# A polynomial change of variables for a Koras–Russell slice

Consider the fourfold algebra over $\mathbb C$ with generators $p,s,u,f,j$ and relation

$$x^2f-(1+2sx)j-p^2j^2-pu=0,\qquad x=s^2+u^3+p^2 f.$$

Here $x$ abbreviates a polynomial in the generators. This is the presentation in [*An explicit failure of complex affine-space cancellation*](https://github.com/openai/math/tree/main/preprints/An-explicit-failure-of-complex-affine-space-cancellation-September-23-2026). The following calculation identifies the hypersurface section $p+x=0$.

After substituting $p=-x$, change variables to $S=s+xj$ and $Y=f+j^2-2S(1+u)$, and write $q=S^2+u^3$. Subtract the defining relation for $x$ from the other equation to obtain $j=x(1+u)-q$. Substitution now gives

$$x-(1+2Sx)q-x^2Y=0.$$

The inverse formulas $s=S-xj$ and $f=Y-j^2+2S(1+u)$ are polynomial. It remains to remove the factor $1+2Sx$ without dividing by it.

On the $(S,u)$-plane consider the sum of four shears

$$\delta=\tfrac12(S+u)^2(\partial_S-\partial_u)+\tfrac12(S-u)^2(\partial_S+\partial_u)-u^2\partial_S+4u^3\partial_S.$$

Writing their derivations as $D_i$, each fixes its coefficient, hence $\exp(xD_i)$ is a polynomial automorphism fixing $x$. Direct differentiation gives $\delta=(S^2+4u^3)\partial_S-2Su\partial_u$ and $\delta(q)=2Sq$. Compose the four shears in the displayed order to obtain $\Phi$. Since each is the identity modulo $x$, their linear terms add. Therefore $\Phi(q)=q+2xSq+x^2R$ with $R$ polynomial in $x,S,u$. Extend $\Phi$ by $Y\mapsto Y-R$. This automorphism sends $x-q-x^2Y$ to the equation of the slice. Its inverse on $Y$ is $Y\mapsto Y+\Phi^{-1}(R)$.

With $y=-Y$, $z=\sqrt{-1}S$ and $t=-u$, the resulting equation is $x+x^2y+z^2+t^3=0$. The section is thus the Koras–Russell cubic by polynomial maps in both directions. Whether its cylinder is affine four-space requires a separate set of four global coordinates and an inverse.
