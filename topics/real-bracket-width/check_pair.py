"""Check the matrix identity in bounds-on-image.md by polynomial interpolation.

Every entry has degree at most three in each of seven real variables.
Four distinct values per variable suffice. The factor 6 clears denominators.
The small Gaussian integer operations here are exact in binary64, with all
real and imaginary intermediate integers far below 2**53.
"""

from itertools import product


def matrix(x, p, u, z, r):
    return [
        [x + 1j * p, u, 0],
        [z, -2 * x, u.conjugate()],
        [r, z.conjugate(), x - 1j * p],
    ]


def bracket_entry(left, right, j, k):
    return sum(
        left[j][l] * right[l][k] - right[j][l] * left[l][k]
        for l in range(3)
    )


def main():
    count = 0
    for point in product([-2, -1, 0, 1], repeat=7):
        a, c1, c2, x, p, z1, z2 = point
        z = z1 + 1j * z2
        c = c1 + 1j * c2
        R = matrix(x, p, 1, z, -2 * (c1 + 3 * a * x))
        S6 = matrix(-p, 9 * x, 3j, 3j * (z - 2 * a), 6 * (c2 + a * p))
        b = (
            a**2 - (z1 - a)**2 - z2**2
            + 2 * a * (9 * x**2 + p**2)
            + 2 * (3 * x * c1 + p * c2)
        )
        D = [[a, 0, 1], [c, -2 * a, 0], [b, c.conjugate(), a]]
        for j, k in product(range(3), repeat=2):
            if 1j * bracket_entry(R, S6, j, k) != 6 * D[j][k]:
                raise ArithmeticError((point, j, k))
        count += 1
    print(f"Verified i[R,6S] = 6D at all {count} interpolation nodes.")


if __name__ == "__main__":
    main()
