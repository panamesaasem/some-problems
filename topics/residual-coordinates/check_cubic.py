"""Verify the numerator of the cubic candidate through order three. Requires SymPy."""

import sympy as sp


def verify():
    T, X, Y, Z, lam = sp.symbols("T X Y Z lam")
    P = X * Z + Y**2
    G = T * Y + X * P
    F = X + T * G
    H = T**2 * Z - 2 * T * Y * P - X * P**2
    line = G + lam * T * H
    numerator = F**2 * H + F * line**2 + (1 + 2 * lam) * T * line**3 - T**2 * line
    special = -Y + (3 * lam + 2) * X * P**2 + (4 * lam + 2) * X**3 * P**5 / 5
    for order in range(4):
        coeff = sp.diff(numerator, T, order).subs(T, 0) / sp.factorial(order)
        expected = special if order == 3 else 0
        remainder = sp.rem((coeff - expected).expand(), 5 * lam**2 + 5 * lam + 1, lam)
        assert remainder.expand() == 0
    print("Cubic numerator and special-fiber coefficient verified symbolically.")


if __name__ == "__main__":
    verify()
