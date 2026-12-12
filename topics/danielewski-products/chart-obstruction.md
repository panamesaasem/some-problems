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
