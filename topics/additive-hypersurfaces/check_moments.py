"""Verify the finite coefficient identities in the unbounded family over Q."""

from fractions import Fraction
from math import comb


def verify(r):
    n = 2 * r
    degree = 2 * n - 2
    alpha = Fraction(-n, n + 1)
    beta = alpha ** (n + 1) / n
    moments = [alpha ** (i + 2) / n for i in range(n - 1)]
    moments.extend(alpha ** (i - n + 1) for i in range(n - 1, degree + 1))
    for j in range(n - 1):
        assert moments[n + j] == alpha * moments[n - 1 + j]
        assert moments[j] == alpha * moments[n + j] / n
    assert moments[n - 1] == 1

    h = [comb(degree, i) * (beta if i < n - 1 else 1)
         for i in range(degree + 1)]
    for i, coefficient in enumerate(h):
        assert coefficient * alpha**i == (
            alpha ** (n - 1) * comb(degree, i) * moments[i]
        )
        next_term = (i + 1) * h[i + 1] if i < degree else 0
        lhs = next_term + (i - degree) * coefficient
        rhs = -(beta - 1) * n * comb(degree, n - 2) if i == n - 2 else 0
        assert lhs == rhs
    assert h[0] != 0 and h[-1] == 1


if __name__ == "__main__":
    for parameter in range(2, 16):
        verify(parameter)
    print("Moment relations and polynomial identity verified for r = 2 through 15.")
