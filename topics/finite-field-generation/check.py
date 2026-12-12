"""Exact finite checks for README.md. Python 3.10+, standard library only.

Only the exceptional plane case uses enumeration in the proof. The other
checks are independent tests of the indicated finite instances.
"""

from collections import Counter, defaultdict
from itertools import product
from math import gcd


# F4 = F2[w]/(w^2+w+1), in the order 0, 1, w, 1+w.
F4 = range(4)
MUL = ((0, 0, 0, 0), (0, 1, 2, 3), (0, 2, 3, 1), (0, 3, 1, 2))


def plane_group(T):
    """Enumerate the two parameter groups via their four basis generators."""
    points = tuple(product(F4, repeat=2))
    index = {v: i for i, v in enumerate(points)}

    def perm(func):
        return tuple(index[func(x, y)] for x, y in points)

    steps = []
    for c in (1, 2):
        steps.append(perm(lambda x, y: (x ^ MUL[c][T[y]], y)))
        steps.append(perm(lambda x, y: (x, y ^ MUL[c][x])))
    identity = tuple(range(16))
    seen = {identity}
    stack = [identity]
    while stack:
        g = stack.pop()
        for h in steps:
            gh = tuple(g[i] for i in h)
            if gh not in seen:
                seen.add(gh)
                stack.append(gh)
    return len(seen), perm(lambda x, y: (x ^ y, y)) in seen


def check_plane():
    # The images of 1,w specify an arbitrary additive map. The three
    # nonzero scalars, three twisted scalars and nine maps of rank one
    # account for every nonzero map.
    counts = defaultdict(int)
    for a, b in product(F4, repeat=2):
        if not (a or b):
            continue
        T = (0, a, b, a ^ b)
        if len(set(T)) == 2:
            expected = (8 * 168, False)  # kernel of size 2^3, quotient SL3(2)
        elif b == MUL[a][2]:
            expected = (60, True)  # SL2(4)
        else:
            assert T == tuple(MUL[a][MUL[x][x]] for x in F4)
            expected = (2520, False)
        result = plane_group(T)
        assert result == expected, (T, result, expected)
        counts[result] += 1
    print("Plane over F4, (order, contains ordinary unit shear):", dict(counts))


def axpy(x, a, y):
    """x + a*y over F4."""
    return tuple(i ^ MUL[a][j] for i, j in zip(x, y))


def in_span(v, columns):
    pivots = {}
    for c in columns:
        for i in range(len(c)):
            a = c[i]
            if a:
                if i not in pivots:
                    pivots[i] = tuple(MUL[MUL[a][a]][z] for z in c)
                    break
                c = axpy(c, a, pivots[i])
    for i in range(len(v)):
        if v[i]:
            if i not in pivots:
                return False
            v = axpy(v, v[i], pivots[i])
    return True


def half_words(length, starts_upper):
    # A column concatenates its values (y,z) for t=0,1,w,1+w.
    # A new translation parameter contributes the corresponding column
    # of the preceding linear product. The coefficients remain free.
    for params in product(F4, repeat=length):
        u, v = (1, 0) * 4, (0, 1) * 4
        columns = []
        upper = starts_upper
        for a in params:
            if upper:
                columns.append(u)
                v = tuple(z ^ MUL[MUL[a][i // 2]][u[i]] for i, z in enumerate(v))
            else:
                columns.append(v)
                u = axpy(u, a, v)
            upper = not upper
        yield (u, v), tuple(columns)


def realizes_square(pairs):
    # W = P R equals translation by (t^2,0) iff P and R^-1 have equal
    # linear parts and their translations differ by that vector. P has
    # 'pairs' individual factors from the left, R the rest. R^-1 starts
    # in the lower group, with free parameters in the reversed order.
    target = tuple(z for t in F4 for z in (MUL[t][t], 0))
    left = defaultdict(list)
    for matrix, columns in half_words(pairs, True):
        left[matrix].append(columns)
    for matrix, columns in half_words(pairs, False):
        for other in left.get(matrix, ()):
            if in_span(target, columns + other):
                return True
    return False


def check_length():
    # Padding by identity pairs covers every length below five as well.
    assert not realizes_square(5)
    assert realizes_square(6)
    print("Three-space over F4/F2: minimum = 6 pairs")


def check_trace(q, r):
    # Matrix computations in K[t]/(t^r-1), with q = 3, 4 or 5.
    p = 2 if q == 4 else q

    def add(a, b):
        return a ^ b if q == 4 else (a + b) % p

    def neg(a):
        return a if q == 4 else (-a) % p

    def mul(a, b):
        return MUL[a][b] if q == 4 else (a * b) % p

    def term(a, i=0):
        v = [0] * r
        v[i % r] = a
        return tuple(v)

    zero, one = term(0), term(1)

    def plus(u, v):
        return tuple(add(a, b) for a, b in zip(u, v))

    def minus(u):
        return tuple(map(neg, u))

    def times(u, v):
        w = [0] * r
        for i, a in enumerate(u):
            if a:
                for j, b in enumerate(v):
                    k = (i + j) % r
                    w[k] = add(w[k], mul(a, b))
        return tuple(w)

    def U(a):
        return (one, term(a, 1), zero, one)

    def L(a):
        return (one, zero, term(a), one)

    def mm(A, B):
        return tuple(plus(times(A[i], B[j]), times(A[i + 1], B[j + 2]))
                     for i in (0, 2) for j in (0, 1))

    def inv(A):
        a, b, c, d = A
        return d, minus(b), minus(c), a

    def power(A, n):
        out = U(0)
        while n:
            if n & 1:
                out = mm(out, A)
            n //= 2
            A = mm(A, A)
        return out

    def conj(A, B):
        return mm(mm(A, B), inv(A))

    def comm(A, B):
        return mm(conj(A, B), inv(B))

    def at_one(poly):
        y = 0
        for x in poly:
            y = add(y, x)
        return y

    def swap(a):
        # Evaluates to [[0,a],[-1/a,0]] at t=1.
        b = next(b for b in range(q) if mul(a, b) == 1)
        return mm(mm(U(a), L(neg(b))), U(a))

    if p == 2:
        A = mm(mm(U(2), L(2)), mm(U(3), L(3)))
    else:
        A = mm(U(1), L((-4) % p))

    # Move the eigenline of A(1) to the first coordinate.
    if not at_one(A[1]):
        A = conj(swap(1), A)
    for a in range(q):
        candidate = conj(L(a), A)
        if not at_one(candidate[2]):
            A = candidate
            break
    assert not at_one(A[2]) and at_one(A[1])
    h, m = 1, r
    while m % p == 0:
        h, m = h * p, m // p
    # All m-th roots lie in the field of size q^phi(m).
    phi = sum(gcd(a, m) == 1 for a in range(1, m + 1))
    M = q ** (2 * phi) - 1
    B = power(A, h * M)
    if h > 1 and p == 2:
        B = comm(mm(swap(2), inv(swap(1))), B)
    elif h > 1:
        B = comm(U(1), comm(B, conj(swap(1), B)))
    assert B[0] == B[3] == one and B[2] == zero
    assert len(set(B[1])) == 1 and B[1][0], (q, r, B)


def orbit_bound(gens):
    # All permutations extend by the identity on the unused bytes.
    identity = bytes(range(256))
    order = 1
    for v in (1, 2, 4, 8, 16, 32):
        reps = {v: identity}
        queue = [v]
        for x in queue:
            for g in gens:
                if g[x] not in reps:
                    reps[g[x]] = reps[x].translate(g)
                    queue.append(g[x])
        order *= len(queue)
        inverse = {}
        for x, rep in reps.items():
            inv = bytearray(identity)
            for i in range(64):
                inv[rep[i]] = i
            inverse[x] = bytes(inv)
        # Any selection of Schreier generators gives a subgroup of the
        # stabilizer. Truncation only weakens the lower bound.
        stabilizer = {}
        for x in queue:
            for g in gens:
                h = reps[x].translate(g).translate(inverse[g[x]])
                if h != identity:
                    stabilizer[h] = None
            if len(stabilizer) >= 70:
                break
        gens = list(stabilizer)
    return order


def check_eight():
    # F8 = F2[z]/(z^3+z+1).
    def product8(x, y):
        value = 0
        while y:
            if y & 1:
                value ^= x
            y >>= 1
            x = (x << 1) ^ (11 if x & 4 else 0)
        return value

    def perm(f):
        return bytes(f(i & 7, i >> 3) for i in range(64)) + bytes(range(64, 256))

    lower = [perm(lambda x, y: x + 8 * (y ^ product8(b, x))) for b in (1, 2, 4)]
    counts = Counter()
    # The only proper subfield of F8 is F2. For a nonscalar map, the
    # stabilizer has order |SL_m(2)| * 2^(m * dim W). Scalar multiplication
    # gives SL_2(8). These are a priori upper bounds from the fixed space.
    for code in range(1, 512):
        a, b, c = code & 7, (code >> 3) & 7, code >> 6
        if next(v for v in (a, b, c) if v) != 1:
            continue  # Nonzero scalar multiples give the same generating sets.
        T = (0, a, b, a ^ b, c, a ^ c, b ^ c, a ^ b ^ c)
        upper = [perm(lambda x, y: (x ^ product8(t, T[y])) + 8 * y) for t in (1, 2, 4)]
        d = len(set(T)).bit_length() - 1
        m = 3 + d
        expected = 8 * (64 - 1) if T == tuple(range(8)) else 2 ** (m * (3 - d))
        if T != tuple(range(8)):
            for i in range(m):
                expected *= 2 ** m - 2 ** i
        got = orbit_bound(upper + lower)
        assert got == expected, (code, T, got, expected)
        counts[got] += 1
    assert sum(counts.values()) == 73
    print("Plane over F8, counts by verified order:", dict(counts))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so that all assertions are checked.")
    check_plane()
    check_eight()
    check_length()
    for q in (3, 4, 5):
        for r in range(1, 17):
            check_trace(q, r)
    print("Trace extraction: q = 3, 4, 5 and 1 <= r <= 16 passed")
