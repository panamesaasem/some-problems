# A degree obstruction for relative coordinate companions

Fix $\delta\in\{0,1\}$. In $A=\mathbb C[T,X,Y,Z]$ put $P=XZ+Y^2+\delta Y$, $G=TY+XP$, $F=X+TG$, $R=\mathbb C[T,F]$. The relative coordinate question asks whether $A=R[B,C]$ as a polynomial ring. Both attempted companions must have degree at least three in a specific generic coordinate system. Degrees refer throughout to total degree in that system, over $\operatorname{Frac}R$. Background on the two forms is in [Gupta, §7](https://arxiv.org/abs/2208.14736) and [Blanc and Poloni](https://doi.org/10.5802/afst.1724).

Put $H=T^2Z-T(2Y+\delta)P-XP^2$. Direct expansion gives $XH+G^2+\delta TG=T^2P$. From $X=F-TG$, $Y=(G-XP)/T$ and the definition of $H$ one recovers $X,Y,Z$ after inverting $T$. Thus $G,H$ are coordinates on the generic plane.

## All degree-two elements

Write $S=(G-FP)/T=Y-GP$. The elements $1,P,H,GH,H^2,S$ are an $R$-basis for the elements of $A$ of generic degree at most two. Over $R[1/T]$ this follows from $G=TS+FP$ and $G^2=T^2P-FH+TGH-\delta TG$. They give the usual six monomials in $G,H$ of total degree at most two. To remove denominators, reduce at $T=0$ and set $p=FZ+Y^2+\delta Y$. The six reductions are

$$1,\quad p,\quad -Fp^2,\quad -F^2p^3,\quad F^2p^4,\quad Y-Fp^2.$$

These are independent over $\mathbb C[F]$ since $p,Y$ are algebraically independent over $\mathbb C(F)$. Thus a numerator with a minimal positive power of $T$ as denominator gives a contradiction upon reduction.

## Incompatible requirements on two fibers

Take $B$ with respective coefficients $b_0,\ldots,b_5$ in that basis. A coordinate of degree at most two on the generic plane has quadratic homogeneous part of discriminant zero. Otherwise the general level curve has two distinct points at infinity over the algebraic closure, while the polynomial parametrization of an affine-line fiber extends from $\mathbb P^1$ with at most one point left over. The zero quadratic part also satisfies the discriminant condition.

The quadratic coefficients of $B$ in the order $G^2,GH,H^2$ are $(Tb_1-Fb_5)/T^3$, $b_3-(Tb_1-Fb_5)/T^2$ and $b_4$. Vanishing of their discriminant gives

$$(T^2b_3-Tb_1+Fb_5)^2=4Tb_4(Tb_1-Fb_5).$$

Setting $T=0$ forces $T\mid b_5$. At the point $(T,F)=(0,0)$, $B$ therefore reduces to a constant plus a scalar multiple of $Y^2+\delta Y$. Its general level set is either empty or a disjoint pair of lines, excluding a plane coordinate. If $B,C$ constitute a relative coordinate pair, each must be a coordinate in both fibers. Applying the obstruction twice yields the stated lower bound. Higher-degree companions and coordinate changes that move $T$ remain outside this argument.

## A cubic candidate and the fiber that rules it out

Take $\delta=0$, a root $\lambda$ of $5\lambda^2+5\lambda+1=0$ and $l=G+\lambda TH$. Put

$$N=F^2H+Fl^2+(1+2\lambda)Tl^3-T^2l.$$

Expansion using the definitions gives $N\in T^3A$. The polynomial $B=N/T^3$ reduces at $T=0$ to

$$-Y+(3\lambda+2)XP^2+\tfrac{4\lambda+2}{5}X^3P^5,\qquad P=XZ+Y^2.$$

This reduction has the form $B_0=-Y+Xh(X,P)$. It is a coordinate over $\mathbb C[X]$: use $Z'=(P-B_0^2)/X$, a polynomial, so that $P=XZ'+B_0^2$ and $Y=-B_0+Xh(X,P)$. Then $Z=(P-Y^2)/X$ is polynomial in the new coordinates. On $TF\ne0$, keeping $l$ fixed makes $B$ linear in $H$ with invertible coefficient, so $(l,B)$ gives coordinates there as well. However, at $F=0$, $T\ne0$ it becomes $(1+2\lambda)l^3/T^2-l/T$: a general geometric fiber has three components. Neither choice of $\lambda$ gives a global companion. The [symbolic check](check_cubic.py) verifies the low coefficients of $N$ over $\mathbb Q[\lambda]/(5\lambda^2+5\lambda+1)$.
