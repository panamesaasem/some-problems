"""Minimum word length in the A^3 example over F_4/F_2 by exact enumeration."""

from collections import defaultdict
from itertools import product

# Bits represent 1 and w, with w^2=w+1. Addition is XOR.
field = range(4)
times = ((0, 0, 0, 0), (0, 1, 2, 3), (0, 2, 3, 1), (0, 3, 1, 2))
target = tuple(v for x in field for v in (x, 0))


def axpy(v, a, u):
    return tuple(b ^ times[a][c] for b, c in zip(v, u))


def reduce_column(v, pivots, insert=False):
    for i in range(len(v)):
        a = v[i]
        if a == 0:
            continue
        if i not in pivots:
            if insert:
                pivots[i] = tuple(times[times[a][a]][b] for b in v)
            return False
        v = axpy(v, a, pivots[i])
    return True


def words(count, inverse=False):
    # For each choice of the linear parameters retain ALL possible translations
    # as a subspace, with one column per free translation parameter.
    for params in product(field, repeat=2 * count):
        columns = []
        u = (1, 0) * 4
        v = (0, 1) * 4
        for i, a in enumerate(params):
            if (i % 2 == 0) != inverse:
                columns.append(u)
                v = tuple(b ^ times[times[a][times[j // 2][j // 2]]][u[j]]
                          for j, b in enumerate(v))
            else:
                columns.append(v)
                u = axpy(u, a, v)
        yield (u, v), columns


def possible(count):
    # A B = translation iff A = translation B^{-1}. Match equal linear parts.
    left = defaultdict(list)
    for linear, columns in words(count // 2):
        left[linear].append(columns)
    for linear, columns in words(count - count // 2, inverse=True):
        for other in left.get(linear, ()):
            pivots = {}
            for v in columns + other:
                reduce_column(v, pivots, True)
            if reduce_column(target, pivots):
                return True
    return False


if __name__ == "__main__":
    # Identity pairs allow padding any shorter word.
    assert not possible(5)
    assert possible(6)
    print("Over F_4/F_2, translation by x needs exactly six pairs.")
