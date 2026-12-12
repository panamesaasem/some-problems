"""Exact type B root-string checks on the family in Theorem 4. Python 3.10+.

This enumerates the short runs and, up to rank eight, the full runs for
singleton targets. The transition function uses no predicted
block-splitting transitions or stopping times. The independent targets here
are initial singletons. The final two-summand component stops at deletion.
"""
from functools import lru_cache


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def sub(x, y):
    return tuple(a - b for a, b in zip(x, y))


def neg(x):
    return tuple(-a for a in x)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def run(m, n):
    r = m + n
    unit = [tuple(int(i == j) for j in range(r)) for i in range(r)]
    simple = [sub(unit[i], unit[i + 1]) for i in range(r - 1)] + [unit[-1]]
    positive = set(unit)
    for i, x in enumerate(unit):
        for y in unit[i + 1:]:
            positive.update((add(x, y), sub(x, y)))
    roots = positive | {neg(x) for x in positive}
    # Coefficients in the simple-root basis are prefix sums.
    expansion = {x: tuple(sum(x[:j+1]) for j in range(r)) for x in positive}
    support = {x: frozenset(i for i, c in enumerate(v) if c)
               for x, v in expansion.items()}
    height = {x: sum(v) for x, v in expansion.items()}

    @lru_cache(None)
    def data(levi):
        central = {x: tuple(v[j] for j in range(r) if j not in levi)
                   for x, v in expansion.items()}
        fibers = {}
        for x, val in central.items():
            if any(val):
                fibers.setdefault(val, set()).add(x)
        top = {val: max(xs, key=height.get) for val, xs in fibers.items()}
        return central, fibers, top

    @lru_cache(None)
    def validate(levi, active):
        cen, fibers, _ = data(levi)
        psi = {cen[x] for x in active}
        assert set().union(*(fibers[val] for val in psi)) == set(active)
        inactive = set(fibers) - psi
        assert all(add(a, b) not in psi for a in inactive for b in inactive)
        return psi

    def step(levi, active, target, delta):
        # Remove the highest line and the negative parabolic tangent space.
        in_levi = {x for x in positive if support[x] <= levi}
        keep = {x for x in active if x != delta and sub(delta, x) not in in_levi}
        in_perp = set(active) | {neg(x) for x in positive - in_levi}
        shifted = {}
        for x in keep:
            y, occupied = x, 0
            while sub(y, delta) in roots:
                y = sub(y, delta)
                occupied += int(y in in_perp)
            for _ in range(occupied):
                y = add(y, delta)
            shifted[x] = y
        new_levi = frozenset(j for j in levi if dot(simple[j], delta) == 0)
        new_active = frozenset(shifted.values())
        assert len(new_active) == len(keep) and new_active <= positive
        validate(new_levi, new_active)
        return new_levi, new_active, shifted[target]

    @lru_cache(None)
    def outcomes(levi, active, target, mode):
        cen, fibers, top = data(levi)
        key = cen[target]
        assert fibers[key] == {target}
        psi = validate(levi, active)
        inside = {val for val in psi if support[top[val]] <= support[target]}
        if mode != "full":
            # Short algorithm, C1.
            active = frozenset().union(*(fibers[val] for val in inside))
            psi = validate(levi, active)
        if psi == {key}:
            return frozenset({(0, target, levi)})
        # Full algorithm first takes the supported outside set (phase A)
        # and then, once empty, the entire outside set (phase B).
        outside = (inside - {key}) or (psi - {key})
        choices = {val for val in outside
                   if all(sub(other, val) not in fibers for other in outside)}
        if mode == "priority" and len(choices) > 1:
            last = cen[unit[-1]]
            choices.discard(add(last, last))
        assert choices
        return frozenset(
            (1 + d, end, terminal_levi)
            for val in choices
            for d, end, terminal_levi in outcomes(
                *step(levi, active, target, top[val]), mode
            )
        )

    levi = frozenset(range(m, r-1))
    initial = frozenset(set(unit) | {add(unit[i], unit[j])
                                  for i in range(m, r) for j in range(i+1, r)})
    validate(levi, initial)
    cen, _, top = data(levi)
    last_support = support[top[cen[unit[m]]]] | support[top[cen[add(unit[m], unit[m+1])]]]
    assert all(not support[t] <= last_support for t in unit[:m])
    possible = []
    for i, target in enumerate(unit[:m]):
        short = outcomes(levi, initial, target, "short")
        assert all(end == simple[i] and i not in final for _, end, final in short)
        values = {d for d, _, _ in short}
        assert values == set(range(1 + int(i == m - 1), 2 + n // 2))
        priority = outcomes(levi, initial, target, "priority")
        assert {d for d, _, _ in priority} == {min(values)}
        possible.append(values)
        if r <= 8:
            full = outcomes(levi, initial, target, "full")
            assert len(full) == 1
            cost, end, final = next(iter(full))
            assert cost == r - 1 and end == simple[i] and not final
    assert sum(map(min, possible)) == m + 1
    assert sum(map(max, possible)) == m * (1 + n // 2)
    return len(possible)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so assertions are enabled.")
    inputs = targets = 0
    for rank in range(4, 13):
        for m in range(1, rank - 2):
            targets += run(m, rank - m)
            inputs += 1
    print(f"OK: {inputs} inputs, {targets} singleton targets, short 4..12, full 4..8.")
