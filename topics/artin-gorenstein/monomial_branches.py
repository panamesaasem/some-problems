"""Exact Tjurina numbers and maximal logarithmic ranks of monomial branches.

Run without arguments for Buchweitz's branch and two explicit parameter choices.
Add --max-genus 16 to enumerate numerical semigroups up to genus 16 with
embedding dimension at least four. Uses integer arithmetic, with ranks over Q.
"""

from argparse import ArgumentParser
from dataclasses import dataclass
from functools import cache
from math import gcd


def rational_rank(rows):
    """Fraction-free row reduction. Dividing by contents controls coefficient size."""
    pivots = {}
    for original in rows:
        row = list(original)
        for column in range(len(row)):
            coefficient = row[column]
            if not coefficient:
                continue
            if column not in pivots:
                pivots[column] = row
                break
            pivot = pivots[column]
            row = [pivot[column] * a - coefficient * b for a, b in zip(row, pivot)]
            content = gcd(*row)
            if content > 1:
                row = [x // content for x in row]
    return len(pivots)


@dataclass
class MonomialBranch:
    gaps: tuple
    generators: tuple
    apery: tuple

    @classmethod
    def from_gaps(cls, gaps):
        if not gaps:
            raise ValueError("A singular numerical semigroup is required")
        conductor = gaps[-1] + 1
        missing = set(gaps)
        multiplicity = next(i for i in range(1, conductor + 1) if i not in missing)
        generators = []
        for value in range(multiplicity, conductor + multiplicity):
            if value not in missing and not any(
                i not in missing and value - i not in missing
                for i in range(multiplicity, value // 2 + 1)
            ):
                generators.append(value)
        apery = tuple(
            next(n for n in range(r, conductor + multiplicity, multiplicity) if n not in missing)
            for r in range(multiplicity)
        )
        return cls(gaps, tuple(generators), apery)

    def logarithmic_orders(self):
        missing = set(self.gaps)
        return [
            a for a in range(self.gaps[-1] + 1)
            if all(a + n not in missing for n in self.generators)
        ]

    def maximal_log_rank(self):
        # Match the least available column to the first feasible gap.
        columns = self.logarithmic_orders()
        matched = 0
        for gap in self.gaps:
            if matched < len(columns) and columns[matched] <= gap:
                matched += 1
        return matched

    def log_rank(self, coefficients):
        # coefficients[j] is the coefficient of t^j in w=t*g'/g.
        columns = self.logarithmic_orders()
        return rational_rank(
            [coefficients.get(j - a, 0) for a in columns] for j in self.gaps
        )

    def monomial_representatives(self, limit):
        words = {0: (0,) * len(self.generators)}
        for value in range(1, limit + 1):
            for i, n in enumerate(self.generators):
                if value - n in words:
                    word = list(words[value - n])
                    word[i] += 1
                    words[value] = tuple(word)
                    break
        return words

    def binomial_relations(self):
        ns = self.generators
        m = ns[0]
        words = self.monomial_representatives(max(self.apery))
        # x_i M_a = x_0^h M_b. The M_a span the quotient over C[x_0]
        # and their distinct residue classes give independence in C[t].
        relations = set()
        for a in self.apery:
            for i, n in enumerate(ns):
                degree = a + n
                b = self.apery[degree % m]
                h = (degree - b) // m
                difference = [u - v for u, v in zip(words[a], words[b])]
                difference[i] += 1
                difference[0] -= h
                if any(difference):
                    relations.add((degree, tuple(difference)))
        return sorted(relations)

    def tangent_weights(self):
        missing = set(self.gaps)

        def outside(n):
            return n < 0 or n in missing

        relations = self.binomial_relations()
        e = len(self.generators)
        assert rational_rank(r for _, r in relations) == e - 1
        weights = {}
        # Below -max(degree) all rows occur and all generator shifts are gaps.
        # Above the conductor every shift is in the semigroup.
        for weight in range(-max(d for d, _ in relations), self.gaps[-1] + 1):
            absent = sum(outside(n + weight) for n in self.generators)
            if absent:
                rows = (r for d, r in relations if outside(d + weight))
                dimension = absent - 1 - rational_rank(rows)
                assert dimension >= 0
                if dimension:
                    weights[weight] = dimension
        return weights

    def section_dimensions(self, v, with_tail):
        """Length and derivations directly from the Jacobian of (I, t^v(1+tail)).

        The tail is t or zero. No deformation-theoretic identities enter.
        """
        gaps = set(self.gaps)
        conductor = self.gaps[-1] + 1
        if v <= 0 or v in gaps or (with_tail and v + 1 in gaps):
            raise ValueError("Every exponent of the parameter must belong to the semigroup")
        basis = [b for b in range(v + conductor) if b not in gaps and (b < v or b - v in gaps)]
        positions = {b: i for i, b in enumerate(basis)}

        @cache
        def reduce_monomial(degree):
            if degree >= v + conductor:
                return 0, 0
            if degree in positions:
                return 1, positions[degree]
            if with_tail:
                # Multiply t^v+t^(v+1) by t^(degree-v).
                sign, index = reduce_monomial(degree + 1)
                return -sign, index
            return 0, 0

        def jacobian_rows():
            equations = [[r] for r in self.binomial_relations()]
            terms = [v, v + 1] if with_tail else [v]
            words = self.monomial_representatives(max(terms))
            equations.append([(d, words[d]) for d in terms])
            variables = len(basis) * len(self.generators)
            for terms in equations:
                rows = [[0] * variables for _ in basis]
                for degree, powers in terms:
                    for i, coefficient in enumerate(powers):
                        if coefficient:
                            for k, b in enumerate(basis):
                                sign, row = reduce_monomial(degree - self.generators[i] + b)
                                rows[row][i * len(basis) + k] += coefficient * sign
                yield from (row for row in rows if any(row))

        return len(basis), len(basis) * len(self.generators) - rational_rank(jacobian_rows())


def next_genus(previous, genus):
    # Filling the largest gap is the unique parent. Removing an irreducible
    # nongap above all old gaps gives every child, and its Frobenius is <=2g-1.
    children = []
    for gaps in previous:
        missing = set(gaps)
        start = gaps[-1] + 1 if gaps else 1
        for value in range(start, 2 * genus):
            if not any(i not in missing and value - i not in missing for i in range(1, value // 2 + 1)):
                children.append(gaps + (value,))
    return children


def scan(max_genus):
    generation = [()]
    count = 0
    minimum = None
    for genus in range(1, max_genus + 1):
        generation = next_genus(generation, genus)
        for gaps in generation:
            branch = MonomialBranch.from_gaps(gaps)
            if len(branch.generators) < 4:
                continue
            difference = sum(branch.tangent_weights().values()) - branch.maximal_log_rank()
            minimum = difference if minimum is None else min(minimum, difference)
            count += 1
    print(f"Genus <= {max_genus}, embedding dimension >= 4: {count} semigroups; minimum tau-nu = {minimum}")


def examples():
    gaps = tuple(range(1, 13)) + (19, 21, 24, 25)
    branch = MonomialBranch.from_gaps(gaps)
    weights = branch.tangent_weights()
    assert branch.generators == (13, 14, 15, 16, 17, 18, 20, 22, 23)
    monomial = branch.log_rank({0: 26})
    perturbed = branch.log_rank({0: 26, 1: 1})
    assert (sum(weights.values()), monomial, perturbed, branch.maximal_log_rank()) == (36, 4, 5, 5)
    print("Buchweitz:", branch.generators, "T^1 dimensions by weight:", weights)
    print("tau=36, q(t^26)=4, q(t^26 exp(t))=5, maximal q=5")
    assert branch.section_dimensions(26, False) == (26, 58)
    assert branch.section_dimensions(26, True) == (26, 57)
    print("Direct (length, dim Der): R/(t^26)=(26,58), R/(t^26+t^27)=(26,57)")

    for k in range(1, 9):
        cusp = MonomialBranch.from_gaps(tuple(range(1, 2 * k, 2)))
        assert sum(cusp.tangent_weights().values()) == 2 * k
        assert cusp.log_rank({0: 2 * k}) == 1
        assert cusp.log_rank({0: 2 * k, 1: 1}) == cusp.maximal_log_rank() == k
    print("Plane cusps <2,2k+1>, k=1..8: tau=2k and q=1,k for the two parameters.")
    for gaps, v, expected in (
        ((1, 2, 3, 4, 9), 10, (16, 15)),
        ((1, 2, 3, 4, 9), 11, (16, 16)),
        ((1, 2, 3, 4, 9), 12, (19, 18)),
        ((1, 2, 3, 5, 6), 10, (20, 20)),
        ((1, 2, 3, 5, 7), 10, (20, 18)),
        ((1, 2, 3, 4, 6, 9), 11, (21, 20)),
    ):
        small = MonomialBranch.from_gaps(gaps)
        for with_tail, dimension in zip((False, True), expected):
            assert small.section_dimensions(v, with_tail) == (v, dimension)
        print(f"{small.generators}, order {v}, dim Der for monomial/binomial = {expected}")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--max-genus", type=int, default=0)
    args = parser.parse_args()
    examples()
    if args.max_genus:
        scan(args.max_genus)
