# Derivations of local Artin algebras

Let $A$ be a nonzero finite-dimensional commutative local algebra with unit over $\mathbb C$, $n=\dim_\mathbb C A$, and $e=\dim_\mathbb C\mathfrak m/\mathfrak m^2$. Christophersen's conjecture predicts $\dim\operatorname{Der}_{\mathbb C} A\ge n-1$, with equality precisely for $\mathbb C[t]/(t^n)$. A stronger working question asks whether $\dim\operatorname{Der} A\ge n+e-2$. Several results below allow arbitrary socle type. The inverse-system calculation uses the Gorenstein hypothesis. [Christophersen's seminar abstract](https://www.mi.fu-berlin.de/math/groups/ag-algebra/seminaralgeom/WS1617/index.html).

| Hypotheses | Result and evidence |
| --- | --- |
| $\mathfrak m^4=0$, arbitrary $e$ and socle type | The stronger bound holds. If $e\ge3$ and $\dim\mathfrak m^3\ge3$, there is one more derivation than the bound requires. Equality is attained in Hilbert function $(1,e,3,2)$ for every $e\ge3$. [Full working proof and multiplication tables, in Russian](fourth-power-zero.tex) |
| $\dim\mathfrak m^2/\mathfrak m^3=2$, arbitrary length and socle type | The same bound follows by specialization of two normal-form families. The proof includes the geometric argument in embedding dimension two and the exact change in derivations under a quadratic extension of a Gorenstein algebra. [Full working proof, in Russian](quadratic-layer-dimension-two.tex) |
| $R$ a reduced singular curve, $A=R/(g^N)$, $N$ sufficiently large | The excess above length is $\tau(R)-q_R(g)$. On a branch, a maximum matching computes the largest possible $q_R(g)$. [Working proof and exact computations](curve-sections.md) |
| Iterated fibre product of $r$ copies of $B$ over $B/I$ | The dimension is a quadratic polynomial in $r$. Gluing can lower the number of derivations even as length increases. [Working proof and example](amalgamated-powers.md) |
| Inverse system with homogeneous leading part and arbitrary polynomial tail on one axis, $e\ge3$ | $\dim\operatorname{Der} A\ge n+\binom{e-1}{2}$. The bound for $e=3$ is attained. [Working proof](one-axis.md) |
| Finite flat family with Gorenstein fibres | A bound for the jump in $\dim\operatorname{Der}$ depends on the kernels of the universal differentials. Five points can coalesce with a jump of just three. [Working proof and example](collisions.md) |

## Homological methods and higher socle degrees

| Starting point | What can be reused |
| --- | --- |
| Socle quotient $B=A/\operatorname{Soc}A$ of a Gorenstein algebra, $e\ge2$ | The jump formula is $\dim\operatorname{Der} B=\dim\operatorname{Der} A-e+\mu_A(L_A)$ for the image $L_A$ of the Jacobian transpose. For $\mathfrak m_A^5=0$ the lower bound gains $q$, the excess of the minimal number of relations over $\mu_A(L_A)$. [Statement, proofs and exceptional quartic cases, in Russian](socle-quotients-and-fourth-degree.tex) |
| Three-variable algebras with five Pfaffian relations | For the inverse system $X^{[s]}+Y^{[s]}+Z^{[s]}+X^{[a]}YZ$ with $a\ge2$, $s\ge2a+1$, length is $3s+2a-3$, $\dim\operatorname{Der}=3s+5a-3$, and every derivation has zero linear part. The Euler defect grows as $a$. [Presentation, Pfaffian matrix and solution of all Jacobian equations, in Russian](five-pfaffians.tex) |
| Essential quartic with a cubic tail | A fixed one-parameter subgroup of the graded automorphism group lifts precisely when the cubic class has the top weight modulo $P_1(R_2F_4)$. A length-16 example needs a nonlinear lift and admits no positive grading. [Proof and rational example](quartic-torus-lifting.md) |
| Derivatives of a free resolution | On $\operatorname{Tor}^P(A,A)$ the full coordinate composition gives a nonzero socle generator. Explicit parameter derivatives in a flat Pfaffian family give an unbounded gap in a proposed kernel bound. [Proofs and countermodel, in Russian](coordinate-operators.tex) |
| $\mathfrak m^7=0\ne\mathfrak m^6$, Gorenstein | Two estimates in $(e,h_2)$ prove the stronger bound for every $e\ge9$ in socle degree six. Includes a map of unresolved smaller embedding dimensions. [Working proof and boundary](socle-degree-six.md) |
| Trivial extension $B\ltimes B^*$ | In the known decomposition of its derivations, balanced alternating forms can contribute unboundedly more than the socle-type estimate. [Block decomposition and exact example](trivial-extensions.md) |

Here “working proof” identifies an argument included for inspection. Its status is unrefereed. The general conjecture remains open in these notes. Priority of the working arguments has not been determined. The Russian TeX sources compile with XeLaTeX. The short-algebra notes use DejaVu Serif/Sans or Times New Roman/Arial. The homological notes use Times New Roman or the Cyrillic CM Unicode fonts. Rerun XeLaTeX until cross-references stabilize. The Python computations use only the standard library. Run the exact rational apolar checks for the one-axis example, five members of the Pfaffian family, and the length-12 collision with the following command. [Source](apolar_examples.py).

~~~sh
python3 apolar_examples.py
~~~

## Additional proofs and computations

| Question | What the proof supplies |
| --- | --- |
| [Up to three Jordan blocks](three-jordan-blocks.tex) | The stronger derivation bound at arbitrary length. A [companion proof](three-block-normal-form.tex) gives a multiplication table and distinguishes the possible length-eight examples. Both texts are in Russian. |
| [Conormal lengths](conormal-lengths.md) | Explicit principal ideals and annihilators with unbounded conormal length ratio. |
| [Differential constants and filtrations](filtered-differentials.md) | A [rational calculation](check_differentials.py) at length 64 and a [family in two variables](filtered-plane-family.md) with an unbounded gap. |
| [First Koszul homology](koszul-lengths.md) | A graded count on minimal generators contradicts a length bound for Gorenstein ideals. |
| [Weighted socle identifications](weighted-socle-identifications.md) | A formula for the dimension of all derivations, including those that change the base. |
| [Fixed tails of Fermat inverse systems](fermat-tails.md) | A dimension formula reduces infinitely many leading degrees to finitely many exact rank calculations. |

## Geometric input for small embedding dimension

In a minimal presentation $A=P/I$ by $e$ variables, the orbit of $I$ under finite coordinate changes has dimension $e(n-1)-\dim\operatorname{Der} A$. Indeed derivations of $A$ preserve its maximal ideal in characteristic zero. In sufficiently high jet order the stabilizer Lie algebra is the inverse image of $\operatorname{Der} A$ under reduction of coefficients to $\mathfrak m_A^e$.

In the plane, Briançon's irreducibility theorem gives the punctual Hilbert scheme dimension $n-1$. The curvilinear locus is open, so every orbit of embedding dimension two has dimension at most $n-2$. This gives $\dim\operatorname{Der} A\ge n$. In three variables and length at most 11, Jelisiejew–Keneshlou give irreducibility, so the dense curvilinear orbit has dimension $2(n-1)$ and the complement has dimension at most $2(n-1)-1$. Thus an algebra of embedding dimension three and length at most 11 has at least $n$ derivations. [Briançon](https://doi.org/10.1007/BF01390164), [Premet, Corollary 4.1](https://arxiv.org/abs/math/0302204), [Jelisiejew–Keneshlou, Theorem 1.3](https://arxiv.org/abs/2112.14106).

## Boundaries for further work

* Passage to the associated graded algebra is a specialization. The derivation space can grow there, so a lower bound on that fibre needs a lifting argument before it can be used on $A$.
* Flat degeneration to a local algebra can preserve $\dim(\Omega/dA)$ while increasing the kernel of $d$. This is precisely where a lower bound based only on the number of colliding points can fail.
* For inverse systems with several independent tail directions the univariate chain used in the one-axis proof splits into interacting subspaces. The estimate in that proof applies under the stated single-axis hypothesis.
* For curve sections, distinguishing $\tau-\nu=-1$ from $\tau-\nu<-1$ matters. The first would refute the equality characterization and the second would violate the numerical bound. The finite semigroup computation finds neither.
* An arbitrary non-Gorenstein finite algebra need not satisfy $\dim\operatorname{Der} A=\dim\Omega_A$. Several of the arguments use Frobenius duality at exactly this step.
