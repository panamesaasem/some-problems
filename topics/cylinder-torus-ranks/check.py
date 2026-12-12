"""Exact Laurent-polynomial checks for the one-node action in nodal-base.md.

Run with Python 3.10 or later. No third-party packages are used.
The symbols z and h represent c*s^m and lambda^m. This script checks the
matrix construction only. It does not decide maximality or linearization.
"""

from __future__ import annotations

from dataclasses import dataclass
from operator import add

VARIABLES = "t z h k a b c d".split()
ZERO_POWER = (0,) * len(VARIABLES)


@dataclass
class Laurent:
    terms: dict[tuple[int, ...], int]

    def __neg__(self) -> Laurent:
        return Laurent({m: -v for m, v in self.terms.items()})

    def __add__(self, other: Laurent) -> Laurent:
        ans = self.terms.copy()
        for m, v in other.terms.items():
            ans[m] = ans.get(m, 0) + v
            if not ans[m]:
                del ans[m]
        return Laurent(ans)

    def __mul__(self, other: Laurent) -> Laurent:
        ans = {}
        for m, v in self.terms.items():
            for n, u in other.terms.items():
                power = tuple(map(add, m, n))
                ans[power] = ans.get(power, 0) + v * u
        return Laurent({p: v for p, v in ans.items() if v})

    def inverse_unit(self) -> Laurent:
        (item,) = self.terms.items()
        exponents, coeff = item
        assert abs(coeff) == 1
        return Laurent({tuple(-e for e in exponents): coeff})


def variable(i: int) -> Laurent:
    return Laurent({tuple(int(i == j) for j in range(len(VARIABLES))): 1})


zero = Laurent({})
one = Laurent({ZERO_POWER: 1})
t, z, h, k, a, b, c, d = (variable(i) for i in range(len(VARIABLES)))


@dataclass
class Matrix:
    p: Laurent
    q: Laurent
    r: Laurent
    s: Laurent

    def __matmul__(self, other: Matrix) -> Matrix:
        return Matrix(
            self.p * other.p + self.q * other.r,
            self.p * other.q + self.q * other.s,
            self.r * other.p + self.s * other.r,
            self.r * other.q + self.s * other.s,
        )

    def inverse_sl2(self) -> Matrix:
        assert self.p * self.s + -(self.q * self.r) == one
        return Matrix(self.s, -self.q, -self.r, self.p)


def diag(x, y):
    return Matrix(x, zero, zero, y)


def triple(parameter, unit):
    upper = Matrix(one, parameter * unit, zero, one)
    lower = Matrix(one, zero, -parameter * unit.inverse_unit(), one)
    return upper @ lower @ upper


def frame(parameter, unit):
    return triple(parameter, unit) @ triple(parameter, -one)


def action(parameter, unit, shift, x, y):
    return (
        frame(parameter, shift * unit).inverse_sl2()
        @ diag(x, y)
        @ frame(parameter, unit)
    )


def main():
    identity = diag(one, one)
    assert frame(zero, z) == identity
    assert frame(one, z) == diag(z, z.inverse_unit())
    assert frame(t, z).inverse_sl2() @ frame(t, z) == identity
    assert action(t, z, one, one, one) == identity
    # The second shift acts on the already translated base point.
    assert (
        action(t, h * z, k, c, d) @ action(t, z, h, a, b)
        == action(t, z, k * h, c * a, d * b)
    )
    assert action(zero, z, h, a, b) == diag(a, b)
    assert action(one, z, h, a, b) == diag(a * h.inverse_unit(), b * h)
    assert action(zero, z, one, a, b) == action(one, z, one, a, b)
    print("Verified the frame, identity, composition, and both node values.")


if __name__ == "__main__":
    main()
