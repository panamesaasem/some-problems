"""Finite exact checks for the Avdeev--Zaitseva series. Python 3.10+."""
from collections import defaultdict
from fractions import Fraction
from math import comb, gcd


def basis(n):
    return [(i, j) for j in range(2*n+3) for i in range(2*n+1)
            if not ((j >= 2 and i >= n) or (j >= n+3 and i))]


def reduce_monomial(n, i, j):
    while True:
        if j >= 2*n+3 or (i and j >= n+3):
            return None
        if i >= n and j >= 2:
            i, j = i-n, j+n
        elif i >= 2*n+1:
            i, j = i-2*n, j+n+1
        else:
            return i, j


def jacobian(n):
    """Sparse columns of the differential of all three original relations."""
    for variable in (0, 1):
        for i, j in basis(n):
            col = defaultdict(int)
            for row, terms in enumerate([
                    [(1, 0, 2*n+3)],
                    [(1, n, 2), (-1, 0, n+2)],
                    [(1, 2*n+1, 0), (-1, 1, n+1)]]):
                for sign, a, b in terms:
                    coeff = sign*(a, b)[variable]
                    if coeff:
                        mon = reduce_monomial(n, i+a-1+variable, j+b-variable)
                        if mon is not None:
                            col[row, mon] += coeff
            yield col


def rank(columns, p):
    def scalar(t):
        return t % p if p else Fraction(t)

    pivots = {}
    for raw in columns:
        v = {k: scalar(t) for k, t in raw.items() if scalar(t)}
        while v:
            lead = min(v)
            val = v[lead]
            if lead not in pivots:
                inv = pow(val, -1, p) if p else 1/val
                pivots[lead] = {k: scalar(t*inv) for k, t in v.items()}
                break
            for k, t in pivots[lead].items():
                z = scalar(v.get(k, 0)-val*t)
                if z:
                    v[k] = z
                else:
                    v.pop(k, None)
    return len(pivots)


def predicted_rank(n, p):
    if p == 2:
        return 4*n+2 if n % 2 else 4*n-1+int(n == 2)
    if p and n % p == 0:
        return 5*n+1
    if p and (n-1) % p == 0:
        return 6*n-1
    return 6*n+1


def check_ranks():
    count = 0
    for n in range(2, 31):
        assert len(basis(n)) == n*n+6*n+2
        cols = list(jacobian(n))
        for p in (0, 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
            value = rank(cols, p)
            assert value == predicted_rank(n, p), (n, p, value, predicted_rank(n, p))
            count += 1
    print(f"Verified {count} exact Jacobian ranks.")


def verify_substitution(n, char_two):
    """Treat c,d as indeterminates. Check four expansions over Z or F_2."""
    q = n if char_two else n+1
    H, T = (0, n+2), (1, n+1)

    def verify(a, b, factor, rhs):
        terms = defaultdict(int)

        def put(coeff, i, j, c, d):
            mon = reduce_monomial(n, i, j)
            if mon is not None:
                terms[mon, c, d] += coeff

        for i in range(a+1):
            for j in range(b+1):
                put(comb(a, i)*comb(b, j), a-i+q*j, n*i+b-j, i, j)
        for coeff, i, j, c, d in rhs:
            put(-coeff, factor[0]+i, factor[1]+j, c, d)
        residue = {k: v for k, v in terms.items() if (v % 2 if char_two else v)}
        assert not residue, (n, q, a, b, residue)

    unit = [(1, 0, 0, 0, 0)]
    P = unit + [(n, n-1, 0, 1, 0)]
    R = unit[:]
    S = unit[:]
    Q = unit + [(1, n-1, 0, 1, 0)]
    if char_two:
        P.append((1, 0, n-1, 0, 2))
        R.append((n, 0, n-1, 0, 1))
    else:
        P.append((2, 1, 0, 0, 1))
    if n == 2:
        P.append((1, 0, 2, 2, 0))
        S.append((5, 1, 1, 1, 0))
        if char_two:
            Q.extend([(1, 0, 1, 0, 1), (1, 1, 1, 1, 1), (1, 0, 1, 0, 2)])
        else:
            Q.append((3, 1, 1, 0, 1))
    verify(n, 2, H, P)
    verify(0, n+2, H, R)
    verify(2*n+1, 0, T, S)
    verify(1, n+1, T, Q)


def check_expansions():
    for n in range(2, 101):
        for char_two in (False, True):
            verify_substitution(n, char_two)
    print("Verified 792 expansions over the integers and in characteristic 2.")


def count_points(n, p):
    """Count F_p automorphisms by imposing the three original relations.

    The coefficients of X,Y in m are variables. A monomial in them is
    a sorted tuple of variable indices. For F_p-valued functions Frobenius
    fixes every variable, making large powers cheap.
    """
    mons = [m for m in basis(n) if m != (0, 0)]
    size = len(mons)

    def add(poly, key, val):
        new = (poly.get(key, 0)+val) % p
        if new:
            poly[key] = new
        else:
            poly.pop(key, None)

    def times(f, g):
        out = {}
        for ((i, j), a), u in f.items():
            for ((r, s), b), v in g.items():
                prod = reduce_monomial(n, i+r, j+s)
                if prod is not None:
                    add(out, (prod, tuple(sorted(a+b))), u*v)
        return out

    def power(f, a):
        if a == 1:
            return f
        if a % p:
            return times(f, power(f, a-1))
        out = {}
        for ((i, j), indices), val in power(f, a//p).items():
            prod = reduce_monomial(n, p*i, p*j)
            if prod is not None:
                add(out, (prod, indices), val)
        return out

    X = {(m, (i,)): 1 for i, m in enumerate(mons)}
    Y = {(m, (i+size,)): 1 for i, m in enumerate(mons)}
    a, b = mons.index((1, 0)), mons.index((0, 1))
    # det^(p-1) = 1 exactly when the linear part is invertible.
    det = {((0, 0), (a, b+size)): 1, ((0, 0), (b, a+size)): p-1}
    equations = []
    for f, g in [(power(det, p-1), {((0, 0), ()): 1}),
                 (power(Y, 2*n+3), {}),
                 (times(power(X, n), power(Y, 2)), power(Y, n+2)),
                 (power(X, 2*n+1), times(X, power(Y, n+1)))]:
        grouped = defaultdict(dict)
        for (mon, indices), value in f.items():
            add(grouped[mon], indices, value)
        for (mon, indices), value in g.items():
            add(grouped[mon], indices, -value)
        equations.extend(eq for eq in grouped.values() if eq)

    def solve(system, remaining, linear=(a, b, a+size, b+size)):
        if not system:
            return p**remaining
        if any(len(eq) == 1 and () in eq for eq in system):
            return 0
        # A coefficient that occurs only linearly can be solved for
        # without branching, even if the remaining terms are nonlinear.
        nonlinear = {i for eq in system for m in eq if len(m) > 1 for i in m}
        for pivot in system:
            v = next((m for m in pivot if len(m) == 1 and m[0] not in nonlinear), None)
            if v is None:
                continue
            reduced = []
            inv = pow(pivot[v], -1, p)
            for eq in system:
                if v not in eq:
                    reduced.append(eq)
                    continue
                new = eq.copy()
                for key, coeff in pivot.items():
                    add(new, key, -eq[v]*inv*coeff)
                if new:
                    reduced.append(new)
            return solve(reduced, remaining-1, tuple(i for i in linear if i != v[0]))
        # Branch on a variable of a short equation.
        shortest = min(system, key=lambda eq: len(eq)-int(() in eq))
        var = linear[0] if linear else min((m for m in shortest if m), key=len)[0]
        systems = [[] for _ in range(p)]
        for eq in system:
            if all(var not in m for m in eq):
                for sub in systems:
                    sub.append(eq)
                continue
            restricted = [{} for _ in range(p)]
            for m, val in eq.items():
                deg = m.count(var)
                tail = tuple(i for i in m if i != var)
                for c in range(p):
                    add(restricted[c], tail, val*c**deg)
            for c, poly in enumerate(restricted):
                if poly:
                    systems[c].append(poly)
        return sum(solve(sub, remaining-1, linear[1:]) for sub in systems)

    return solve(equations, 2*size)


def predicted_codimension(n, p):
    def prime_to_p(a):
        while a % p == 0:
            a //= p
        return a

    if p == 2:
        if n % 2:
            return 4*n+2+prime_to_p(n-1)
        return 4*n+1+2*prime_to_p(n)
    if n % p == 0:
        return 5*n+1+prime_to_p(n)
    if (n-1) % p == 0:
        return 6*n
    return 6*n+1


def check_orders():
    count = 0
    for p, largest in ((2, 11), (3, 10), (5, 6)):
        for n in range(2, largest+1):
            value = count_points(n, p)
            dim = 2*len(basis(n))-predicted_codimension(n, p)
            expected = gcd(p-1, n*(n-1))*p**dim
            assert value == expected, (p, n, value, expected)
            count += 1
    print(f"Verified {count} group orders by direct finite-field counting.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so that assertions are checked.")
    check_ranks()
    check_expansions()
    check_orders()
