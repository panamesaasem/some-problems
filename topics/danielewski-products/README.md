# Flexibility of products containing a quadratic Danielewski surface of exponent two

Let the ground field be algebraically closed of characteristic zero. Write

$$D_j=\{(x,y,z)\in\mathbb A^3:x^jy=z^2-1\}.$$

[Gaifullin, Pal and Perepechko, §3.1](https://arxiv.org/pdf/2612.15476#page=5) ask whether a product of at least two such surfaces is flexible when every exponent exceeds one. Their Proposition 3.1 gives flexibility away from the simultaneous zero of the distinguished base coordinates. We prove that **every such product having an exponent two is flexible**. Every other exponent is arbitrary. The case where all exponents are at least three remains open here. A [Vandermonde argument](chart-obstruction.md) shows that the separating invariant used below cannot be extended to those exponents in the same cylinder coordinates with arbitrary polynomial corrections independent of $Z$ and a coefficient of $Z$ in $k[Y,H]$. In particular $D_2\times D_2$ is flexible although neither factor is generically flexible.

The same note [constructs nonlinear separating functions in every exponent](chart-obstruction.md#nonlinear-separators-in-every-exponent) and shows why fixing the resulting function together with $Y$ forces $x$ to stay fixed when $n\ge3$.

## A chart and a function that vanishes on the missing component

Consider $X=D_m\times D_2$ with equations

$$x^my=z^2-1,\qquad u^2v=w^2-1.$$

Delete the divisor $E=\{x=0,z=-1\}$. On this chart write $p=(z-1)/(2x^m)$, so that $z=1+2x^mp$ and $y=4p+4x^mp^2$. The coordinate extends regularly across $x=0,z=1$ by $p=y/(2(z+1))$. We will use the notation

$$s=x^m,\qquad p=(z-1)/(2s),\qquad P=(z+1)/(2s),\qquad p=P-1/s.$$

Here $P=y/(2(z-1))$ near $E$. Thus $X\setminus E$ is $\mathbb A^1_x\times\mathbb A^1_p\times D_2$.

Use the cylinder change of coordinates

$$Z=w+up,\qquad Y=uv+2wp+up^2,\qquad H=wv+3uvp+3wp^2+up^3.$$

They satisfy $uY=Z^2-1$ and $uH=ZY-2p$. These coordinates realize $\mathbb A^1_p\times D_2$ as $D_1\times\mathbb A^1_H$. Indeed the inverse formulas are

$$p=(ZY-uH)/2,\qquad w=Z-up,\qquad v=(w^2-1)/u^2.$$

The last expression is polynomial on the new chart. Since $w=Z(1-uY/2)+u^2H/2$ and $Z^2=1+uY$, one has

$$v=-3Y^2/4+uY^3/4+Z(1-uY/2)H+u^2H^2/4.$$

The formulas are inverse after inverting $u$, hence everywhere.

Define

$$C=Z+2sY+s^2H.$$

This function is regular on all of $X$ and vanishes on $E$. To check this, set

$$Z_P=w+uP,\qquad Y_P=uv+2wP+uP^2,\qquad H_P=wv+3uvP+3wP^2+uP^3.$$

Substitution of $p=P-1/s$ gives

$$Z=Z_P-u/s,\qquad Y=Y_P-2Z_P/s+u/s^2,$$

$$H=H_P-3Y_P/s+3Z_P/s^2-u/s^3.$$

Consequently $C=s^2H_P-sY_P$ on the opposite chart. At $x=u=0,z=1$, on the other hand, $C=w=\pm1$.

## An additive action moving points out of the exceptional locus

On $X\setminus E$ use the triangular derivation

$$\partial x=Y,\qquad \partial Y=\partial H=0,\qquad \partial Z=-2mx^{m-1}(Y+sH)Y,\qquad \partial u=-4mx^{m-1}(Y+sH)Z.$$

It kills $uY-Z^2+1$ and is locally nilpotent by the ordering $Y,H,x,Z,u$. Also

$$
 \partial C=\partial Z+2(Y+sH)\partial s=0,\qquad
 \partial s=mx^{m-1}Y.
$$

The principal open $X_C$ therefore carries this locally nilpotent derivation. Multiplying by $C^N$ for a sufficiently large integer $N$ clears denominators on a finite set of generators of $\mathcal O(X)$. As $\partial C=0$, the resulting derivation is locally nilpotent on $\mathcal O(X)$.

In fact **$N=9$ suffices for every $m\ge1$**. On the chart with coordinate $P$ say that an expression has bound $j$ if multiplying it by $s^j$ makes it regular there. The change of charts gives bounds $1,2,3$ for $Z,Y,H$, respectively. Thus $Y+sH$ has bound $2$, and the displayed derivation gives bounds $2,4,3$ for $\partial x,\partial Z,\partial u$. The inverse formulas give bound $6$ for $\partial p$ from $(Y\partial Z-H\partial u)/2$, hence also for $\partial P=\partial p-\partial s/s^2$ and $\partial w=\partial Z-p\partial u-u\partial p$. Differentiating the polynomial formula for $v$ gives bound $9$ since $\partial Y=\partial H=0$. This accounts for every generator $x,P,u,v,w$ of the second chart, and $C$ is divisible there by $s$.

At a point with $x=u=0,z=1$ and $p\ne0$ this derivation has nonzero $x$-component $C^9 Y=w^9(2wp)$. Its orbit meets $x\ne0$, where flexibility holds by Proposition 3.1 of the cited paper. Hence the original point is flexible. The usual triangular action $\dot z=x^m,\ \dot y=2z$ on the first factor translates $p$ on $x=0,z=1$, and the involution $z\mapsto-z$ exchanges the two components. This covers all points over $x=u=0$ and proves the assertion for two factors.

Every remaining Danielewski surface with squarefree defining polynomial has a flexible cylinder, by the cylinder isomorphism with a surface of exponent one times the affine line. Therefore [Gaifullin, Pal and Perepechko, Corollary 2.6](https://arxiv.org/pdf/2612.15476#page=4) lets us append such factors one at a time. In particular the conclusion holds for any number of quadratic factors as long as one exponent is two.

## Stable flexibility index

The stable flexibility index of $V$ is the least $a\ge0$ for which $V\times\mathbb A^a$ is flexible, with value infinity if no such $a$ exists. For every $m\ge2$,

$$
 \operatorname{sflex}(D_m)=\operatorname{sflex}(D_2)=1,
 \qquad
 \operatorname{sflex}(D_m\times D_2)=0.
$$

Indeed the individual surfaces fail generic flexibility because their Makar-Limanov invariant contains the base coordinate, and their cylinders are flexible, as recalled in [Gaifullin, Pal and Perepechko, §3.1](https://arxiv.org/pdf/2612.15476#page=4). The result above supplies the product equality.

This gives counterexamples among products of surfaces to the final equality in [Isaev, Proposition 4.6, version 1](https://arxiv.org/pdf/2612.02361v1#page=28). The upper bound in that proposition permits index zero. For any number of factors at least two, each of index one, the same drop occurs in the quadratic family as soon as one exponent is two.

There is an independent example already implicit in [Gaifullin, Pal and Perepechko, Proposition 3.4 and Theorem 3.5](https://arxiv.org/pdf/2612.15476#page=6). Their rigid surface $S$ has $S\times\mathbb A^1$ semirigid and $S\times\mathbb A^2$ flexible, so $S$ has index two. In particular their results also answer negatively the stabilization question just before [Isaev’s Definition 4.3](https://arxiv.org/pdf/2612.02361v1#page=28). They prove that $W=S\times\mathbb A^1$ has a flexible square although $W$ has index one.
