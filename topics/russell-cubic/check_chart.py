"""Verify the chart on t != 0 and compute the pole on a polynomial arc."""

import sympy as sp


def chart(x, y, z, t, u):
    w = z + x * u
    h = y + u**2
    v = 1 + x * y - 2 * z * u - x * u**2
    s = -(2 * v * u + w * h) / (2 * t**3)
    return x, w, v, t, s


def inverse(x, w, v, t, s):
    h = -v * (v - 1) / t**3 + 2 * w * s
    u = w * (v - 1) / (2 * t**3) + x * s
    return x, h - u**2, w - x * u, t, u


def main():
    x, z, t, u = sp.symbols("x z t u")
    y = -(x + z**2 + t**3) / x**2
    original = (x, y, z, t, u)
    _, w, v, _, _ = variables = chart(*original)
    assert sp.cancel(x * v + w**2 + t**3) == 0
    recovered = inverse(*variables)
    assert all(sp.cancel(a - b) == 0 for a, b in zip(original, recovered))

    x0, w0, v0, _, s0 = chart(1, -2 - t**3, 1, t, 0)
    transformed_u = inverse(-v0, -w0, -x0, t, s0)[-1]
    pole = (4 + 3 * t**3 + t**6) / (2 * t**3)
    assert sp.cancel(transformed_u - pole) == 0
    print("quadric relation, inverse chart and Weyl-element pole verified")


if __name__ == "__main__":
    main()
