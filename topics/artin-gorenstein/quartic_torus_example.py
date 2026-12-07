#!/usr/bin/env python3
"""Finite rational checks for the quartic torus-lifting note. No dependencies."""
from fractions import Fraction as Q
from itertools import product
from math import factorial

N = 4
ZERO = (0,) * N


def clean(p):
    return {a: Q(c) for a, c in p.items() if c}


def add(*ps):
    r = {}
    for p in ps:
        for a, c in p.items():
            r[a] = r.get(a, Q(0)) + c
    return clean(r)


def scale(p, c):
    return clean({a: c * v for a, v in p.items()})


def mul(p, q):
    r = {}
    for a, c in p.items():
        for b, d in q.items():
            k = tuple(x + y for x, y in zip(a, b))
            r[k] = r.get(k, Q(0)) + c * d
    return clean(r)


def mon(a, c=1):
    return {tuple(a): Q(c)}


def deriv(p, a):
    r = {}
    for b, c in p.items():
        if all(x <= y for x, y in zip(a, b)):
            k = tuple(y - x for x, y in zip(a, b))
            f = 1
            for x, y in zip(a, b):
                f *= factorial(y) // factorial(y - x)
            r[k] = r.get(k, Q(0)) + c * f
    return clean(r)


def apply(op, p):
    return add(*(scale(deriv(p, a), c) for a, c in op.items()))


def mons(d):
    return [a for a in product(range(d + 1), repeat=N) if sum(a) == d]


def rank(polys):
    pivots = {}
    for v in polys:
        v = dict(v)
        while v:
            a = max(v)
            if a in pivots:
                v = add(v, scale(pivots[a], -v[a]))
            else:
                pivots[a] = scale(v, 1 / v[a])
                break
    return len(pivots)


def hilbert(p):
    dims = [rank([deriv(p, a) for j in range(k, 5) for a in mons(j)])
            for k in range(5)] + [0]
    return [dims[i] - dims[i + 1] for i in range(5)]


def weighted_euler(p, w):
    return clean({a: c * sum(x * y for x, y in zip(a, w))
                  for a, c in p.items()})


ys = [mon(tuple(int(i == j) for i in range(N))) for j in range(N)]
F4 = mon((1, 1, 1, 1))
cubes = [mul(mul(y, y), y) for y in ys]
G3 = add(*cubes[:3])
tail = mon((1, 0, 0, 2))
F = add(F4, G3, tail)
G = add(F4, G3)
W = [mul(y, deriv(F4, a)) for y in ys for a in mons(2)]
assert rank(W) == 16
assert rank(W + cubes) == 20
assert rank(W + [tail]) == 16
assert hilbert(F) == hilbert(G) == [1, 4, 6, 4, 1]

# phi(x_4) = x_4 - x_2*x_3, phi(x_i) = x_i for i < 4.
# Exact transpose formula, not merely its first-order approximation.
q4 = mon((0, 1, 1, 0), -1)
phi_dual_F = dict(F)
qpow = mon(ZERO)
ypow = mon(ZERO)
for k in range(1, 3):
    qpow = mul(qpow, q4)
    ypow = mul(ypow, ys[3])
    phi_dual_F = add(phi_dual_F,
                     scale(mul(ypow, apply(qpow, F)), Q(1, factorial(k))))
assert phi_dual_F == G

# A genuine nonlinear infinitesimal lift; D(x_4) = 2*x_2*x_3.
DdualF = add(weighted_euler(F, (1, 1, 1, 0)),
             scale(mul(ys[3], deriv(F, (0, 1, 1, 0))), 2))
assert DdualF == scale(F, 3)

# Linear scaling of the first three coordinates alone does not preserve Ann(F).
p = add(mon((0, 0, 0, 2)), mon((0, 1, 1, 1), -2))
assert not apply(p, F)
tau2_p = add(mon((0, 0, 0, 2)), mon((0, 1, 1, 1), -8))
assert apply(tau2_p, F) == mon((1, 0, 0, 0), -6)

# Scalar torus fails the obstruction, while (1,1,1,0) passes.
obs_scalar = add(weighted_euler(F, (1, 1, 1, 1)), scale(F4, -4),
                 scale(add(G3, tail), -4))
assert rank(W + [obs_scalar]) == 17
obs_lift = add(weighted_euler(add(G3, tail), (1, 1, 1, 0)),
               scale(add(G3, tail), -3))
assert rank(W + [obs_lift]) == 16

print("Hilbert function:", hilbert(F))
print("Ranks of W, W with scalar obstruction, W with lift obstruction :",
      rank(W), rank(W + [obs_scalar]), rank(W + [obs_lift]))
print("Nonlinear lift and annihilator identities verified over the rationals.")
