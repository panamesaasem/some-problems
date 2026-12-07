"""Use SageMath's Python to compare two exact apolar product ranks modulo 1009."""

from itertools import combinations_with_replacement
from math import factorial, prod

from sage.all import GF, PolynomialRing, matrix


def exponent_vectors(degree, variables):
    return [tuple(indices.count(i) for i in range(variables))
            for indices in combinations_with_replacement(range(variables), degree)]


def add_exponents(a, b):
    return tuple(i + j for i, j in zip(a, b))


def ranks(form):
    ring = form.parent()
    field = ring.base_ring()
    n = ring.ngens()
    quadrics = exponent_vectors(2, n)
    cubics = exponent_vectors(3, n)
    sextics = exponent_vectors(6, n)
    # Each row has been rescaled by its multi-index factorial.
    coefficients = {tuple(a): c * prod(factorial(i) for i in a)
                    for a, c in form.dict().items()}
    catalecticant = matrix(field, [[coefficients.get(add_exponents(a, b), 0)
                                    for b in cubics] for a in quadrics])
    basis = [ring(dict(zip(cubics, row))) for row in catalecticant.right_kernel().basis()]
    products = []
    for f, g in combinations_with_replacement(basis, 2):
        coeffs = {tuple(a): c for a, c in (f * g).dict().items()}
        products.append([coeffs.get(a, 0) for a in sextics])
    return catalecticant.rank(), matrix(field, products).rank()


if __name__ == "__main__":
    ring = PolynomialRing(GF(1009), names=("a", "b", "c", "d", "e"))
    y = ring.gens()
    q = sum(v**2 for v in y)
    diagonal = sum(v**3 for v in y)
    cyclic = sum(v * y[(i + 1) % len(y)]**2 for i, v in enumerate(y))
    for name, cubic, expected in [("diagonal", diagonal, (15, 169)),
                                  ("cyclic", cyclic, (15, 205))]:
        actual = ranks(q * cubic)
        assert actual == expected, (name, actual, expected)
        print(f"{name}: catalecticant rank {actual[0]}, product rank {actual[1]}")
