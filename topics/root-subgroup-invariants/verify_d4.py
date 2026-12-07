from collections import Counter
from itertools import combinations

def add(a, b):
    return tuple(x+y for x, y in zip(a, b))

def neg(a):
    return tuple(-x for x in a)

def dot(a, b):
    return sum(x*y for x, y in zip(a, b))

P = frozenset(tuple(int(k == i) + s*int(k == j) for k in range(4))
              for i, j in combinations(range(4), 2) for s in (1, -1))
F = P | frozenset(map(neg, P))
simple = [(1,-1,0,0), (0,1,-1,0), (0,0,1,-1), (0,0,1,1)]

def sums(S):
    return {add(a,b) for a,b in combinations(S,2)} & F

def reductive_closure(S):
    D = S | frozenset(map(neg, S))
    while True:
        extra = sums(D) - D
        if not extra:
            return D
        D |= extra

def rank(S):
    rows = [list(x) for x in S]
    r = 0
    for j in range(4):
        pivot = next((k for k in range(r,len(rows)) if rows[k][j]), None)
        if pivot is None:
            continue
        rows[r], rows[pivot] = rows[pivot], rows[r]
        for k in range(r+1, len(rows)):
            if rows[k][j]:
                rows[k] = [rows[r][j]*a - rows[k][j]*b
                           for a,b in zip(rows[k],rows[r])]
        r += 1
    return r


maps = [{x: tuple(y - dot(x,a)*z for y,z in zip(x,a)) for x in F}
        for a in simple]
for perm in [(2,1,0,3), (3,1,2,0)]:
    action = {}
    for x in F:
        a,b,c,d = x
        coeff = (a, a+b, (a+b+c-d)//2, (a+b+c+d)//2)
        action[x] = tuple(sum(t*simple[i][k] for t,i in zip(coeff,perm))
                          for k in range(4))
    maps.append(action)

def orbit(S):
    known, todo = {S}, [S]
    while todo:
        A = todo.pop()
        for f in maps:
            B = frozenset(f[a] for a in A)
            if B not in known:
                known.add(B)
                todo.append(B)
    return known

chambers = orbit(P)
assert len(chambers) == 192
two_flags = {P & chamber for chamber in chambers}
remaining = {frozenset(s) for n in range(13) for s in combinations(P,n)
             if sums(s) <= set(s)}
assert len(remaining) == 888
counts, totals, leftovers = Counter(), Counter(), []
while remaining:
    S = min(remaining, key=lambda s: (len(s), sorted(s)))
    O = {A for A in orbit(S) if A <= P}
    remaining -= O
    if reductive_closure(S) != F:
        label = "subsystem"
    elif any(len(P-A) - rank(P-A) <= 1 for A in O):
        label = "complexity"
    elif O & two_flags:
        label = "two flags"
    else:
        label = "residual"
        leftovers.append((len(O), sorted(S)))
    counts[label] += 1
    totals[label] += len(O)
print(counts)
print(totals)
print(leftovers)
assert counts == {"subsystem":14, "complexity":18, "two flags":11, "residual":2}
assert totals == {"subsystem":310, "complexity":197, "two flags":367, "residual":14}
assert [size for size, S in leftovers] == [3,11]
for _, roots in leftovers:
    S = set(roots)
    normalizer = {g for g in F if neg(g) not in S
                  and all(add(g,s) not in F-S for s in S)}
    assert len(normalizer) == 9
