"""Enumerate the one- and two-arc contributions at n=20, e=12."""

from itertools import combinations


def small_arc_counts(n, exponent):
    arcs = list(combinations(range(1, n + 1), 2))
    single = sum(k - i - 1 == exponent for i, k in arcs)
    double = [0, 0]
    for (i, k), (j, ell) in combinations(arcs, 2):
        if i == j or k == ell:
            continue
        crosses = i < j < k < ell
        degree = k - i - 1 + ell - j - 1 - int(crosses)
        if degree == exponent:
            double[int(crosses)] += 1
    return single, *double


if __name__ == "__main__":
    counts = small_arc_counts(20, 12)
    assert counts == (7, 580, 322)
    print("one arc, two noncrossing arcs, two crossing arcs:", *counts)
