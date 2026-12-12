"""Verify the type A flag towers and exhaust the posets. Python 3.10+."""
from itertools import permutations, product, combinations
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run without -O")


def opposite(p):
    return tuple(sum(1 << j for j, b in enumerate(p) if b >> i & 1)
                 for i in range(len(p)))


def relabel(p, order):
    bits = [0] * len(p)
    for i, j in enumerate(order):
        bits[j] = 1 << i
    return tuple(sum(b for k, b in enumerate(bits) if p[j] >> k & 1)
                 for j in order)


def canonical(p, q):
    blocks = {}
    for i, (a, b) in enumerate(zip(p, q)):
        blocks.setdefault((a.bit_count(), b.bit_count()), []).append(i)
    choices = []
    for _, block in sorted(blocks.items()):
        if len({(p[i], q[i]) for i in block}) == 1:
            choices.append([tuple(block)])
        else:
            choices.append(permutations(block))
    return min(relabel(p, sum(order, ())) for order in product(*choices))


def key(p):
    q = opposite(p)
    return min(canonical(p, q), canonical(q, p))


def extend(orders, m):
    """Adjoin a maximal vertex above any down-set."""
    result = set()
    for p in orders:
        for b in range(1 << m):
            if all(not x & ~b for i, x in enumerate(p) if b >> i & 1):
                r = p + (b,)
                result.add(canonical(r, opposite(r)))
    return result


def two_orders(z):
    return tuple(sum(1 << i for i in range(j) if z[i] < z[j])
                 for j in range(len(z)))


def split(p):
    """Disconnected comparability or incomparability graph."""
    for complement in (False, True):
        s = 1
        while True:
            old = s
            for j, b in enumerate(p):
                x = b ^ ((1 << j) - 1) if complement else b
                if s >> j & 1 or s & x:
                    s |= x | (1 << j)
            if s == old:
                break
        if s != (1 << len(p)) - 1:
            return True
    return False


def switches(p):
    q = opposite(p)
    for i, j in combinations(range(len(p)), 2):
        if p[i] == p[j] & ~(1 << i) and q[j] == q[i] & ~(1 << j):
            r = list(p)
            r[j] ^= 1 << i
            yield key(tuple(r))


def tower(line):
    n, d, *items = line.split()
    n, d = int(n), int(d)
    top = (1 << n) - 1
    assert 6 <= n <= 8 and d > 0
    coeff = {(1 << i) - 1: 2*d for i in range(1, n)}
    slack = {}
    pos = {x: i for i, x in enumerate(coeff)}
    p = [(1 << j) - 1 for j in range(n)]
    extra = False
    for word in items:
        term = tuple(map(int, word.split(',')))
        if len(term) == 3:
            x, y, t = term
            assert not extra and x in coeff and y not in coeff
            assert 0 < y < top and 0 < t <= d
            a, b = x & ~y, y & ~x
            assert a.bit_count() == b.bit_count() == 1 and a < b
            j = b.bit_length() - 1
            assert p[j] & a
            p[j] ^= a
            for z in (x & y, x | y):
                if z not in (0, top):
                    coeff[z] -= t
            coeff[x] -= d-t
            coeff[y] = d+t
            slack[y] = t
            pos[y] = len(pos)
        else:
            extra = True
            u, v, w, h = term
            assert h > 0 and max(pos[u], pos[w]) < pos[v]
            assert u.bit_count() == v.bit_count() and (u ^ v).bit_count() == 2
            assert w in (u & v, u | v)
            coeff[u] -= h
            coeff[v] -= h
            coeff[w] += h
            slack[v] -= h
    assert min(coeff.values()) > 0 and min(slack.values()) > 0
    # Recompute the stabilizer from all recorded subspaces.
    for j in range(n):
        actual = (1 << j) - 1
        for label in coeff:
            if label >> j & 1:
                actual &= label
        assert p[j] == actual
    return key(tuple(p)), extra


def main():
    rows = Path(__file__).with_name("towers.txt").read_text().splitlines()
    direct, auxiliary = set(), set()
    for line in rows:
        p, extra = tower(line)
        assert p not in direct
        direct.add(p)
        if extra:
            auxiliary.add(p)
    orders = {()}
    print("n  isomorphism  with_duality  two_orders  split  plain  extra  switched  left")
    for n in range(1, 9):
        orders = extend(orders, n-1)
        all_keys = {key(p) for p in orders}
        two = {key(two_orders(z)) for z in permutations(range(n))}
        assert two <= all_keys
        rest = all_keys - two
        smaller = {p for p in rest if split(p)}
        pending = rest - smaller
        cert = {p for p in direct if len(p) == n}
        assert cert <= rest
        used = pending & cert
        left = pending - used
        while True:
            new = {p for p in left if all(t in left for t in switches(p))}
            if new == left:
                break
            left = new
        print(n, len(orders), len(all_keys), len(two), len(smaller),
              len(used - auxiliary), len(used & auxiliary),
              len(pending - used - left), len(left))
        expected = {key((0, 0, 0, 0, 7, 11, 13, 14))} if n == 8 else set()
        assert left == expected
    print("Verified", len(rows), "towers. Remaining:", sorted(left))


if __name__ == "__main__":
    main()
