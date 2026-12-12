# Small maximal tori and maximal reductive subgroups of polynomial automorphisms

[Working proof in Russian, XeLaTeX](affine-maximal-tori.tex). All groups act regularly over $\mathbb C$. Maximality is by inclusion in the indicated class. These arguments depend on the December 2026 preprint of [Asok, Dubouloz, Wendt and Wittich (ADWW)](https://arxiv.org/abs/2612.13509v1).

## Statements

* For $N\ge5$ and each $1\le d\le N-4$, the full automorphism group of $\mathbb A^N$ contains algebraic families of pairwise nonconjugate **maximal** tori of rank $d$, with arbitrarily many independent parameters. All become linear after adding one fixed coordinate.
* Put $r=N-d-3$. If $r\ge2$ and $H$ is any subgroup of $S_r$, the tori can be chosen as diagonals in maximal connected reductive subgroups $\mathrm{GL}_d$. Their products $\mathrm{GL}_d\times H$ are maximal among all reductive subgroups, allowing disconnected groups. The entire product action becomes linear after one stabilization. In particular every finite group occurs as the component group for some $N$.
* For these examples the centralizer modulo the torus is $K\rtimes H$ with $K$ residually torsion-free nilpotent. Its finite subgroups are exactly the subgroups of $H$ up to isomorphism. In dimension six one gets a one-dimensional torus maximal even among disconnected reductive subgroups.
* In the original one-base-variable family of ADWW §2.6 with $\rho=s$, the note computes $\operatorname{Aut}(Y)=K\rtimes\mu_9$ when $[x^{n-1}]A(x)^3\ne0$. Section 6 describes membership in $K$ by testing a polynomial automorphism over the localized base and a congruence modulo $\rho^2$. No generators for that group are asserted.

## Proof map

1. Use ADWW's universal polynomial cylinder, with $\rho=\prod s_i$. Replace their constant coefficient vector by a polynomial function on the base. Stabilization commutes with this substitution.
2. Reprove the Derksen invariant statement after substitution. Take successive leading forms, starting with a coordinate at which a putative invariant has a pole. The last graded ring has constant coefficients, and the obstruction in ADWW Proposition 2.5.6 applies there.
3. Recover the coordinate divisors and the marked fibers. The coefficient $c_2$ restricted to their union records exactly a prescribed permutation subgroup. A relative two-form and a Laurent coefficient rule out extra finite automorphisms over the base.
4. Scale the last $d$ variables in $Y\times\mathbb A^d$. Maximality uses the absence of tori on $Y$. The weight monoid bounds the Weyl group, and the normalizer of the constant general linear group controls the remaining components.

## What remains open in this argument

The [rank questions of Gaifullin and Petrov](https://arxiv.org/pdf/2607.13593#page=45) motivate the construction. The standard rank is $N$, and rank $N-1$ is excluded by linearization in complexity one. The gap itself already follows from the observation in §11 and the [failure of affine-space cancellation](https://github.com/openai/math/tree/main/preprints/An-explicit-failure-of-complex-affine-space-cancellation-September-23-2026). The new calculation proposed here identifies actual maximal tori of each small rank. It leaves $N-2,N-3$ undetermined and does not address the absence of rank one in Question 11.5. The general [automorphism group questions of ADWW](https://arxiv.org/pdf/2612.13509v1#page=67) extend beyond the subfamilies treated here.
