"""Reproduce the two exceptional finite-field cases in criterion.md."""
from collections import Counter
from itertools import combinations, product


def unit(n, i):
    return tuple(int(i == j) for j in range(n))


class Span:
    """Incremental elimination over a prime field."""

    def __init__(self, p):
        self.p = p
        self.rows = {}

    def add(self, v):
        for i in range(len(v)):
            if not v[i]:
                continue
            if i not in self.rows:
                scale = pow(v[i], -1, self.p)
                self.rows[i] = tuple(scale * a % self.p for a in v)
                return
            v = tuple((a - v[i] * b) % self.p for a, b in zip(v, self.rows[i]))

    def __len__(self):
        return len(self.rows)


def gl3(x, y):
    # First six coordinates are off-diagonal entries in row-major order.
    # The next two multiply E11-E33 and E22-E33. The last is the identity.
    def matrix(v):
        a, b, c, d, e, f, u, w, z = v
        return ((u ^ z, a, b), (c, w ^ z, d), (e, f, u ^ w ^ z))

    X, Y = matrix(x), matrix(y)

    def entry(i, j):
        return sum(X[i][k] * Y[k][j] - Y[i][k] * X[k][j] for k in range(3)) % 2

    off = tuple(entry(i, j) for i in range(3) for j in range(3) if i != j)
    return off + (entry(0, 0), entry(1, 1), 0)


def sch1(x, y):
    # sl2 in basis H,E,F acting on its standard module, then the center.
    a, b, c, u, v, _ = x
    A, B, C, U, V, _ = y
    coordinates = (b*C-c*B, 2*(a*B-b*A), 2*(c*A-a*C),
                   a*U+b*V-A*u-B*v, c*U-a*V-C*u+A*v, u*V-v*U)
    return tuple(t % 3 for t in coordinates)


def verify(bracket, p, n):
    # Both examples have a one-dimensional center in the final coordinate.
    basis = [unit(n, i) for i in range(n)]
    pairs = list(combinations(range(n-1), 2))

    def wedge(x, y):
        return tuple((x[i]*y[j]-x[j]*y[i]) % p for i, j in pairs)

    def minus(a, b):
        return tuple((u-v) % p for u, v in zip(a, b))

    def cyclic(f, x, y, z):
        return tuple(sum(t) % p for t in zip(f(x, y, z), f(y, z, x), f(z, x, y)))

    ad = Span(p)
    for x in basis:
        assert not any(bracket(x, x)) and not any(bracket(x, basis[-1]))
        ad.add(tuple(c for y in basis for c in bracket(x, y)))
    assert len(ad) == n - 1
    relations = Span(p)
    for triple in combinations(basis, 3):
        assert not any(cyclic(lambda x, y, z: bracket(bracket(x, y), z), *triple))
        relations.add(cyclic(lambda x, y, z: wedge(bracket(x, y), z), *triple))

    representatives = [v + (0,) for v in product(range(p), repeat=n-1)]
    symbols = {}
    derived = Span(p)
    for x, y in product(representatives, repeat=2):
        b = bracket(x, y)
        w = wedge(x, y)
        if b in symbols:
            relations.add(minus(w, symbols[b]))
        else:
            symbols[b] = w
            derived.add(b)

    sizes = Counter(b[:-1] for b in symbols)
    missing = Counter(p - sizes[x[:-1]] for x in representatives)
    dim_e = len(pairs) - len(relations)
    dim_p = dim_e - (n - 1)
    assert max(missing) <= 1
    if p == 2 and 0 not in missing:
        assert len(derived) == n-1 and dim_p == 0  # Case B
    else:
        assert len(derived) == n and dim_p == 1  # Case A, only N = 0
    print(bracket.__name__, "brackets", len(symbols), "cosets by number missing",
          dict(sorted(missing.items())), "dim E", dim_e, "dim P", dim_p)


if __name__ == "__main__":
    verify(sch1, 3, 6)
    verify(gl3, 2, 9)
