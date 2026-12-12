# Differentiating bracket symbols in a perfect Lie algebra

Let $R$ be a finite-dimensional Lie algebra over an algebraically closed field $k$ of characteristic zero. The UA property means that every bracket-preserving bijection from $R$ to an arbitrary Lie ring preserves addition. We consider the [missing-bracket test](missing-brackets.md)
$$
 \text{each coset of } Z(R) \text{ contains at most one element which is not a single bracket.} \tag{M}
$$
This test is necessary by transposing two missing points. For the criterion problem and the transposition obstruction see [Arzhantsev, *Uniqueness of addition in Lie algebras revisited*, pp. 180–182](https://hrcak.srce.hr/file/485508#page=2). For the distinction between bijections and injections see [Sosnov, *Uniqueness of addition in Schrödinger algebras*, §§1, 4](https://arxiv.org/abs/2611.16812).

We assume $\dim Z(R)=1$ and (M). In particular $R$ is perfect and its bracket map is dominant. Indeed differences within a single coset of bracket values exhaust the center, and every coset meets the image in a cofinite subset. Write $R=\mathfrak s\ltimes\mathfrak n$ with solvable radical $\mathfrak n$. It is nilpotent by the usual inclusion $[R,\mathfrak n]\subseteq\operatorname{nilrad}R$ and perfectness. Put
$$
 \mathfrak n^1=\mathfrak n,\qquad
 \mathfrak n^{i+1}=[\mathfrak n,\mathfrak n^i],\qquad
 V_i=\mathfrak n^i/\mathfrak n^{i+1},\qquad
 a_i=\dim V_i^{\mathfrak s},\qquad B_i=\sum_{p=2}^i a_p.
$$
For each nontrivial simple $\mathfrak s$-module $U$ put
$$
 d_U=\dim U,\quad m_U=[V_1:U],\quad e_U=\max(0,m_U-d_U),\quad
 A=\bigoplus_U U^{e_U}.
$$
There is no trivial constituent in $V_1$ by perfectness. Let $d$ be the smallest dimension of a simple constituent of $V_1$. Fix $0\ne c\in Z(R)$ and let $l$ be its depth, so $c\in\mathfrak n^l\setminus\mathfrak n^{l+1}$ and $l\ge2$.

**Theorem.** Assume that for each $U$ with $e_U>0$ and each $j\ge2$ with $j+1\ge l$ for which $U^*$ occurs in $V_j$, at least one of the following inequalities holds
$$
           a_{j+1}<d_U+\mathbf 1_{\{j+1=l\}},\qquad B_{j+1}<2d_U. \tag{1}
$$
Then the space $P$ of the [missing-bracket test, §1](missing-brackets.md) satisfies
$$
     \dim P=1\ \text{if }l>2,\qquad
     \dim P\le 1+\dim(\textstyle\bigwedge^2 A^*)^{\mathfrak s}\ \text{if }l=2. \tag{2}
$$
Consequently (M) suffices for UA if the last invariant space has dimension at most two. If it vanishes then $L:E\to R$ in the symbol construction is an isomorphism.

In particular the nilpotency class is unrestricted in all the following cases.

* Every first-layer multiplicity is at most the dimension of its simple module.
* The simple modules with excess multiplicity have no dual among themselves or in any deeper layer. The excesses can be arbitrarily large.
* The only excess is at a single nontrivial simple module, by one copy, and (1) holds for that module.

Two further sufficient conditions for UA allow arbitrary multiplicities.

* **Thin invariant layers.** If $a_l\le d$ and $a_i<d$ for every $i>l$, then $L$ is an isomorphism. There is no bound here on the sum of these layer dimensions.
* **Few invariants in total.** If $\dim\mathfrak n^{\mathfrak s}\le 2d$, then $\dim P\le3$. In particular four invariant dimensions always suffice.

**A test without a bound on $\dim P$.** Under (1), if each duality class in $A$ contributes at most one invariant alternating form, then the secants are dense and $R$ is UA. In particular it suffices to have $m_U\le d_U+1$ for every $U$ under (1), with arbitrarily many different types. The proof uses the central derivative of the whole symbol. The invariant bracket need not split by duality classes.

## 1. The differential of a scalar symbol

Here are the parts of the [exterior-square criterion](criterion.md) used below. Write $Z=Z(R)$, $H=R/Z$, and take $E$ to be $\bigwedge^2 H$ modulo the Jacobi relations and the differences of decomposables giving equal brackets in $R$. Denote the symbol of the images of $x,y\in R$ by $\sigma(x,y)$. It is alternating, bilinear and a cocycle for trivial coefficients. The map $L:E\to R$ sends $\sigma(x,y)$ to $b(x,y)=[x,y]$. Thus $L$ is onto, and for $P=L^{-1}Z$ we have $\dim P=1+\dim\ker L$. By [the secant and linear-subgroup arguments, §§3–5](missing-brackets.md), $\dim P\le3$ suffices for UA under (M). If $L$ is invertible, the injection test alone excludes any nonzero admissible subgroup since the differences of central brackets exhaust $Z$.

For $\ell\in E^*$ put $h=\ell\sigma$. It is a scalar cocycle constant on the fibers of $b$. There is a rational function $f$ on $R$ with $h=f\circ b$ on the inverse image of a dense open set. For completeness, put $F=k(R\times R)$ and $K_0=k(R)$ embedded by $b$. The difference of the two pullbacks of $h$ on the fiber product vanishes on closed points, hence is nilpotent. Its image in $F\otimes_{K_0} F$ is zero by separability in characteristic zero. The tensor equality $h\otimes 1=1\otimes h$ forces $h\in K_0$ by applying linear functionals on the first factor. Clearing denominators gives the assertion.

Take $(x,y)$ general and $w=[x,y]$. Use a fixed basis of $E^*$ so all functions considered are regular at $w$ simultaneously. The differential
$$
 D:R\oplus R\longrightarrow R,\qquad D(u,v)=[u,y]+[x,v]
$$
is onto by dominance in characteristic zero. Define
$$
 \eta_\ell(a,b')=h(a,b')-df_w([a,b']).
$$
This is again a cocycle. Differentiating in each argument gives
$$
                  x,y\in\operatorname{rad}\eta_\ell .
$$
Here the radical of a form is its kernel in either argument. It is a Lie subalgebra by the cocycle identity. Moreover $\eta_\ell=0$ holds exactly for $\ell\in L^*R^*$, because the symbols span $E$ and a linear function of the bracket has that same linear differential. In particular
$$
 \mathcal A_w=\{\eta_\ell:\ell\in E^*\},\qquad
 \dim\mathcal A_w=\dim\ker L. \tag{3}
$$
This already proves $L$ invertible for a two-generated $R$. Generating pairs form an open set by testing the rank of finitely many Lie words.

## 2. A dimension identity for the common radical

Let $K$ be the common radical of $\mathcal A_w$, let $Q=R/K$ as a vector space, and put $r=\dim Q$. We claim
$$
 \boxed{\quad [K,K]=D(K\oplus K),\qquad
         \dim K/[K,K]=r,\qquad Q\oplus Q\xrightarrow{\ \overline D\ }R/[K,K]
         \text{ is an isomorphism.}\quad} \tag{4}
$$
In this formula $[K,K]$ is the linear span of brackets. The same assertion holds with any **fixed** subspace of $E^*$ in place of $E^*$, taking the general point after fixing that subspace.

Indeed the second derivative of $h=f\circ b$ gives
$$
 d^2 f_w(D(u,v),D(u',v'))=\eta_\ell(u,v')+\eta_\ell(u',v).
$$
Surjectivity of $D$ shows that the inverse image of the common kernel of the Hessians is $K\oplus K$. In particular the common kernel is $D(K\oplus K)$ of codimension $2r$. To see that it contains $[K,K]$, vary $w$ on the open set where the common kernel of the alternating forms has constant dimension. This is possible since the entries of the forms are regular there. Each $a,b'\in K$ extends to local regular sections $a(w'),b'(w')$ of that kernel by solving linear equations with an invertible minor. Differentiate
$$
                   \eta_{\ell,w'}(a(w'),b'(w'))=0
$$
at $w$ in any direction $p$. Both terms from differentiating the arguments vanish. What remains gives $d^2 f_w(p,[a,b'])=0$. The opposite inclusion holds since $x,y\in K$. This proves (4).

The projections of $x,y$ generate $\mathfrak s$ for a general pair. For example take a Cartan element separating all roots and a sum of the positive and negative simple root vectors. Interpolation gives the individual vectors. Thus $K$ contains a Levi subalgebra mapping isomorphically to $\mathfrak s$, by Levi decomposition of $K$ and solvability of $K\cap\mathfrak n$. Use that Levi subalgebra for the splitting of $R$ from now on. The modules $V_i$ are independent of this choice since $\mathfrak n$ acts trivially on them.

The forms in (3) are invariant under this Levi algebra by the cocycle identity. They induce alternating forms on the $\mathfrak s$-module $Q$, with zero common radical. The quotient $K/[K,K]$ is a trivial module, so (4) gives
$$
        r+\dim Q^{\mathfrak s}\ \le\ \dim\mathfrak n^{\mathfrak s},\qquad
        \dim\ker L\ \le\ \dim(\textstyle\bigwedge^2 Q^*)^{\mathfrak s}. \tag{5}
$$
The first bound counts the trivial constituents of $R/[K,K]$ via its submodule $K/[K,K]$ and quotient $Q$. In particular, if $K\ne R$ it is a subalgebra of codimension $r$ whose abelianization has that very dimension.

## 3. The first layer and the last layer outside $K$

For a general pair the quotient $R/(K+\mathfrak n^2)$ is a quotient of $A$ as an $\mathfrak s$-module. We give the argument since it matters that the Levi subalgebra was chosen **after** the pair. For the classical generator problem see [T. Sato, *On generators of Lie algebras*, Hiroshima Math. J. 4 (1974), 29–51, §4](https://doi.org/10.32917/hmj/1206137150).

In a fixed initial splitting modulo $\mathfrak n^2$, write the pair as $X+a,Y+b'$, with $a,b'\in V_1$. For any simple $U$ in $V_1$, consider the map
$$
 \operatorname{Hom}_{\mathfrak s}(V_1,U)\longrightarrow
 (U\oplus U)/\{(Xu,Yu):u\in U\},\qquad
 p\longmapsto [(pa,pb')].
$$
The target has dimension $d_U$ because the generating pair $X,Y$ has no common fixed vector on $U$. In coordinates on the $U$-isotypic component of $V_1$, the columns of this map are arbitrary classes of pairs, independently. Thus its kernel has dimension $e_U$ for a general pair. The rank conditions are simultaneous open conditions on the locus of generating $X,Y$.

Changing the Levi splitting modulo $\mathfrak n^2$ changes the radical components by a pair $(Xu_0,Yu_0)$ up to sign, by the first Whitehead lemma applied to the difference of the two splittings. Hence the displayed map is unchanged. With the new splitting inside $K$, the components belong to the image of $K\cap\mathfrak n$. Consequently every map to $U$ factoring through $R/(K+\mathfrak n^2)$ belongs to this kernel. This proves the claimed bound on multiplicities.

Suppose $K\ne R$. Let $j$ be the largest index for which $\mathfrak n^j\not\subseteq K$, and put $Q_j=(\mathfrak n^j+K)/K$. The cocycle identity, together with $\mathfrak n^{j+1}\subseteq K$, gives
$$
                \eta_\ell(\mathfrak n^j,\mathfrak n^2)=0
                \quad\text{for all }\ell .
$$
Indeed expand the second input as a bracket of two elements of $\mathfrak n$. Thus $Q_j$ pairs only with $R/(K+\mathfrak n^2)$, and the collection of pairings has zero common kernel on $Q_j$. Every simple summand of $Q_j$ therefore has the form $U^*$ with $e_U>0$, and also occurs in $V_j$. If $j\ge2$ then $Q_j$ lies in the kernel of $Q\to R/(K+\mathfrak n^2)$. In particular $r\ge 2d_U$ for each such summand.

## 4. Where the central direction can occur

The index $j$ is constant on a dense open set since it is determined by finitely many rank conditions. The containment $\mathfrak n^{j+1}\subseteq K$ there implies
$$
            \mathfrak n^{j+2}\subseteq [R,\mathfrak n^{j+1}]\subseteq[K,K].
$$
Indeed for fixed $a\in\mathfrak n^{j+1}$ and $b'\in R$ the identity $df_w([a,b'])=h(a,b')$ holds on that open set. Differentiating gives the common Hessian kernel in (4). In particular (5) improves to $r+\dim Q^{\mathfrak s}\le B_{j+1}$.

If $K\ne R$, some $d^2 f_w(c,c)$ is nonzero at a general $w$. Otherwise, in linear coordinates $(t,z)\in H\oplus kc$ each $f$ is affine in $z$ over $k(H)$ by characteristic zero. In reduced form its denominator thus depends on $t$ alone. The identity after clearing denominators holds on all pairs. Along a divisor of the denominator the numerator would vanish for cofinitely many $z$ at every $t$ by (M), contradicting coprimality. So each $f$ is polynomial, hence linear by scaling one argument of the bracket. This gives $K=R$. In particular $c\notin[K,K]$ when $K\ne R$, and $j+1\ge l$.

There is a lower bound on the number of invariants in a **single** layer
$$
                         a_{j+1}\ge\dim Q_j. \tag{6}
$$
In (4) restrict $\overline D$ to $Q_j\oplus Q_j$ and project its output to $Q$. This composite is $(u,v)\mapsto Xv-Yu$ on $Q_j$ because the radical contributions lie in $\mathfrak n^{j+1}$. Its kernel has dimension at least $\dim Q_j$. Lift each input in an $\mathfrak s$-stable complement of $\mathfrak n^j\cap K$ in $\mathfrak n^j$. On this kernel the Levi contribution cancels **in the complement itself**, leaving an output in $\mathfrak n^{j+1}$. By injectivity in (4) the image of that layer in $K/[K,K]$ thus has dimension at least $\dim Q_j$. This image factors through $V_{j+1}$, and the target is trivial as an $\mathfrak s$-module, proving (6).

**If $j+1=l$, inequality (6) is strict.** For $j\ge2$, the Hessian identity gives $d^2 f_w(D(u,v),D(u,v))=2\eta_\ell(u,v)=0$ whenever $u,v\in\mathfrak n^j$, by §3. Since $[K,K]$ is in the common Hessian kernel, the class of $c$ cannot be in $\overline D(Q_j\oplus Q_j)$. It gives an additional independent element in the image of $V_{j+1}$.

For $j=1$ we have $Q_j=Q$. Here strictness follows because at least one invariant dimension in $V_2$ already belongs to the image of $[K,K]\cap\mathfrak n^2$. To see this, choose a nonzero invariant functional on $V_2$, which exists by (6). The induced alternating pairing on $V_1$ is nonzero since brackets span $V_2$. The image of $K\cap\mathfrak n$ in $V_1$ contains, in every isotypic component $U\otimes k^{m_U}$, the submodule $U\otimes S_U$ where $S_U$ is the annihilator of the kernel of the map of §3 in the multiplicity space. Indeed the annihilator of the image is contained in that kernel. For fixed generating $X,Y$, these $S_U$ are independent general subspaces of dimensions $\min(m_U,d_U)$, since the maps in §3 have arbitrary independent columns. A nonzero invariant alternating pairing stays nonzero on their direct sum for general choices. On two distinct dual types one can include two multiplicity vectors with nonzero pairing. On a self-dual type one needs at most two vectors in a single multiplicity space, which is possible since $d_U\ge2$ or the entire multiplicity space is already used. This yields a bracket in $[K,K]\cap\mathfrak n^2$ detected by the invariant functional. Complete reducibility now gives $a_2\ge r+1$.

## 5. Consequences

Under (1) these bounds exclude $j\ge2$. Thus either $K=R$ or $j=1$, in which case $l=2$ and $Q$ is a quotient of $A$. This proves (2) by (5). The thin-layer condition excludes every $j$ by (6) and strictness when $j+1=l$.

Finally suppose $\dim\mathfrak n^{\mathfrak s}\le 2d$ and $K\ne R$. If $j=1$, then $a_2\ge r+1$ gives $r<2d$, so $Q$ is simple and its invariant alternating forms have dimension at most one. If $j\ge2$, then $r\ge 2d_U$ in §3 forces equality throughout $2d\ge r\ge 2d_U\ge 2d$. Thus $Q$ is the direct sum of $Q_j\simeq U^*$ and a complement isomorphic to $U$. All the forms in (3) vanish on $Q_j\times Q_j$. Their cross term has at most one degree of freedom by Schur's lemma, and the restriction to the complement has at most one more. Hence $\dim\ker L\le 2$, as claimed.

## 6. Separating the duality classes

Group the isotypic summands of $V_1$ by the orbits $i$ of $U\mapsto U^*$, writing $V_1=\bigoplus_i W_i$. Write $A_i$ for the corresponding summand of $A$. Schur's lemma gives
$$
      \mathcal F=(\textstyle\bigwedge^2 V_1^*)^{\mathfrak s}
                =\bigoplus_i\mathcal F_i,\qquad
      \mathcal F_i=(\textstyle\bigwedge^2 W_i^*)^{\mathfrak s}.
$$
Let $\mathcal B\subseteq\mathcal F$ be the image of $(V_2^*)^{\mathfrak s}$ under pullback by the graded bracket $V_1\wedge V_1\to V_2$. Assume (1) and
$$
                \dim(\textstyle\bigwedge^2 A_i^*)^{\mathfrak s}\le1
                \quad\text{for every } i. \tag{7}
$$
This holds if every $e_U\le1$, by Schur's lemma. We show that the cone of differences of symbols with equal image in $H$ is dense in $P$.

We may assume $K\ne R$. By (1) and §5, $\mathfrak n^2\subseteq K$ for a general $w$. Thus $\eta_\ell$ on $\mathfrak n\times\mathfrak n$ induces a form $F_{\ell,w}\in\mathcal F$, using the adapted Levi subalgebra of §2. The action on $V_1$ is canonical. The class of $F_{\ell,w}$ in $\mathcal F/\mathcal B$ is independent of $w$. Indeed the difference at two general points is obtained from a linear functional on $R$ applied to the bracket. That functional annihilates $\mathfrak n^3$ since both forms kill $\mathfrak n^2$ in either input. It thus gives a functional on $V_2$, necessarily invariant since the graded bracket is onto and its pullback is invariant. We obtain a fixed linear map
$$
             \pi:E^*/L^*R^*\longrightarrow \mathcal F/\mathcal B .
$$

**Independent parameters.** Use the subspaces $S_U$ from §4, and write $S=\bigoplus_U U\otimes S_U\subseteq V_1$. For each $i$ let $\mathcal C_i$ be the space of forms in $\mathcal F_i$ killing $S$ in either slot. It depends only on the parameters $S_U$ of that class, and has dimension at most one by (7), since $V_1/S\simeq A$. Put $\mathcal C=\bigoplus_i\mathcal C_i$. Each $F_{\ell,w}$ belongs to $\mathcal C$ by §4.

Projection to $\mathcal F/\mathcal B$ is injective on $\mathcal C$. To see this, one can choose a Levi splitting in which both first-layer components of the pair lie in $S$. Indeed in the notation of §3, for each $p$ in the kernel of the displayed map there is a unique $u_p$ with $(pa,pb')=(Xu_p,Yu_p)$. This assignment is linear on the kernel. Extend it to the full multiplicity dual, independently for each $U$. The extensions amount to choosing $u_0\in V_1$ with $pu_0=u_p$. Shifting the splitting by conjugation with the exponential of the adjoint of a lift of $\pm u_0$ subtracts $(Xu_0,Yu_0)$ from the radical entries modulo $\mathfrak n^2$, as required. Now a form in $\mathcal C\cap\mathcal B$ extends by zero on this Levi and on $\mathfrak n^2$ in either input to $\lambda\circ b$ for some $\lambda\in R^*$, by extending its invariant functional on $V_2$ by zero on the Levi and an invariant complement of $\mathfrak n^2$ in $\mathfrak n$. Its radical contains $x,y$, so $\lambda$ annihilates the image of $D$ and is zero. This proves injectivity.

For a general pair, the parameters $S_U$ really are independent coordinates up to extra variables. Over an open set of $X,Y$, take rational bases of the quotients in §3 and split the corresponding surjections by choosing nonzero minors. The matrices in §3 have independent arbitrary entries in these coordinates, with their kernel components in the source of the surjections free. A full-rank matrix of size $d_U\times m_U$ with $m_U>d_U$ has a row-space chart given by an invertible block and the remaining columns after normalizing that block to the identity. Its row space is $S_U$. If $m_U\le d_U$, $S_U$ is constant. Thus the space of pairs is birational to the product of the parameter charts for all $S_U$ and a space of remaining variables.

**The two descriptions of a kernel.** At a general $w$ consider
$$
          T_w:E^*/L^*R^*\longrightarrow R^*,\qquad
          \ell\longmapsto d^2 f_w(c,-).
$$
Choose $u,v$ with $D(u,v)=c$ and use the splitting just constructed. For this splitting $\eta_\ell$ is exactly the extension of $F_{\ell,w}$ by zero on the Levi and $\mathfrak n^2$ in either argument. In fact the extension is a cocycle by invariance and the definition of $V_1$. It kills $x,y$ because their first-layer components lie in $S$. The difference between $\eta_\ell$ and this extension vanishes on $\mathfrak n\times\mathfrak n$, and its radical contains the subalgebra generated by $x,y$. That subalgebra projects onto $\mathfrak s$, so it and $\mathfrak n$ span $R$. Hence the difference is zero.

Call a class $i$ inactive if the first-layer projections of $u,v$ lie in the common radical of $\mathcal C_i$. This is a fixed list on a dense open set since we can make all choices rationally by solving linear equations. The Hessian identity gives $T_w(\ell)=0$ exactly when $u,v\in\operatorname{rad}\eta_\ell$. By the disjoint supports and (7), this means that the components of $F_{\ell,w}$ on all active classes vanish. By injectivity on $\mathcal C$,
$$
      \ker T_w=\pi^{-1}\left(\operatorname{image}\left(
             \bigoplus_{i\text{ inactive}}\mathcal C_i\longrightarrow
             \mathcal F/\mathcal B\right)\right). \tag{8}
$$
In particular this kernel depends only on the parameters $S_U$ in the inactive classes.

On the other hand consider the rational functions $g_\ell(x,y)=df_{[x,y]}(c)$. Their differentials are $T_w(\ell)\circ D$. By the Hessian identity these differentials vanish on every variation of $x,y$ in the first-layer summands of any inactive class, for every $\ell$. Indeed only the corresponding component of $F_{\ell,w}$ can enter the pairing with such a variation, and it kills $u,v$. Here a variation of the radical components projects to the same $V_1$ in every splitting. In particular the derivatives in all the inactive parameter coordinates vanish, since varying those coordinates with the other variables fixed changes only those first-layer summands in the initial splitting. In characteristic zero the $g_\ell$ are therefore rational functions of the remaining coordinates alone. The linear relations among their differentials at a general point depend only on those remaining coordinates. By surjectivity of $D$ this space of relations is again $\ker T_w$.

A rational map on a product depending separately on each of two disjoint sets of variables is constant, by fixing one general value of either set. Applying this to the kernel in the appropriate Grassmannian, we obtain a fixed kernel on a dense open set. Any nonzero class in it would have $d^2 f_w(c,c)=0$ identically, forcing $f$ to be linear by §4, contrary to (3). Thus $T_w$ is injective.

Finally let $s:R\dashrightarrow E$ be the rational symbol, obtained by assembling the functions $f$. Thus $Ls(w)=w$, and $s(w)$ is an actual symbol for $w$ in a dense open set. The map $w\mapsto ds_w(c)$ takes values in $L^{-1}(c)$ and has surjective differential there, since its transpose on $(\ker L)^*=E^*/L^*R^*$ is $T_w$. Its image is therefore dense in that affine space. Each derivative belongs to the closure of the cone of differences since it is the value at zero of the regular extension of
$$
                       \frac{s(w+\tau c)-s(w)}{\tau}.
$$
For general nonzero $\tau$ this is a difference of two symbols with equal image in $H$, by scaling. The cone over $L^{-1}(c)$ is dense in $P$, proving the assertion. By [the density argument and uniqueness for linear subgroups, §§3–4](missing-brackets.md), every admissible subgroup is linear and equals $\ker L$.

## Scope of the argument

These tests use ordinary characteristic-zero structure theory and the earlier proofs for the exterior square and $\dim P\le3$. They impose no regularity or scalar-linearity on the original bijection or its target. The rank condition in §2 concerns a fixed family of symbols at a general bracket. One cannot apply it to a linear combination chosen as a function of the point without checking the constant-rank step anew.

The test in §6 avoids an upper bound on the number of duality classes. It does not construct an algebra satisfying (M) with $\dim P\ge4$. For larger multiplicities, a proper nonzero subspace of a single $\mathcal C_i$ can kill the two projected vectors. Its dependence on the pair prevents the separation of variables in (8). When (1) fails, the forms can also involve layers beyond $V_1$. The unrestricted case remains open in this argument.
