"""Finite checks for Sections 2, 5 and 6 and the Engel note, Section 7. Run with Python 3.10+ without -O.

These check specified identities, residue-field cyclicity and root lists.
They do not prove the existence of global sections or the theorems.
"""

from fractions import Fraction
from itertools import combinations, product
from random import Random

rng = Random(202612)
if not __debug__:
    raise RuntimeError("Run without -O to enable assertions.")


def rank(rows, p=None):
    """Gaussian elimination over Q or a prime field."""
    a = [[x % p if p else Fraction(x) for x in row] for row in rows]
    r = 0
    for j in range(len(a[0])):
        i = next((i for i in range(r, len(a)) if a[i][j]), None)
        if i is None:
            continue
        a[r], a[i] = a[i], a[r]
        inv = pow(a[r][j], -1, p) if p else 1 / a[r][j]
        for k in range(r + 1, len(a)):
            if a[k][j] == 0:
                continue
            c = a[k][j] * inv
            for l in range(j, len(a[0])):
                a[k][l] -= c * a[r][l]
                if p:
                    a[k][l] %= p
        r += 1
        if r == len(a):
            break
    return r


def roots():
    # Coordinates of Euclidean roots are doubled. G2 uses its simple basis.
    def singles(n):
        return {tuple(s * (i == j) for j in range(n))
                for i in range(n) for s in (-2, 2)}

    def pairs(n):
        return {tuple(s * (i == k) + t * (j == k) for k in range(n))
                for i, j in combinations(range(n), 2)
                for s, t in product((-2, 2), repeat=2)}

    def check(root_set, chosen, r):
        assert set(chosen) <= root_set
        assert rank(chosen) == r
        for i in range(len(chosen)):
            assert rank(chosen[:i] + chosen[i + 1:]) == r
        for x, y in combinations(chosen, 2):
            assert tuple(a + b for a, b in zip(x, y)) not in root_set

    for r in range(3, 10):
        s = sorted(x for x in pairs(r) if x[0] == 2)
        check(pairs(r) | singles(r), s, r)
        if r >= 4:
            check(pairs(r), s, r)
        if r == 4:
            check(pairs(r) | singles(r) | set(product((-1, 1), repeat=4)), s, r)
    e8 = pairs(8) | {x for x in product((-1, 1), repeat=8) if x.count(-1) % 2 == 0}
    e7 = {x for x in e8 if x[6] == -x[7]}
    e6 = {x for x in e7 if x[5] == x[6]}
    assert tuple(map(len, (e6, e7, e8))) == (72, 126, 240)
    for r, rs in enumerate((e6, e7, e8), 6):
        s = sorted(x for x in rs if x[0] == 2 and
                   (r == 8 or not any(x[r - 1:])))
        if r != 8:
            s += sorted(x for x in rs if x[0] == 1 and x[6:] == (1, -1))[:2]
        check(rs, s, r)
    check({(1, 0), (0, 1), (1, 1), (2, 1), (3, 1), (3, 2)},
          [(2, 1), (3, 1), (3, 2)], 2)


def matrix(n, diag=0):
    return [[diag * (i == j) for j in range(n)] for i in range(n)]


def mul(x, y):
    return [[sum(a * b for a, b in zip(row, col))
             for col in zip(*y)] for row in x]


def trprod(x, y):
    return sum(a * b for row, col in zip(x, zip(*y)) for a, b in zip(row, col))


def verify(x, target, p, exact):
    n = len(x)
    powers = []
    power = matrix(n, 1)
    for _ in range(n):
        t = trprod(target, power)
        assert t == 0 if exact else t % p == 0
        powers.append(sum(power, []))
        power = mul(power, x)
    assert rank(powers, p) == n


def local_case(n, p, case, e):
    """Use integral lifts with j,a powers of p. Equations (6) hold over Z."""
    m, l = n - 1, n - 2
    modulus = p ** e
    rnd = lambda: rng.randrange(-p, p + 1)
    unit = lambda: rng.randrange(1, p)
    j, a = 1, 1
    C = [[rnd() for _ in range(m)] for _ in range(m)]
    c = [rnd() for _ in range(l)]
    if case == "J":
        assert n % modulus == 0
        j = modulus
        t, d = j * rnd(), j * rnd()
        c = [j * unit()] + [j * rnd() for _ in range(l - 1)]
        C = [[j * C[i][k] + (i == k) for k in range(m)] for i in range(m)]
    elif case == "shared":
        a, t = modulus, unit()
        d = a * ((c[0] + unit()) * pow(t, -1, p) % p)
        assert (t*d - a*c[0]) % (p*a) != 0
        C[-1][0] = unit()
        hinvc = c[1:] + [c[0] * pow(t, -1, p)]
        C[-1][-1] = sum(x*y for x, y in zip(C[-1], hinvc)) + unit()
    else:
        assert case == "extra" and p > m + 1
        a, d = modulus, unit()
        t = next(i for i in range(1, p) if (pow(d, l, p)-i) % p)
        C[-1][0] = unit()
    B = matrix(m)
    for i in range(l - 1):
        B[i + 1][i] = 1
    B[0][l - 1], B[-1][l - 1], B[-1][-1] = t, a, d
    for i in range(l):
        B[i][-1] = c[i]
    powers = [B]
    while len(powers) < m:
        powers.append(mul(powers[-1], B))
    if case == "extra":
        # Solve the trace congruence by varying C_PP for the fixture.
        F = [[x - t*y for x, y in zip(row, row0)] for row, row0 in zip(powers[-1], B)]
        C[-1][-1] -= trprod(C, F) * pow(F[-1][-1], -1, a) % a
    z = [-trprod(C, power) for power in powers]
    assert all(v % j == 0 for v in z)
    assert (z[-1] - t*z[0]) % (j*a) == 0
    u = [v//j for v in z[:-1]] + [(z[-1] - t*z[0])//(j*a)]
    x = [[0] + u] + [[0] + row for row in B]
    h = -sum(C[i][i] for i in range(m))
    target = [[h] + [rnd() for _ in range(m)]] + [
        [j * (i == 0)] + row for i, row in enumerate(C)]
    if case == "J":
        target[0][1:] = [j * rnd() for _ in range(m)]
        assert h % j == 1
    verify(x, target, p, True)


def weighted():
    count = 0
    for n in range(3, 10):
        for p in (2, 3, 5):
            if (n, p) == (3, 2):
                continue
            b = 2 if (n-1) % p else 3
            s = n-b+1
            for d, j, r, a, gamma in product(range(p), repeat=5):
                B, C = -s*d*gamma, j*gamma
                if r == 0 and C % p == 0:
                    continue
                if a == 0 and r * B % p == 0:
                    continue
                x, target = matrix(n), matrix(n, d)
                target[0][0] -= n*d
                target[b-1][0] = j
                for i in range(n-1):
                    x[i+1][i] = 1
                x[b-1][b-2], x[-1][-2] = r, a
                x[0][-1], x[b-1][-1] = B, C
                verify(x, target, p, False)
                count += 1
    for j, t, r, a, gamma, c in product(range(2), repeat=6):
        f, d = r*t + a*gamma, t*j
        if not a and (not (r*t*gamma) or c):
            continue
        if not r and not ((f*f-f-a*c) % 2):
            continue
        x = [[f, t, t*gamma], [r, 1, c], [0, a, 0]]
        target = [[0, 0, 0], [j, d, 0], [0, 0, d]]
        verify(x, target, 2, False)
        count += 1
    return count


def engel_three():
    """Check all entries of the rank-three construction over five fields."""
    count = 0
    for p in (5, 7, 11, 13, 17):
        def mul(left, right):
            return [[sum(x*y for x, y in zip(row, col)) % p
                     for col in zip(*right)] for row in left]

        for b, c, r in product(range(p), repeat=3):
            if (27*b**2 - 4*c**3*r - 1) % p:
                continue
            x = [[0, 0, b], [1, 0, c], [0, r, 0]]
            y = [[18*b*c, 27*b*b - 8*c**3*r, 6*b*c*c],
                 [6*c*c, -9*b*c, 2*c**3], [-27*b, 6*r*c*c, -9*b*c]]
            xy, yx = mul(x, y), mul(y, x)
            target = [[-2, 0, -2*c], [0, 1, 0], [0, 0, 1]]
            for i, j in product(range(3), repeat=2):
                assert (xy[i][j] - yx[i][j] - target[i][j]) % p == 0
            for z in (y, xy, mul(x, xy)):
                assert sum(z[i][i] for i in range(3)) % p == 0
            count += 1
    assert count == 648
    return count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so assertions are enabled.")
    print("Rank-three Engel triples passed:", engel_three())
    roots()
    print("Root lists and deletion ranks passed.")
    totals = {"shared": 0, "extra": 0, "J": 0}
    for size in range(3, 10):
        for prime in (2, 3, 5, 7, 11, 13):
            for exponent in (1, 2, 3):
                for kind in totals:
                    if kind == "J" and size % prime**exponent:
                        continue
                    if kind == "extra" and prime <= size:
                        continue
                    for repeat in range(4):
                        local_case(size, prime, kind, exponent)
                        totals[kind] += 1
    print("Local trace and cyclicity checks passed:", totals)
    print("Weighted and characteristic-two cases passed:", weighted())
