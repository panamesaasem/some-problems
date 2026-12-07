"""Exact rational checks of the single nonzero-kernel pair in the note.

Run with Python 3; no third-party packages. This verifies polynomial identities,
not the general proof or the optimality argument, which are in the note.
"""
from fractions import Fraction as F
import json


class Poly:
    def __init__(self, terms=None):
        self.t = {e: F(c) for e, c in (terms or {}).items() if c}

    @staticmethod
    def cast(p):
        return p if isinstance(p, Poly) else Poly({(0, 0): p})

    def __add__(self, other):
        out = dict(self.t)
        for e, c in self.cast(other).t.items():
            out[e] = out.get(e, F(0)) + c
        return Poly(out)

    __radd__ = __add__

    def __neg__(self):
        return Poly({e: -c for e, c in self.t.items()})

    def __sub__(self, other):
        return self + -self.cast(other)

    def __rsub__(self, other):
        return self.cast(other) + -self

    def __mul__(self, other):
        out = {}
        for (i, j), a in self.t.items():
            for (k, l), b in self.cast(other).t.items():
                e = (i + k, j + l)
                out[e] = out.get(e, F(0)) + a * b
        return Poly(out)

    __rmul__ = __mul__

    def __pow__(self, n):
        out = self.cast(1)
        for _ in range(n):
            out = out * self
        return out

    def d(self, axis):
        out = {}
        for e, c in self.t.items():
            if e[axis]:
                v = list(e)
                v[axis] -= 1
                out[tuple(v)] = c * e[axis]
        return Poly(out)

    def substitute(self, px, py):
        return sum((c * px**i * py**j for (i, j), c in self.t.items()), self.cast(0))

    def degree(self):
        return max((i + j for i, j in self.t), default=-1)

    def __eq__(self, other):
        return self.t == self.cast(other).t


x = Poly({(1, 0): 1})
y = Poly({(0, 1): 1})
one = Poly.cast(1)
zero = Poly()
W = [one, x, y]
V = [one, x, y - x**2]
f = y**2
g = y**2 + 2*x**2*y - F(1, 3)*x**4
P = x**2
Q = 2*x*y**2 + F(8, 3)*x**3*y + F(16, 15)*x**5


def pullback(p):
    return p.substitute(x, y + P)


checks = {}


def check(name, left, right):
    checks[name] = left == right
    assert checks[name], name


# All three module operators, on all three basis vectors of both kernels.
for name, basis in [('source', W), ('target', V)]:
    last_dx = zero if name == 'source' else -2*x
    for i, expected in enumerate([zero, one, last_dx]):
        check(f'{name}_kernel_dx_{i}', basis[i].d(0), expected)
    for i, expected in enumerate([zero, zero, one]):
        check(f'{name}_kernel_dy_{i}', basis[i].d(1), expected)
    for i, expected in enumerate([zero, zero, x]):
        check(f'{name}_kernel_xdy_{i}', x*basis[i].d(1), expected)

check('source_f_xx_in_W', f.d(0).d(0), zero)
check('source_lift_bracket_in_W', f.d(1)-x*f.d(0).d(1), 2*y)
check('target_g_xx_in_V', g.d(0).d(0), 4*(y-x**2))
check('target_lift_bracket_in_V', g.d(1)-x*g.d(0).d(1), 2*(y-x**2))
for i in range(3):
    check(f'kernel_pullback_{i}', pullback(V[i]), W[i])
check('D_condition_exact', Q.d(0), 2*pullback(g))
check('L0_condition_exact', Q.d(1), pullback(g.d(0)))
check('L1_condition_exact', x*Q.d(1)+f, pullback(g))
check('inverse_base_composition', (y+P).substitute(x, y-P), y)
check('Q_x_forced_x4', Poly.cast(Q.d(0).t.get((4, 0), 0)), F(16, 3))
check('Q_forced_x5', Poly.cast(Q.t.get((5, 0), 0)), F(16, 15))

degrees = {
    'source_kernel': max(p.degree() for p in W),
    'target_kernel': max(p.degree() for p in V),
    'source_f': f.degree(),
    'target_g': g.degree(),
    'P': P.degree(),
    'Q': Q.degree(),
    'universal_Q_bound': (1+1)*(3+1)+1,
}
assert degrees == {
    'source_kernel': 1, 'target_kernel': 2, 'source_f': 2,
    'target_g': 4, 'P': 2, 'Q': 5, 'universal_Q_bound': 9,
}
result = {
    'arithmetic': 'exact fractions over Q',
    'm': 1, 'r': 3, 'group_dimension': 6,
    'all_passed': all(checks.values()),
    'identity_count': len(checks),
    'identities': checks,
    'degrees': degrees,
    'minimum_Q_degree': {
        'value': 5,
        'status': 'proved in note; forced x^5 coefficient checked here',
    },
    'scope': 'one explicit pair; no search and no general decision solver',
}
print(json.dumps({k: result[k] for k in ['all_passed', 'identity_count', 'degrees']}, indent=2))
