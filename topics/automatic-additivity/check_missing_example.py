"""Exact checks for the 20-dimensional algebra in missing-example.md."""
from fractions import Fraction
from itertools import combinations, product


def plus(u, v):
    return tuple(a + b for a, b in zip(u, v, strict=True))


def minus(u, v):
    return tuple(a - b for a, b in zip(u, v, strict=True))


def det(u, v):
    return u[0]*v[1] - u[1]*v[0]


def act(x, u):
    a, b, c = x
    p, q = u
    return (a*p + b*q, c*p - a*q)


def comm(x, y):
    a, b, c = x
    A, B, C = y
    return (b*C-c*B, 2*(a*B-b*A), 2*(c*A-a*C))


def old(x, y):
    X, u, v = x[:3], x[3:5], x[5:7]
    Y, r, s = y[:3], y[3:5], y[5:7]
    return (comm(X, Y) + minus(act(X, r), act(Y, u)) + minus(act(X, s), act(Y, v))
            + (det(u, r), det(u, s) + det(v, r)))


def on_module(x, m):
    # T tensor U' is four rows of length two.
    rows = [m[i:i+2] for i in range(0, 8, 2)]
    out = [act(x[9:12], row) for row in rows]
    for j in range(2):
        u = (rows[1][j], rows[2][j])
        b = rows[3][j]
        mid = plus(act(x[:3], u), (x[5]*b, x[6]*b))
        col = (det(x[3:5], u) + x[8]*b, *mid, 0)
        for i in range(4):
            out[i] = tuple(out[i][l] + (col[i] if l == j else 0) for l in range(2))
    return sum(out, ())


def bracket(x, y):
    return (old(x, y) + comm(x[9:12], y[9:12])
            + minus(on_module(x, y[12:]), on_module(y, x[12:])))


def rank(rows):
    pivots = {}
    for row in rows:
        v = tuple(map(Fraction, row))
        for i, a in enumerate(v):
            if a:
                if i not in pivots:
                    pivots[i] = tuple(z/a for z in v)
                    break
                v = tuple(b-a*c for b, c in zip(v, pivots[i], strict=True))
    return len(pivots)


def check_structure():
    basis = [tuple(int(i == j) for j in range(20)) for i in range(20)]
    for x, y in product(basis, repeat=2):
        assert not any(plus(bracket(x, y), bracket(y, x)))
    for x, y, z in combinations(basis, 3):
        value = plus(bracket(x, bracket(y, z)), bracket(y, bracket(z, x)))
        assert not any(plus(value, bracket(z, bracket(x, y))))
    assert rank(bracket(x, y) for x, y in combinations(basis, 2)) == 20
    assert rank(sum((bracket(x, y) for y in basis), ()) for x in basis) == 19
    assert all(not any(bracket(basis[7], x)) for x in basis)
    print("Jacobi on 1140 basis triples, derived dimension 20, center dimension 1")


def check_nilpotent_slice():
    # Compute in Q. If q=l=0 and t=p^2/2, then the parameter
    # b must be -p. Exercise the resulting identity s=p*r.
    A, B = (1, 0, 0), (0, Fraction(1, 2), 0)
    count = 0
    for p, r, a, g, h in product(range(-2, 3), repeat=5):
        u, v = (a, -p), (g, h)
        U = act(A, plus((p, 0), act(B, u)))
        V = act(A, plus((r, 0), act(B, v)))
        assert old(A+u+v, B+U+V) == (0, 1, 0, p, 0, r, 0, Fraction(p*p, 2), p*r)
        count += 1
    print("Exceptional-level substitutions over Q:", count)


if __name__ == "__main__":
    check_structure()
    check_nilpotent_slice()
