"""Compute the full derivation rank for plane monomial quotients over Q."""

from fractions import Fraction


def partitions(total, limit=None):
    if total == 0:
        yield ()
        return
    for width in range(min(total, limit or total), 0, -1):
        for tail in partitions(total - width, width):
            yield (width, *tail)


def rank(rows):
    pivots = {}
    for coefficients in rows:
        row = dict(coefficients)
        while row:
            column = min(row)
            leading = row[column]
            if column not in pivots:
                pivots[column] = {i: Fraction(c, leading) for i, c in row.items()}
                break
            for i, c in pivots[column].items():
                row[i] = row.get(i, 0) - leading * c
                if row[i] == 0:
                    del row[i]
    return len(pivots)


def dimensions(shape):
    basis = [(a, b) for b, width in enumerate(shape) for a in range(width)]
    points = set(basis)
    relations = [(0, len(shape))]
    relations.extend((width, b) for b, width in enumerate(shape)
                     if b == 0 or width < shape[b - 1])
    rows = []
    for a, b in relations:
        equations = {}
        for index, (i, j) in enumerate(basis):
            for target, scalar, column in (
                ((a - 1 + i, b + j), a, index),
                ((a + i, b - 1 + j), b, len(basis) + index),
            ):
                if scalar and target in points:
                    equations.setdefault(target, {})[column] = scalar
        rows.extend(equations.values())
    edges = sum(((i + 1, j) in points) + ((i, j + 1) in points) for i, j in basis)
    return 2 * len(basis) - rank(rows), edges


if __name__ == "__main__":
    count = 0
    for length in range(2, 13):
        for shape in partitions(length):
            derivations, edges = dimensions(shape)
            assert derivations >= edges >= length - 1
            assert (derivations == length - 1) == (len(shape) == 1 or shape[0] == 1)
            count += 1
    print(f"Verified the bound and equality test on {count} plane staircases.")
