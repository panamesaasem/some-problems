"""Exact apolar length and derivation counts via rational polynomial spaces."""

from collections import deque
from fractions import Fraction
from math import factorial


class PolynomialSpan:
    def __init__(self):
        self.basis = {}

    def add(self, polynomial):
        row = dict(polynomial)
        while row:
            pivot = max(row)
            coefficient = row[pivot]
            if pivot not in self.basis:
                self.basis[pivot] = {
                    monomial: Fraction(value) / coefficient
                    for monomial, value in row.items()
                }
                return True
            for monomial, value in self.basis[pivot].items():
                row[monomial] = row.get(monomial, 0) - coefficient * value
                if row[monomial] == 0:
                    del row[monomial]
        return False


def shift(monomial, axis, offset):
    result = list(monomial)
    result[axis] += offset
    return tuple(result)


def apolar_dimensions(polynomial):
    """Use H = span of derivatives and dim Der = (e+1)dim H - dim(H+XH)."""
    axes = range(len(next(iter(polynomial))))
    derivatives = PolynomialSpan()
    queue = deque([polynomial])
    while queue:
        row = queue.popleft()
        if derivatives.add(row):
            for axis in axes:
                queue.append({
                    shift(monomial, axis, -1): value * monomial[axis]
                    for monomial, value in row.items() if monomial[axis] > 0
                })
    extended = PolynomialSpan()
    for row in derivatives.basis.values():
        extended.add(row)
        for axis in axes:
            extended.add({shift(monomial, axis, 1): value for monomial, value in row.items()})
    length = len(derivatives.basis)
    return length, (len(axes) + 1) * length - len(extended.basis)


def diagonal_top(degree, coefficient=1):
    return {tuple(degree if i == j else 0 for i in range(3)): coefficient for j in range(3)}


def main():
    one_axis = diagonal_top(6)
    for i in range(4):
        for j in range(4 - i):
            k = 3 - i - j
            one_axis[i, j, k] = factorial(3) // (factorial(i) * factorial(j) * factorial(k))
    observed = apolar_dimensions(one_axis)
    assert observed == (17, 18)
    print("Sextic plus one-axis cubic:", observed)
    for axis_power, degree in ((2, 5), (2, 6), (3, 7), (4, 10), (6, 14)):
        polynomial = diagonal_top(degree, Fraction(1, factorial(degree)))
        polynomial[axis_power, 1, 1] = Fraction(1, factorial(axis_power))
        observed = apolar_dimensions(polynomial)
        expected = 3 * degree + 2 * axis_power - 3, 3 * degree + 5 * axis_power - 3
        assert observed == expected
        print(f"Five Pfaffians (a, s) = {(axis_power, degree)}: {observed}")
    collision = {(4, 0, 0): Fraction(1, 24), (0, 5, 0): Fraction(1, 120),
                 (0, 0, 4): Fraction(1, 24), (1, 1, 1): 1}
    observed = apolar_dimensions(collision)
    assert observed == (12, 13)
    print("Collision special fibre:", observed)


if __name__ == "__main__":
    main()
