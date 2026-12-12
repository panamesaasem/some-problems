# Automorphisms and additive hypersurfaces in the Avdeev–Zaitseva series

Let $k$ be a field of characteristic $p$, possibly zero. For $n\ge 2$ set

$$
 A=A_n=k[x,y]/(y^{2n+3},\, F,\, G),\qquad
 F=x^ny^2-y^{n+2},\qquad G=x^{2n+1}-xy^{n+1}.
$$

[Avdeev and Zaitseva, Remark 5](https://arxiv.org/pdf/2604.04793v2#page=11)
and [Remark 7](https://arxiv.org/pdf/2604.04793v2#page=13) ask for dimensions of the automorphism group and the derivation Lie algebra of these algebras. They prove that the line $k y^{2n+1}$ is invariant in characteristic zero and in characteristics prime to $n(n-1)$. Their Corollary 3 distinguishes hypersurfaces according to whether the complementary hyperplane contains this line.

## Results

Throughout let $\mathfrak m=(x,y)$, $z=y^{2n+1}$ and $s=y^{2n+2}$. Write $\mathcal G=\underline{\operatorname{Aut}}_{k\text{-alg}}(A)$ for the automorphism scheme and $L=\dim_k A=n^2+6n+2$. Group dimension means dimension as a variety after extension to an algebraic closure. We retain the scheme structure when discussing smoothness or tangent spaces.

**Theorem 1.** If $p=0$ or $p\nmid n(n-1)$, then $\mathcal G$ is smooth and

$$
 \boxed{\dim\mathcal G=\dim_k\operatorname{Der}_k(A)=2n^2+6n+3.}
$$

**Theorem 2.** Suppose $k$ is algebraically closed of characteristic zero. Every hyperplane complementary to the socle $ks$ in $\mathfrak m$ has a unique expression $U=\ker\ell$ with $\ell(s)=1$. Two such hyperplanes are conjugate if and only if

$$
 \boxed{\ell_1(z)^{n-1}=\ell_2(z)^{n-1}.}
$$

The same test classifies the corresponding nondegenerate additive hypersurfaces up to projective equivalence. The identity component acts transitively on each fiber of $\ell\mapsto\ell(z)$, and the invariant ring of the full group on the space of complements is $k[\ell(z)^{n-1}]$.

Explicit representatives are obtained from the basis $\mathcal B$ of Section 1 by taking

$$
 U_t=\operatorname{span}_k\big((\mathcal B\setminus\{1,z,s\})\cup\{z-ts\}\big),\qquad t\in k.
$$

They give hypersurfaces of degree $3n+1$ in $\mathbb P^{L-1}$, with parameters identified exactly when $t_1^{n-1}=t_2^{n-1}$. In particular the algebra $A_2$ gives a full affine line of pairwise projectively inequivalent degree-seven hypersurfaces in $\mathbb P^{17}$.

**Theorem 3.** In all characteristics put
$R=2L-\dim_k\operatorname{Der}_k(A)$ and $S=2L-\dim\mathcal G$.
For a positive integer $a$ and $p>0$ write $a_{p'}=a/p^{v_p(a)}$.

| Characteristic | $R$ | $S$ |
| --- | ---: | ---: |
| $p=0$ or $p\nmid n(n-1)$ | $6n+1$ | $6n+1$ |
| $p$ odd, $p\mid n$ | $5n+1$ | $5n+1+n_{p'}$ |
| $p$ odd, $p\mid n-1$ | $6n-1$ | $6n$ |
| $p=2$, $n$ odd | $4n+2$ | $4n+2+(n-1)_{2'}$ |
| $p=2$, $n$ even | $4n-1+\mathbf 1_{n=2}$ | $4n+1+2n_{2'}$ |

Thus $\mathcal G$ fails to be smooth precisely in the excluded characteristics. Over an algebraic closure the geometric components correspond bijectively to the distinct roots of $\lambda^{n(n-1)}=1$ via the coefficient of $x$ in the image of $x$. Over a finite field $\mathbb F_q$ the order is

$$
 |\mathcal G(\mathbb F_q)|=\gcd(q-1,n(n-1))\,q^{2L-S}.
$$

Sections 1–3 prove Theorems 1 and 2. Sections 4–6 give the uniform substitution formulas, prove the component and counting assertions, and handle the exceptional characteristics.

## 1. Two principal ideals

We use the monomial basis and socle from [Avdeev and Zaitseva, Proposition 1, Corollary 4 and Proposition 3](https://arxiv.org/pdf/2604.04793v2#page=4). The basis consists of $x^iy^j$ with

* $j=0,1$ and $0\le i\le 2n$,
* $2\le j\le n+2$ and $0\le i<n$,
* $n+3\le j\le 2n+2$ and $i=0$.

Write $\mathcal B$ for this basis. For computations use $x^ny^2=y^{n+2}$, $x^{2n+1}=xy^{n+1}$ and

$$
 xy^{n+3}=x^{2n+1}y^2=x^{3n+1}=0,\qquad
 x^{3n}=z,\qquad x^{2n}y^2=x^{3n}y=s.
$$

These identities give $\mathfrak m^{3n+1}=ks$ and $\mathfrak m^{3n+2}=0$. Indeed the only surviving monomial of degree at least $3n+1$ is $x^{3n}y$. Monomials with $y$ exponent at least two vanish in that range by $x^{2n+1}y^2=x^{n+1}y^3=xy^{n+3}=y^{2n+3}=0$.

In fact $y^{2n+3}$ is redundant in the local presentation. Modulo $F,G$ we have $xy^{n+3}=xy^{2n+2}$, so $xy^{n+3}=0$ at the origin since $1-y^{n-1}$ is a unit. Multiplying by $x^{n-1}$ gives $y^{2n+3}=0$. This argument works for any nilpotent substituted $Y$ and also over the dual numbers near the identity. Thus the two relations $F,G$ suffice for the tangent calculation and for testing substitutions in $\mathfrak m$.

Set $H=y^{n+2}$ and $T=xy^{n+1}$. Multiplication by $H$ and $T$ identifies the modules $(H)$ and $(T)$ with $P$ and $Q$, respectively, where

$$
 P=A/\operatorname{ann}(H)=k[x,y]/(xy,x^n-y^n),\qquad
 Q=A/\operatorname{ann}(T)=k[x,y]/(x^n,y^2).
$$

Indeed the indicated relations annihilate the respective elements. Multiplying $H$ by $1,x,\ldots,x^n,y,\ldots,y^{n-1}$, or $T$ by $x^i,x^iy$ for $0\le i<n$, gives in each case $2n$ distinct basis monomials after reduction. In particular

$$
 (H)\cap(T)=\langle z,w_1,\ldots,w_n\rangle_k,\qquad
 w_i=x^i y^{n+2},\qquad w_n=s.
$$

The common quotient $W=A/(\operatorname{ann}H+\operatorname{ann}T)$ is $k[x,y]/(xy,x^n,y^2)$ of dimension $n+1$. The image of $A$ in $P\oplus Q$ consists of pairs agreeing in $W$, so it has dimension $3n-1$. Indeed the difference of any two lifts of a compatible pair lies in the sum of the two ideals and can be split accordingly.

## 2. A short proof of Theorem 1

Consider an infinitesimal substitution $x\mapsto x+\epsilon u$, $y\mapsto y+\epsilon v$, with $\epsilon^2=0$. The coefficient map for the two relations is

$$
 J(u,v)=
 \begin{pmatrix}
 n x^{n-1} y^2 u+(2x^ny-(n+2)y^{n+1})v\\
 ((2n+1)x^{2n}-y^{n+1})u-(n+1)xy^n v
 \end{pmatrix}.
$$

Its kernel is the space of derivations. On pairs $(x\alpha,y\beta)$ the image is

$$
 \big(nH(\alpha-\beta),\, T(2n\alpha-(n+1)\beta)\big).
 \tag{1}
$$

The scalar determinant is $n(n-1)$. Under the hypotheses of Theorem 1 this gives the entire space $(H)\oplus(T)$, of dimension $4n$.

Modulo this space there are $2n+1$ further independent columns. In the first row the inputs $(y^j,0)$ for $0\le j<n$ have pivots $x^{n-1}y^{j+2}$ with coefficient $n$. The inputs $(0,x^i)$ for $0\le i\le n$ have pivots $x^{n+i}y$ with coefficient $2$. The latter pivots occur only in their respective columns, so one can eliminate those columns first. Both coefficients are nonzero. The remaining basis inputs modulo $(x)\oplus(y)$ are $(y^j,0)$ for $j=n,n+1$ and $(0,x^i)$ for $n+1\le i\le 2n$. Their images belong to $(H)\oplus(T)$ by the relations in Section 1. This proves $\operatorname{rank}J=6n+1$.

To check the group dimension independently of separability, restrict the substitutions $(X,Y)$ to

$$
 X\in(x,y^n),\qquad Y\in(y,x^{n+1}).
 \tag{2}
$$

This costs $2n+1$ linear conditions in $A^2$. Throughout this space, $F(X,Y)\in (H)$ and $G(X,Y)\in (T)$. For instance terms of $X^nY^2$ lie in $(H)$ by expanding $(x,y^n)^n(y,x^{n+1})^2$, and the other products follow in the same way. The explicit expansions are given in Section 4. Near the identity the linear part is invertible, hence vanishing of the two relations suffices for an automorphism by Nakayama's lemma. The defining equations on (2) impose at most $4n$ further conditions by the height theorem. Consequently the local dimension at the identity is at least $2L-6n-1$, equal to the tangent dimension just computed. After extending to an algebraic closure the identity is therefore smooth, as is every translate. This proves Theorem 1 over the original field by descent.

## 3. The orbit invariant in characteristic zero

Assume now that $k$ is algebraically closed of characteristic zero. We first determine the common kernel $C$ of all derivations on $\mathfrak m$.

By [Avdeev and Zaitseva, Theorem 1 and Remark 4](https://arxiv.org/pdf/2604.04793v2#page=11), the linear part of an automorphism is $(x,y)\mapsto(\lambda x,\lambda^n y)$ with $\lambda^{n(n-1)}=1$, and the line $kz$ is invariant. Their proof gives the scalar $\lambda^{3n}=\lambda^{n(2n+1)}$ on $z$. Since $zx=z\mathfrak m^2=0$ and $zy=s$, the scalar on $s$ is $\lambda^n$ times the scalar on $z$. In particular both vectors are fixed by the identity component. Differentiating this action gives $z,s\in C$.

To bound $C$ from above, use the two families of derivations obtained from (1) by taking

$$
 (u,v)=(x\gamma,y\gamma),\quad \gamma\in\operatorname{ann}(T),
 \qquad
 (u,v)=((n+1)x\eta,2ny\eta),\quad \eta\in\operatorname{ann}(H).
$$

In the monomial basis of Section 1 let $E$ multiply the coefficient of $x^iy^j$ by $i+j$, and let $E'$ multiply it by $(n+1)i+2nj$. For $f\in C$ the two tests give $Ef\in(T)$ and $E'f\in(H)$ by double annihilation. Indeed, the pairing $(a,b)\mapsto \rho(ab)$ for any linear functional $\rho$ nonzero on $s$ is perfect because every nonzero ideal contains $ks$. The annihilator of an ideal is its orthogonal complement for this pairing. Both operators have nonzero weights on every nonconstant monomial, and both ideals are spanned by basis monomials. Thus $f\in(H)\cap(T)$.

One more derivation separates all the $w_i$ except $s$. Take

$$
 \alpha=\frac{2(n+1)}{n(n-1)}x+\mathbf 1_{n=2}\frac34xy,
 \qquad \beta=\frac4{n-1}x,\qquad
 D(x)=x\alpha,\qquad D(y)=y\beta+x^{n+1}.
$$

In fact $J(0,x^{n+1})=(2xH,-3\mathbf 1_{n=2}\,xyT)$, canceled by (1). For $1\le i<n$, using $x^{i+n+1}y^{n+1}=0$ gives

$$
 D(w_i)=\left(\frac{2i(n+1)}{n(n-1)}+\frac{4(n+2)}{n-1}\right) w_{i+1}.
$$

These images are independent, proving $C=kz\oplus ks$.

We use the tangent argument for [moduli of socle complements](README.md) with the explicit two-dimensional space of constants computed above.

Let $\mathcal H=\{\ell\in\mathfrak m^*:\ell(s)=1\}$. The tangent space to a fiber of $\ell\mapsto\ell(z)$ consists of functionals vanishing on $C$. At any $\ell$, the image of the infinitesimal action of the identity component consists of $-\ell\circ D$, since this component fixes $s$. The annihilator of this image in $\mathfrak m$ is exactly $C$. Indeed, if $\ell(Df)=0$ for every $D$, taking $aD$ for all $a\in A$ gives $\ell(aDf)=0$ for every $a$. Extend $\ell$ arbitrarily to $A$ and apply the perfect pairing to conclude $Df=0$. Thus the differential of the orbit map surjects onto the tangent space of the fiber. Since the characteristic is zero, the orbit has that same dimension. A locally closed orbit of full dimension is open in this irreducible affine space. All orbits in the fiber are therefore open, so the fiber is one orbit.

For an automorphism $\phi$ the action on functionals is $\ell\mapsto(\ell\circ\phi^{-1})/\ell(\phi^{-1}s)$. Thus the coordinate $\ell(z)$ is multiplied by $\lambda^n$. All these scalars occur, since the diagonal substitutions above preserve the relations. They form precisely $\mu_{n-1}(k)$. The invariant ring follows by restricting invariant polynomials to an affine-linear section of the fiber projection and then taking these finite invariants.

Finally $U=\ker\ell$ generates $A$ since $s\in\mathfrak m^2$. The closure of $\{[\exp u]:u\in U\}$ in $\mathbb P(A)$ is a nondegenerate hypersurface with an induced additive action. By [Arzhantsev and Zaitseva, Theorems 2.6, 2.30 and 2.32](https://arxiv.org/pdf/2008.09828#page=38), isomorphism of the pairs is equivalent here to projective equivalence of the hypersurfaces. In the reverse direction, transporting an action along a projective equivalence and applying uniqueness is essential. The degree equals the socle degree $3n+1$ by their Theorem 2.30. For $U_t$ the normalized functional has $\ell(z)=t$, so the stated representatives exhaust the possibilities. This proves Theorem 2.

## 4. Substitutions in arbitrary characteristic

We now compute the reduced group over an algebraic closure. The substitutions for field-valued points work over the original field as well. In particular we do not impose the ensuing restrictions on infinitesimal automorphisms. Put

$$
 \nu= \begin{cases}n+1 & p\ne 2,\\ n & p=2.\end{cases}
$$

**Claim.** Every automorphism satisfies

$$
 X\in (x,y^n),\qquad Y\in(y,x^{\nu}).
 \tag{3}
$$

First the linear parts $X_1,Y_1$ are diagonal. The lowest homogeneous piece $X_1 Y_1^{n+1}$ of $XY^{n+1}$ must belong to the span of $xy^{n+1}$ and $x^ny^2-y^{n+2}$ by the relation $G$. Both have degree $n+2$, the least degree of a defining relation. If $Y_1$ has a nonzero $x$ coefficient, comparison of $x^{n+2}$ forces $X_1$ proportional to $y$, and comparison of $x^{n+1}y$ is impossible. Thus $Y_1$ is proportional to $y$, and the coefficient of $x^ny^2$ forces the $y$ coefficient of $X_1$ to be zero.

Use the basis of Section 1 to write

$$
 X=x\alpha+u(y),\qquad Y=y\beta+v(x)
$$

with $\alpha,\beta$ units and $u,v$ of order at least two, of degrees at most $n+1,2n$ respectively. Write $t=\operatorname{ord}_x v$, treating the zero polynomial as having infinite order. Reduce $F(X,Y)=0$ modulo $y^2$, where $x^{2n+1}=0$. In the constant coefficient in $y$, the factor $X^n-Y^n$ starts with a nonzero multiple of $x^n$. Thus $n+2t\ge 2n+1$. If $p\ne 2$, the coefficient of $y$ in $Y^2(X^n-Y^n)$ has leading term of order $n+t$ whenever $n+t\le 2n$. Indeed the term from differentiating the second factor has order at least $n-1+2t>n+t$. Hence $t\ge n+1$ for $p\ne 2$.

For $p=2$ and $n$ even, work modulo $(H)$. Here $y^{n+2}=x^ny^2=0$ and $x^{2n+1}=xy^{n+1}$. The polynomial $Y^2(X^n-Y^n)$ is a square before reduction. If $t<n$, its pure $x$ part starts in degree $n+2t$ between $2n+1$ and $3n-2$. This gives the nonzero term $x^{2t-n}y^{n+1}$. A term already containing $y$ cannot contribute to this odd $y$ degree, since it starts in even $y$ degree and a reduction by $x^{2n+1}$ would kill it. This proves $t\ge n$ in this case.

We next show $u\in (y^n)$ in all cases. Modulo $(T)$ we have $x^{2n+1}=xy^{n+1}=y^{2n+1}=0$. Every monomial of degree at least $2n+1$ vanishes there except possibly $x^{2n}y$, by the basis and the reduction $x^ny^2=y^{n+2}$. The latter monomial cannot appear in $X^{2n+1}$ by diagonality. Consequently $XY^{n+1}=0$ in this quotient. Terms with two or more factors $v$ have $x$ degree at least $2t\ge n+1$. With $y$ degree at least two they vanish by $x^{n+1}y^2=0$ modulo $(T)$, and with $y$ degree at most one they have at least $n$ factors $v$. With exactly $n$ such factors, $X$ must contribute a factor of $x$ since the remaining $y\beta$ already contributes one $y$. This gives $x$ degree at least $nt+1\ge 2n+1$. With $n+1$ factors $v$ the bound $(n+1)t\ge 2n+2$ suffices. Terms with one factor $v$ vanish as well, since $t\ge n$ gives $x^ny^n=y^{2n}$ annihilated by $X$ modulo $(T)$, and in the remaining case $p=2$, $n$ odd, the coefficient $n+1$ vanishes. We obtain $u(y)y^{n+1}\beta^{n+1}=0$ modulo $(T)$, as desired since the pure powers through $y^{2n}$ survive independently.

It remains to show $t\ge n$ for $p=2$ and $n$ odd. Assume $t<n$. Modulo $(H)$ the product $X^nY^2$ equals $x^n \alpha^n v^2$. Indeed any term involving $u$ either has $y$ degree at least $n+2$ or has $y$ degree at least $n$ and $x$ degree at least $2t\ge n+1$. The first surviving term of $x^n \alpha^n v^2$ after reduction is a nonzero multiple of $x^{2t-n}y^{n+1}$. In $Y^{n+2}$ the term with a single $v$ has $x$ degree at least $t>2t-n$ before reduction and already contains $y^{n+1}$. Terms with at least two $v$'s and $y$ degree at least two vanish by $x^ny^2=0$. Those of lower $y$ degree involve at least $n+1$ factors $v$ and have $x$ degree at least $(n+1)t>2n+1$. A term containing one $y$ then dies, and the term $v^{n+2}$ vanishes by $(n+2)t>3n$ for $n\ge3$, $2t\ge n+1$. No cancellation is possible. This proves (3).

### Unit parameters and exact equations

Use redundant parameters $h,b\in A^\times$, $c,d\in A$ with

$$
 M=x+y^n c,\qquad N=y+x^{\nu}d,\qquad
 X=hbM,\qquad Y=bN.
$$

These parameters cover the open part of (3) where the linear coefficients are nonzero. After the invertible change $(h,b,c,d)\mapsto(hb,b,hbc,bd)$, the map to $(X,Y)$ is linear, restricted to an open set pulled back from the target. It is therefore a product projection with an affine space as fiber, by choosing a linear splitting. We may count codimensions in these parameters, adding $n+\nu$ for (3).

Put $\delta=\mathbf 1_{n=2}$. The equations in the parameters are

$$
 h^n P_1=P_2\ \text{in } P,\qquad
 h^{2n} b^{n-1}Q_1=Q_2\ \text{in } Q,
 \tag{4}
$$

where

$$
\begin{aligned}
 P_1&=1+n x^{n-1}c+\delta y^2 c^2+
 \begin{cases}2x d &p\ne2,\\ y^{n-1}d^2 &p=2,\end{cases}\\
 P_2&=\begin{cases}1 &p\ne2,\\1+n y^{n-1}d &p=2,\end{cases}\\
 Q_1&=1+5\delta xy c,\\
 Q_2&=1+x^{n-1}c+
 \begin{cases}3\delta xy d &p\ne2,\\
 \delta(y d+xy c d+y d^2)&p=2.\end{cases}
\end{aligned}
$$

Here is a verification. In $A$ the four products $M^nN^2,N^{n+2},M^{2n+1},MN^{n+1}$ equal $HP_1,HP_2,TQ_1,TQ_2$ respectively, with arbitrary lifts of the factors. To see the truncations, index a term by $(i,j)$, the numbers of occurrences of $y^nc,x^{\nu}d$ in $M^aN^e$. Its monomial factor is

$$
 x^{a-i+\nu j} y^{ni+e-j}.
$$

In addition to $(0,0)$ the table lists all terms that can survive. Entries marked by a star occur only when $n=2$.

| Product | $p\ne 2$ | $p=2$ |
| --- | --- | --- |
| $M^nN^2$ | $(1,0),(2,0)^{\ast},(0,1)$ | $(1,0),(2,0)^{\ast},(0,2)$ |
| $N^{n+2}$ | none | $(0,1)$ |
| $M^{2n+1}$ | $(1,0)^{\ast}$ | $(1,0)^{\ast}$ |
| $MN^{n+1}$ | $(1,0),(0,1)^{\ast}$ | $(1,0),(0,1)^{\ast},(1,1)^{\ast},(0,2)^{\ast}$ |

Indeed the factor vanishes if its exponent pair dominates any of $(0,2n+3),(1,n+3),(n+1,3),(2n+1,2),(3n+1,0)$ coordinatewise, by Section 1. Applying these five tests gives the table after omitting terms with zero binomial coefficient in characteristic two. For instance in $N^{n+2}$ at $n=2$, $p=2$, the extra candidate terms have coefficients $\binom42$ and $\binom43$, both zero. Multiplying the surviving terms by $\binom ai\binom ej c^i d^j$ gives the four stated expressions. Canceling the units in $F(X,Y)$ and $G(X,Y)$ and using the annihilators gives (4).

## 5. Dimension and components of the reduced group

Write a subscript $0$ for the scalar part of a parameter. The constant equations in (4) are $h_0^n=b_0^{n-1}=1$. They are equivalent to $h_0b_0=\lambda$, $b_0=\lambda^n$, $\lambda^{n(n-1)}=1$. Fix one such pair in each calculation. The codimensions below include the conditions fixing scalar parts.

We use two elementary facts. On the units of any of the local quotients, raising to a power invertible in $k$ has a unique polynomial inverse once compatible scalar parts are fixed. Indeed one solves successively modulo powers of the maximal ideal by dividing by the nonzero derivative at the scalar part. Also, for $a=r m$ with $r$ a power of $p$ and $p\nmid m$, an $a$-th power is the $m$-th power of a Frobenius power. When describing reduced loci, an equation $v^r=0$ simply sets the coefficient $v$ to zero.

**Good characteristics.** The first equation determines $h$ in $P$, and then the second determines $b$ in $Q$ after an arbitrary lift of $h$. This costs $4n$ parameters in addition to $2n+1$ for (3).

**Odd $p$ dividing $n$.** Here $n\ge3$. Write $n=r m$, $r=p^{v_p(n)}$. The first equation is $h^n(1+2x d)=1$ in $P$. The constant part and the pure $y$ terms of degree less than $n$ require $h_0^n=1$ and the vanishing of the coefficients of $y,\ldots,y^{m-1}$ in $h$ modulo $x$. To see this, reduce modulo $x$ to $k[y]/(y^n)$ and take the $r$-th power first. The remaining discrepancy $h^{-n}-1$ lies in $xP$ of dimension $n$ and determines $2xd$ uniquely. This costs $m+n$ conditions. The second equation determines $b$ in $Q$ since $p\nmid n-1$. Adding $2n+1$ gives $S=5n+1+m$.

**Odd $p$ dividing $n-1$.** Again $n\ge3$. Solve separately for $h$ in $P$ and $Q$, since $n$ and $2n$ are invertible. For compatible solutions this prescribes $3n-1$ coefficients of $h$. Agreement on $W$ is equivalent to

$$
 b^{n-1}=(1+x^{n-1}c)(1+n x^{n-1}c+2x d)^2
 \quad\text{in }W.
$$

Indeed both proposed values of $h$ have the same scalar part and their $2n$-th powers must agree. The $y$ term on the left vanishes by Frobenius and there is no $y$ term on the right. Besides $b_0^{n-1}=1$, the equation solves successively for the $n-1$ coefficients of $d$ on $1,x,\ldots,x^{n-2}$ with diagonal coefficient $4$. Thus $S=(2n+1)+(3n-1)+n=6n$.

**Characteristic two, $n$ odd.** Write $n-1=r m$, $r=2^{v_2(n-1)}$. The first equation prescribes $h$ in $P$. In $W$ this gives $h^n=1+x^{n-1}c$, because $y^{n-1}=0$ there. Hence $h^{2n}=1$ throughout $Q$, since the kernel of $Q\to W$ lies in $(y)$ and squares to zero. The second equation becomes

$$
 b^{n-1}=1+x^{n-1}c\quad\text{in } Q.
$$

The left side contains only pure $x$ powers divisible in degree by $r$. We must impose $b_0^{n-1}=1$ and set the coefficients of $x,\ldots,x^{m-1}$ in $b$ modulo $y$ to zero, by the same Frobenius calculation modulo $x^{n-1}$. Then the coefficient of $x^{n-1}$ determines $c_0$ and the coefficient of $x^{n-1}y$ sets the coefficient of $y$ in $c$ to zero. These choices precede solving for $h$. Thus $S=2n+2n+m+2$.

**Characteristic two, $n$ even.** Write $n=r m$, $r=2^{v_2(n)}$. The first equation reads

$$
 h^n(1+y^{n-1}d^2+\delta y^2c^2)=1\quad\text{in }P.
$$

The $y^{n-1}$ coefficient forces $d_0=0$ because $h^n$ is a square and $n-1$ is odd. Then $y^{n-1}d^2=0$ in $P$. For $n>2$ it remains to impose $h^n=1$. With $h_0$ fixed this is equivalent to $(h-h_0)^r=0$ in $P$ by the invertibility of $m$ in $k$. The coefficients of $x^j,y^j$ in $h$ for $1\le j<m$ must vanish. At $j=m$ their sum must vanish because $x^n=y^n$ in $P$. This costs $2m$ conditions including $h_0$. For $n=2$ the same count holds, with $h_0=1$ and the sum of the coefficients of $x,y$ equal to $c_0$ instead of zero. Finally $n-1$ is odd, so (4) determines $b$ in $Q$. Thus $S=2n+1+2m+2n$.

In every case, for fixed admissible scalar parts the reduced parameter space is an affine space. The calculations solve for coefficients by polynomial operations, and lifts along surjective linear maps can be made with arbitrary free kernel coordinates. By the product projection in Section 4 the corresponding locus of automorphisms is geometrically irreducible. Distinct scalar parts separate the components. Each fiber over an admissible $\lambda$ defined over $\mathbb F_q$ has $q^{2L-S}$ points by dividing the parameter count by the size of the affine fiber of that projection. The scalar equation has $\gcd(q-1,n(n-1))$ solutions in $\mathbb F_q^\times$, proving the order formula.

## 6. Tangent dimensions in the exceptional characteristics

For odd $p$ dividing $n(n-1)$, first restrict $J$ to the linear subspace (2). Its image there lies in $(H)\oplus(T)$ by Section 4. In the parameters of (4), at $(h,b,c,d)=(1,1,0,0)$ and with tangent variables $a,b',c',d'$, the map to $P\oplus Q$ is

$$
 \big(n a+n x^{n-1} c'+2x d',\quad
 2n a+(n-1)b'-x^{n-1}c'\big).
 \tag{5}
$$

Here $n\ge3$ since $p$ is an odd exceptional prime. The redundant parameters map surjectively on tangent spaces to (2) by the linear projection description.

If $p\mid n$, (5) has image $xP\oplus Q$ of dimension $3n$. The omitted $n+1$ inputs $(0,x^i)$ for $0\le i\le n$ contribute independent first-row pivots outside $(H)$ as in Section 2. The $n$ omitted inputs $(y^j,0)$ have first row zero and second rows
$(x^{2n}-y^{n+1})y^j$, $0\le j<n$, independent modulo $(T)$ by the basis (use $x^{2n},x^{2n}y$ first, then $y^{n+1+j}$). This gives $R=5n+1$.

If $p\mid n-1$, the $a$ terms of (5) have rank $3n-1$ and their image is the kernel of $(u,v)\mapsto v-2u$ in $W$. The two remaining terms span precisely $xW$ after this projection, since the $d'$ term gives $-4xd'$ and the $c'$ term lies in $xW$. Thus the restricted rank is $4n-2$. All $2n+1$ omitted columns have the independent pivots of Section 2, giving $R=6n-1$.

For $p=2$ return to $J$ on the whole space. Put $e=x^{2n}-y^{n+1}$, so $xe=0$. The ideal $(e)$ has basis $e,ey,\ldots,ey^{n+1}$. The first two vectors have distinct $x^{2n},x^{2n}y$ terms. For $j\ge2$ the vector $ey^j$ is $-y^{n+1+j}$ with a single correction $+s$ at $j=2$.

* If $n$ is odd, $J(u,v)=(x^{n-1}y^2u-y^{n+1}v,eu)$. The second projection has rank $n+2$. Its kernel in the input has $u\in(x)$ since $\dim A/(x)=n+2$. On this kernel the first projection has image $(y^{n+1})$, of dimension $3n$ by the basis. Thus $R=4n+2$.
* If $n$ is even, $J(u,v)=(0,eu-xy^n v)$. The ideal $(xy^n)$ has dimension $3n$ with basis $x^iy^j$ for $1\le i<n$, $n\le j\le n+2$, together with $y^{2n},y^{2n+1},y^{2n+2}$. Modulo this ideal the two initial vectors $e,ey$ survive independently, and for $2\le j\le n+1$ precisely those with $j\le n-2$ survive. This gives $R=3n+2+\max(n-3,0)$ as stated.

The difference $S-R$ is positive in every exceptional case. Since $\operatorname{Lie}\mathcal G=\operatorname{Der}_k(A)$ by the dual-number calculation, this proves the failure of smoothness and completes Theorem 3.

## Scope and checks

The geometric classification concerns the fixed algebra $A_n$ and projective equivalence in the ambient projective space. It makes no assertion about abstract isomorphism of the underlying varieties. The positive-characteristic results concern automorphisms and derivations of the algebras. The argument with exponentials and complementary hyperplanes is confined to characteristic zero.

Run `python3 check_avdeev_zaitseva.py` with Python 3.10 or later. It checks the original three-relation Jacobian by sparse elimination for $2\le n\le30$ over $\mathbb Q$ and every prime field through $31$. It also verifies the four product expansions of Section 4 for $2\le n\le100$ with independent indeterminates $c,d$, both over $\mathbb Z$ for $\nu=n+1$ and over $\mathbb F_2$ for $\nu=n$.

There is a separate check of the order formula over prime fields. Starting with arbitrary $X,Y\in\mathfrak m$, the script imposes the three defining relations and requires the linear determinant raised to $p-1$ to equal one. It counts solutions by linear elimination and branching on individual coefficients without using (3) or (4). The ranges are $2\le n\le11$ over $\mathbb F_2$, $2\le n\le10$ over $\mathbb F_3$ and $2\le n\le6$ over $\mathbb F_5$. These tests are finite and do not certify the orbit argument or the general dimension formulas.

## References

* R. Avdeev and Y. Zaitseva, [*An infinite series of Gorenstein local algebras failing the affine homogeneity property*](https://arxiv.org/abs/2604.04793v2), [Mediterranean Journal of Mathematics 23 (2026), article 224](https://doi.org/10.1007/s00009-026-03205-0). Numbering and page references above refer to version 2.
* I. Arzhantsev and Y. Zaitseva, [*Equivariant completions of affine spaces*](https://arxiv.org/abs/2008.09828), [Russian Mathematical Surveys 77 (2022), 571–650](https://www.mathnet.ru/eng/rm10046). See §2, especially the correspondence and uniqueness theorems cited in Section 3.
