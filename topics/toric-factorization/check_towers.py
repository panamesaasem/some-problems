"""Compare both star words on complete fans, including mixed-dimensional centers."""

from itertools import combinations, product
from math import comb
from random import Random


def total(face):
    return tuple(map(sum, zip(*face)))


def star(fan, center):
    center = frozenset(center)
    assert len(center) >= 2
    new = total(center)
    affected = {s for s in fan if center <= s}
    assert affected and not any(new in s for s in fan)
    fan.difference_update(affected)
    for s in affected:
        fan.update(s - {u} | {new} for u in center)


def execute(initial, word):
    fan = initial.copy()
    for center in word:
        star(fan, center)
    return fan


def commute(word, events, f):
    """Move a lift list through a base word, recording both resulting words."""
    history = []
    for center in word:
        current = {i: i for i in center}
        history.append(tuple(current.values()))
        new_events = []
        for u in events:
            new_events.append(u)
            if u in current:
                current[u] = total([current[u], f])
                history.append(tuple(current.values()))
                new_events.append(total(center))
        events = new_events
    lifts = []
    tops = {}
    for u in events:
        w = tops.get(u, u)
        lifts.append((w, f))
        tops[u] = total([w, f])
    return history, lifts


def check(d, q, n, seed):
    dim = d + q
    basis = [tuple(int(i == j) for j in range(dim)) for i in range(dim)]
    e, vertical = basis[:d], basis[d:]
    initial = set(map(frozenset, combinations(basis + [(-1,) * dim], dim)))
    horizontal = {frozenset(e)}
    rng = Random(seed)
    word = []
    active = e
    for _ in range(n):
        if seed:
            cone = rng.choice(sorted(tuple(sorted(s)) for s in horizontal))
            center = rng.sample(cone, rng.randrange(2, d + 1))
        else:
            center = active
            active = sorted(active)[1:] + [total(center)]
        star(horizontal, center)
        word.append(center)
    path_b = word
    path_a = []
    for f in vertical:
        path_b, lifts = commute(path_b, [e[0]], f)
        path_a.extend(lifts)
    a = execute(initial, word)
    b = execute(initial, [(e[0], f) for f in vertical])
    common = execute(a, path_a)
    assert common == execute(b, path_b)
    rays = set().union(*horizontal)
    expected = sum(comb(u[0] + q, q) - 1 for u in rays)
    assert len(path_a) == expected
    assert len(path_b) == expected + n - q
    forced = {u[:d] + z for u in rays for z in product(range(u[0] + 1), repeat=q)
              if sum(z) <= u[0]}
    assert set().union(*common) == forced | set(vertical) | {(-1,) * dim}
    if not seed:
        heights = [1] + [0] * (d - 1)
        cost = q
        for _ in range(n):
            t = sum(heights)
            cost += comb(t + q, q) - 1
            heights[heights.index(min(heights))] = t
        assert cost == expected
    return expected


if __name__ == "__main__":
    cases = 0
    for d, q, n, seed in product((2, 3, 4), (1, 2, 3), range(4), range(5)):
        s = check(d, q, n, seed)
        if (d, q, n, seed) == (2, 2, 3, 0):
            assert s == 18
        cases += 1
    print(f"Verified both paths and all forced rays in {cases} cases.")
