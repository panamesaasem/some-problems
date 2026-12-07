"""Exact ranks of the ordinary and filtered universal differential."""

import argparse
from fractions import Fraction
from functools import lru_cache

from apolar_examples import PolynomialSpan


def add_multiple(target, source, scalar):
    for key, value in source.items():
        new_value = target.get(key, 0) + scalar * value
        if new_value:
            target[key] = new_value
        else:
            target.pop(key, None)


def derivative(poly, axis):
    result = {}
    for exponent, coefficient in poly.items():
        power = exponent[axis]
        if power:
            index = list(exponent)
            index[axis] -= 1
            result[tuple(index)] = coefficient * power
    return result


def ranks(t):
    p = 2 * t + 7
    side = p - 1
    max_degree = 2 * (side - 1)
    f = {(p, 0): 1, (0, p): 1, (3, p - 2): 1, (t + 3, t + 5): 1}
    jacobian = [derivative(f, axis) for axis in (0, 1)]
    substitutions = []
    for axis, relation in enumerate(jacobian):
        lead = (side, 0) if axis == 0 else (0, side)
        substitutions.append({
            (i - lead[0], j - lead[1]): -Fraction(value, relation[lead])
            for (i, j), value in relation.items() if (i, j) != lead
        })

    @lru_cache(maxsize=None)
    def normal(i, j):
        if i + j > max_degree:
            return {}
        if i < side and j < side:
            return {(i, j): 1}
        axis = 0 if i >= side else 1
        result = {}
        for (di, dj), coefficient in substitutions[axis].items():
            add_multiple(result, normal(i + di, j + dj), coefficient)
        return result

    basis = [(i, j) for i in range(side) for j in range(side)]
    relations = []
    for equation in jacobian:
        partials = [derivative(equation, axis) for axis in (0, 1)]
        for i, j in basis:
            row = {}
            for axis, partial in enumerate(partials):
                for (u, v), coefficient in partial.items():
                    term = {(axis, a, b): c for (a, b), c in normal(i + u, j + v).items()}
                    add_multiple(row, term, coefficient)
            if row:
                relations.append(row)

    images = []
    for i, j in basis:
        image = {}
        if i:
            image[(0, i - 1, j)] = i
        if j:
            image[(1, i, j - 1)] = j
        images.append((i + j, image))

    space = PolynomialSpan()
    for row in relations:
        space.add(row)
    omega = 2 * len(basis) - len(space.basis)
    relation_rank = len(space.basis)
    for _, row in images:
        space.add(row)
    ordinary = len(space.basis) - relation_rank

    associated = 0
    for degree in range(1, max_degree + 1):
        # Work modulo both the Hessian relations and all higher filtration terms.
        truncated = PolynomialSpan()
        for row in relations:
            truncated.add({key: value for key, value in row.items()
                           if key[1] + key[2] + 1 <= degree})
        before = len(truncated.basis)
        for source_degree, row in images:
            if source_degree == degree:
                truncated.add(row)
        associated += len(truncated.basis) - before
    return len(basis), omega, ordinary, associated


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("t", type=int, nargs="?", default=1)
    t = parser.parse_args().t
    if t < 1:
        parser.error("t must be a positive integer")
    length, omega, ordinary, associated = ranks(t)
    print(f"t={t}  length={length}  dim Omega={omega}")
    print(f"rank d={ordinary}  rank gr(d)={associated}")
    print(f"dim ker d={length - ordinary}  dim ker gr(d)={length - associated}")
    if t == 1:
        assert (length, omega, ordinary, associated) == (64, 96, 56, 55)
