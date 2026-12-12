# A sharp obstruction for invariants affine in the cylinder coordinate

Let $k$ be algebraically closed of characteristic zero and let $m\ge1$, $n\ge2$. Consider

$$
X=D_m\times D_n,\qquad x^my=z^2-1,\qquad u^nv=w^2-1 .
$$

The [exponent-two construction](README.md) addresses the flexibility question in [Gaifullin, Pal and Perepechko, §3.1](https://arxiv.org/pdf/2612.15476#page=5) by finding an invariant vanishing on a deleted divisor. We determine what happens to that step for the natural cylinder coordinates of every exponent. The conclusion concerns this particular method. The flexibility question for products with all exponents at least three remains open here.

## The chart

Write $E=\{x=0,z=-1\}$, $s=x^m$, and put

$$
 p=\frac{z-1}{2s},\qquad P=\frac{z+1}{2s},\qquad p=P-1/s .
$$

The chart $X\setminus E$ has coordinates $(x,p)$ and the second surface. The opposite chart has coordinates $(x,P)$ and the second surface. For example $z=1+2sp$ and $y=4p+4sp^2$ on the first chart.

Define

$$
 B_n(Z)=Z\sum_{j=0}^{n-1}\binom{-1/2}{j}(Z^2-1)^j,\qquad
 Z=w+up,\qquad Y=\frac{Z^2-1}{u},\qquad
 H=\frac{2(w-B_n(Z))}{u^n}.
$$

Here $\deg B_n=2n-1$ and $B_n(Z)^2-1$ is divisible by $(Z^2-1)^n$ by the truncated binomial identity. The expression for $Y$ is polynomial since $Z^2-1=u^nv+2uwp+u^2p^2$. Modulo $u^n$ the product $(w-B_n(Z))(w+B_n(Z))$ vanishes and the second factor is a unit, since it is $2w$ modulo $u$ and $w^2\equiv1\bmod u$. This proves regularity of $H$.

Thus the first chart has coordinate ring

$$
R=k[x,Y,H,Z,u]/(uY-Z^2+1).
$$

Indeed $w=B_n(Z)+u^n H/2$, $p=(Z-w)/u$ and $v=(w^2-1)/u^n$ are polynomial in these coordinates by $uY=Z^2-1$ and the same binomial identity. The formulas are inverse on $u\ne0$, hence everywhere.

## The obstruction

**Theorem.** Let $n\ge3$ and consider

$$
 C=A(Y,H)Z+\Phi(x,Y,H),\qquad A\in k[Y,H],\quad \Phi\in k[x,Y,H].
$$

If $C$ is regular at the generic point of $E$, then $A$ and $\Phi(0,Y,H)$ are constants. If $C$ also vanishes on $E$, then both constants are zero. In particular no such function separates $E$ from a point of the component $\{x=0,z=1\}$.

No bounds on the degrees in $x,Y,H$ are assumed. The coefficient of $Z$ is required to be independent of $x$.

### Extracting a weight

Work on $u\ne0$ near $E$. The variables $u,w,T=w+uP$ are independent there, and

$$
 Z=T-u/s,\qquad s=\frac{u}{T-Z},\qquad
 Y=\frac{Z^2-1}{u},\qquad H=\frac{2(w-B_n(Z))}{u^n}.
$$

First keep only the terms in $\Phi$ in which the exponent of $x$ is divisible by $m$. This is averaging under $x\mapsto\zeta x$ for $\zeta^m=1$ with $P,u,w$ fixed. It preserves regularity and vanishing along $E$ and keeps $A$ and $\Phi(0,Y,H)$ unchanged. We can now use powers of $s$.

Separate terms of weight $-W$ for the scaling $(s,u)\mapsto(\lambda s,\lambda u)$ with $T,w$ fixed. Thus $Z$ has weight zero and $Y,H$ have weights $-1,-n$. Regularity and vanishing can be checked separately on weight components, by taking Laurent coefficients in $s$ and then in $u$. We need only $W\ge0$ to detect terms surviving at $x=0$ on the first chart.

Fix an integer $b\ge0$ with $a=W-nb\ge0$. Multiply the component of weight $-W$ by $u^W$ and take its coefficient of $w^b$, keeping $T$ independent. Regularity along $E$ means bounded degree at $Z=\infty$ over $k(T)$, since $s=u/(T-Z)$. Vanishing means strictly negative degree. Extracting the coefficient of $w^b$ preserves either condition since all denominators after substitution are powers of $T-Z$.

The terms which can contribute are listed below. Degree means numerator degree minus denominator degree in $Z$.

| Monomial before substitution | Conditions | Degree after extraction |
| --- | --- | --- |
| $Z Y^{a-nd}H^{b+d}$ | $d\ge0$, $a-nd\ge0$ | $2a+1-d$ |
| $s^jY^{a+j-nd}H^{b+d}$ | $j,d\ge0$, $a+j-nd\ge0$ | $2a+j-d$ |

For example the second row gives a nonzero constant multiple of

$$
 (Z^2-1)^{a+j-nd} B_n(Z)^d (T-Z)^{-j}.
$$

The constant includes $\binom{b+d}{b}$. This calculation uses the full independence of $w$ and $T$ on the opposite chart.

### The leading coefficients

Suppose the largest individual degree in the table among terms present is $L>0$. Terms of degree $L$ have the form

$$
 c\, Z^L (1+O(Z^{-1}))(1-T/Z)^{-j},\qquad c\ne0,
$$

where the first parenthesis is independent of $T$ and $j=0$ for the first row. For $r\ge0$ the coefficient of $T^rZ^{L-r}$ receives contributions only from these terms, each equal to

$$
 c\,p_r(j),\qquad p_0(j)=1,\qquad
 p_r(j)=\frac{j(j+1)\cdots(j+r-1)}{r!}\quad(r\ge1).
$$

Indeed a term of degree $L'<L$ can have $T^r$ only at powers of $Z$ at most $L'-r$. The $p_r$ have successive degrees $r$. Consequently, if at most $L$ distinct indices $j$ occur at degree $L$, regularity forces the sum of the leading constants at **each** such $j$ to be zero. This follows by the Vandermonde determinant using $0\le r<L$. Vanishing gives the same conclusion for at most $L+1$ indices, using also $r=L$.

### Eliminating nonconstant coefficients of Z

Suppose first that the coefficient of $ZY^aH^b$ is nonzero with $a\ge1$, and use $W=a+nb$ in the calculation. Then $L\ge 2a+1$. The first row can contribute at this maximum only through the specified monomial, with $j=0$. In the second row

$$
 j=L-2a+d\ge1,\qquad 0\le d\le\left\lfloor\frac{L-a}{n-1}\right\rfloor .
$$

Thus every index at the maximum occurs just once. The number of indices is at most

$$
 \left\lfloor\frac{L-a}{n-1}\right\rfloor+2\le L
$$

because $n\ge3$, $a\ge1$ and $L\ge 2a+1$. This contradicts regularity. Hence $A$ is a polynomial in $H$ alone.

Now suppose the coefficient of $ZH^b$ is $c\ne0$ for some $b\ge0$. Use $W=nb$ and extract $w^b$, so $a=0$. A maximum $L>1$ could come only from the second row, with at most $\lfloor L/(n-1)\rfloor+1\le L$ distinct indices, each occurring once. This is impossible. At $L=1$ the only possibilities are $ZH^b$ and $sYH^b$, because $0\le d\le\lfloor1/(n-1)\rfloor=0$ in the second row. Since $sY=(Z^2-1)/(T-Z)$ has leading term $-Z$, regularity forces the coefficient of $sYH^b$ to equal $c$.

If $b\ge1$, keep the same weight but now extract $w^{b-1}$. In the table replace $b$ by $b-1$ and take $a=n$. The two terms just identified have degree $2n$. A maximum $L>2n$ could only come from the second row, with distinct indices numbering at most $\lfloor(L-n)/(n-1)\rfloor+1\le L$. Thus the maximum is $2n$. Its second-row terms have $j=d$ with $0\le d\le\lfloor n/(n-1)\rfloor=1$. The first row has only index zero. Consequently $sYH^b$ is the unique contribution at index one, and its leading constant is nonzero. The Vandermonde test contradicts regularity again. This proves that $A$ is constant.

### The remaining restriction at x equal to zero

Since $Z+sY$ is regular at $E$, subtract $A(Z+sY)$ and consider the resulting polynomial in $s,Y,H$. If a monomial $Y^{a_0}H^{b_0}$ of positive weight parameter $W=a_0+nb_0$ occurs at $s=0$, extract $w^0$ and use $a=W$, $b=0$ in the table. The monomial has degree $2a_0+(2n-1)b_0>0$. At the maximum degree $L$ the second row is the only row. Its indices are distinct and their number is at most $\lfloor(L-W)/(n-1)\rfloor+1\le L$. This is impossible, so $\Phi(0,Y,H)$ is constant.

Finally return to the original averaged expression and take $W=b=0$. As above no degree bigger than one can occur. The degree-one terms combine to give $A(Z+sY)$, whose restriction to $E$ is $-AT$. For a second-row term of degree zero we have $j=d$ and $j-nd\ge0$, hence $j=d=0$. Thus the weight-zero restriction is exactly $\Phi(0,Y,H)-AT$. If $C$ vanishes along $E$, both constants vanish. This proves the theorem.

## Rational changes and the scope of the obstruction

Let $F\in k(x,Y,H)$ be arbitrary. If a nonzero multiplier $M\in k(Y,H)$ makes $M(Z+F)$ regular on the first chart, then in fact $M\in k[Y,H]$ and $MF\in k[x,Y,H]$. To see this, invert $Y$ in $R$. Uniqueness of coefficients in the polynomial variable $Z$ gives both coefficients in $k[x,Y,Y^{-1},H]$. If a positive power $Y^e$ is needed to clear their denominators, take $e$ minimal. Reducing $Y^eM(Z+F)$ modulo $Y$ gives zero on both components $Z=1$ and $Z=-1$, so both cleared coefficients are divisible by $Y$, contrary to minimality.

It follows that no rational $F$ admits such a clearing with $M(Z+F)$ regular on $X$ and zero on $E$. This also covers invariant clearing factors drawn from $k(x,Y,H)$ for a derivation fixing $Y,H$ and moving $x$. Indeed on this subfield the derivation is $(\partial x)\,d/dx$, with field of constants $k(Y,H)$ in characteristic zero. The result places no restriction on nonlinear polynomial invariants in $Z$, multipliers involving $Z$, or derivations using other cylinder charts.

## The exponent-two check

For $n=2$ the formula for $H$ gives exactly

$$
 H=\frac{Z^3-3Z+2w}{u^2}=wv+3uvp+3wp^2+up^3 .
$$

Here $C=Z+2sY+s^2H$ works. Indeed, writing $Y_P,H_P$ for the same expressions with $P$ in place of $p$ and $T=w+uP$, one has

$$
 Z=T-u/s,\quad
 Y=Y_P-2T/s+u/s^2,\quad
 H=H_P-3Y_P/s+3T/s^2-u/s^3 .
$$

Thus $C=s^2H_P-sY_P$ is regular and vanishes on $E$, while $C=w=\pm1$ at $x=u=0,z=1$. The extra monomial $s^2H$ has index $j=2$ at degree one for $W=b=0$, precisely where the counting argument for $n\ge3$ excludes it.

## Nonlinear separators in every exponent

The restriction on the dependence on $Z$ is substantive. There is a separator of degree $n-1$ in $Z$ for every $n\ge2$. Here a separator is simply a regular function vanishing on $E$ and nonzero at every point with $x=u=0,z=1$. Invariance under an action moving $x$ is a further requirement.

Let $F$ be the monic polynomial specified by

$$
 F'(Z)=(2n-1)(Z^2-1)^{n-1},\qquad F(0)=0 .
$$

Then $F=F(1)B_n$. Indeed $F(1)\ne0$, since otherwise the odd polynomial $F$ of degree $2n-1$ would have zeros of multiplicity $n$ at both $1$ and $-1$. The two polynomials $F/F(1)$ and $B_n$ agree modulo $(Z-1)^n$ and $(Z+1)^n$ and both have degree at most $2n-1$. In particular

$$
 J=\frac{F(Z)-F(1)w}{u^n}=-\frac{F(1)}2H .
$$

Define

$$
 C_n=s^n J+
 \sum_{j=1}^n
 \frac{\binom{n}{j}}{\binom{2n-1}{j}}\,
 s^{n-j}Y^{n-j}
 \frac{F^{(j)}(Z)}{j!\,(Z^2-1)^{n-j}} .
$$

Each quotient involving $F^{(j)}$ is a polynomial of degree $j-1$ by the formula for $F'$. To check the opposite chart, let $\mathcal F$ be the symmetric polynomial affine in each of $2n-1$ arguments whose diagonal value is $F$. Concretely, replace each monomial $Z^a$ by the elementary symmetric polynomial of degree $a$ divided by $\binom{2n-1}{a}$. Put

$$
 Q(T,Z)=\mathcal F(\underbrace{T,\ldots,T}_{n},
                          \underbrace{Z,\ldots,Z}_{n-1}).
$$

In the expansion of $Q(T,Z)$ in powers of $T-Z$, the coefficient of $(T-Z)^j$ is $\binom{n}{j}F^{(j)}(Z)/(j!\binom{2n-1}{j})$. Indeed, varying all $2n-1$ arguments gives the ordinary Taylor coefficients, and varying just $n$ arguments keeps the indicated fraction of identical contributions by symmetry. Thus, for $u\ne0$,

$$
 C_n=\left(\frac{s}{u}\right)^n\bigl(Q(T,Z)-F(1)w\bigr).
$$

Since $\deg_Z Q\le n-1$ and $Z=T-u/s$, this vanishes to order at least one in $s$ at the generic point of $E$. The first chart already covers the complement of $E$, so normality of the smooth variety $X$ gives global regularity. At $x=u=0,z=1$ the term with $j=n$ gives

$$
 C_n=\frac{(2n-1)(2w)^{n-1}}{n\binom{2n-1}{n}}\ne0 .
$$

For example,

$$
 C_2=Z+2sY+s^2H,\qquad
 C_3=Z^2-\tfrac13+3sZY+3s^2Y^2-\tfrac43s^3H .
$$

These separators alone do not supply a locally nilpotent derivation preserving $C_n$ for $n\ge3$.

## Why a derivation fixing both $Y$ and $C_n$ cannot work

In fact for $n\ge3$, every locally nilpotent derivation of the chart ring $R$ fixing $Y$ and $C_n$ kills $x$. This applies also to a global additive action on $X$ fixing these two rational functions. Indeed the only polar divisor of $Y$ on $X$ is $E$, with order $2m$ as seen from $Z=T-u/s$. Such an action preserves $E$ and hence acts on the affine chart $X\setminus E$.

To prove this claim, write $C_n=-\frac12 F(1)x^{mn}H+P_n(x,Y,Z)$, with $P_n$ the displayed sum. The two functions $Y,C_n$ are algebraically independent, by the nonzero coefficient of $H$ after inverting $xY$. Localize at all nonzero polynomials in them and write $K=k(Y,C_n)$. The localized ring has presentation

$$
 K[x,Z,V]/(x^{mn}V-C_n+P_n(x,Y,Z)),\qquad V=-\tfrac12 F(1)H,
$$

since $u=(Z^2-1)/Y$. The polynomial $C_n-P_n(0,Y,Z)$ has degree $n-1\ge2$ in $Z$, from the $j=n$ term. In particular it has distinct roots over an algebraic closure, since $C_n$ is transcendental over $k(Y)$. Now [Poloni, Theorem 3.1](https://arxiv.org/pdf/0912.3241#page=3) gives that every locally nilpotent derivation over $K$ kills $x$, since $mn\ge2$. The cited result is stated over $\mathbb C$. For a counterexample over any characteristic-zero field one could take the finitely generated subfield over $\mathbb Q$ containing the equation and the coefficients of the images of the three generators. Embedding this field into $\mathbb C$ preserves the defining relation, local nilpotence on the generators and nonvanishing of the image of $x$ by faithful field extension.

A derivation fixing $Y,C_n$ stays locally nilpotent under this localization. The ring $R$ injects into it, proving the claim. In contrast, the degree at $x=0$ drops to one when $n=2$. This identifies a precise limitation of this pair of invariants, leaving actions that move $Y$ or change the invariant available.

## A divisibility constraint even when $Y$ moves

Suppose $\delta$ is any locally nilpotent derivation of the chart fixing $C_n$ with $\delta x\ne0$. Let $d$ be the degree of $x$ along a general additive orbit, equivalently the largest $d$ with $\delta^d x\ne0$. Then

$$
 n-1\ \mid\ d.
$$

In fact let $L=\operatorname{Frac} R=k(x,Y,Z,C_n)$, a purely transcendental presentation since one can solve for $H$ and $u$. Put $P(Z)=P_n(0,Y,Z)$, which is independent of $Y$. The polynomial $P(U)-C_n$ in a new variable $U$ is irreducible of degree $n-1$ over $L$. This follows by viewing $C_n$ as an indeterminate, using the prime graph equation $C_n=P(U)$ and Gauss's lemma.

Start the flow at the generic point. For any irreducible factor of $x(t)=\exp(t\delta)x$ over $L$, let $\tau$ be a root. Evaluation at $\tau$ gives a point of the chart with $x=0$, so $P(Z(\tau))=C_n$. The extension $L(\tau)$ therefore contains a subextension of degree $n-1$. Each factor has degree divisible by $n-1$, proving the claim. In particular for $n\ge3$ we cannot have $\delta^2 x=0$.

For $m\ge2$ this also excludes actions moving $x$ and normalized by $\mu_m$ acting by $x\mapsto\zeta x$ with $Y,H,Z,u$ fixed. Indeed, $\delta x$ cannot vanish identically on the prime divisor $x=0$, since divisibility of $\delta x$ by $x$ contradicts the strict drop of orbit degree under nonzero differentiation. Choose any point of that divisor where the flow is transverse. Its orbit is an affine line, and a primitive $m$-th root acts on the orbit parameter by multiplication by $\zeta$, as follows by differentiating $x(t)$ at zero. Every intersection with the divisor is fixed by this root of unity, so the polynomial $x(t)$ has the single simple root zero and has degree one. Such orbits sweep out a dense subset by transversality, forcing $\delta^2 x=0$.

These restrictions apply to global additive actions preserving $C_n$ as well. The deleted divisor $E$ is an irreducible component of its zero set and is preserved by connectedness.
