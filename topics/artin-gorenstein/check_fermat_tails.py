"""Compare the fixed-tail rank formula with the full apolar calculation."""

from fractions import Fraction
from itertools import product
from math import factorial, prod

from apolar_examples import PolynomialSpan, apolar_dimensions, shift


def pure_power(variables, axis, degree):
    return tuple(degree if i == axis else 0 for i in range(variables))


def derivatives(form, mixed_only=False):
    indices = set()
    for monomial in form:
        indices.update(product(*(range(exponent + 1) for exponent in monomial)))
    for index in sorted(indices):
        if mixed_only and sum(power > 0 for power in index) < 2:
            continue
        row = {}
        for monomial, value in form.items():
            if all(a >= b for a, b in zip(monomial, index)):
                reduced = tuple(a - b for a, b in zip(monomial, index))
                factor = prod(factorial(a) // factorial(c) for a, c in zip(monomial, reduced))
                row[reduced] = value * factor
        yield row


def check(tail, degrees):
    # Input coefficients are in divided powers. Compute in ordinary powers.
    form = {m: Fraction(value, prod(factorial(a) for a in m)) for m, value in tail.items()}
    e = len(next(iter(form)))
    d = max(map(sum, form))
    low = PolynomialSpan()
    for axis in range(e):
        for power in range(d + 1):
            low.add({pure_power(e, axis, power): 1})
    for row in derivatives(form, mixed_only=True):
        low.add(row)
    u = len(low.basis)
    products = list(low.basis.values())
    for row in low.basis.values():
        for axis in range(e):
            products.append({shift(m, axis, 1): value for m, value in row.items()})

    observed = []
    for s in degrees:
        assert s >= max(d + 2, 2 * d - 2)
        rank = PolynomialSpan()
        for row in products:
            rank.add(row)
        euler = {m: (sum(m) - s) * value for m, value in form.items()}
        for row in derivatives(euler):
            rank.add(row)
        full = dict(form)
        for axis in range(e):
            full[pure_power(e, axis, s)] = Fraction(1, factorial(s))
        length, derivations = apolar_dimensions(full)
        surplus = derivations - length + 1
        assert length == u + e * (s - d - 1) + 1
        assert surplus == e * u + 1 - len(rank.basis)
        observed.append(surplus)
    print(f"e={e}, d={d}, s={list(degrees)}, surplus={observed}")


if __name__ == "__main__":
    check({(2, 1, 1): 1, (1, 2, 1): 3, (1, 0, 3): 2, (2, 1, 0): 1, (0, 2, 1): -1},
          range(6, 11))
    check({(3, 2, 0): 1, (2, 2, 1): 1, (0, 2, 3): 1}, [8, 13, 17])
    check({(1, 1, 1): 1}, [5, 9, 12])
    check({(2, 1, 0, 1): 1, (0, 1, 1, 1): -2, (1, 1, 1, 0): 1}, range(6, 12))
