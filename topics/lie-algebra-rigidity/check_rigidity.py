"""Exact rigidity check for Example 4.3 of arXiv:2605.04602v2, equation (18).
Run with Python 3.9+ (standard library). V1 and V2 use the monomial bases.
All eliminations preserve row spans over Q and use Python integers.
"""
import sys
from itertools import combinations
from math import gcd
from functools import reduce

N, L = 14, 17
weights = [1, -1] * 4 + [2, 0, -2, 0, 0, 0, 2, 0, -2]
# In order: X,Y in copies 1,2,3,4; X²,XY,Y²; r,s,t; E,H,F.

def add(table, i, j, k, v):
    if not v:
        return
    if i > j:
        i, j, v = j, i, -v
    assert i != j and k not in table.get((i, j), {})
    table.setdefault((i, j), {})[k] = v


def value(table, i, j):
    if i <= j:
        return table.get((i, j), {}).items()
    return ((k, -v) for k, v in table.get((j, i), {}).items())


def sparse_sum(terms):
    result = {}
    for key, v in terms:
        result[key] = result.get(key, 0) + v
    return {key: v for key, v in result.items() if v}


def make_bracket():
    b = {}
    for i in range(2):
        for j in range(2):
            if i < j:
                add(b, i, j, 13, j - i)
                add(b, 2+i, 2+j, 11, j - i)
            add(b, i, 2+j, 12, j - i)
            add(b, 2+i, 4+j, 8+i+j, 1)
        add(b, i, 11, 6+i, 1)
        add(b, i, 13, 6+i, 1)
        add(b, 2+i, 11, 4+i, 1)
        add(b, 2+i, 12, 6+i, 1)
        add(b, 11, 4+i, 6+i, -3)
    for j in range(3):
        add(b, 2, 8+j, 6+j-1, -j)
        add(b, 3, 8+j, 6+j, 2-j)
    for start, degree in [(0, 1), (2, 1), (4, 1), (6, 1), (8, 2)]:
        for j in range(degree+1):
            i = start+j
            add(b, 14, i, i-1, j)
            add(b, 15, i, i, degree-2*j)
            add(b, 16, i, i+1, degree-j)
    add(b, 14, 15, 14, -2)
    add(b, 14, 16, 15, 1)
    add(b, 15, 16, 16, -2)
    return b


def make_cocycle():
    psi = {}
    # Each tuple is (two inputs, output, coefficient). Unlisted values are zero.
    entries = [
        (0,1,11,1), (0,2,14,-2), (0,3,12,-3), (0,3,15,1),
        (0,5,11,3), (0,6,8,1), (0,7,9,1), (0,9,4,1), (0,10,5,2),
        (0,11,2,-3), (0,12,4,1), (1,2,12,3), (1,2,15,1), (1,3,16,2),
        (1,4,11,-3), (1,6,9,1), (1,7,10,1), (1,8,4,-2), (1,9,5,-1),
        (1,11,3,-3), (1,12,5,1), (2,3,11,-3), (2,5,12,-9), (2,7,13,-3),
        (2,11,0,9), (2,13,0,3), (3,4,12,9), (3,6,13,3), (3,11,1,9),
        (3,13,1,3), (4,5,13,9), (11,12,13,-6), (11,13,12,6),
    ]
    for i, j, k, v in entries:
        add(psi, i, j, k, v)
    return psi


def composition(outer, inner, I):
    """Sum cyclic outer(inner(x,y),z) on a basis triple."""
    i, j, k = I
    return sparse_sum((v, a*b) for x, y, z in [(i,j,k),(j,k,i),(k,i,j)]
                      for t, a in value(inner,x,y) for v,b in value(outer,t,z))


def basis(degree, weight, dimension=N):
    return [(*I, v) for I in combinations(range(dimension), degree) for v in range(L)
            if weights[v] - sum(weights[i] for i in I) == weight]


def differential(b, degree, weight, dimension=N):
    """Weight submatrix of the CE differential C^degree(N,L) -> C^(degree+1)."""
    source = basis(degree, weight, dimension)
    idx = {c: j for j, c in enumerate(source)}
    target = basis(degree+1, weight, dimension)
    rows = {}
    for cell in target:
        I, out = cell[:-1], cell[-1]
        entries = []
        for i, u in enumerate(I):
            J = I[:i] + I[i+1:]
            for v in range(L):
                for z, k in value(b, u, v):
                    if z == out:
                        entries.append((idx[(*J, v)], (-1)**i * k))
        for i, j in combinations(range(len(I)), 2):
            J = [u for k, u in enumerate(I) if k != i and k != j]
            for v, k in value(b, I[i], I[j]):
                if v not in J:
                    flips = sum(t < v for t in J)
                    K = (*sorted([v, *J]), out)
                    entries.append((idx[K], (-1)**(i+j+flips) * k))
        rows[cell] = sparse_sum(entries)
    return source, rows


def exact_rank(rows):
    pivots = {}
    for R in rows:
        row = dict(R)
        while row:
            index = min(row)
            if index not in pivots:
                pivots[index] = row
                break
            base = pivots[index]
            a, b = base[index], row[index]
            common = gcd(a, b)
            a, b = a//common, b//common
            row = sparse_sum([(j, a*v) for j,v in row.items()] +
                             [(j, -b*v) for j,v in base.items()])
            content = reduce(gcd, row.values(), 0)
            if content > 1:
                row = {j: v//content for j, v in row.items()}
    return len(pivots)


def main():
    b, psi = make_bracket(), make_cocycle()
    for I in combinations(range(L), 3):
        assert not composition(b, b, I), ('Jacobi', I)
        linear = sparse_sum([*composition(b,psi,I).items(), *composition(psi,b,I).items()])
        assert not linear, ('cocycle', I)
    assert dict(value(psi, 11, 13)) == {12: 6}
    assert not list(value(b, 11, 13))
    assert all(v != 12 for i in [11,13] for j in range(L) for v, _ in value(b,i,j))
    cert = [((2,5,9,12),1), ((0,5,13,12),1), ((0,5,9,13),-1), ((0,1,5,3),-1)]
    h2 = []
    for weight in [0,2]:
        a, d1 = differential(b, 1, weight)
        c, d2 = differential(b, 2, weight)
        ranks = exact_rank(d1.values()), exact_rank(d2.values())
        h2.append(len(c) - sum(ranks))
        print('weight, cochain dims C1,C2,C3, ranks, H2:',
              weight, (len(a),len(c),len(d2)),ranks,h2[-1])
        if weight == 0:
            assert not sparse_sum((j,k*v) for cell,k in cert for j,v in d2[cell].items())
            pairing = sum(k * composition(psi,psi,cell[:3]).get(cell[3], 0) for cell,k in cert)
            assert pairing == 36
            print('obstruction pairing:', pairing)
    assert h2 == [9,8]
    print('dim H2(L17,L17):', h2[0]-h2[1])
    if '--full' in sys.argv:
        # Independent direct CE computation on L (no Hochschild--Serre reduction).
        d1rank = d2rank = 0
        for weight in range(-8, 9):
            d1rank += exact_rank(differential(b, 1, weight, L)[1].values())
            d2rank += exact_rank(differential(b, 2, weight, L)[1].values())
        dimc2 = L * (L-1) * L // 2
        assert dimc2 - d1rank - d2rank == 1
        print('full CE C2 dimension and ranks d1,d2:', dimc2, d1rank, d2rank)


if __name__ == '__main__':
    main()
