"""Verify the determinant, transformed identities and a collision using SymPy."""

import sympy as sp


def main():
    x, y, z = sp.symbols("x y z")
    u = 1 + x * y
    m = 2 - 3 * x * y - x**2 * z
    a = u**3 * z + y**2 * u * (4 + 3 * x * y)
    b = y + 3 * x * u**2 * z + 3 * x * y**2 * (4 + 3 * x * y)
    c = x * m
    fields = sp.Matrix([a, b, c])
    assert sp.expand(fields.jacobian((x, y, z)).det()) == -2
    assert sp.expand(x**2 * a - u - u**2 + m * u**3) == 0
    assert sp.expand(x * b - 2 - 4 * u + 3 * m * u**2) == 0
    target = sp.Matrix([-sp.Rational(1, 4), 0, 0])
    for point in [(0, 0, -sp.Rational(1, 4)), (1, -sp.Rational(3, 2), sp.Rational(13, 2))]:
        assert fields.subs(dict(zip((x, y, z), point))) == target
    print("determinant -2; both transformed identities and the two-point collision verified")


if __name__ == "__main__":
    main()
