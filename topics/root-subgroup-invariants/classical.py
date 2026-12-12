"""Independent exact check of the signed flags and the B4/C4 counts."""
from itertools import product, permutations, combinations
from fractions import Fraction
from pathlib import Path
from collections import Counter

if not __debug__:
    raise RuntimeError("Run without -O")


def add(x, y):
    return tuple(a+b for a, b in zip(x, y))


def neg(x):
    return tuple(-a for a in x)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def rank(rows):
    basis = {}
    for row in rows:
        v = list(map(Fraction, row))
        for i, b in basis.items():
            v = [x-v[i]*y for x, y in zip(v, b)]
        if any(v):
            i = next(i for i, t in enumerate(v) if t)
            basis[i] = [t/v[i] for t in v]
    return len(basis)


def audit(kind):
    n = range(4)
    B = kind == 'b4'
    roots = sorted([tuple((1 if B else 2)*int(k == i) for k in n) for i in n]
                   + [tuple(int(k == i)+s*int(k == j) for k in n)
                      for i, j in combinations(n, 2) for s in (-1, 1)])
    all_roots = set(roots) | set(map(neg, roots))
    pos = frozenset(roots)
    simple = [tuple(int(k == i)-int(k == i+1) for k in n) for i in range(3)]
    simple.append((0, 0, 0, 1 if B else 2))
    fund = [tuple((1 if B and i == 3 else 2)*int(k <= i) for k in n) for i in n]
    # Doubled fundamental weights.
    actions = []
    ordinary = {}
    for perm in permutations(n):
        for signs in product((-1, 1), repeat=4):
            def act(x):
                return tuple(signs[k]*x[perm[k]] for k in n)
            actions.append({r: act(r) for r in pos})
            for i, r in enumerate(simple):
                ns = []
                for j, s in enumerate(simple):
                    if i != j:
                        ns += [act(fund[j])] * (-2*dot(r,s)//dot(s,s))
                x = act(fund[i])
                ordinary[x, tuple(sorted(ns))] = act(r)
    chambers = {frozenset(w.values()) for w in actions}
    assert len(chambers) == 384

    def mask(s):
        return sum(1 << i for i, a in enumerate(roots) if a in s)

    def decode(m):
        return frozenset(a for i, a in enumerate(roots) if m >> i & 1)

    sums = [(1 << i, 1 << j, 1 << roots.index(add(a,b)))
            for i, a in enumerate(roots) for j, b in enumerate(roots[:i])
            if add(a,b) in pos]
    closed = {m for m in range(65536)
              if all(not (a & m and b & m) or c & m for a,b,c in sums)}

    def subsystem(s):
        t = set(s) | set(map(neg, s))
        while True:
            u = t | ({add(a,b) for a,b in combinations(t,2)} & all_roots)
            if u == t:
                return t
            t = u

    radicals = [pos - subsystem({r for i,r in enumerate(simple) if m >> i & 1})
                for m in range(15)]
    two = {mask(pos & w) for w in chambers}
    canon, residual, counts = {}, set(), Counter()
    for m in sorted(closed):
        if m in canon:
            continue
        s = decode(m)
        orbit = {frozenset(w[r] for r in s) for w in actions}
        images = [a for a in orbit if a <= pos]
        masks = {mask(a) for a in images}
        assert m == min(masks) and masks <= closed
        canon.update(dict.fromkeys(masks, m))
        if subsystem(s) != all_roots:
            how = 'subsystem'
        elif any(len(pos-a)-rank(pos-a) <= 1 for a in images):
            how = 'complexity'
        elif masks & two:
            how = 'two'
        elif any(r <= a for r in radicals for a in images):
            how = 'parabolic'
        else:
            how = 'residual'
            residual.add(m)
        counts[how] += 1
    assert len(closed) == (5310 if B else 5318)
    assert len(residual) == 103
    print(kind, len(closed), counts, flush=True)

    def support(x):
        return frozenset((i+1)*(1 if a > 0 else -1) for i,a in enumerate(x) if a)

    def verify(words):
        m, d = map(int, words[1:3])
        v = list(fund)
        c = [2*d]*4
        room = [0]*4
        left = set(pos)
        mixed = False
        assert d > 0
        for word in words[3:]:
            if word.startswith('+'):
                i,j,h,a = map(int, word[1:].split(','))
                assert 0 <= i < j < len(v) and 0 <= h < j and a > 0
                u,z,w = (support(v[k]) for k in (i,j,h))
                assert len(u) == len(z) and len(u ^ z) == 2 and w in (u & z, u | z)
                assert not B or len(u) < 4
                c[i] -= a
                c[j] -= a
                c[h] += (2 if B and len(w) == 4 else 1)*a
                room[j] -= a
                continue
            i, b, t, *neighbors = map(int, word.split(','))
            assert all(0 <= j < len(v) and v[j] is not None for j in [i]+neighbors)
            x, r = v[i], roots[b]
            ns = tuple(sorted(v[j] for j in neighbors))
            assert 0 <= b < 16 and r in left and 0 < t <= d
            assert all(dot(x,r) >= 0 for x in v if x is not None)
            if (x,ns) in ordinary:
                assert ordinary[x,ns] == r
                y = add(x, neg(add(r,r)))
                assert y not in v
            else:
                mixed = True
                assert len(support(x)) == (3 if B else 4)
                arms = [z for z in ns if len(support(z)) == (4 if B else 3)]
                other = [z for z in ns if z not in arms]
                assert len(arms) == 2 and len(set(arms)) == 2
                assert len(other) == int(B)
                a, f = [ordinary[x,tuple(sorted(other+[z,z]))] for z in arms]
                assert add(a,f) == add(r,r) and dot(r,r) == (1 if B else 2)
                y = None
            left.remove(r)
            c[i] -= d-t
            for j in neighbors:
                c[j] -= t
            c.append(d+t)
            room.append(t)
            v.append(y)
        assert min(c) > 0 and min(room[4:]) > 0
        assert canon[mask(left)] == m
        return m, mixed

    seeds = set()
    polar = set()
    for line in Path(__file__).with_name('bc.txt').read_text().splitlines():
        words = line.split()
        if words[0] == kind:
            m, mixed = verify(words)
            assert m not in seeds
            seeds.add(m)
            if mixed:
                polar.add(m)
    adj = {m: set() for m in set(canon.values())}
    for m in adj:
        s = decode(m)
        for a in pos-s:
            if all(add(x,y) not in all_roots or add(x,y) in s
                   for x in s for y in (a,neg(a))):
                j = canon[mask(s | {a})]
                adj[m].add(j)
                adj[j].add(m)
    good = set(seeds)
    while True:
        t = good | set().union(*(adj[m] for m in good))
        if t == good:
            break
        good = t
    assert (len(seeds), len(polar), len(residual & seeds), len(residual & good)) == (
        (46, 19, 43, 60) if B else (51, 32, 50, 72))
    print("seeds, mixed, direct residual, total residual covered:",
          len(seeds), len(polar), len(residual & seeds), len(residual & good))
    print("Residual masks covered:", sorted(residual & good))
    print("Residual masks left:", sorted(residual - good))


if __name__ == '__main__':
    audit("b4")
    audit("c4")
