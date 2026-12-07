# Projective bundles on the Plücker quadric

Let $Y=\mathrm{Gr}(2,4)\simeq Q^4\subset\mathbb P^5$ over $\mathbb C$, $L=\mathcal O_Y(n)$ with $n\ge1$, and $X=\mathbb P_Y(\mathcal O\oplus L)$. Denote by $S$ the infinity section in the compactification of $\operatorname{Tot}(L)$. Put $h=p^*c_1(\mathcal O_Y(1))$. Two calculations use only the projective bundle and the quadric.

## Divisor of the infinitesimal action

On the chart $p_{12}\ne0$ points of $Y$ are graphs of two-by-two matrices. The lower block unitriangular subgroup of $\mathrm{SL}_4$ acts on these matrices by translations. The section $\sigma=p_{12}^n$ of $L$ is invariant under these translations. Translation of a fiber by $s\sigma$ commutes with the four base translations. Together the five parameters give an additive action with open orbit $\mathbb A^5$. Set $E=p^{-1}\{p_{12}=0\}$.

The wedge of the four fields on $Y$ is a section of $-K_Y=\mathcal O_Y(4)$. Its zero divisor is supported on the irreducible hyperplane section $p_{12}=0$, so has multiplicity four. In a fiber coordinate $w$ the vertical field is $\sigma\partial_w$. In the reciprocal coordinate $v=1/w$ it is $-\sigma v^2\partial_v$. Taking the determinant in the relative tangent sequence therefore gives the zero divisor
$$
2S+(n+4)E.
$$
This computes the multiplicity along each component, including the contribution from zeros of the chosen section.

## Cohomology of the tangent bundle

Write $d_j=\binom{j+5}{5}-\binom{j+3}{5}$ for $j\ge0$, interpreting a binomial coefficient as zero when the upper entry is too small. The relative Euler sequence on the projective line bundle gives
$$
p_* T_{X/Y}=\mathcal O_Y\oplus L\oplus L^{-1},\qquad R^i p_* T_{X/Y}=0\quad(i>0).
$$
Indeed, the direct image is the endomorphism bundle of $\mathcal O\oplus L$ modulo scalars. The Euler and normal sequences on the quadric give $h^0(T_Y)=15$ and $H^i(T_Y)=0$ for $i>0$. Surjectivity onto the space of quadratic equations modulo the defining equation follows by differentiating linear changes of coordinates of a nondegenerate quadratic form. All base fields lift by the $\mathrm{SL}_4$-linearization of $L$.

The tangent sequence now gives $h^0(T_X)=16+d_n$ and $H^i(T_X)=0$ for $i>0$ except possibly $i=4$. Restriction from $\mathbb P^5$ and Serre duality using $K_Y=\mathcal O_Y(-4)$ give $h^4(T_X)=d_{n-4}$ for $n\ge4$ and zero otherwise. For example $n=4$ gives $H^1(T_X)=0$ and $h^4(T_X)=1$.
