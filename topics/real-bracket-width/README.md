# Bracket width of real semisimple Lie algebras

**Classification (working proof).** A nonzero finite-dimensional real semisimple Lie algebra has bracket width two precisely when it contains a simple ideal on this list, up to isomorphism.

* $\mathfrak{su}(p,q)$ with $1\le p<q$
* $\mathfrak{so}^{*}(4m+2)$ with $m\ge1$
* $\mathfrak e_{6(-14)}$ (EIII)

All others have width one. The list consists of the simple Hermitian algebras of non-tube type, see [Burger, Iozzi and Wienhard, Remark 2](https://www.mathi.uni-heidelberg.de/~wienhard/paper/biw1.pdf#page=4). In every width-two case the single brackets even miss a nonempty Euclidean open cone. In every width-one case single brackets satisfy the norm bound in Section 3.

**Questions and scope.** This gives a negative answer to the universal surjectivity question in [Glutsyuk, Question 5](https://arxiv.org/pdf/math/0409556#page=41), and determines exactly when his Solovay–Kitaev inequality holds. It gives finite-dimensional real examples for [Gordeev, Kunyavskiĭ and Plotkin, Question 6.4(ii)](https://arxiv.org/pdf/1808.02303#page=32). By the separate [automatic additivity theorem](../automatic-additivity/README.md), the list also detects exactly when there exists a nonadditive bracket-preserving injection into a Lie ring. A [local group corollary](local-groups.md) combines the classification with D’Andrea and Maffei’s local change of variables to characterize openness at the identity of the group commutator map. Global group surjectivity is a separate question.

**Exact image and a fixed orbit.** The [image theorem](image.md) identifies the single brackets and their Euclidean closure in all three families. It also gives a uniform result for every real semisimple Lie algebra. Fix any regular $H$ in a maximally split Cartan subalgebra. Whenever $X$ is one bracket, it can be written as $[\operatorname{Ad}(g)H,D]$ for some inner automorphism $\operatorname{Ad}(g)$ and some $D$.

**Individual elements.** The [unitary image theorem](unitary-image.md) goes further. In $\mathfrak{su}(p,q)$ with $p\ge q$, $X$ is a single bracket precisely when $-iX$ has a trace-zero orthogonal compression to a positive $(p-q)$-plane. Every such $X$ can be obtained with the first entry in one fixed regular semisimple conjugacy class. The [quaternionic orthogonal image theorem](quaternionic-image.md) gives a vector test for $\mathfrak{so}^{*}(4m+2)$.

**Limits of brackets.** The [closedness theorem](closedness.md) shows that the image is Euclidean closed if and only if every simple factor either has width one or is isomorphic to $\mathfrak{su}(2,1)$. In that eight-dimensional example the two missing cones are exactly the sets where $-iHX$ is positive or negative definite. The [norm estimate on the image](bounds-on-image.md) proves that a uniform square-root bound for all attainable elements holds exactly when the image is closed.

## 1. Reduction to the exceptional case

Width means the maximum, over elements, of the minimum number of brackets required in a sum. For direct sums it is the maximum of the widths of the factors, by projection and padding shorter expressions with zeros. An open cone missed in one factor pulls back to such a cone in the sum.

We use [Akhiezer, Corollary 1.2 and Theorems 1.3–1.4](https://arxiv.org/pdf/1501.02934#page=2) for the positive cases settled there. The list immediately following Theorem 1.4 leaves three classical families and EIII. The accompanying [matrix proofs](classical.md) give the uniform upper bound two, exhibit open obstructions for the first two families in our classification and prove surjectivity for $\mathfrak{su}(p,p)$ and $\mathfrak{so}(p,p+2)$. It remains to produce the obstruction for EIII.

## 2. A cone meeting every centralizer in EIII

Let $\mathfrak g=\mathfrak e_{6(-14)}$ and $G$ its connected adjoint group. Write $B$ for the Killing form and $\mathfrak g=\mathfrak k\oplus\mathfrak p$ for a Cartan decomposition with compact group $K$. Write $gU$ for $\operatorname{Ad}(g)U$. Let $Z$ generate the one-dimensional center of $\mathfrak k$, normalized so that $J=\operatorname{ad}(Z)|_{\mathfrak p}$ is the complex structure. We will show that every $A\in\mathfrak g$ commutes with some nonzero element of the closed invariant cone

$$
 \mathcal C=\{U\in\mathfrak g:B(U,gZ)\le0\ \text{for all }g\in G\}.
$$

### Why this suffices

Every nonzero $U\in\mathcal C$ satisfies $B(U,Z)<0$. Indeed, if it were zero, the average of $kU$ over $K$ would vanish. The average lies in $\mathfrak g^K=\mathbb R Z$, since $J$ is invertible on $\mathfrak p$, and it is orthogonal to $Z$. For every fixed $g$, the continuous function $k\mapsto B(kU,gZ)$ would then be nonpositive with zero average, hence identically zero. This forces $U=0$ since the span of $GZ$ is a nonzero ideal and $B$ is nondegenerate.

By compactness of the intersection of $\mathcal C$ with a Euclidean unit sphere, strict negativity on all its nonzero elements persists when $Z$ is replaced by any $X$ in some neighborhood of $Z$. No such $X$ can have the form $[A,D]$ if a nonzero $U\in\mathcal C$ centralizes $A$, since then $B(U,[A,D])=0$. Positive dilation gives the stated open cone.

### Constructing an element centralizing a maximal abelian subspace of $\mathfrak p$

Take a compact Cartan subalgebra $\mathfrak t\subset\mathfrak k$. We use the root conventions and the strongly orthogonal root construction in [Burger, Iozzi and Wienhard, §2.2, pp. 8–9](https://www.mathi.uni-heidelberg.de/~wienhard/paper/biw1.pdf#page=8). A positive noncompact root $\alpha$ has $\alpha(Z)=i$. Write $H_\alpha$ for its complex coroot and $T_\alpha=iH_\alpha\in\mathfrak t$. Choose root vectors with $[E_\alpha,E_{-\alpha}]=H_\alpha$ so that

$$
 X_\alpha=E_\alpha+E_{-\alpha}\in\mathfrak p,\qquad
 JX_\alpha=i(E_\alpha-E_{-\alpha}),\qquad
 [X_\alpha,JX_\alpha]=-2T_\alpha .
$$

Choose strongly orthogonal positive noncompact roots $\gamma_1,\ldots,\gamma_r$ such that the $X_{\gamma_j}$ span a maximal abelian subspace $\mathfrak a$ of $\mathfrak p$. Their root triples commute pairwise. Put $T_j=T_{\gamma_j}$ and define

$$
 Y=Z-\tfrac12\sum_j T_j.
$$

Then $\gamma_j(Y)=0$ for every $j$, so $Y$ centralizes $\mathfrak a$. It is the orthogonal projection of $Z$ off the span of the $T_j$ for $-B$ on $\mathfrak t$. Equivalently $Y=(Z+wZ)/2$ for the product $w$ of the commuting root reflections in the complex Weyl group. Here $w$ acts only on the Cartan subalgebra. We do not need a real representative of $w$.

We check $Y\ne0$. Since $\dim_{\mathbb R}\mathfrak p=32$ and $J^2=-1$, we have $-B(Z,Z)=32$. Every $-B(T_j,T_j)=48$. Indeed the [root system of type $E_6$](https://ocw.mit.edu/courses/18-755-lie-groups-and-lie-algebras-ii-spring-2024/mit18_755_s24_lec_full.pdf#page=126) has 72 roots of squared length two in rank six under the usual normalization. The sum of the operators $\beta\otimes\beta$ over its roots is scalar by Weyl invariance and irreducibility, with scalar $72\cdot 2/6=24$ by the trace. Evaluating on a coroot of squared length two gives $\sum_\beta\beta(H_{\gamma_j})^2=48$. Thus $-B(Y,Y)=32-12r$, which cannot be zero for integral $r$.

### Checking the cone inequalities

For every positive noncompact root $\beta$ the number $\beta(Y)/i$ is nonnegative. It is the average of $1$ and $(w^{-1}\beta)(Z)/i$, the latter belonging to $\{-1,0,1\}$. On each real root plane in $\mathfrak p$, $\operatorname{ad}Y$ therefore acts as a nonnegative multiple of $J$. These planes are orthogonal for the positive form $B|_{\mathfrak p}$. It follows that

$$
 B(Y,[V,JV])=B([Y,V],JV)\ge0\qquad (V\in\mathfrak p).
$$

Taking $V=kX_{\gamma_j}$, and using that $K$ preserves $J$, gives $B(Y,kT_j)\le0$ for every $k\in K$. For $a=\sum_j t_j X_{\gamma_j}$ the projection to $\mathfrak k$ satisfies

$$
 \operatorname{pr}_{\mathfrak k}(\exp(\operatorname{ad}a)Z)
 =Z+\tfrac12\sum_j(\cosh(2t_j)-1)T_j .
$$

Indeed $Y$ is fixed, and on each triple $(\operatorname{ad}X_{\gamma_j})^2 T_j=4T_j$ with the odd terms in $\mathfrak p$. Now $G=K\exp(\mathfrak a)K$, $K$ fixes $Z$, and $B(Y,Z)=B(Y,Y)<0$. The displayed formula gives $B(Y,gZ)<0$ for all $g$, so $Y\in\mathcal C$.

### From one subspace to every centralizer

First take $A$ regular semisimple. Up to $G$-conjugation its Cartan centralizer is stable under the Cartan involution and has the form $\mathfrak t'\oplus\mathfrak a'$ with $\mathfrak t'\subset\mathfrak k$, $\mathfrak a'\subset\mathfrak p$. Up to a further $K$-conjugation we may take $\mathfrak a'\subseteq\mathfrak a$. These are the Cartan conjugacy facts in [Knapp, *Structure Theory of Semisimple Lie Groups*, pp. 23–24](https://math.stonybrook.edu/~aknapp/pdf-files/1-27.pdf#page=24).

The subalgebra $\mathfrak t'$ is maximal abelian in $C_{\mathfrak k}(\mathfrak a')$ since the Cartan subalgebra is self-centralizing. As $Y$ belongs to this compact centralizer algebra, a conjugation by the identity component of $C_K(\mathfrak a')$ puts it into $\mathfrak t'$. Undoing all conjugations gives a nonzero element of $\mathcal C$ commuting with $A$.

Finally the regular semisimple elements are dense in the real Euclidean topology, since they form a nonempty Zariski open set. Approximate any $A$ by such elements, normalize the corresponding elements of $\mathcal C$ to unit length and pass to a convergent subsequence. Its limit is still in $\mathcal C$, has unit length and commutes with $A$. This completes the proof for EIII.

## 3. Quantitative single brackets

In [Glutsyuk’s Definition 7.11 and Question 5](https://arxiv.org/pdf/math/0409556#page=40), the estimate for a fixed Euclidean norm asks that for each $X$ one can achieve

$$
 X=[A,D],\qquad \|A\|=\|D\|\le c\sqrt{\|X\|},
$$

where $c$ depends only on the algebra and norm. It implies surjectivity. Conversely, in the surjective cases above we have the following argument.

For the cases covered by [Akhiezer’s proofs of Theorems 4.1 and 4.3](https://arxiv.org/pdf/1501.02934#page=4), a compact group of automorphisms moves each $X$ into the orthogonal complement of a fixed Cartan subalgebra, hence into $[H,\mathfrak g]$ for a fixed regular $H$ there. The same holds for the two positive [matrix constructions](classical.md). For equal signatures fix the parameters $r_j=j$ and absorb the phases by diagonal unitary changes of basis. In the orthogonal case the changes of bases lie in a product of orthogonal groups. The compact and split cases are covered by [Akhiezer, Corollaries 3.2 and 3.3](https://arxiv.org/pdf/1501.02934#page=3). For complex simple Lie algebras viewed as real one can also use [Glutsyuk, Theorem 7.13](https://arxiv.org/pdf/math/0409556#page=40) directly.

Choose a fixed linear right inverse of $\operatorname{ad}H$ on its image. Applying it after the compact change of coordinates and undoing that change gives $X=[A,D]$ with $\|A\|\cdot\|D\|\le C\|X\|$, by uniform boundedness on the compact group. The product estimate passes to finite direct sums: first balance each nonzero component by reciprocal rescaling, take both entries zero for zero components, then use equivalence of norms. Finally, for nonzero $X$, replacing $(A,D)$ by $(tA,t^{-1}D)$ with $t=\sqrt{\|D\|/\|A\|}$ gives the desired equality and bound.
