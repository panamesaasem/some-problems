"""Polynomial identities for the two explicit families, over the integers."""
from collections import Counter
from itertools import product
from math import comb


# All coefficients in the displayed multiplication laws are nonnegative.
# Represent a monomial by the sorted tuple of its variable indices.
ONE = Counter({(): 1})


def multiply(*polynomials):
    result = ONE
    for polynomial in polynomials:
        new = Counter()
        for u, a in result.items():
            for v, b in polynomial.items():
                new[tuple(sorted(u + v))] += a * b
        result = new
    return result


def power(x, n):
    assert n >= 0
    return multiply(*([x] * n))


def weight(g, w):
    assert len(g) == len(w)
    return multiply(*(power(x, n) for x, n in zip(g, w)))


def corank_two(a, b, d, offset):
    # The second pair is (d*a + offset, d*b + offset).
    def shifted(w, i):
        return tuple(i * x + z for x, z in zip(w, offset))

    def law(left, right):
        *g, x, u = left
        *h, y, v = right
        first = multiply(weight(h, b), x) + multiply(weight(g, a), y)
        last = (multiply(weight(h, shifted(b, d)), u)
                + multiply(weight(g, shifted(a, d)), v))
        for j in range(1, d):
            term = multiply(weight(g, shifted(a, d - j)),
                            weight(h, shifted(b, j)), power(x, j), power(y, d - j))
            last.update({key: comb(d, j) * value for key, value in term.items()})
        return tuple(multiply(p, q) for p, q in zip(g, h)) + (first, last)

    return law


def external_center(a, b):
    def law(left, right):
        t, x, y, z = left
        T, X, Y, Z = right
        p, q = power(t, a), power(T, b)
        return (multiply(t, T), x + X, multiply(p, Y) + multiply(q, y),
                multiply(p, Z) + multiply(q, z) + multiply(x, p, Y))

    return law


def check(law, rank, n):
    def point(start):
        return tuple(Counter({(i,): 1}) for i in range(start, start + n))

    x, y, z = (point(j * n) for j in range(3))
    identity = (ONE,) * rank + (Counter(),) * (n - rank)
    assert law(x, identity) == x == law(identity, x)
    assert law(law(x, y), z) == law(x, law(y, z))


if __name__ == "__main__":
    for r, limit, max_degree in [(1, 4, 6), (2, 2, 4)]:
        total = 0
        weights = list(product(range(limit + 1), repeat=r))
        for a, b in product(weights, repeat=2):
            bounds = [range(-min(i, j), 2) for i, j in zip(a, b)]
            for delta in product(*bounds):
                if min(delta) >= 0:
                    continue
                for d in range(2, max_degree + 1):
                    check(corank_two(a, b, d, delta), r, r + 2)
                    total += 1
        print("Rank", r, "corank two with a correction term:", total)

    pairs = [(a, b) for a, b in product(range(1, 6), repeat=2) if a != b]
    for a, b in pairs:
        check(external_center(a, b), 1, 4)
    print("External center:", len(pairs))
