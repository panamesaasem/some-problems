# Levi closures and idempotents of algebraic monoids on affine space

Work over an algebraically closed field $k$ of characteristic zero. Let $M$ be an algebraic monoid whose underlying variety is $\mathbb A^n$, let $G=M^\times$ be its open unit group, and write $E(M)=\{a\in M\mid a^2=a\}$. Fix a maximal torus $T$ of $G$, of dimension $r$.

[Arzhantsev, Avdeev and Zaitseva (AAZ), *Algebraic monoid structures on the affine 3-space*, Questions 1–3, pp. 16–17](https://arxiv.org/pdf/2412.09559v3#page=16) ask about the number of components of $E(M)$, their intersections with the torus closure, and the structure of that closure. Their [Question 4, p. 18](https://arxiv.org/pdf/2412.09559v3#page=18) asks whether an external component of the center forces an indecomposable monoid to admit a zero.

For the classification in higher corank see [corank three and the full list on affine four-space](corank-three.md).

**Answers.** Questions 1 and 2 have affirmative answers for a given $M$ exactly when $G$ is solvable. Both parts of Question 3 hold for every $M$. Question 4 has a negative answer even for a solvable unit group in dimension four.

Sections 5 and 6 give two further consequences. The possible unit groups are exactly the connected affine groups whose Levi subgroup is a product of general linear groups. For each monoid the projection to the Levi closure is a trivial affine-space bundle, equivariantly for the left and right Levi actions.

The [classification by representations and weight inequalities](classification.md) uses this splitting to parametrize all monoids on affine space. It includes a test for isomorphism, degree bounds at fixed representations and an explicit list in corank two.

The essential structural step is to pass from $M$ to the closure of a Levi subgroup. For reductive monoids on affine spaces the matrix-product classification is already [AAZ, Theorem 3 and its proof, pp. 18–20](https://arxiv.org/pdf/2412.09559v3#page=18). For a general $M$ the closure of its Levi subgroup is initially only a retract of affine space. We give an argument that works for this retract without assuming it is affine space or invoking a general linearization theorem.

## 1. The Levi closure

**Theorem.** Choose a Levi subgroup $L$ containing $T$ and let $U=R_u(G)$. The group projection $G=U\rtimes L\to L$ extends to a monoid retraction $M\to\overline L$. There are positive integers $d_1,\ldots,d_s$ such that, as algebraic monoids,

$$
 \overline L \simeq \prod_{j=1}^s \operatorname{Mat}_{d_j}(k).
$$

Under this identification $L=\prod_j\operatorname{GL}_{d_j}$ and one can take $T$ to be the product of the diagonal tori. In particular $r=\sum_j d_j$. Empty products are allowed.

### The block projection

The group $G$ is connected since it is open in the irreducible variety $M$. We use the Levi decomposition in characteristic zero and conjugacy of maximal tori. We may realize $M$ as a closed submonoid of $\operatorname{End}(V)$ for a finite-dimensional vector space $V$. Indeed, take a finite-dimensional space of functions on $M$ containing algebra generators and stable under right translations $f(b)\mapsto f(ba)$. Such a space exists since each translate span is finite dimensional by the comultiplication formula. These operators represent $M$ faithfully as a closed submonoid, since evaluation at the identity recovers all the chosen generators from matrix coefficients.

Take a composition series of the $G$-module $V$ and split its flag as $L$-modules. In the resulting block coordinates $G$ is block upper triangular, $L$ is block diagonal, and $U$ is the identity on the diagonal blocks. Indeed, each simple $G$-quotient contains a nonzero $U$-fixed vector, and normality makes the fixed space $G$-stable. Thus each block on the diagonal is a simple $L$-module.

By density, $M$ is block upper triangular as well. Taking the block diagonal is multiplicative there. On $G$ it is the Levi projection, so on $M$ it takes values in $N=\overline L$ and restricts to the identity on $N$. Denote the resulting retraction by $\pi$.

In particular $N$ is smooth. To check this directly, view $\pi$ as an idempotent polynomial self-map of affine space. For $a\in N$ the image of the idempotent $d\pi_a$ is exactly $T_aN$, since $\pi$ factors through $N$ and acts identically there. Its rank equals its trace, a regular function taking finitely many values on the irreducible variety $N$. Thus the tangent dimension is constant and equals $\dim N$ on the smooth locus, hence everywhere.

### A positive central grading

Ignore the constant trivial blocks. For each remaining block $V_i$ let $\rho_i$ be its representation of $L$, and let $\chi_i=\det\rho_i$. Its block determinant extends to a regular multiplicative function on $M$.

We first show that each $\chi_i$ is nontrivial. We use the following elementary fixed point observation. A polynomial automorphism $f$ of $\mathbb A^n$ satisfying $f^\ell=1$ for a prime $\ell$ has a fixed point. Otherwise the Nullstellensatz gives a polynomial identity

$$
 \sum_{j=1}^n b_j(X)(f_j(X)-X_j)=1 .
$$

Take the finitely generated $\mathbb Z[1/\ell]$-subalgebra of $k$ generated by all coefficients involved. Reduction modulo a maximal ideal gives a finite field $\mathbb F_q$ of characteristic different from $\ell$, since any field finitely generated as a ring over $\mathbb Z$ is finite. Both polynomial identities survive. The resulting permutation on $q^n$ points would have all its cycles of length $\ell$, which is impossible.

If $\chi_i=1$, the corresponding block would be invertible on all of $M$ by density of $G$. Choose $t\in T$ of prime order acting nontrivially on $V_i$. Such an element exists because a nontrivial representation of a connected reductive group has a nonzero torus weight, and a prime may be chosen not dividing that weight in the character lattice. Left multiplication by $t$ has a fixed point $a$ by the observation. The identity $\rho_i(t)\pi(a)_i=\pi(a)_i$ contradicts invertibility of $\pi(a)_i$.

No nonzero combination $\sum_i m_i\chi_i$ with $m_i\in\mathbb Z_{\ge0}$ can be zero in the character lattice of $L$. Such a relation would make the corresponding product of block determinants identically one on $M$, hence every participating determinant would be an invertible regular function on affine space and therefore constant.

Restrict to the connected center $S=Z(L)^\circ$. Restriction is injective on the character group of $L$, since $S$ and $[L,L]$ generate $L$. By rational strict separation there is a cocharacter $\lambda:\mathbb G_m\to S$ with $\langle\chi_i,\lambda\rangle>0$ for every remaining block. Indeed zero is outside the convex hull of these finitely many integral characters, since a convex relation would give a rational one and then a nonnegative integral relation. Choose a rational separating functional and clear denominators.

The central cocharacter acts on each simple $V_i$ by scalars $t^{a_i}$, with $a_i\dim V_i=\langle\chi_i,\lambda\rangle>0$. Left multiplication by $\lambda(t)$ therefore scales every matrix entry in that block by $t^{a_i}$. It follows that $k[N]$ has a positive grading with degree-zero part $k$. The origin of the nontrivial blocks is a point $o\in N$ by taking the limit at $t=0$. If all blocks were trivial, $N$ would already be a point.

### Free matrix coordinates

Let $\mathfrak m$ be the maximal ideal of $o$. The matrix-entry spaces of the nontrivial blocks together surject onto $\mathfrak m/\mathfrak m^2$ as $L\times L$-modules for left and right multiplication. Each source block is the simple module $V_i^*\otimes V_i$ with the two factors acting separately. We may therefore select whole blocks whose images give a direct sum equal to the cotangent space. Indeed each image is zero or simple, and a simple image not contained in the sum of those already chosen meets that sum trivially.

The entries of these blocks generate $k[N]$ by induction on the positive grading. Modulo $\mathfrak m^2$ they span in every degree, and the remainder is a sum of products of lower positive degrees. The number of selected entries equals $\dim N$ by smoothness. Since $N$ is irreducible, there are no algebraic relations among these generators. Thus the projection to the selected blocks is an isomorphism of varieties onto the product of their full matrix spaces. It is multiplicative, proving the theorem. The invertible elements of $N$ are precisely $L$, since $N\cap G=L$.

## 2. Torus orbits and idempotent components

Taking closures in the matrix description gives

$$
 \overline T\simeq\mathbb A^r
$$

with coordinatewise multiplication. Its cone is an orthant, with $2^r$ faces. This proves both assertions of Question 3.

By [Brion, *On Algebraic Semigroups and Monoids, II*, Theorem 2.14, p. 11](https://arxiv.org/pdf/1303.3955#page=11), the idempotent scheme is smooth, its connected components are $G$-conjugacy classes, and each meets $\overline T$. These components are also the irreducible components. Every $T$-orbit in $\overline T$ contains exactly one idempotent, the diagonal tuple having ones on the nonzero coordinates and zeros elsewhere.

Two such diagonal idempotents are conjugate under $G$ precisely when their block ranks agree. Necessity follows by applying $\pi$ to a conjugacy, and sufficiency follows by block permutation matrices in $L$. Thus the components are indexed by tuples $(b_1,\ldots,b_s)$ with $0\le b_j\le d_j$. In particular

$$
 \#\operatorname{Irr} E(M)=\prod_{j=1}^s(d_j+1),\qquad
 \#\{\text{torus orbits meeting the component of ranks }(b_j)\}
 =\prod_{j=1}^s\binom{d_j}{b_j}.
$$

Since $d+1\le 2^d$ with equality only at $d=1$ for positive integers, both properties asked for in Questions 1 and 2 hold exactly when every block has size one, equivalently when $G$ is solvable.

In particular every commutative monoid on affine space has **exactly** $2^r$ idempotents. This settles the issue raised in [Arzhantsev, Bragin and Zaitseva, Proposition 10 and Remark 3](https://arxiv.org/pdf/1809.05291#page=18), which gives the lower bound in general and equality for $r\le2$.

Neither question assumes solvability. The smallest counterexample to both is the ordinary matrix monoid $\operatorname{Mat}_2(k)$ on $\mathbb A^4$. Its three components have ranks zero, one and two. The middle component contains the two distinct diagonal idempotents of rank one. This elementary example is separate from the structural theorem.

## 3. Geometry over the matrix idempotents

The retraction also describes the individual components. Fix a diagonal idempotent $e$ of ranks $(b_j)$ and set $H=C_L(e)$ and $U_e=C_U(e)$. The projection onto the corresponding matrix idempotent orbit is the homogeneous bundle

$$
 G\cdot e\ \simeq\ L\times^H(U/U_e)\ \longrightarrow\ L/H,
 \qquad
 H\simeq\prod_j\bigl(\operatorname{GL}_{b_j}\times\operatorname{GL}_{d_j-b_j}\bigr).
$$

Here $\operatorname{GL}_0$ means the trivial group. Indeed $C_G(e)=U_e\rtimes H$ by applying $\pi$ to a centralizing element. Writing elements of $G$ as $lu$, the map of the associated bundle to the conjugacy orbit sends $[l,uU_e]$ to $lueu^{-1}l^{-1}$.

This is a vector bundle up to isomorphism over the base. To see the required $H$-equivariant linearization of $U/U_e$, put $\mathfrak u=\operatorname{Lie}U$, $\mathfrak v=\operatorname{Lie}U_e$. Choose an $H$-stable complement $W$ of $\mathfrak v$ in $\mathfrak u$ compatible with the lower central filtration. Such a choice follows by splitting the filtration and the induced subspaces degree by degree using reductivity of $H$. The map

$$
 W\times\mathfrak v\longrightarrow U,\qquad (w,v)\longmapsto \exp(w)\exp(v)
$$

is an equivariant isomorphism of varieties. In logarithmic coordinates it is $w+v$ modulo the second filtration step. At step $j$ the unknown components of degree $j$ enter only through their sum modulo step $j+1$, since each nonlinear Baker–Campbell–Hausdorff term is a bracket. This gives a polynomial inverse by induction. Right cosets of $U_e$ correspond to fixed $w$, as claimed. In particular

$$
 \dim(G\cdot e)=\sum_j 2 b_j(d_j-b_j)+\dim U-\dim U_e .
$$

When $G$ is solvable, every component is therefore an affine space.

## 4. An indecomposable monoid without a zero

Following [AAZ, p. 14](https://arxiv.org/pdf/2412.09559v3#page=14), an irreducible component of $Z(M)$ is external if it does not come from the closure of a component of $Z(G)$.

For any distinct positive integers $a,b$ define on $\mathbb A^4$

$$
 (t,x,y,z)(T,X,Y,Z)
 =
 (tT,\ x+X,\ t^aY+T^b y,\ t^a Z+T^b z+x t^aY).
$$

On $t\ne0$ use $\eta=y/t^b$ and $\zeta=z/t^b$. Writing the second point in the same coordinates, multiplication takes the form

$$
 (t,x,\eta,\zeta)(T,X,\eta',\zeta')
 =(tT,x+X,\eta+t^{a-b}\eta',\zeta+t^{a-b}\zeta'+x t^{a-b}\eta').
$$

This is the semidirect product with the three-dimensional Heisenberg group, where the torus fixes $x$ and scales $\eta,\zeta$ by the same character. Hence multiplication is associative on the dense open group and, being polynomial, on the whole space. The identity is $(1,0,0,0)$. No point of $t=0$ is invertible, and the additive coordinate $x$ rules out an absorbing zero.

For a central element, comparing the third coordinates against arbitrary second factors gives $t^a=t^b$ and $y=0$. Comparing fourth coordinates then gives $z=0$ and $xt^a=0$. Thus the center consists of the finite unit center

$$
 \{(t,0,0,0)\mid t^{|a-b|}=1\}
$$

and the disjoint external line $\{(0,x,0,0)\mid x\in k\}$.

Finally this monoid is indecomposable. Its unit group has rank one, with unipotent radical the Heisenberg group, and has finite center. In a product decomposition into positive-dimensional algebraic monoids the factors would be irreducible affine varieties, being images under projection and closed slices of the product. Their open unit groups would be connected positive-dimensional affine algebraic groups. Ranks add, so one factor would have rank zero. Such a group is unipotent in characteristic zero and has positive-dimensional center, contradicting finiteness of the center of the product group. This answers Question 4.

## 5. Which groups occur as unit groups?

The necessary condition on the Levi subgroup is also sufficient, with no restriction on its action on the unipotent radical.

**Theorem.** A connected affine algebraic group $G$ is the unit group of a monoid on affine space if and only if a Levi subgroup is isomorphic to a product of general linear groups. The affine space necessarily has dimension $\dim G$. If the product is nonempty, such a monoid can be chosen with an absorbing zero.

Necessity follows from Section 1. For the converse write $G=U\rtimes L$ and suppose

$$
 L=\prod_i\operatorname{GL}_{d_i},\qquad
 N=\prod_i\operatorname{Mat}_{d_i},\qquad
 D(g)=\prod_i\det(g_i).
$$

If $L$ is trivial, take the unipotent group itself, with underlying affine space via the exponential map. Assume henceforth that the product is nonempty.

Use the lower central filtration $\mathfrak u^1=\mathfrak u=\operatorname{Lie}U$, $\mathfrak u^{j+1}=[\mathfrak u,\mathfrak u^j]$. Choose $L$-stable complements $V_j$ so that $\mathfrak u^j=V_j\oplus\mathfrak u^{j+1}$. We use $\rho(g)$ for the action of $g\in L$ on $\mathfrak u$. Choose an integer $K\ge1$ so large that every entry of $D(g)^{K-1}\rho(g)$ is polynomial on $N$. This is possible since $L=N_D$.

In coordinates $(g,X)$ corresponding to $\exp(X)g\in G$, multiplication is

$$
 (g,X)(h,Y)=\bigl(gh,\operatorname{BCH}(X,\rho(g)Y)\bigr).
$$

Use instead the coordinates

$$
 x_j=D(g)^{Kj}X_j,\qquad y_j=D(h)^{Kj}Y_j,\qquad X_j,Y_j\in V_j .
$$

This is an isomorphism of varieties from $G$ to the principal open $L\times\mathfrak u$ in the affine space $N\times\mathfrak u$.

To check polynomial extension, expand the finite Baker–Campbell–Hausdorff polynomial multilinearly. Consider one term projected to $V_k$, with sum of filtration indices $a$ among the $X$-inputs and $b$ among the $Y$-inputs. Then $k\ge a+b$ for a nonzero contribution, since $[\mathfrak u^i,\mathfrak u^j]\subseteq\mathfrak u^{i+j}$. After the change of coordinates the scalar powers in this term are

$$
 D(g)^{K(k-a)}D(h)^{K(k-b)} .
$$

The number of occurrences of $\rho(g)$ is at most $b$. Thus the first power clears all denominators, with at least one factor $D(g)$ left whenever $b>0$. The second power is polynomial as well. This works also for the linear terms. Hence the group law extends to a polynomial law on $N\times\mathfrak u$, associative and unital by density. Its units are precisely the indicated open group, since the first projection is multiplicative.

Finally $(0,0)$ is absorbing. With $(g,x)=(0,0)$, terms involving $x$ vanish and every remaining term has the factor $D(g)$. With $(h,y)=(0,0)$, terms involving $y$ vanish and every remaining term has a positive power of $D(h)$. This proves sufficiency and the assertion about the zero.

## 6. The Levi projection is a trivial affine-space bundle

**Theorem.** For every $M$ in Section 1 there is an $L\times L$-module $W$ and an equivariant isomorphism of varieties

$$
 M\simeq N\times W,\qquad N=\overline L,\qquad
 \dim W=\dim U,
$$

taking $\pi$ to the first projection and $N\subset M$ to $N\times\{0\}$. Here $(l_1,l_2)$ acts by $x\mapsto l_1 x l_2^{-1}$ on $M$ and $N$. The restriction of $W$ to the diagonal $L$ is isomorphic to $\operatorname{Lie} U$ with its conjugation action. The multiplication of $M$ need not be a product law in these coordinates.

### Removing the weight-zero part

Use the original block representation and central cocharacter from Section 1. Denote the zero of the matrix monoid $N$ by $e$. In the original representation $e$ is identity on the trivial diagonal blocks and zero on the others. If $N$ is a point, take $e=1$ and the constant cocharacter. The action

$$
 x\longmapsto \lambda(t)x\lambda(t)
$$

extends to $t=0$ with value $q(x)=exe$. Set $Y=eMe$ and $F=q^{-1}(e)$. The group $L\times L$ fixes $Y$ pointwise, since $le=el=e$ for $l\in L$.

The closed submonoid $Y$ with identity $e$ is a unipotent group. Indeed it embeds by restriction to $eV$ into the group of upper unitriangular matrices, since all its surviving diagonal blocks are identities. For $y\in Y$ the polynomial map $t\mapsto\exp(t\log y)$ in that matrix group lies in $Y$ for all nonnegative integers $t$, hence for all $t\in k$, and in particular at $-1$. Thus inversion preserves $Y$. The exponential map identifies this group as a variety with its Lie algebra.

We next show $Y\subseteq Ue$. The left $G$-orbit $Ge$ is dense and locally closed in $Me$, hence is its unique open orbit. For $y\in Y$, right multiplication by $y$ on $Me$ is an automorphism with inverse right multiplication by $y^{-1}$ in $Y$. This automorphism commutes with the left action of $G$, so it preserves $Ge$. Consequently $y=ey\in Ge=Ue$.

We can choose $u(y)\in U$ with $u(y)e=y$ regularly in $y$, with $u(e)=1$ and $u(y)$ commuting with $L$. In fact $Ue$ is the homogeneous space $U/U'$ for $U'=\{u\in U\mid ue=e\}$, which is stable under conjugation by $L$. The filtered exponential construction of Section 3, applied with $L$ in place of $H$ and $U'$ in place of $U_e$, supplies an $L$-equivariant section of $U\to Ue$ for conjugation. Each $y\in Y$ is fixed under this action, giving the desired choice. In particular $u(y)$ commutes with $e$ by density of $L$ in $N$.

Now the mutually inverse maps

$$
 Y\times F\longrightarrow M,\quad (y,x)\longmapsto u(y)x,
 \qquad
 M\longrightarrow Y\times F,\quad z\longmapsto
 (q(z),u(q(z))^{-1}z)
$$

are $L\times L$-equivariant. Indeed $q(u(y)x)=u(y)q(x)$, and $\pi(u(y)x)=\pi(x)$. Also $N\subseteq F$.

### Linearizing the positive degrees

The fiber $F$ is smooth and irreducible by the product description. Its coordinate ring has a positive grading with degree-zero part $k$, since the cocharacter action contracts it to $e$. This grading commutes with the $L\times L$-action. The restriction $\pi|_F$ is a retraction onto $N$, so pullbacks of the matrix entries of $N$ form a graded $L\times L$-subspace of $k[F]$ mapping injectively into the cotangent space at $e$. Indeed their restrictions to $N$ already give a basis of its cotangent space at $e$.

Choose a graded $L\times L$-stable complement in the cotangent space and lift it equivariantly to homogeneous functions vanishing on $N$. Such lifts exist by complete reducibility in each finite-dimensional degree, subtracting pullbacks of restrictions to $N$ to arrange vanishing. This subtraction leaves the prescribed cotangent classes unchanged if the complement is chosen as the kernel of restriction to the cotangent space of $N$.

As in Section 1 the resulting homogeneous functions together with the pulled-back entries freely generate $k[F]$ by positive grading and smoothness. Thus $F\simeq N\times W_+$ equivariantly, with the specified projection and section, for a module $W_+$. Combining this with $Y\simeq\operatorname{Lie}Y$ gives the assertion with $W=W_+\oplus\operatorname{Lie}Y$, the latter summand carrying the trivial action. Differentiating at $1\in M$ identifies the kernel of $d\pi_1$ with $W$ for the diagonal action and also with $\operatorname{Lie} U$. This proves the theorem.
