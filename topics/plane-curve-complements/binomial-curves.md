# Torus domination for binomial plane curves

Work over $\mathbb C$. Fix $d\ge2$ and $0<a<d$ with $\gcd(a,d)=1$. Set $b=d-a$ and $C=\{y^az^b=x^d\}\subset\mathbb P^2$. The complement admits a dominant morphism from an algebraic torus if and only if $\min(a,b)=1$.

If $a=1$, the map $(t,s)\mapsto[t:t^d+s:1]$ embeds the two-dimensional torus as the locus $xz\ne0$ of the complement. Its inverse is $(x/z,y/z-(x/z)^d)$. Interchanging $y$ and $z$ treats $b=1$.

If $a,b\ge2$, the parametrization $[p:q]\mapsto[p^a q^b:p^d:q^d]$ is birational since $\gcd(a,d)=1$. The two coordinate singularities have local equations $y^a=x^d$ and $z^b=x^d$. Both are cusps, and the dense torus contains no further singularity. For a rational plane curve with two cusps the logarithmic Kodaira dimension of its complement is at least one, by the Wakabayashi–Tsunoda bound recalled in [Tono, introduction](https://arxiv.org/abs/1205.1248).

A smooth surface dominated by a torus has logarithmic Kodaira dimension at most zero. Indeed, at a point of differential rank two restrict to a translate of a coordinate two-torus in the independent directions. The restriction is dominant and generically finite. Logarithmic pluricanonical forms pull back injectively. The two-torus has trivial log canonical bundle on its square compactification, so the plurigenera of the target are bounded by one. This rules out domination in the two-cusp case.

A separate rational example is the nodal cubic $F=y^2z-x^2(x+z)$. In coordinates $U=y-x$, $V=y+x$ one has $F=UVz-(V-U)^3/8$. The map

$$
(t,s)\longmapsto [(t-1)/2:(t+1)/2:((t-1)^3/8+s)/t]
$$

embeds a torus in the complement. Here $U=1$, $V=t$ and $F=s$, so the inverse on $UVF\ne0$ is $(V/U,F/U^3)$. These constructions give dense open charts. The classification above concerns domination.
