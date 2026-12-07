# The Hilbert function does not determine log canonicity

For each socle degree $d\ge5$ the examples below are standard graded Artinian Gorenstein $\mathbb C$-algebras with the **same full Hilbert function**. All their additive hypersurfaces are normal. One algebra gives log canonical hypersurfaces for every socle complement, the other gives a global ambient log canonical threshold strictly below one.

Write $C_d=\mathbb C[z]/(z^{d+1})$, $p=d-1$, $n=d-2$ and $r=d-4$. In the connected sum $\#$ the units and chosen socle generators are identified, and products between distinct maximal ideals vanish. Take

$$A_+=C_d^{\# n},\qquad A_-=\mathbb C[x,y]/(x^{p+1},y^2)\ \#\ C_d^{\# r}.$$

The socle generator of the two-variable block is $s=x^p y$. In each degree $1\le j<d$ this block has basis $x^j,x^{j-1}y$. It can therefore replace two copies of $C_d$ without changing any layer dimension. Both algebras have Hilbert function $(1,n,\ldots,n,1)$ with $d-1$ middle entries and length $2+(d-1)n$. The thresholds of their hypersurfaces are

$$c_+=1,\qquad c_-=\frac3p+\frac rd=1-\frac{d-4}{d(d-1)}.$$

In degree five the common function is $(1,3,3,3,3,1)$, the length is 14 and the thresholds are $1$ and $19/20$.

**Status.** This is a research proof for the displayed families, using the published normality, Newton polyhedron and semicontinuity theorems cited below. The discrepancy arguments apply to all $d\ge5$; the exact value in degree five illustrates the formulas.

## From complements to a local threshold

For a divisor $X$ on a smooth $M$, its ambient log canonical threshold is the infimum of $A_M(E)/\operatorname{ord}_E X$ over divisorial valuations with positive denominator. For normal $X$ in this setting, inversion of adjunction identifies log canonicity of $X$ with the ambient threshold being one. Both algebras are positively graded, so all complements are equivalent by the [orbit dimension argument](README.md). Work with the functional extracting $s$. The top forms on the degree-one generators are respectively $\sum a_i^d$ and $dX^pY+\sum Z_i^d$. Both are squarefree: in the latter case the derivatives in $Y$ and $Z_1$ are coprime. Squarefreeness implies normality by the [normality criterion](https://arxiv.org/abs/2404.18484).

The projective action by multiplication by $\exp(U)$ fixes precisely $[s]$. Indeed $U$ generates the maximal ideal and the commuting nilpotent multiplication operators fix a line precisely when they kill it. Every nonempty closed invariant subset contains a fixed point by the fixed point theorem for connected solvable groups. Thus testing the ambient pair at $[s]$ suffices for every coefficient, by closedness and invariance of the non-log-canonical locus. Write $T$ for the scalar coordinate, $w$ for the vector of all intermediate basis coordinates in the chart centered at $[s]$. Its equation is

$$G=T^{d-1}+\sum_{k=2}^d(-1)^{k-1}T^{d-k}[s](w^k)/k,$$

where $[s]$ extracts the coefficient of $s$.

## The positive example

Keep the two coordinates $a_i,b_i$ of $z_i,z_i^2$ on each branch. Give $T,a_i,b_i$ weights $2,1,0$ respectively, and all omitted coordinates weight greater than $d$. The least weight is $d$. Up to a common nonzero factor its initial form is a sum of power sums $u_i^d+v_i^d$, with $u_i+v_i=-a_i$, $u_iv_i=Tb_i$. This follows by extracting the degree-$d$ coefficient in the logarithm of $1+a_i z/T+b_i z^2/T$. The $T^{d-1}$ term has weight $2(d-1)>d$.

In each branch the exponent vectors $(j,d-2j,j)$ of $T^ja_i^{d-2j}b_i^j$, $0\le j\le\lfloor d/2\rfloor$, form one segment. Each face polynomial uses an endpoint or the whole segment from each participating branch. For the latter, the partial derivatives with respect to the sum and product of the two roots are proportional to $(u_i^d-v_i^d)/(u_i-v_i)$ and $(u_i^{d-1}-v_i^{d-1})/(u_i-v_i)$. They cannot both vanish for nonzero distinct roots. At a repeated nonzero root the first divided difference is nonzero. An endpoint monomial has a nonzero partial in $a_i$ or $b_i$. Since these variables occur in no other branch, this proves Newton nondegeneracy.

Normalize monomial orders to be at least one and call the nonnegative weights of $T,a_i,b_i$ respectively $t,a,b$ in a single branch. Its two endpoint inequalities give $a\ge1/d$ and $a+b\ge 3/d-t$. For even $d$ the second follows by adding $a\ge1/d$ to $b\ge2/d-t$. For odd $d=2m+1$ use $a+m(t+b)\ge1$ and $a\ge1/d$. If $t\ge2/d$, the total weight is at least $(2+n)/d$. If $t\le2/d$ it is at least $t+n(3/d-t)\ge(2+n)/d$. Equality is attained at $t=2/d$, $a=1/d$, $b=0$ on every branch. The Newton formula therefore gives threshold $\min(1,(2+n)/d)=1$ for the initial form at the origin. Lower semicontinuity gives at least that threshold for $G$: divide the weighted rescaling by its least weight power of the parameter and specialize at zero. For nonzero parameter the germ is isomorphic to $G$. The smooth open orbit gives the upper bound one. See [Howald's Newton formula](https://arxiv.org/abs/math/0303203) and [the semicontinuity theorem](https://arxiv.org/abs/math/9910118).

On the full positive equation, give $T$ weight two, every branch head $a_i$ weight one, and the remaining coordinates weight zero. Each surviving $k$-fold product has at least $\max(0,2k-d)$ heads, so its order is at least $2(d-k)+\max(0,2k-d)\ge d$. The pure $a_i^d$ attain $d$. The exceptional divisor has ambient log discrepancy $2+n=d$, hence log discrepancy zero for the pair. Its center is a proper subset of the hypersurface. Consequently $X(A_+,U)$ is log canonical but fails to be klt, and in particular fails to be canonical. [Inversion of adjunction for local complete intersections](https://arxiv.org/abs/math/0301164).

## The negative example

Keep the coordinates $X,Y,V,Z_i$ of $x,y,x^2,z_i$. Give $(T,X,Y,V,Z_i)$ respective weights $(2,1,1,0,1)$ and the other coordinates weight greater than $d$. Up to a common nonzero scalar the least weight part of $G$ is

$$H=Y R_p(X,TV)+\frac1d\sum_i Z_i^d,\qquad
R_p(X,B)=\sum_{j=0}^{\lfloor p/2\rfloor}(-1)^j{p-j\choose j}X^{p-2j}B^j.$$

Indeed a block word contributing to $s$ uses one $y$, $j$ copies of $x^2$ and $p-2j$ copies of $x$. Its logarithm coefficient including multinomial multiplicity gives the displayed binomial coefficient. The pure branch words give $Z_i^d$. On writing $X=u+v$, $B=uv$, one has $R_p=(u^{p+1}-v^{p+1})/(u-v)$. On the torus its zeros are simple in $X^2/B$: they correspond to distinct pairs $\{\zeta,\zeta^{-1}\}$ of $(p+1)$st roots of unity with $\zeta\ne1$, via $X^2/B=2+\zeta+\zeta^{-1}$. The case $\zeta=-1$ contributes only $X=0$, outside the torus. Thus $H$ is Newton nondegenerate on every face. A face containing $Z_i^d$ has a nonzero $Z_i$-derivative, and the block segment alone contributes either a monomial or the smooth torus zero set of $R_p$.

For weights $t,x,y,v,z_i$ write $b=t+v$ and $m=\lfloor p/2\rfloor$. The endpoint constraints are $px+y\ge1$ and $(p-2m)x+mb+y\ge1$, together with $dz_i\ge1$. Multiply the endpoint inequalities by $3/p-1/m$ and $1/m$ respectively. These coefficients are nonnegative for $p\ge4$. Their sum gives $x+b+(3/p)y\ge3/p$. The total weight is therefore at least $3/p+r/d$, attained with $t=2/p,x=1/p,y=v=0,z_i=1/d$. By the Newton formula and the same degeneration, $G$ has threshold at least $\min(1,3/p+r/d)$.

For the opposite inequality one must bound the order of the **full equation**. Give $T,X,Z_i$ weights $2d,d,p$ and every other coordinate zero. A $k$-fold word in the block has at most one degree-one $y$ and all non-head factors have internal degree at least two. It must therefore have at least $\max(0,2k-d-1)$ occurrences of $x$ to survive. Its term has weight at least $2d(d-k)+d\max(0,2k-d-1)\ge pd$. Similarly a surviving pure-branch word has at least $\max(0,2k-d)$ heads, giving weight at least $2d(d-k)+p\max(0,2k-d)\ge pd$. The term $X^pY$ realizes $pd$. Dividing the sum $3d+rp$ of the weights by this order gives the claimed upper bound. Zero weights designate free coordinates along the center of the valuation. This proves the threshold on the full hypersurface and the failure of log canonicity despite the common Hilbert function.
