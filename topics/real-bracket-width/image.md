# The exact image of the bracket map in non-tube type

Let $\mathfrak g$ be a simple real Hermitian Lie algebra of non-tube type, $G$ its connected adjoint group and $B$ its Killing form. Use the root conventions of the [classification](README.md) with $J=\operatorname{ad}Z|_{\mathfrak p}$ and

$$
Y=Z-\frac12\sum_{j=1}^r T_{\gamma_j}
$$

for a maximal system of strongly orthogonal positive noncompact roots. Write $gY$ for $\operatorname{Ad}(g)Y$ and set

$$
\mathcal D=\{X\in\mathfrak g\mid B(X,gY)\le0\text{ for every }g\in G\}.
$$

Write $\mathcal B$ for the image of the bracket map and $\mathcal B_{\rm rs}$ for its image when the first argument is required to be regular semisimple.

**Theorem.** Every single bracket admits a regular semisimple first argument. More precisely,

$$
\mathcal B=\mathcal B_{\rm rs}=\bigcup_{g\in G}(gY)^\perp,\qquad
\overline{\mathcal B}=\mathfrak g\setminus
\bigl(\operatorname{int}\mathcal D\cup(-\operatorname{int}\mathcal D)\bigr).
$$

All closures and interiors here are Euclidean. In particular membership in $\mathcal B$ is equivalent to the vanishing of the linear functional $B(X,\cdot)$ somewhere on a fixed adjoint orbit.

## 1. Replacing the first argument

For a real semisimple Lie algebra, a vector has a presentation with a regular semisimple first argument precisely when it is orthogonal to a Cartan subalgebra. Indeed $[A,\mathfrak g]=C_{\mathfrak g}(A)^\perp$, and every Cartan contains a regular semisimple element. This criterion applies to any nondegenerate invariant symmetric form.

The [unitary case](unitary-image.md) and [quaternionic orthogonal case](quaternionic-image.md) give the replacement property for the two classical non-tube families. All the positive cases of the [classification](README.md) have this property by construction. In particular the proofs of [Akhiezer, Theorems 4.1 and 4.3](https://arxiv.org/pdf/1501.02934#page=4) produce orthogonality to a Cartan subalgebra. For complex simple Lie algebras viewed as real, the split complex Cartan argument gives the same conclusion. It remains to handle $\mathfrak g=\mathfrak e_{6(-14)}$.

### Every element of EIII commutes with a nonzero semisimple element

If $A$ has nonzero semisimple part, take that part. The case $A=0$ is immediate. Suppose $A$ is nonzero nilpotent. By the real Jacobson–Morozov theorem extend it to an $\mathfrak{sl}_2$-triple $(A,H,F)$. Let $\mathfrak g_j$ be the weight-$j$ space of $\operatorname{ad}H$. In the adjoint representation the dimension of the simultaneous centralizer of the triple is

$$
\dim\mathfrak g_0-\dim\mathfrak g_2.
$$

Indeed each nontrivial irreducible of even highest weight contributes one to both dimensions, each irreducible of odd highest weight contributes zero to both, and each trivial summand contributes one only to weight zero.

The element $H$ is hyperbolic, since its adjoint action is diagonalizable with real eigenvalues. We may conjugate it into a maximal abelian subspace $\mathfrak a\subset\mathfrak p$. To see this, put it in a Cartan subalgebra, conjugate that Cartan to one stable under the Cartan involution and decompose $H$ into commuting compact and split parts. The former acts with purely imaginary eigenvalues and the latter with real ones, so the former vanishes by faithfulness. The conjugacy facts used here are recalled in [Knapp, pp. 23–24](https://math.stonybrook.edu/~aknapp/pdf-files/1-27.pdf#page=24).

The restricted root system is $BC_2$. With coordinates $\varepsilon_i$ its positive roots and multiplicities are

| Roots | Multiplicity |
| --- | ---: |
| $\varepsilon_1,\varepsilon_2$ | 8 |
| $\varepsilon_1-\varepsilon_2,\varepsilon_1+\varepsilon_2$ | 6 |
| $2\varepsilon_1,2\varepsilon_2$ | 1 |

See [Hilgert, Pasquale and Przebinda, §1.2 and Table 1, pp. 3–4](https://pasquale.perso.math.cnrs.fr/preprints/resonances-rank2-final.pdf#page=4), which orders the multiplicities as long, medium, short. See also [Gupta and Hare, p. 17](https://arxiv.org/pdf/2009.13976#page=17). Thus $\dim C_{\mathfrak g}(\mathfrak a)=78-2(16+12+2)=18$. Arrange $h_1=\varepsilon_1(H)\ge h_2=\varepsilon_2(H)\ge0$ by the restricted Weyl group.

* If $h_2>0$, then $\dim\mathfrak g_0\ge18$. At most one medium root can take value two. For each index at most one of its short and long roots can contribute to $\mathfrak g_2$. If both short roots contribute, no medium root does, and $\dim\mathfrak g_2=16$. Otherwise $\dim\mathfrak g_2\le8+1+6=15$.
* If $h_2=0$, then $\dim\mathfrak g_0\ge18+2(8+1)=36$. The weight-two space has dimension at most $8+2\cdot6=20$, since it can receive the first short and both medium root spaces together, or just the first long root space.

In both cases the centralizer of the triple is nonzero. The Killing form restricts nondegenerately to it, since this centralizer is the trivial isotypic component and is orthogonal to every nontrivial irreducible. Choose $U$ in it with $B(U,U)\ne0$. Then $U$ is not nilpotent, and its nonzero semisimple part still commutes with $A$ by Jordan decomposition.

### Descent to a proper reductive centralizer

Suppose $X=[A,D]$ in EIII and take a nonzero semisimple $S$ commuting with $A$. The centralizer $\mathfrak m=C_{\mathfrak g}(S)$ is reductive of full rank and $B$ is nondegenerate on it. For instance, after complexification the zero eigenspace of $\operatorname{ad}S$ is orthogonal to all nonzero eigenspaces and consists of a Cartan and the root spaces vanishing on $S$. Since $A$ centralizes $S$, the orthogonal projection $P$ onto $\mathfrak m$ commutes with $\operatorname{ad}A$. Hence

$$
PX=[A,PD]\in[\mathfrak m,\mathfrak m].
$$

The center of $\mathfrak m$ contains $S$, so every simple ideal of its derived algebra has absolute rank at most five. These ideals all have the replacement property established above, since none can be EIII. In each simple ideal choose a Cartan orthogonal to the corresponding component of $PX$. Their direct sum together with the center of $\mathfrak m$ is a Cartan of $\mathfrak m$, hence of $\mathfrak g$ by full rank. It is orthogonal to $X$. This proves $\mathcal B=\mathcal B_{\rm rs}$.

## 2. A fixed first factor up to conjugacy in every real semisimple algebra

In fact let $\mathfrak g$ now be **any** finite-dimensional real semisimple Lie algebra and fix any regular element $H_*$ of a maximally split Cartan subalgebra. Then

$$
 \mathcal B(\mathfrak g)=\bigcup_{g\in G}[gH_*,\mathfrak g].
$$

Indeed the preceding replacement result holds on each simple summand and hence on the direct sum. Thus each $X\in\mathcal B(\mathfrak g)$ is orthogonal to some Cartan subalgebra. Conjugate it and $X$ together so the Cartan is stable under the Cartan involution, say $\mathfrak t'\oplus\mathfrak a'$ in the compact and noncompact parts respectively.

If $\mathfrak a'$ is not maximal abelian in $\mathfrak p$, the orthogonal complement of $\mathfrak a'$ inside $C_{\mathfrak p}(\mathfrak a')$ is nonzero. The abelian algebra $\mathfrak t'$ acts on this complement by commuting skew-adjoint maps for $B|_{\mathfrak p}$. It has no common fixed vector there since the Cartan is self-centralizing. Simultaneous diagonalization over $\mathbb C$ therefore supplies a real rotation plane on which the action is via a nonzero real weight $\beta$ times a fixed quarter-turn.

Choose a nonzero $V$ in this plane orthogonal to $X$. The subalgebra

$$
 \ker(\beta:\mathfrak t'\to\mathbb R)\oplus\mathfrak a'\oplus\mathbb RV
$$

is abelian, consists of commuting semisimple elements and has the full absolute rank, hence is again a Cartan. It remains orthogonal to $X$ and its split dimension has increased by one. Iteration and [conjugacy of maximally split Cartan subalgebras](https://math.stonybrook.edu/~aknapp/pdf-files/1-27.pdf#page=24) give the asserted formula. The reverse inclusion is immediate.

## 3. The centralizer of Y

We give details that work simultaneously for the three non-tube families. Their complex root systems are simply laced. The norm computation of the classification gives

$$
-B(Y,Y)=\dim_{\mathbb R}\mathfrak p-r\,\frac{|\Phi|}{\operatorname{rank}\Phi},
$$

where $\Phi$ denotes the complex root system. Indeed $-B(T_{\gamma_j},T_{\gamma_j})=4|\Phi|/\operatorname{rank}\Phi$. For $\mathfrak{su}(p,q)$, $p>q$, we have $r\le q$ since strongly orthogonal positive noncompact roots $e_a-e_b$ with $a\le p<b$ have disjoint pairs of indices. The difference is at least $2pq-q(p+q)>0$. For $\mathfrak{so}^*(2n)$, $n$ odd, the difference $(n-1)(n-2r)$ cannot be zero. For EIII the difference is $32-12r\ne0$. Thus $Y\ne0$ throughout.

The reductive centralizer $\mathfrak l=C_{\mathfrak g}(Y)$ contains the compact Cartan $\mathfrak t$ and is stable under the Cartan involution. Its center is $\mathbb RY$. To see this, for every root $\beta$ the number $\beta(2Y)/i$ belongs to $\{-1,0,1\}$. In fact $2Y=Z+wZ$ with $w$ the product of the reflections in the $\gamma_j$. A putative value $2$ requires $\beta$ to be positive noncompact, with $\sum_j\beta(H_{\gamma_j})=0$. Each summand is nonnegative, since a negative pairing would make $\beta+\gamma_j$ a root, impossible by its value on $Z$. Vanishing of all pairings in a simply laced system would allow another strongly orthogonal positive noncompact root, contradicting maximality. Negating $\beta$ excludes $-2$.

Choose positive roots making $2Y/i$ dominant. Exactly one simple root is nonzero on this element, because the highest root has strictly positive coefficients on all simple roots. The remaining simple roots span the system vanishing on $Y$. Hence the center has dimension one.

Every simple ideal of $[\mathfrak l,\mathfrak l]$ has width one, and in fact each has the stronger property that its elements are orthogonal to suitable Cartan subalgebras. Here is a root-theoretic verification. The involution preserves the simple ideals, since otherwise the Cartan inner product would vanish on one of them. A noncompact simple ideal $\mathfrak s$ is Hermitian, since the component of $Z$ in it is central in its compact part and acts as the complex structure on its noncompact part. Each of the root triples for the $\gamma_j$ belongs to one simple ideal. Their noncompact generators span $\mathfrak a\subset\mathfrak l$, so the triples in $\mathfrak s$ give a maximal system there. The component in $\mathfrak s$ of

$$
Z-Y=\tfrac12\sum_j T_{\gamma_j}
$$

is the component of $Z$, as $Y$ is central in $\mathfrak l$. Thus the corresponding residual element of $\mathfrak s$ is zero. The nonvanishing calculation above excludes all non-tube families. The assertion follows by the positive constructions in the classification for the remaining Hermitian and compact cases.

## 4. The orbit and its orthogonals

The argument for regular semisimple elements in the classification applies to all these families. Every Cartan can be conjugated to a Cartan stable under the Cartan involution whose split part lies in $\mathfrak a$. Its compact part is maximal abelian in the compact centralizer of its split part and hence contains a conjugate of $Y$. Therefore $\mathcal B_{\rm rs}$ lies in the displayed union.

For the converse assume $X\perp Y$. Project $X$ orthogonally to $\mathfrak l$ for $B$. The restriction is nondegenerate by stability under the Cartan involution. The projection lies in $[\mathfrak l,\mathfrak l]$, by the description of the center. In each simple ideal choose a Cartan orthogonal to the projected component. We can use $B$ for this, since its restriction is invariant and nondegenerate, and the orthogonal of a Cartan is the image of the adjoint operator of a regular element in it for any such form. Adjoin $\mathbb RY$ to their direct sum. This is a Cartan of $\mathfrak l$ and hence of $\mathfrak g$, since $\mathfrak l$ contains a Cartan of $\mathfrak g$ and has full rank. It is orthogonal to $X$, proving that $X$ is a bracket with a regular semisimple first factor. Conjugation proves the first formula.

## 5. Passage to the closure

Regular semisimple elements are dense in $\mathfrak g$, so both bracket images have the same closure. For any Euclidean norm this closure is the union of the hyperplanes $U^\perp$ for

$$
U\in M=\overline{\{gY/\|gY\|\mid g\in G\}}.
$$

Indeed $M$ is compact, and hyperplanes vary continuously with their nonzero normals. Explicitly, if $U_n\to U$ and $B(X,U)=0$, choose $V$ with $B(V,U)\ne0$ and use $X_n=X-B(X,U_n)V/B(V,U_n)$ for all sufficiently large $n$. Conversely any convergent sequence of points in the union has a convergent subsequence of corresponding normals.

The set $M$ is connected because $G$ is connected. A continuous function $U\mapsto B(X,U)$ on $M$ has no zero exactly when it has a strict constant sign. Strict negativity on $M$ is precisely membership in $\operatorname{int}\mathcal D$, by compactness, nondegeneracy and the definition of the dual cone. This proves the second formula.
