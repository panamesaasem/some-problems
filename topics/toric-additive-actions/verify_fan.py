#!/usr/bin/env python3
"""Exact, dependency-free checks for the six-ray example.

This is a verification supplement. Exhaustiveness of the root list and the
classification of actions are proved in the accompanying mathematical text.
Run from any directory; the JSON report is printed to standard output.
"""
from itertools import product, permutations
from fractions import Fraction
import json

P = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (-1, -1, -1),
     (-1, -1, 0), (-1, 0, -1)]
C = [(1, 2, 3), (1, 4, 5), (1, 3, 5), (2, 3, 5),
     (1, 4, 6), (1, 2, 6), (4, 5, 6), (2, 5, 6)]
Q = [(1, 1, 1), (1, 1, 0), (1, 0, 1), (1, 0, 0),
     (0, 1, 0), (0, 0, 1)]

def dot(a, b):
    return sum(x * y for x, y in zip(a, b))

def det_cols(a, b, c):
    return (a[0] * (b[1] * c[2] - b[2] * c[1])
            - b[0] * (a[1] * c[2] - a[2] * c[1])
            + c[0] * (a[1] * b[2] - a[2] * b[1]))

def solve(rows, rhs):
    """Gaussian elimination over Q."""
    a = [[Fraction(x) for x in r] + [Fraction(v)]
         for r, v in zip(rows, rhs)]
    for j in range(3):
        k = next(k for k in range(j, 3) if a[k][j])
        a[j], a[k] = a[k], a[j]
        v = a[j][j]
        a[j] = [x / v for x in a[j]]
        for k in range(3):
            if k != j:
                v = a[k][j]
                a[k] = [x - v * y for x, y in zip(a[k], a[j])]
    return tuple(a[j][-1] for j in range(3))

def subdivide(cones, edge, new_ray):
    ans = []
    for c in cones:
        if set(edge) <= set(c):
            for v in edge:
                ans.append(tuple(sorted((set(c) - {v}) | {new_ray})))
        else:
            ans.append(c)
    return sorted(ans)

original = [(1, 2, 3), (1, 2, 4), (1, 3, 4), (2, 3, 4)]
built = subdivide(subdivide(original, (3, 4), 5), (2, 4), 6)
assert built == sorted(C)
determinants = {''.join(map(str, c)): det_cols(*(P[i-1] for i in c)) for c in C}
assert all(abs(x) == 1 for x in determinants.values())

roots = [[] for _ in P]
for e in product(range(-2, 3), repeat=3):
    values = [dot(p, e) for p in P]
    for i, value in enumerate(values):
        if value == -1 and all(v >= 0 for j, v in enumerate(values) if j != i):
            roots[i].append(e)
expected = [[(-1, 0, 0), (-1, 0, 1), (-1, 1, 0)],
            [(0, -1, 0)], [(0, 0, -1)], [], [], []]
assert roots == expected

monomials = {}
for degree in Q:
    monomials[str(degree)] = []
    for a in product(range(2), repeat=6):
        if tuple(sum(a[i] * Q[i][j] for i in range(6)) for j in range(3)) == degree:
            monomials[str(degree)].append(a)
assert sorted(map(len, monomials.values())) == [1, 1, 1, 2, 2, 4]

symmetries = []
cone_set = {frozenset(c) for c in C}
for images in permutations(range(6), 3):
    cols = [P[i] for i in images]
    if abs(det_cols(*cols)) != 1:
        continue
    transformed = [tuple(sum(p[j] * cols[j][i] for j in range(3)) for i in range(3))
                   for p in P]
    if set(transformed) != set(P):
        continue
    perm = [P.index(v) + 1 for v in transformed]
    if {frozenset(perm[i-1] for i in c) for c in C} == cone_set:
        symmetries.append(perm)
assert symmetries == [[1, 2, 3, 4, 5, 6]]

anticanonical = []
for c in C:
    m = solve([P[i-1] for i in c], [-1, -1, -1])
    slacks = [dot(m, p) + 1 for p in P]
    assert all(s >= 0 for s in slacks)
    anticanonical.append({'cone': c, 'cartier_character': [int(x) for x in m],
                         'slacks': [int(x) for x in slacks]})
assert any(slack == 0 for d in anticanonical
           for i, slack in enumerate(d['slacks'], 1) if i not in d['cone'])

# Rows are the characters of the action on a,b,c, in the torus coordinates.
weights = [(1, -2, 0), (1, -1, -1), (1, 0, -2)]
assert tuple(weights[0][i] + weights[2][i] - 2 * weights[1][i] for i in range(3)) == (0, 0, 0)
assert det_cols(*weights) == 0
assert weights[0][0] * weights[1][1] - weights[0][1] * weights[1][0] != 0

print(json.dumps({
    'arithmetic': 'exact integers and rational numbers; no third-party dependencies',
    'rays': P, 'maximal_cones': C,
    'sequential_star_subdivisions_match': True,
    'cone_determinants': determinants,
    'roots_in_check_box': roots,
    'root_exhaustiveness': 'analytic proof in the note; this enumeration is a cross-check',
    'cox_degrees': Q, 'cox_degree_monomials_as_exponent_vectors': monomials,
    'fan_symmetries': symmetries,
    'anticanonical': anticanonical,
    'weak_fano': True, 'fano': False,
    'weights_on_a_b_c': weights,
    'invariant_weight_a_c_over_b_squared': [0, 0, 0],
    'rank_of_torus_weights': 2,
    'all_checks_passed': True,
}, ensure_ascii=False, indent=2))
