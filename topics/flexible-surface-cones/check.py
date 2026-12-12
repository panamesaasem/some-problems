"""Integer inequality and unique nonnegative tuple for Section 7. Python 3."""

from itertools import combinations_with_replacement


def candidates(k):
    for c in combinations_with_replacement(range(1, k // 2 + 1), 6):
        if c[1] == 1:  # At most one component of F-degree one.
            continue
        upper = 2 * k * (k - 1) - sum(v * (k - v) for v in c)
        for m in range(3, k + 1):
            ruled = min(2 * max(m, c[-1] + 2) + 2 * k - 2, 3 * k + 2)
            lower_sum = max(2 * m, ruled - sum(c))
            lower = (k - m) * lower_sum + m * (m - 1)
            yield upper - lower, c, m


if __name__ == "__main__":
    for k, expected in ((7, -11), (8, -10), (9, -6), (10, 1)):
        rows = list(candidates(k))
        maximum = max(rows)[0]
        possible = [row for row in rows if row[0] >= 0]
        print(f"k={k}, cases={len(rows)}, maximum={maximum}, nonnegative={possible}")
        target = [(1, (1, 2, 2, 2, 2, 2), 10)] if k == 10 else []
        if maximum != expected or possible != target:
            raise ArithmeticError("Unexpected maximum or nonnegative tuple")
