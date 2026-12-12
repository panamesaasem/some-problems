"""Finite exact checks for the Avdeev--Zaitseva series. Python 3.10+."""
from collections import defaultdict
from fractions import Fraction
from math import comb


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


if __name__ == "__main__":
    count = 0
    for n in range(2, 31):
        assert len(basis(n)) == n*n+6*n+2
        cols = list(jacobian(n))
        for p in (0, 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
            value = rank(cols, p)
            assert value == predicted_rank(n, p), (n, p, value, predicted_rank(n,p))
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


if __name__ == "__main__":
    for n in range(2, 101):
        for char_two in (False, True):
            verify_substitution(n, char_two)
    print("Verified 792 expansions over the integers and in characteristic 2.")


def binary_automorphisms(n):
    """Count F_2 points from the original equations in arbitrary X,Y in m.

    Use Boolean polynomials (each variable squares to itself). Monomials in
    the coefficients are bit masks. Symmetric difference adds polynomials.
    """
    mons = [m for m in basis(n) if m != (0, 0)]
    size = len(mons)

    def toggle(terms, key):
        if key in terms:
            terms.remove(key)
        else:
            terms.add(key)

    def times(f, g):
        out = set()
        for (i, j), a in f:
            for (r, s), b in g:
                prod = reduce_monomial(n, i+r, j+s)
                if prod is not None:
                    toggle(out, (prod, a | b))
        return out

    def power(f, a):
        if a == 1:
            return f
        if a % 2:
            return times(f, power(f, a-1))
        out = set()
        for (i, j), mask in power(f, a//2):
            prod = reduce_monomial(n, 2*i, 2*j)
            if prod is not None:
                toggle(out, (prod, mask))
        return out

    def variable(m, offset):
        return 1 << (mons.index(m)+offset)

    X = {(m, variable(m, 0)) for m in mons}
    Y = {(m, variable(m, size)) for m in mons}
    equations = [{0, variable((1, 0), 0) | variable((0, 1), size),
                     variable((0, 1), 0) | variable((1, 0), size)}]
    for f in (power(Y, 2*n+3),
              times(power(X, n), power(Y, 2)) ^ power(Y, n+2),
              power(X, 2*n+1) ^ times(X, power(Y, n+1))):
        grouped = defaultdict(set)
        for mon, mask in f:
            grouped[mon].add(mask)
        equations.extend(grouped.values())

    def solve(system, remaining):
        if not system:
            return 1 << remaining
        if {0} in system:
            return 0
        # Branch on a variable of a short equation.
        shortest = min(system, key=lambda eq: len(eq-{0}))
        m = min(shortest-{0}, key=int.bit_count)
        bit = m & -m
        zero, one = [], []
        for eq in system:
            restricted = {a for a in eq if not a & bit}
            if restricted:
                zero.append(restricted)
            restricted = restricted ^ {a ^ bit for a in eq if a & bit}
            if restricted:
                one.append(restricted)
        return solve(zero, remaining-1) + solve(one, remaining-1)

    return solve(equations, 2*size)


if __name__ == "__main__":
    for n in range(2, 8):
        value = binary_automorphisms(n)
        odd_part = n if n % 2 == 0 else n-1
        while odd_part % 2 == 0:
            odd_part //= 2
        codim = 4*n + (2+odd_part if n % 2 else 1+2*odd_part)
        assert value == 2**(2*len(basis(n))-codim), (n, value)
        print(f"Verified |Aut(A_{n})(F_2)| = 2^{value.bit_length()-1}.")
