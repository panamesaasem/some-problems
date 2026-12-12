# Automatic additivity and bracket width in semisimple Lie algebras

**Scope.** This working proof answers [Arzhantsev, Conjecture 1](https://hrcak.srce.hr/file/485508#page=11) positively for split semisimple Lie algebras in characteristic zero, including all semisimple Lie algebras over algebraically closed fields of characteristic zero. The statement with no restriction on the ground field fails already for the real algebra $\mathfrak{su}(2,1)$, as shown in Section 7. A [shorter proof for split algebras](split-proof.md) uses only rank-one additivity and the root decomposition.

**General criterion.** The [intrinsic test for unique addition](criterion.md) treats arbitrary Lie rings, including the exceptional case of a center of order two. It gives a finite subgroup test for finite Lie rings.

**Missing brackets.** [The central coset test](missing-brackets.md) avoids the subgroup search in several finite-dimensional cases. A [twenty-dimensional example](missing-example.md) over the complex numbers has unique addition for bijections, fails it for injections and has bracket width two.

**Bijections.** [The centerless theorem](centerless.md) treats Arzhantsev Problems 2 and 4 for Lie rings without field or dimension restrictions. Combined with the theorem on central maps it gives unique addition for every finite-dimensional Lie algebra of bracket width one over an algebraically closed field of any characteristic.

**Central maps beyond the semisimple case.** For Sosnov's Question 4.12 see the [finite-dimensional positive result and linear criterion](central-maps.md) and the [infinite-dimensional counterexample](central-counterexample.md). The counterexample gives a nonadditive central involution on a perfect Lie algebra of bracket width one.

**Theorem.** Let $\mathfrak g$ be a finite-dimensional semisimple Lie algebra over **any field $k$ of characteristic zero**, and $S$ any Lie ring. If a map $b:\mathfrak g\to S$ satisfies

$$b([x,y])=[b(x),b(y)]\qquad (x,y\in\mathfrak g),$$

then there exists a unique additive, bracket-preserving map $L:\mathfrak g\to S$ agreeing with $b$ on every single bracket. No injectivity, regularity, or linear structure on the target is assumed.

**Corollary.** For such $\mathfrak g$, the following are equivalent.

1. Every bracket-preserving injection into any Lie ring is additive.
2. Every bracket-preserving map into any Lie ring is additive.
3. Every element of $\mathfrak g$ is a single bracket.

Here and below **single bracket** means a value of $(x,y)\mapsto [x,y]$, as distinct from a sum of such values. The first property in the corollary is called iUA. [Sosnov, *Uniqueness of addition in Schrödinger algebras*, Propositions 4.3–4.4 and Conjecture 4.5](https://arxiv.org/pdf/2611.16812#page=7) states the conjecture for finite-dimensional semisimple Lie algebras and gives the equivalence of 1 and 2 and the implication 1 to 3. The direction proved here is **3 to 2** together with a description of all maps when 3 fails. The zero algebra is immediate.

The Jacobi identity for pairs used below and the necessity of the single-bracket condition appear in [Sosnov, *Uniqueness of addition in Lie rings* $\mathfrak{gl}_n(K)$ *and* $\mathfrak{sl}_n(K)$, Lemmas 2.6 and 4.3](https://arxiv.org/abs/2606.08201). His Theorem C treats injections from $\mathfrak{sl}_2$ in every characteristic other than two.

## 1. Second differences forced by Jacobi

Write $\Delta_p b(y)=b(y+p)-b(y)$. We have $b(0)=0$. For $a,d,c\in\mathfrak g$ put

$$z=[c,a],\qquad x=[a,[d,c]],\qquad y=[d,z].$$

Since $x+y=[[a,d],c]$, the Jacobi identity in $S$ gives $b(x+y)=b(x)+b(y)$. Replace $d$ by $d+s a+t c$ with $s,t\in k$. With $p=[a,z]$ and $q=[c,z]$ we get

$$b(x+y+tq)=b(x-sp)+b(y+sp+tq).$$

Taking the mixed difference in $s,t$ yields

$$\Delta_{sp}\Delta_{tq} b(y)=0\qquad(y\in[\mathfrak g,z]).$$

Here $d$ was arbitrary, so $y$ runs over the entire indicated subspace. Replacing $c$ by $c+a$ leaves $z,p$ unchanged and replaces $q$ by $q+p$. Since $\Delta_{t(q+p)}=\Delta_{tp}+T_{tp}\Delta_{tq}$, where $T_v$ denotes translation by $v$, it follows that

$$\Delta_{sp}\Delta_{tp} b(y)=0\qquad(y\in[\mathfrak g,z],\ s,t\in k). \tag{1}$$

Take $y=0$ in (1). In particular $b$ is additive on every line $k[a,[c,a]]$. For any semisimple $a$ the image of $(\operatorname{ad}a)^2$ is the image of $\operatorname{ad}a$, as can be checked after extension of scalars. Thus $b$ is additive on every line in $[\mathfrak g,a]$ when $a$ is semisimple. In particular $b(2v)=2b(v)$ there.

Call a pair $(c,a)$ **good** if $z=[c,a]$ is regular semisimple and the projection of $a$ to every root space for its Cartan centralizer over $\bar k$ is nonzero. We will prove that a nonempty Zariski open subset consists of good pairs.

## 2. Additivity on the image of a good commutator

Suppose $(c,a)$ is good and $k$-rational. Put $V=[\mathfrak g,z]$, and take the connected centralizer $T$ of $z$ in the adjoint group of $\mathfrak g$. It is a $k$-torus. Its $k$-points are Zariski dense. Indeed, for a finite Galois splitting field $K/k$, the norm morphism $\operatorname{Res}_{K/k} T_K\to T$ is dominant since after base change it is multiplication of tori. The source is an open subset of affine space over the infinite field $k$, using a split presentation over $K$.

Each transform of $(c,a)$ by $T(k)$ has the same bracket $z$. Therefore (1) holds in every direction in the orbit of $p=[a,z]$. This orbit spans $V$ over $k$. After extension of scalars, its linear span is $T_{\bar k}$-stable by density. Each root component of $p$ is nonzero by goodness, and all root spaces are one-dimensional with distinct characters. They form precisely $V_{\bar k}$.

Choose a basis $p_1,\ldots,p_N$ of $V$ from this orbit. In these coordinates (1) says that the function is affine-additive separately in each argument, with values in the additive group of $S$. To verify full additivity, for each nonempty index set $I$ define

$$ F_I((s_i)_{i\in I})=\left(\prod_{i\in I}\Delta_{s_i p_i}\right)b(0). $$

The operators commute, and (1) gives additivity in each $s_i$. Doubling all arguments thus multiplies $F_I$ by $2^{|I|}$. On the other hand $b(2v)=2b(v)$ for all $v\in V$ by Section 1 since $z$ is semisimple, so doubling all arguments multiplies $F_I$ by $2$. If $|I|\ge2$, the nonzero integer $M=2^{|I|}-2$ annihilates $F_I$ identically. Replace one argument by $s_i/M$ and use additivity in that argument to get $F_I=0$. This only divides in $k$, even when $S$ has torsion. Expanding the product of the translations $T_{s_i p_i}=1+\Delta_{s_i p_i}$ now proves that $b$ is additive on $V$.

## 3. A nonempty open set of good pairs

It suffices to prove nonemptiness over the algebraic closure, and we assume $\mathfrak g\ne0$. Let $\mathfrak h$ be a Cartan subalgebra and let $(e_i,f_i,h_i)$ be simple root triples. Choose a principal triple $(e,f,h)$ with $e=\sum_i e_i$, all $\alpha_i(h)=2$ for the simple roots, and $f=\sum_i b_i f_i$ where $h=\sum_i b_i h_i$. The triple relations follow from $[e_i,f_j]=0$ for $i\ne j$. The centralizer of $h$ is $\mathfrak h$. No nonzero element centralizes both $e$ and $f$, since it would centralize $h$ and all the simple roots would vanish on it.

The map $P(E,F)=[E,F]$ has surjective differential at $(e,f)$. Its image there is $[\mathfrak g,f]+[e,\mathfrak g]$, whose orthogonal complement for the Killing form is the common centralizer just considered. In particular $P$ is dominant and the fiber $P^{-1}(h)$ is smooth at $(e,f)$. Consider the unique irreducible component of this fiber through the point.

We show that every root coordinate of $E+F$ is nonzero at a general point of this component. Use the grading $\mathfrak g_j$ of eigenvalue $2j$ for $\operatorname{ad}h$, so $j$ is root height. For any positive root $\alpha$ of height $j\ge1$ choose a nonzero root vector $A$ for $\alpha$. We can solve

$$ [A,f]+[e,B]=0,\qquad B\in\mathfrak g_{j-2} $$

because $\operatorname{ad}e:\mathfrak g_{j-2}\to\mathfrak g_{j-1}$ is onto by finite-dimensional $\mathfrak{sl}_2$ theory, since the target has nonnegative weight and the vanishing common centralizer of $e,f$ excludes trivial summands. Thus $(A,B)$ is tangent to the component and the $\alpha$-coordinate of $A+B$ is nonzero. For negative roots use the corresponding lowering operator with $B$ a negative root vector and $A$ of height two higher. This proves the claim by irreducibility.

Take the invertible change of variables $a=E+F,\ c=-F$, so $[c,a]=[E,F]$. At a point of the component where all the indicated coordinates are nonzero and the differential of $P$ is onto, allow $[E,F]$ to vary within $\mathfrak h$. The map to $\mathfrak h$ on this inverse image is smooth near the point, by base change. Hence we can keep all those coordinates nonzero and require additionally that all the root values of $z=[E,F]$ be pairwise distinct and nonzero. These are finitely many open conditions on $\mathfrak h$, simultaneously satisfiable.

To express an open condition over $k$, put $N=\dim\mathfrak g-\operatorname{rank}\mathfrak g$ with absolute rank. For the pair just found the vectors

$$ (\operatorname{ad}z)^i a,\qquad 1\le i\le N, $$

are independent by the Vandermonde determinant on the nonzero distinct root values. Requiring this independence and regular semisimplicity of $z$ is a nonempty Zariski open condition defined over $k$, and implies goodness. This use of an explicit open condition avoids any rational-point inference from dominance alone.

## 4. A transversality lemma for arbitrary centralizers

**Lemma.** For every $x\in\mathfrak g$ there exists a nonempty open subset of $z\in\mathfrak g$ for which

$$ C_{\mathfrak g}(x)+[\mathfrak g,z]=\mathfrak g. \tag{2} $$

This is a rank condition over $k$, so again we may prove nonemptiness over $\bar k$. Write $x=s+n$ for its Jordan decomposition and $\mathfrak l=C_{\mathfrak g}(s)$. This is a reductive Lie algebra of full rank and $C_{\mathfrak g}(x)=C_{\mathfrak l}(n)$. If $n=0$, a Cartan subalgebra contained in $\mathfrak l$ already projects onto itself and taking $z$ regular in it suffices.

Otherwise, by Jacobson–Morozov inside $[\mathfrak l,\mathfrak l]$, choose a triple $(n,h_0,f_0)$. Take a Cartan subalgebra $\mathfrak t\subseteq\mathfrak l$ containing $h_0$, also a Cartan subalgebra of $\mathfrak g$. In the $\mathfrak{sl}_2$-module $\mathfrak l$, the space $C_{\mathfrak l}(n)$ is the direct sum of the highest weight lines. The projection of

$$ \exp(\operatorname{ad}f_0)\, C_{\mathfrak l}(n) $$

onto the zero weight space for $h_0$ is surjective. Indeed, on each simple summand of highest weight $2j$ the term $(\operatorname{ad}f_0)^j/j!$ takes a highest weight vector to a nonzero weight-zero vector, and odd highest weights contribute no weight zero.

Projecting next onto $\mathfrak t$ along its root spaces is still surjective because $\mathfrak t$ lies in weight zero. This composite is just Cartan projection, since the nonzero $h_0$-weight spaces have zero Cartan projection. Consequently for any regular $z_0\in\mathfrak t$ we have

$$ \exp(\operatorname{ad}f_0)\,C_{\mathfrak g}(x)+[\mathfrak g,z_0]=\mathfrak g. $$

Applying the inverse automorphism gives (2). This proves the lemma.

## 5. From separate additivity to a single additive map

Fix an arbitrary $x\in\mathfrak g$. Since the bracket map is dominant by Section 3, the open set of pairs there meets the inverse image of the open set (2). The intersection is a nonempty open subset of affine space defined over $k$. It contains a $k$-point because $k$ is infinite. For this choice of $(c,a)$ and $z=[c,a]$, Section 2 gives additivity on $V=[\mathfrak g,z]$, and (2) gives $[x,V]=[x,\mathfrak g]$. Therefore $b$ is additive on $[x,\mathfrak g]$, since for $u,v\in V$ we have

$$
 b([x,u]+[x,v])=[b(x),b(u+v)]=[b(x),b(u)]+[b(x),b(v)].
$$

The map $B(x,y)=b([x,y])$ is now biadditive. It is alternating, and automatically balanced over $k$ because $[\lambda x,y]=[x,\lambda y]$. Hence it gives an additive homomorphism

$$ \widetilde B:\bigwedge\nolimits^2_k\mathfrak g\to S,\qquad x\wedge y\mapsto b([x,y]) $$

of abelian groups. Indeed, the balanced additive map factors through the tensor product over $k$, and it kills every scalar multiple of $x\otimes x$ since $[\lambda x,x]=0$.

By Jacobi in $S$, this homomorphism kills

$$ [x,y]\wedge z+[y,z]\wedge x+[z,x]\wedge y $$

and every scalar multiple, by absorbing the scalar into $x$. These generate the image of the third Chevalley–Eilenberg boundary with trivial coefficients. By the second Whitehead lemma and finite-dimensional duality, $H_2(\mathfrak g,k)=0$, so this image is precisely the kernel of the bracket $\bigwedge^2_k\mathfrak g\to\mathfrak g$. The bracket is onto as a linear map by perfectness. Factoring $\widetilde B$ through it gives the unique additive $L$ agreeing with $b$ on single brackets.

For $u,v$ themselves single brackets, $L([u,v])=b([u,v])=[L(u),L(v)]$. Every element is a sum of single brackets, so biadditivity gives this identity everywhere. The theorem follows.

For the converse in the corollary, if $y$ is not a single bracket, the injection $x\mapsto(x,\mathbf 1_{x=y})$ into $\mathfrak g\oplus k$ with central last summand preserves brackets but fails additivity at $(y,y)$. This proves all equivalences.

**Description of the possible errors.** Write $d(x)=b(x)-L(x)$. It vanishes on single brackets. In fact $d(x)$ commutes with every $b(y)$. To see this write $x=\sum u_i$ as a sum of single brackets. Then

$$
 [L(x),b(y)]=\sum_i [b(u_i),b(y)]=\sum_i L([u_i,y])=L([x,y])=[b(x),b(y)].
$$

As every $L(y)$ is a sum of image elements of $b$, the values of $d$ commute with $L(\mathfrak g)$ and with one another. Conversely any such function $d$, vanishing on single brackets, gives a bracket-preserving map $L+d$. Also $b$ is injective exactly when $L$ is. If $b$ is injective and $L(x)=0$, then $b([x,y])=0$ for all $y$, so $x$ is central and zero. If $L$ is injective and $b(x)=b(x')$, then $L([x-x',y])=0$ for all $y$, giving $x=x'$.

## 6. The split case

The width-one result for split algebras is classical, due to G. Brown. See the [introduction of Akhiezer](https://arxiv.org/pdf/1501.02934#page=1).

For completeness, here is the Cartan argument for bracket width one in the split case. Fix a split Cartan subalgebra $\mathfrak h$ and write $V$ for the sum of the root spaces. Every element $x$ is conjugate to an element of $V$.

Expand the Cartan component as $x_0=\sum_i c_i h_i$ in the simple coroot basis. If it is nonzero, some $i$ has $c_i\ne0$ and $\alpha_i(x_0)\ne0$, by invertibility of the principal submatrix of the Cartan matrix on the support of $(c_i)$. Apply conjugation by the root $\mathrm{SL}_2$ for $\alpha_i$. It fixes $\ker(\alpha_i)\subseteq\mathfrak h$ pointwise, preserves the sum of root spaces other than those for $\pm\alpha_i$, and acts by the adjoint representation on the span of $e_i,f_i,h_i$. The component of $x$ in this last summand is nonzero since its coefficient of $h_i$ in this splitting is $\alpha_i(x_0)/2$.

Any nonzero traceless $2\times2$ matrix can be conjugated to one with any prescribed first diagonal entry. For a matrix $M$ choose a vector $u$ such that $u,Mu$ are independent and use the basis $u,Mu-\tau u$ for the desired entry $\tau$, rescaling the second basis vector to get determinant one. Thus one may change $x_0$ by precisely $-c_i h_i$ without affecting its other simple coroot coefficients. Induction proves the claim.

Taking $s$ regular in $\mathfrak h$ gives $V=[s,\mathfrak g]$ by the root decomposition. Conjugating back writes every element as a single bracket.

## 7. A real counterexample in dimension eight

Set $H=\operatorname{diag}(1,1,-1)$ and

$$
 \mathfrak g=\mathfrak{su}(2,1)=
 \{A\in\mathfrak{sl}_3(\mathbb C):A^*H+HA=0\},\qquad
 X=i\operatorname{diag}(1,2,-3).
$$

This is a real form of $\mathfrak{sl}_3(\mathbb C)$, being the fixed algebra of $A\mapsto-H^{-1}A^*H$, a conjugate-linear involution. Hence it is absolutely simple. The element $X$ is regular semisimple.

If $X=[A,B]$, put $C=-iA$ and $D=-iX=[C,B]$. We have $C^*H=HC$. Consequently $\det(C-tI)$ is a real polynomial of odd degree, so there is a real eigenvalue $t$. For a corresponding nonzero complex eigenvector $w$ we have $Cw=tw$ and $w^*HC=tw^*H$. Thus

$$
 w^*HDw=w^*H[C,B]w=0.
$$

But $HD=\operatorname{diag}(1,2,3)$ is positive definite. The contradiction does not require $C$ to be diagonalizable or $w^*Hw$ to be nonzero. Therefore $X$ is not a single bracket. The injection in Section 5 with $y=X$ is an explicit counterexample to the unrestricted-field conjecture. The same matrices give an example over $\mathbb Q$ with quadratic extension $\mathbb Q(i)$, since a bracket there would remain a bracket over $\mathbb R$.

**Related work on nonsplit forms.** The finite-dimensional width problem is discussed by [Dubouloz, Kunyavskiĭ and Regeta, p. 2](https://arxiv.org/pdf/2102.08674#page=2). A separate counterexample over another characteristic-zero field follows directly from [H.-Y. Jang, Theorem 6.1](https://arxiv.org/pdf/2607.20315v2#page=17). In his degree-four central division algebra $D$ the exhibited reduced-trace-zero element is not a commutator even in $D$, hence neither in the Lie algebra $\mathfrak{sl}_1(D)=\ker\operatorname{Trd}$. The latter becomes $\mathfrak{sl}_4$ over an algebraic closure. The real argument above is independent of that result.

The [real classification](../real-bracket-width/README.md) determines the answer for every real semisimple Lie algebra.
