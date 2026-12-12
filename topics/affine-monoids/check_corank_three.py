"""Compare the two boundary tests for corank three over Q. Run with Python 3.10+."""

from collections import Counter, defaultdict
from functools import cache
from itertools import product
from math import comb, gcd


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def scale(a, n):
    return tuple(x * n for x in a)


def fits(a, b):
    return all(x <= y for x, y in zip(a, b))


def primitive(row):
    row = {i: x for i, x in row.items() if x}
    if not row:
        return {}
    factor = gcd(*row.values())
    if row[min(row)] < 0:
        factor = -factor
    return {i: x // factor for i, x in row.items()}


def rank(rows):
    """Fraction-free elimination, with sparse rows indexed by column."""
    basis = {}
    for raw in rows:
        row = primitive(raw)
        while row:
            pivot = min(row)
            if pivot not in basis:
                basis[pivot] = row
                break
            prev = basis[pivot]
            u, v = prev[pivot], row[pivot]
            row = primitive({i: u * row.get(i, 0) - v * prev.get(i, 0)
                             for i in row.keys() | prev.keys()})
    return len(basis)


@cache
def expand(p, q, d):
    """Mixed part of (x+X)^p (y+Y+F(x+X)-F(x)-F(X))^q."""
    # A tuple is the exponent vector on x,y,X,Y.
    coefficients = {(i, 0, p-i, 0): comb(p, i) for i in range(p+1)}
    summands = {(0, 1, 0, 0): 1, (0, 0, 0, 1): 1}
    for i in range(1, d):
        summands[i, 0, d-i, 0] = comb(d, i)
    for _ in range(q):
        result = defaultdict(int)
        for exponent, coefficient in coefficients.items():
            for term, multiple in summands.items():
                result[add(exponent, term)] += coefficient * multiple
        coefficients = result
    return tuple((term, coefficient) for term, coefficient in coefficients.items()
                 if any(term[:2]) and any(term[2:]))


def systems(alpha, beta, d, eps, extra_degree=2):
    """Column zero is the constant term. Other columns are coefficients of Q."""
    w = tuple(a + b for a, b in zip(alpha, beta))
    c = tuple(add(a, scale(b, -1)) for a, b in zip(alpha, beta))
    cutoff = sum(w[1]) + sum(w[2]) + 2
    terms = [(p, n-p) for n in range(2, cutoff + extra_degree + 1)
             for p in range(n+1)
             if add(scale(c[0], p), scale(c[1], n-p)) == c[2]
             and not fits(add(scale(w[0], p), scale(w[1], n-p)), w[2])]

    @cache
    def allowed(side, i, j):
        weights = (alpha, beta)[side]
        return fits(add(scale(weights[0], i), scale(weights[1], j)), weights[2])

    full, deriv = defaultdict(Counter), defaultdict(Counter)

    def monomial(term, column, value):
        i, j, k, l = term
        if not (allowed(0, i, j) and allowed(1, k, l)):
            full[term][column] += value

    def operator(side, direction, i, j, column, value):
        if not allowed(side, i, j):
            deriv[side, direction, i, j][column] += value

    # Double the whole system so that the alternating term is integral.
    if eps:
        monomial((1, 0, 0, 1), 0, 1)
        monomial((0, 1, 1, 0), 0, -1)
        if d:
            monomial((1, 0, d, 0), 0, -1)
            monomial((d, 0, 1, 0), 0, 1)
        for side, sign in enumerate((1, -1)):
            operator(side, 0, 0, 1, 0, -sign)
            operator(side, 1, 1, 0, 0, sign)
            if d:
                operator(side, 0, d, 0, 0, sign)

    for column, (p, q) in enumerate(terms, start=1):
        for term, coefficient in expand(p, q, d):
            monomial(term, column, 2 * coefficient)
        for side in range(2):
            if p:
                operator(side, 0, p-1, q, column, 2*p)
            if q:
                operator(side, 1, p, q-1, column, 2*q)
                if d:
                    operator(side, 0, p+d-1, q-1, column, 2*d*q)
    return terms, list(full.values()), list(deriv.values()), cutoff


def compare(alpha, beta, d, eps):
    terms, full, deriv, cutoff = systems(alpha, beta, d, eps)
    # Equality of augmented row spaces checks every coefficient simultaneously.
    size = rank(full)
    assert size == rank(deriv) == rank(full + deriv), (alpha, beta, d, eps)
    inconsistent = size > rank([{i: a for i, a in row.items() if i} for row in full])
    if not inconsistent:
        # Check two further degrees beyond the proposed cutoff. A forced
        # coefficient vanishes iff its unit vector lies in the row space.
        forced = [{i: 1} for i, (p, q) in enumerate(terms, start=1)
                  if p + q > cutoff]
        assert rank(deriv + forced) == size, (alpha, beta, d, eps)
    return None if inconsistent else len(terms) - size


def example(a, b, d, eps, doubled_q, expected):
    alpha, beta = tuple((i,) for i in a), tuple((i,) for i in b)
    terms, full, deriv, _ = systems(alpha, beta, d, eps)
    assert set(doubled_q) <= set(terms)
    vector = [2] + [doubled_q.get(term, 0) for term in terms]
    for equations in (full, deriv):
        ok = all(sum(v * vector[i] for i, v in row.items()) == 0 for row in equations)
        assert ok == expected


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    for r, entry_max in ((1, 2), (2, 1)):
        vectors = tuple(product(range(entry_max+1), repeat=r))
        counts = Counter()
        for weights in product(vectors, repeat=6):
            alpha, beta = weights[:3], weights[3:]
            w = tuple(a + b for a, b in zip(alpha, beta))
            c = tuple(add(a, scale(b, -1)) for a, b in zip(alpha, beta))
            degrees = [0]  # 0 denotes F=0.
            for d in range(2, entry_max+2):
                if (scale(c[0], d) == c[1] and fits(scale(w[0], d-1), w[1])
                        and not fits(scale(w[0], d), w[1])):
                    degrees.append(d)
            for eps in (0, 1):
                if eps and add(c[0], c[1]) != c[2]:
                    continue
                if not eps and not sum(w[0]) <= sum(w[1]) <= sum(w[2]):
                    continue
                for d in degrees:
                    dimension = compare(alpha, beta, d, eps)
                    counts['systems'] += 1
                    counts['nonzero F'] += bool(d)
                    counts['Heisenberg'] += eps
                    counts['inconsistent'] += dimension is None
        print(f"rank {r}:", dict(counts))

    # The alternating law needs the xy/2 correction at this boundary.
    example((0, 1, 0), (1, 0, 0), 0, 1, {(1, 1): 1}, True)
    example((0, 1, 0), (1, 0, 0), 0, 1, {}, False)
    # The nontrivial torus action with two independent parameters.
    sharp_a, sharp_b = ((3,), (5,), (7,)), ((2,), (3,), (4,))
    terms, _, _, _ = systems(sharp_a, sharp_b, 2, 1)
    assert set(terms) == {(1, 1), (3, 0)}
    assert compare(sharp_a, sharp_b, 2, 1) == 2

    # Here F=x^2. The two higher terms must cancel in D_x Q.
    for eps in (0, 1):
        example((1, 1, 2), (1, 1, 2), 2, eps, {(2, 1): 2, (4, 0): -1}, True)
        example((1, 1, 2), (1, 1, 2), 2, eps, {(2, 1): 2}, False)
        for n in range(4, 9):
            weights = ((1,), (1,), (n-1,))
            assert compare(weights, weights, 0, eps) == n+1
    print("All row spaces, example checks and binary-form dimensions agree.")


if __name__ == "__main__":
    main()
