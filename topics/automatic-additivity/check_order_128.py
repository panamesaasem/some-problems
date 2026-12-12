"""Exhaustive check of the characteristic-two example in centerless.md."""
from itertools import product


# Coordinates of (u, p, s) occupy bits 0..2, 3..5 and 6.
def dot(u, v):
    return (u & v).bit_count() & 1


def rotate(p):
    return ((p << 1) & 7) | (p >> 2)


def inverse_rotate(p):
    return rotate(rotate(p))


def quadratic(u):
    a, b, c = u & 1, (u >> 1) & 1, (u >> 2) & 1
    return (b * c) | ((c * a) << 1) | ((a * b) << 2)


def exterior(u, v):
    return quadratic(u ^ v) ^ quadratic(u) ^ quadratic(v)


def unpack(x):
    return x & 7, (x >> 3) & 7, x >> 6


def bracket(x, y):
    u, p, _ = unpack(x)
    v, q, _ = unpack(y)
    return (exterior(u, v) << 3) | ((dot(u, rotate(q)) ^ dot(v, rotate(p))) << 6)


def make_h():
    h = {}
    for u, v in product(range(8), repeat=2):
        r = exterior(u, v)
        value = dot(u, quadratic(v)) ^ dot(v, quadratic(u))
        assert h.setdefault(r, value) == value
    assert len(h) == 8
    return h


def main():
    h = make_h()
    points = range(128)
    phi = []
    for x in points:
        u, p, s = unpack(x)
        y = u | ((p ^ inverse_rotate(quadratic(u))) << 3)
        phi.append(y | ((s ^ (h[p] if u == 0 else 0)) << 6))
    table = [[bracket(x, y) for y in points] for x in points]
    center = {x for x in points if not any(table[x])}
    assert center == {0, 64}
    assert all(phi[x] == x for x in center)
    assert all(phi[phi[x]] == x and table[x][x] == 0 for x in points)
    noncentral = 0
    for x, y in product(points, repeat=2):
        assert phi[table[x][y]] == table[phi[x]][phi[y]]
        noncentral += (phi[x ^ y] ^ phi[x] ^ phi[y]) not in center
    assert noncentral > 0
    for x, y, z in product(points, repeat=3):
        assert table[x][y ^ z] == table[x][y] ^ table[x][z]
        assert table[x ^ y][z] == table[x][z] ^ table[y][z]
        assert table[x][table[y][z]] ^ table[y][table[z][x]] ^ table[z][table[x][y]] == 0
    print("Pairs:", 128**2, "triples:", 128**3, "noncentral defects:", noncentral)


if __name__ == "__main__":
    main()
