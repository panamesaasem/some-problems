"""Exact finite checks for the orbit-chain and block construction note.

Run python3 check.py. No packages outside the standard library are used.
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from math import gcd


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def det(rows):
    a = [list(row) for row in rows]
    n = len(a)
    if n == 0:
        return 1
    sign = previous = 1
    for i in range(n - 1):
        p = next((h for h in range(i, n) if a[h][i]), None)
        if p is None:
            return 0
        if p != i:
            a[i], a[p] = a[p], a[i]
            sign *= -1
        for h in range(i + 1, n):
            for j in range(i + 1, n):
                val = a[h][j] * a[i][i] - a[h][i] * a[i][j]
                assert val % previous == 0
                a[h][j] = val // previous
        previous = a[i][i]
    return sign * a[-1][-1]


def normal(rows, n):
    return tuple((-1)**i * det([r[:i] + r[i+1:] for r in rows]) for i in range(n))


def faces(rays, maximal):
    """Enumerate faces from supporting hyperplanes, without the block face rule."""
    n = len(rays[0])
    all_faces = set()
    counts = Counter()
    dimensions = {}
    for cone in maximal:
        facets = set()
        for subset in combinations(sorted(cone), n - 1):
            u = normal([rays[j] for j in subset], n)
            vals = {j: dot(u, rays[j]) for j in cone}
            lo, hi = min(vals.values()), max(vals.values())
            if lo == hi == 0 or lo < 0 < hi:
                continue
            facets.add(frozenset(j for j in cone if not vals[j]))
        counts.update(facets)
        local = {cone}
        for f in facets:
            local |= {f & c for c in local}
        assert frozenset() in local
        assert all(frozenset([j]) in local for j in cone)
        for f in sorted(local, key=len):
            dim = 1 + max((dimensions[h] for h in local if h < f), default=-1)
            assert dimensions.setdefault(f, dim) == dim
        assert dimensions[cone] == n
        all_faces.update(local)
    assert set(counts.values()) == {2}
    assert all(x & y in all_faces for x, y in combinations(maximal, 2))
    return all_faces, dimensions


def fan(vectors, sizes, carriers, base_cones):
    """Here carriers are base-ray sets, or None for inactive blocks."""
    d = len(vectors[0])
    n = d + sum(b-1 for b in sizes)
    rays, blocks = [], []
    j = d
    for v, b in zip(vectors, sizes):
        blocks.append(frozenset(range(len(rays), len(rays) + b)))
        rays.append(tuple(v) + tuple(-int(j <= h < j+b-1) for h in range(d, n)))
        for s in range(b-1):
            rays.append(tuple(int(t == j + s) for t in range(n)))
        j += b - 1
    assert len(set(rays)) == len(rays)
    assert all(gcd(*r) == 1 for r in rays)
    maximal = set()
    for c in base_cones:
        omit = [B for B, support in zip(blocks, carriers)
                if support is None or not support <= c]
        for choice in product(*omit):
            maximal.add(frozenset(range(len(rays))) - set(choice))
    return rays, blocks, maximal


def roots(rays, weights):
    """Enumerate the Demazure roots on the *large* fan by a positive relation."""
    n = len(rays[0])
    assert min(weights) > 0
    assert all(dot(col, weights) == 0 for col in zip(*rays))
    basis = next(t for t in combinations(range(len(rays)), n)
                 if det([rays[i] for i in t]))
    rows = [rays[i] for i in basis]
    den = det(rows)
    adj = []
    for j in range(n):
        cofactor = normal(rows[:j] + rows[j+1:], n)
        adj.append(tuple((-1)**j * x for x in cofactor))

    # For a root with negative entry t, the weighted sum of its positive
    # evaluations is weights[t]. This bounds every nonnegative basis entry.
    def generate(j, t, budget, values):
        if j == n:
            nums = [dot(col, values) for col in zip(*adj)]
            if any(val % den for val in nums):
                return
            u = tuple(x // den for x in nums)
            vec = tuple(dot(u, p) for p in rays)
            if vec[t] == -1 and all(i == t or x >= 0 for i, x in enumerate(vec)):
                yield t, frozenset(i for i, x in enumerate(vec) if x > 0), vec
            return
        i = basis[j]
        if i == t:
            yield from generate(j+1, t, budget, values + [-1])
        else:
            for a in range(budget // weights[i] + 1):
                yield from generate(j+1, t, budget-a*weights[i], values + [a])

    return [r for t, w in enumerate(weights) for r in generate(0, t, w, [])]


def components(vertices, edges):
    adj = {v: set() for v in vertices}
    for v, w in edges:
        adj[v].add(w)
        adj[w].add(v)
    unseen = set(vertices)
    while unseen:
        start = unseen.pop()
        seen, stack = {start}, [start]
        while stack:
            for v in adj[stack.pop()] & unseen:
                stack.append(v)
                unseen.remove(v)
                seen.add(v)
        yield frozenset(seen)


def check_ranks(ranks, d):
    assert ranks[frozenset()] == 0
    for x in ranks:
        above = [y for y in ranks if x < y]
        if not above:
            assert ranks[x] == d
        for y in above:
            if not any(z < y for z in above):
                assert ranks[y] == ranks[x] + 1


def regular(rays, cone, dim):
    if len(cone) != dim:
        return False
    g = 0
    for cols in combinations(range(len(rays[0])), dim):
        g = gcd(g, det([[rays[j][h] for h in cols] for j in cone]))
        if g == 1:
            return True
    return False


def example(name, vectors, sizes, carriers, base, relation, expected):
    rays, blocks, maximal = fan(vectors, sizes, carriers, base)
    cones, dim = faces(rays, maximal)
    weights = [x for x, b in zip(relation, sizes) for _ in range(b)]
    rr = roots(rays, weights)
    # Opposite roots detect the equal-class partition.
    pairs = [(i, next(iter(pos))) for i, pos, a in rr if sum(a) == 0]
    assert set(components(range(len(rays)), pairs)) == set(blocks)
    # Edges are the elementary moves of Bazhov, Lemma 2.6.
    edges = [(c, c - {i}) for c in cones for i, pos, _ in rr if i in c and c.isdisjoint(pos)]
    orbits = list(components(cones, edges))
    ranks = {}
    for part in orbits:
        small = frozenset.intersection(*part)
        assert small in part
        assert small == frozenset().union(*(b for b in blocks if b <= small))
        ranks[small] = dim[small] - sum(len(b)-1 for b in blocks if b <= small)
    assert len(ranks) == len(orbits)
    check_ranks(ranks, len(vectors[0]))
    opened = next(p for p in orbits if frozenset() in p)
    codim = min(dim[c] for c in cones - opened)
    uniform = all((c in opened) == regular(rays, c, dim[c]) for c in cones)
    result = len(orbits), codim, uniform
    assert result == expected, (name, result, expected)
    print(f"{name}: {len(cones)} cones, {len(rr)} roots, "
          f"{len(orbits)} connected orbits, codim {codim}, uniform {uniform}")


def examples():
    line = [{1}, {2}]
    example("repeated direction", [(1,), (-1,), (-2,)], [1, 2, 2],
            [{1}, {2}, {2}], line, [3, 1, 1], (2, 3, True))
    example("torsion and reflection", [(2,), (-2,)], [2, 2],
            [{1}, {2}], line, [1, 1], (3, 2, True))
    example("inactive and zero", [(1,), (-1,), (-1,), (0,)], [1, 2, 2, 2],
            [{1}, {2}, None, None], line, [2, 1, 1, 1], (2, 2, False))
    example("smooth reflection", [(1,), (-1,), (1,), (-1,)], [1, 1, 2, 2],
            [{1}, {2}, None, None], line, [1, 1, 1, 1], (3, 1, False))
    plane = [{1, 2}, {2, 3}, {1, 3}]
    example("interior active vector", [(1, 0), (0, 1), (-1, -1), (-1, -2)],
            [1, 1, 2, 2], [{1}, {2}, {3}, {1, 3}], plane, [2, 3, 1, 1], (3, 2, False))
    example("interior active vector, chain", [(1, 0), (0, 1), (-1, -2), (-1, -3)],
            [1, 1, 2, 2], [{1}, {2}, {3}, {1, 3}], plane, [2, 5, 1, 1], (3, 2, False))
    base = [{1, 2, 3, 4}, {1, 2, 5}, {2, 3, 5}, {3, 4, 5}, {4, 1, 5}]
    example("nonsimplicial base", [(2, 0, 2), (0, 2, 2), (-2, 0, 2),
                                   (0, -2, 2), (0, 0, -1)],
            [2, 2, 2, 2, 1], [{i} for i in range(1, 6)], base,
            [1, 1, 1, 1, 8], (10, 2, True))


def weighted():
    # A well-formed weighted projective space has the indicated weights as
    # divisor classes in Z. All nonempty supports occur. Intersect each
    # generated monoid with the weight set to compare them exactly.
    checked = 0
    for m in range(3, 8):
        for weights in combinations_with_replacement(range(1, 9), m):
            if any(gcd(*(weights[:i] + weights[i+1:])) != 1 for i in range(m)):
                continue
            types = frozenset(weights)
            ranks = {}
            for size in range(1, len(types)+1):
                for selected in combinations(types, size):
                    reachable = {0}
                    for a in range(1, max(types)+1):
                        if any(a-x in reachable for x in selected):
                            reachable.add(a)
                    missing = types - reachable
                    ranks[missing] = len(missing)
            check_ranks(ranks, len(types)-1)
            assert (len(ranks) == 2) == (len(types) == 2 and 1 in types)
            seq = sorted(types)
            divisive = all(b % a == 0 for a, b in zip(seq, seq[1:]))
            assert (len(ranks) == len(seq)) == divisive
            checked += 1
    print(f"Well-formed weight tuples checked: {checked}")


def matrices():
    # Theorem 5. Two rows 2p and a. The second can be active or inactive.
    # Work directly in Z^2 by bounded monoid generation, without (16).
    total = minimal = 0
    for d in range(2, 5):
        for p in combinations_with_replacement(range(1, 5), d):
            if gcd(*p) != 1:
                continue
            for a in product(range(4), repeat=d):
                cols = [(2*x, y) for x, y in zip(p, a)]
                if len(set(cols)) != d:
                    continue
                seq = sorted(cols)
                ordered = all(y % x == 0 and b*x >= c*y
                              for (x, c), (y, b) in zip(seq, seq[1:]))
                for active in ([False, True] if any(a) else [False]):
                    total += 1
                    # The complete fan consists of the proper subsets of
                    # {e_1,...,e_d,-p}. A nonzero reduced cone must contain -p.
                    ranks = {frozenset(): 0}
                    for mask in range(1, 1 << d):
                        outside = [i for i in range(d) if mask >> i & 1]
                        inside = set(range(d)) - set(outside)
                        gen = [cols[i] for i in outside]
                        if not active or any(a[j]*p[i] > a[i]*p[j]
                                             for i in outside for j in range(d)):
                            gen.append((0, 1))
                        stack = [(0, 0)]
                        monoid = set(stack)
                        while stack:
                            x, y = stack.pop()
                            for u, v in gen:
                                pair = x+u, y+v
                                if x+u <= 2*max(p) and y+v <= max(a) and pair not in monoid:
                                    monoid.add(pair)
                                    stack.append(pair)
                        if all(cols[i] not in monoid for i in inside):
                            ranks[frozenset(inside | {d})] = 1 + len(inside)
                    check_ranks(ranks, d)
                    assert (len(ranks) == d+1) == ordered, (p, a, active)
                    minimal += int(ordered)
    print(f"Two-row matrices with activity flags: {total}, minimum orbit count: {minimal}")


def fourfolds():
    # The rank-two three-ray case. An evaluation tuple z of a character
    # satisfies (ah+bc)*z1 + h*z2 + b*z3 = 0 and b divides z2 + a*z1.
    checked = accepted = 0
    representatives = {}

    def normalize(a, b, c, h):
        return a % b, b, c + (a // b)*h, h

    for a, c in product(range(7), repeat=2):
        if a + c == 0:
            continue
        for b, h in product(range(1, 7), repeat=2):
            checked += 1
            rel = (a*h + b*c, h, b)
            negative = set()
            comparison = False
            for i in range(3):
                j, l = (i+1) % 3, (i+2) % 3
                for m in range(1 + rel[i] // rel[j]):
                    n, rem = divmod(rel[i] - m*rel[j], rel[l])
                    if rem:
                        continue
                    z = [0]*3
                    z[i], z[j], z[l] = -1, m, n
                    if (z[1] + a*z[0]) % b == 0:
                        negative.add(i)
                        comparison |= (m + n == 1)
            valid = negative == {0} and not comparison
            assert valid == (min(b, h) >= 2 and a+c >= 2)
            if valid:
                accepted += 1
                rep = min(normalize(a, b, c, h), normalize(c, h, a, b))
                key = rel[0], min((b, h, a % b, c % h), (h, b, c % h, a % b))
                assert representatives.setdefault(key, rep) == rep
    assert len(set(representatives.values())) == len(representatives)
    print(f"Fourfold triples: {checked}, admitted: {accepted}, distinct: {len(representatives)}")


def prism():
    e = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    neg = [(-1, -1, 0), (0, -1, -1), (-1, 0, -1)]
    base = [set(map(int, t)) for t in ("123", "126", "135", "156", "234", "246", "345", "456")]
    carriers = [{i} for i in range(1, 7)]
    diagonals = [(1, 6), (2, 4), (3, 5)]
    others = [(2, 5), (3, 6), (1, 4)]
    assert sorted(sum(diagonals, ())) == sorted(sum(others, ()))
    for a, b in zip(diagonals, others):
        assert any(set(a) <= c for c in base)
        assert not any(set(b) <= c for c in base)
        assert all(sum(x[i-1] for i in a) == sum(x[i-1] for i in b) for x in zip(*(e+neg)))
    checked = 0
    for k in range(1, 5):
        for t in [(1, 1, 1), (1, 2, 3), (2, 2, 4)]:
            v = e + [tuple(z*h for z in row) for row, h in zip(neg, t)]
            rays, blocks, maximal = fan(v, [1]*3 + [k+1]*3, carriers, base)
            n = 3 + 3*k
            counts = Counter()
            for c in maximal:
                assert len(c) == n
                index = abs(det([rays[j] for j in c]))
                assert index
                if all(b <= c for b in blocks[3:]):
                    assert index == 2*t[0]*t[1]*t[2]
                counts.update(c - {j} for j in c)
            assert set(counts.values()) == {2}
            checked += len(maximal)
    print(f"Prism extensions checked: 12, maximal cones: {checked}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    examples()
    weighted()
    matrices()
    fourfolds()
    prism()
