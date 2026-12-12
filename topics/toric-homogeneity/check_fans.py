"""Small exact checks for the normal form of smooth complete toric fans."""
from itertools import product, combinations
from collections import Counter

def det(rows):
    a = [list(row) for row in rows]
    prev = sign = 1
    n = len(a)
    for i in range(n-1):
        if not a[i][i]:
            swap = next((h for h in range(i+1, n) if a[h][i]), None)
            if swap is None:
                return 0
            a[i], a[swap] = a[swap], a[i]
            sign *= -1
        for j in range(i+1, n):
            for h in range(i+1, n):
                x = a[i][i]*a[j][h] - a[j][i]*a[i][h]
                assert x % prev == 0
                a[j][h] = x // prev
        prev = a[i][i]
    return sign*a[-1][-1]

def check(vectors, maximal, sizes, expected, k):
    d = len(vectors[0])
    r = len(vectors)
    n = d + sum(m-1 for m in sizes)
    # For the fans tested below all roots have entries between -1 and 1
    # because the rays include a coordinate basis and a negative sum,
    # and, for the seven-ray example, all negative pairwise sums.
    seen = set()
    for u in product(range(-1, 2), repeat=d):
        vals = [sum(a*b for a,b in zip(u,v)) for v in vectors]
        if min(vals) == -1 and vals.count(-1) == 1:
            assert sum(vals) != 0
            seen.add(vals.index(-1))
    used = set().union(*maximal)
    atoms = used - seen
    assert atoms == expected
    assert all(sizes[i]>=k+1 for i in atoms)
    assert all(sizes[j]>=2 for j in set(range(r)) - used)
    rays = {}
    s = d
    for i,b in enumerate(sizes):
        rays[i,0] = vectors[i] + (0,)*(s-d) + (-1,)*(b-1) + (0,)*(n-s-b+1)
        for j in range(1,b):
            rays[i,j] = tuple(int(t==s) for t in range(n))
            s += 1
    assert len(set(rays.values())) == sum(sizes)
    facets = Counter()
    count = 0
    for full in maximal:
        misses = [[(i,j) for j in range(b)] for i,b in enumerate(sizes) if i not in full]
        for omitted in product(*misses):
            cone = tuple(h for h in rays if h not in omitted)
            assert len(cone)==n and abs(det([rays[h] for h in cone])) == 1
            facets.update(combinations(cone,n-1))
            count += 1
    assert set(facets.values()) == {2}
    return count

if __name__ == '__main__':
    oda = [(1,0,0),(0,1,0),(0,0,1),(-1,-1,-1),(-1,-1,0),(0,-1,-1),(-1,0,-1)]
    triples = [tuple(int(j)-1 for j in s) for s in '123 127 136 167 235 257 356 456 457 467'.split()]
    for k in range(1,5):
        number = check(oda, triples, [1]*3+[k+1]*4, {3,4,5,6}, k)
        assert number == (k+1)**4 + 3*(k+1)**3 + 3*(k+1)**2 + 3*(k+1)
        print('Oda extension', k, 'dimension', 4*k+3, 'maximal cones', number)
    examples = 0
    for b in range(1,7):
        for sizes in [[3,1,2],[2,2,2],[2,1,3]]:
            check([(1,),(-1,),(b,)], [(0,),(1,)], sizes, {0},1)
            examples += 1
        for a in range(b+1):
            check([(1,),(-1,),(a,),(b,)], [(0,),(1,)], [2,1,2,2], {0},1)
            examples += 1
            if 0<a<b:
                check([(1,0),(0,1),(-1,-1),(a,b)],[(0,1),(0,2),(1,2)],[1,2,1,2],{1},1)
                examples += 1
    print('Fourfold examples', examples)
