# Parameters and isomorphisms for algebraic monoids on affine space

We work over an algebraically closed field of characteristic zero. The [Levi projection and its equivariant splitting](README.md) reduce the classification of monoids on affine space to polynomial representations of products of matrix monoids, nilpotent Lie brackets and changes of exponential coordinates. Two sets of weight inequalities test extension across the boundary. We give an isomorphism criterion and a uniform degree bound for each fixed pair of representations.

Section 5 specializes the parameters to a nonredundant list in corank two, including noncommutative monoids of every rank.

The general passage from an affine group embedding with both translation actions to a monoid is classical. See [Rittatore, Proposition 1](https://arxiv.org/pdf/math/9802073#page=4). For explicit lists in small dimensions and special ranks see [Arzhantsev, Avdeev and Zaitseva](https://arxiv.org/abs/2412.09559) and [Arzhantsev, Bragin and Zaitseva](https://arxiv.org/abs/1809.05291). The parametrization here retains a change-of-coordinates equivalence and allows continuous families.

## 1. Data and product

Let $N=\prod_i\operatorname{Mat}_{d_i}$, $L=N^\times$ and $T$ the diagonal torus. Choose a vector space $W$ of dimension $m$ and commuting left and right polynomial actions $A,B$ of $N$ by linear endomorphisms. Thus
$$
 A(gh)=A(g)A(h),\qquad B(gh)=B(h)B(g),\qquad A(1)=B(1)=1.
$$
Write $C(g)=A(g)B(g)^{-1}$ for $g\in L$. This is a representation of $L$. In a simultaneous weight basis $e_i$ for the two torus actions let $\alpha_i,\beta_i\in\mathbb N^{\dim T}$ be the respective weights. We include zero in $\mathbb N$. Nonnegativity follows from polynomiality on diagonal matrices. When $N$ is a point both actions are trivial and all weights are empty.

Choose a $C$-equivariant nilpotent Lie bracket on $W$ and a $C$-equivariant polynomial automorphism $E$ of the underlying affine space fixing zero with differential the identity there. Put
$$
 x\star y=E\big(\operatorname{BCH}(E^{-1}x,E^{-1}y)\big).
$$
Equivalently, choose a unipotent group law on $W$ with identity zero and $C(L)$ acting by automorphisms. Exponential and logarithm recover $E$ and $E^{-1}$ in characteristic zero.

**Weight test.** In the $i$-th coordinate of $x\star y$, for each monomial $x^p y^q$ with nonzero coefficient require, coordinatewise,
$$
 \alpha(p):=\sum_j p_j\alpha_j\le\alpha_i,\qquad
 \beta(q):=\sum_j q_j\beta_j\le\beta_i.
 \tag{1}
$$

**Theorem.** Exactly the data passing (1) give monoids on $N\times W$ by polynomial continuation of
$$
 (g,x)(h,y)=
 \big(gh,\ A(g)B(h)\big(A(g)^{-1}x\star B(h)^{-1}y\big)\big)
 \qquad(g,h\in L).
 \tag{2}
$$
Every algebraic monoid on affine space occurs. Its dimension is $\sum_i d_i^2+m$. Sections 3 and 4 below give the equivalence on the data and a bound on the degrees of $E,E^{-1}$ sufficient to represent all isomorphism classes.

Indeed on $L\times W$ formula (2) is the group $(W,\star)\rtimes_C L$ in the coordinates
$$
 (u,g)\longmapsto(g,B(g)u).
$$
This follows by applying $C(g)$ to both arguments of the law, using $B(gh)=B(h)B(g)$. Conversely apply Section 6 of the [splitting theorem](README.md) to a monoid $M$. The left and right actions of $L$ on the $W$ factor extend to linear actions of $N$ since the multiplications on $M$ are regular and the identities expressing linearity hold on the dense open $L$. The unipotent radical $U$ is precisely $\{1\}\times W$. In fact it is the kernel on units of the Levi projection, and this whole fiber consists of units. To see the latter, in the block representation of Section 1 of that note each point over $1$ is upper unitriangular. Its inverse belongs to $M$ by polynomial interpolation of its nonnegative powers along $\exp(t\log u)$. Conjugation on $U$ acts by $C$, and multiplication by $(g,0)$ on the right gives the displayed coordinates. This proves necessity of the form (2).

## 2. Checking the boundary

On $h=1$ and $g=1$ respectively the second coordinates are
$$
 F_A(g,x,y)=A(g)(A(g)^{-1}x\star y),\qquad
 F_B(h,x,y)=B(h)(x\star B(h)^{-1}y).
$$
For diagonal arguments, each monomial in component $i$ acquires factor $t^{\alpha_i-\alpha(p)}$ or $t^{\beta_i-\beta(q)}$, respectively. This proves necessity of (1). We verify sufficiency explicitly.

The only possible polar divisors are determinants of individual matrix blocks. For $l,r\in L$ and an invertible diagonal tuple $t$, equivariance under $C$ gives
$$
\begin{aligned}
 F_A(ltr,x,y)&=A(l)B(r)F_A(t,A(l)^{-1}B(r)^{-1}x,C(r)y),\\
 F_B(ltr,x,y)&=A(l)B(r)F_B(t,C(l)^{-1}x,A(l)^{-1}B(r)^{-1}y).
\end{aligned}
$$
These are regular as functions of $t$ even at singular diagonal tuples by (1). For a specific determinant divisor take $t$ equal to the identity except for one entry $z$ in that block. As $l,r$ vary, $ltr$ at $z=0$ covers the dense rank-drop-one locus with all other blocks invertible. The determinant vanishes to first order in $z$. A genuine pole in a reduced fraction would therefore survive for general $l,r,x,y$, which is impossible. This proves polynomiality of both functions.

When $h$ is invertible the second coordinate of (2) equals $B(h)F_A(g,x,B(h)^{-1}y)$. When $g$ is invertible it equals $A(g)F_B(h,A(g)^{-1}x,y)$. Together these open sets miss only a subset of codimension at least two, so each rational coordinate is polynomial by unique factorization. Associativity and the unit law follow by density. Projection to $N$ precludes any further units.

## 3. Equivalence of the data

Consider two sets of data with primed notation for the second. First identify their matrix monoids by a permutation of factors of equal sizes, allowing all such matchings. After this identification the following is necessary and sufficient for an isomorphism.

* There is a linear Lie algebra isomorphism $D:W\to W'$ intertwining $C$ and $C'$.
* Set $f=E'D E^{-1}$. In weight bases, each monomial $x^p$ occurring in component $i$ of $f$ satisfies $\beta(p)\le\beta'_i$. Require the reverse test on $f^{-1}$ with source and target swapped.

To prove this, a monoid isomorphism takes units to units and unipotent radical to unipotent radical. By conjugacy of Levi subgroups, after composing with an inner automorphism it takes $L$ to $L'$, hence $N$ to $N'$. Any isomorphism $\psi:N\to N'$ sends zero to zero. Write $Q=d_0\psi$. Differentiating $\psi(XY)=\psi(X)\psi(Y)$ at $Y=0$ gives $Q(XY)=\psi(X)Q(Y)$. In particular $Q(X)=\psi(X)Q(1)$. Since $Q$ is surjective, $Q(1)$ has a left inverse and is invertible. Thus $\psi$ is linear, and classification of isomorphisms of products of matrix algebras gives a permutation followed by inner automorphisms. Absorb those by conjugation as well. The case where $N$ is a point requires no such argument.

Now the isomorphism fixes $N$ and acts on the unipotent radical by a $C$-equivariant group isomorphism $f$, necessarily as displayed by functoriality of exponential. On units the full map is
$$
 (g,x)\longmapsto (g,H(g,x)),\qquad H(g,x)=B'(g)f(B(g)^{-1}x).
$$
On diagonal matrices regularity is exactly the stated monomial test. It suffices since
$$
 H(ltr,x)=A'(l)B'(r)H(t,A(l)^{-1}B(r)^{-1}x)
$$
by equivariance. The determinant argument of Section 2 applies. Requiring the inverse test gives an isomorphism everywhere by density.

In particular the two representations are intrinsic up to block matching and simultaneous linear equivalence. Indeed at the zero of the matrix submonoid, the derivative of a normalized isomorphism on the kernel of the differential of the projection to $N$ intertwines both actions. This kernel is the $W$ direction since the projection is the first coordinate, and the zero of $N$ is fixed by left and right $L$-multiplication.

## 4. Finitely many coefficients at fixed representations

For $m>0$ define
$$
 D_0=\max_i\{|\alpha_i|,|\beta_i|\},\qquad
 R=1+3D_0(m-1),\qquad H=mR,
$$
where $|\cdot|$ is the sum of the entries. At fixed $A,B$ every isomorphism class has representatives satisfying
$$
 \deg E^{-1}\le H,\qquad \deg E\le H^{m-1}.
 \tag{3}
$$
For $m=0$ there is only the matrix product. The proof of (3) includes the case where the two actions have a common trivial summand.

### Normalizing the zero weights

Use Section 6 of the [splitting theorem](README.md) with $e=0_N$, $Y=eMe$. We can choose the section there in a specific way. The map
$$
 C_U(L)\longrightarrow Y,\qquad u\longmapsto ue
$$
is surjective by that section. It is a homomorphism since the centralizer commutes with $e$. Choose a linear splitting $s$ of its differential and for $z\in\operatorname{Lie}Y$ take the section $\exp_U(sz)$ over $\exp_Y(z)$. Use this choice in the splitting, so the coordinates on the unipotent fiber are
$$
 W=\operatorname{Lie}Y\oplus W_+,\qquad
 (z,f)=\exp_U(sz)\star (0,f).
 \tag{4}
$$
Here the tangent space at the group identity is identified with $W$. Every weight pair on $W_+$ is nonzero as a pair, since $x\mapsto\lambda(t)x\lambda(t)$ contracts the positive factor, with $\lambda$ as in the splitting theorem. The summand $\operatorname{Lie}Y$ has zero weights for both actions. The intrinsic representation observation above permits a linear change back to any prescribed realization of the same $A,B$.

### Bounding the logarithm

Write $P(x,y)=x\star y$ and $J(x)=d_2P(x,0)$. Its determinant is identically one since each left translation is invertible, a nowhere vanishing polynomial on affine space is constant, and $J(0)=1$. A monomial $x^p$ of $J_{ij}$ comes from $x^p y_j$ in $P_i$. By (1) and $C$-equivariance,
$$
 \alpha(p)\le\alpha_i,\qquad
 \beta(p)=\alpha(p)-\alpha_i+\beta_i+\alpha_j-\beta_j\le\beta_i+\alpha_j .
$$
For $x=(0,f)$ every surviving monomial uses only variables with a nonzero pair of weights. Its ordinary degree is at most $|\alpha(p)|+|\beta(p)|\le 3D_0$. By the cofactor formula the polynomial
$$
 v(t)=J(0,tf)^{-1}(0,f)
$$
has degree at most $R$ in $f$. Here $J(0,tf)$ means evaluation at the single point $(0,tf)$.

Put $Z(t)=\log_U(0,tf)$. This curve starts at zero and satisfies
$$
 Z'(t)=v(t)+\sum_{j\ge1} c_j(\operatorname{ad} Z(t))^j v(t)
$$
for universal constants $c_j$, with only finitely many nonzero terms needed. Indeed modulo $\epsilon^2$ the curve at $t+\epsilon$ is its value at $t$ multiplied on the right by $\exp_U(\epsilon v(t))$, by definition of $J$. Taking logarithms gives precisely the part of BCH linear in the second variable.

Choose a vector-space splitting of the lower central filtration of $\operatorname{Lie}U$, numbered from degree one. The component of $Z(t)$ in filtration degree $a$ has polynomial degree at most $aR$ in $f$. Induct on $a$. A nonlinear contribution to the differential equation uses components of $Z$ of degrees $a_1,\ldots,a_j$ with $\sum a_i+1\le a$, so all are known and the polynomial degrees add up to at most $aR$ including $v$. Integration in $t$ preserves the bound in characteristic zero. Finally
$$
 E^{-1}(z,f)=\operatorname{BCH}(sz,Z(1)).
$$
The same filtration estimate gives degree at most $aR$ in $(z,f)$ in component $a$. Nilpotency class is at most $m$, proving the first bound of (3).

For the second, the inverse of a polynomial automorphism of degree $h$ in dimension $m$ has degree at most $h^{m-1}$. Indeed take the preimage of a general affine line, cut out by $m-1$ equations of degrees at most $h$. Its degree is at most $h^{m-1}$ by Bézout's inequality. Its parametrization by the inverse restricted to the line is an isomorphism from the affine line. A general affine hyperplane cuts the parametrization in as many points, counted with multiplicity, as the degree of the inverse, since a general direction retains its leading term. This gives the bound including $m=1$.

Consequently, for each fixed pair of actions one may take coefficients of two inverse polynomial maps within (3) and structure constants of a nilpotent Lie bracket. Inverse relations, equivariance, the Lie identities, nilpotence and (1) are finite polynomial conditions. For equivariance one clears determinants and compares coefficients. Section 3 compares any two representatives using only block matching and a linear isomorphism subject to finite conditions. This gives bounded parameter spaces for fixed representations. No bound on the weights in terms of dimension alone is asserted.

## 5. An explicit list in corank two

Write $r$ for the rank of the unit group. Suppose $\dim M-r=2$. In dimension three this is the rank-one case of [Arzhantsev, Avdeev and Zaitseva](https://arxiv.org/abs/2412.09559). Here arbitrary rank is allowed, as are noncommutative laws.

**List.** The possibilities for dimension $r+2$ are as follows.

1. For $r\ge2$ there is the reductive monoid $\operatorname{Mat}_2\times\mathbb A^{r-2}$, with ordinary multiplication in every scalar factor.
2. Choose two pairs of weights $(\alpha_i,\beta_i)$, $i=1,2$, in $\mathbb N^r\times\mathbb N^r$. There is always the law
$$
 (g,x)(h,y)=
 \big(gh,\ h^{\beta_1}x_1+g^{\alpha_1}y_1,\
 h^{\beta_2}x_2+g^{\alpha_2}y_2\big),
 \qquad g,h\in\mathbb A^r,\quad x,y\in\mathbb A^2 .
$$
Here $gh$ is coordinatewise multiplication and the powers denote monomials.
3. For the same weights there is **one more** law precisely if, after possibly interchanging the pairs, some integer $d\ge2$ satisfies
$$
\begin{gathered}
 \alpha_2-\beta_2=d(\alpha_1-\beta_1),\\
 (d-1)\alpha_1\le\alpha_2,\qquad (d-1)\beta_1\le\beta_2,\qquad
 d\alpha_1\not\le\alpha_2 .
\end{gathered}
\tag{5}
$$
The last condition means failure in at least one coordinate. By the equality it is equivalent to $d\beta_1\not\le\beta_2$. Add to the **last coordinate** of the preceding law the polynomial
$$
 \sum_{j=1}^{d-1}\binom dj
 g^{\alpha_2-j\alpha_1}h^{\beta_2-(d-j)\beta_1}x_1^j y_1^{d-j}.
 \tag{6}
$$

The only identifications within each type are permutation of the two weight pairs as a multiset and a common permutation of the $r$ scalar coordinates. In (5) the order for writing (6) is forced unless the pairs agree, because the second pair dominates the first. Also $d-1$ must be the largest integer $a$ with $a\alpha_1\le\alpha_2$, so $d$ is unique. The three types are mutually disjoint.

### Proof of exhaustion

The corank equals $m+\sum_i d_i(d_i-1)$. This gives the reductive entry or else $N=\mathbb A^r$ and $m=2$. A two-dimensional nilpotent Lie algebra is abelian, so $\star$ is obtained from addition by a polynomial automorphism $E$ tangent to the identity. Write $c_i=\alpha_i-\beta_i$.

First assume that at least one $c_i$ is nonzero. Any coordinate $E_i$ divisible by $x_i$ must equal $x_i$, since it is irreducible and has linear term $x_i$. Otherwise $E_i$ has a pure power of the other variable $x_j^d$ with $d\ge2$, so $c_i=dc_j$ by equivariance. Both coordinates cannot have this property since at least one weight is nonzero. With one coordinate fixed, the automorphism is affine linear in the other variable over the polynomial ring in the fixed coordinate, with constant leading coefficient. Equivariance thus leaves, after relabeling, only
$$
 E(x_1,x_2)=(x_1,x_2+a x_1^d),\qquad c_2=dc_1,
$$
besides the identity. The resulting law on $W$ has the extra term $a((x_1+y_1)^d-x_1^d-y_1^d)$ in component two. For $a\ne0$, (1) gives the two weak inequalities in (5). If $d\beta_1\le\beta_2$, the change $E^{-1}$ and its inverse pass the isomorphism test to the additive law. Otherwise scaling normalizes $a$ to one, and (2) yields exactly (6).

Now suppose $c_1=c_2=0$. The monoid is commutative by density, and we write $w_i=\alpha_i=\beta_i$. If some $w_i=0$, the splitting in Section 6 of the [preceding note](README.md) is a product of monoids here. Indeed $q(x)=exe$ is multiplicative by commutativity, and the section into the vector group $U$ is a homomorphism when chosen by a linear splitting in logarithmic coordinates. Hence $q^{-1}(e)$ is a submonoid, and $(z,f)\mapsto\exp_U(sz)f$ respects the product law by centrality of the section. The zero-weight factor is a vector group. The positive factor has unipotent dimension at most one, where a polynomial change of coordinates fixing zero and tangent to the identity is the identity. This gives type 2.

Assume $w_1,w_2$ are nonzero. For incomparable weights (1) restricts both coordinates to laws in their respective single variables, of degree at most one in each argument. Their mixed terms vanish since translations have constant Jacobian determinant one. If $w_1=w_2$, (1) forces the law to be $x+y+x\cdot y$ with a commutative associative bilinear multiplication. Every $1+L_x$, where $L_x$ is multiplication by $x$, is invertible. Replacing $x$ by every scalar multiple shows $L_x$ is nilpotent. The commuting nilpotent matrices are simultaneously strictly triangular in a suitable basis. In dimension two, commutativity then allows only $e_1\cdot e_1=a e_2$, with all other products zero. This yields type 2 or type 3 with $d=2$.

In the remaining case let $w_1\le w_2$ with unequal weights. By (1) the first coordinate is $x_1+y_1+a x_1 y_1$, and its derivative in $y_1$ cannot vanish since translations are invertible. Thus $a=0$. The Jacobian determinant in each argument now forces the second coordinate to be
$$
 x_2+y_2+P(x_1,y_1).
$$
The first coordinate of the exponential map is additive and tangent to the first coordinate, hence equals it. Consequently $E(x)=(x_1,x_2+F(x_1))$ by polynomial invertibility and the normalization of the differential. We have $P=F(x_1+y_1)-F(x_1)-F(y_1)$. Put $a_0=\max\{a\in\mathbb N\mid aw_1\le w_2\}$. By (1) every term of $F$ has degree at most $a_0+1$. The shear subtracting terms of degrees at most $a_0$ and its inverse both pass the isomorphism test, leaving only a possible term of degree $a_0+1$. Scaling again normalizes its nonzero coefficient to one. This proves exhaustion.

### Distinguishing the entries

The reductive case is distinguished by its unit group. Among the others the two weight pairs are intrinsic by Section 3. For a law of type 3 an isomorphism to type 2 on the unipotent fiber must be $D E^{-1}$ for an invertible linear $D$. Some component with $D_{i2}\ne0$ must then contain both $x_2$ and $x_1^d$ with nonzero coefficients. The latter is forbidden since $\beta'_i\le\beta_2$ after matching the two pairs, whereas $d\beta_1\not\le\beta_2$. Conversely permuting the indicated coordinates gives isomorphisms within each type. This finishes the list.

## Checking the formulas

Run `python3 check_laws.py` in this directory with assertions enabled. [The script](check_laws.py) expands associativity and the two identity laws as polynomial identities over the integers. For type 3 it uses
$$
 \alpha_2=d\alpha_1+\delta,\qquad \beta_2=d\beta_1+\delta.
$$
At rank one the first weights range from zero to four and $2\le d\le6$. At rank two the first weight entries range from zero to two and $2\le d\le4$. Each entry of $\delta$ ranges from the negative minimum of the two corresponding first weights to one, with at least one negative entry required. This gives 150 and 615 parameter choices respectively. The script also tests the 20 ordered pairs of distinct exponents from one to five in the [external-center example](README.md). These calculations check the explicit formulas. The general identities and exhaustiveness are proved above.
