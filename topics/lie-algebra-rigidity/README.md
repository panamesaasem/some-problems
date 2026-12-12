# A rigid 17-dimensional Lie algebra with nonzero second adjoint cohomology

Let $L$ be the perfect, centerless complex Lie algebra of [Gan, Omirov and Ruan, Example 4.3, equation (18)](https://arxiv.org/pdf/2605.04602v2#page=19). Their example has only inner derivations. The question here is whether the bracket admits a nontrivial formal deformation.

## Results and scope

The [working proof in Russian](rigidity.tex) gives $\dim H^2(L,L)=1$. A generator has a nonzero primary obstruction. Thus $L$ is formally rigid although the scheme of Lie brackets is nonreduced at its law. For $p\ge1$, the completed local ring at the bracket of $L^{\oplus p}$ is

$$\mathbb C[[x_1,\ldots,x_b,u_1,\ldots,u_p]]/(u_1^2,\ldots,u_p^2),\qquad b=(17p)^2-17p.$$

The transverse scheme has length $2^p$. The proof includes a splitting argument for transverse schemes of direct sums of perfect centerless Lie algebras. The final section gives two sufficient conditions for an outer derivation in related semidirect products.

This excludes the 17-dimensional algebra as a counterexample to the adjoint cohomology formulation of Pirashvili's conjecture. The general question remains unresolved here. See [the issue with an earlier proposed proof](https://arxiv.org/abs/1908.11596) and [Burde and Wagemann on the 25-dimensional example](https://www.sciencedirect.com/science/article/abs/pii/S0021869323001473).

## Exact checks

Run `python3 check_rigidity.py --full` with assertions enabled. [The script](check_rigidity.py) uses the standard library and integer elimination over the rationals. It checks Jacobi, the explicit cocycle and a four-entry functional detecting its obstruction.

| Check | Output |
| --- | --- |
| Full cochain space in degree two | 2312 |
| Ranks of the first and second differentials | 272 and 2039 |
| Radical cohomology, multiplicities of weights zero and two | 9 and 8 |
| Obstruction paired with the annihilator of coboundaries | 36 |

The full computation gives $2312-272-2039=1$. The independent calculation on the radical gives $9-8=1$ by the Hochschild–Serre formula. The obstruction calculation detects why this infinitesimal deformation cannot lift even to order two.
