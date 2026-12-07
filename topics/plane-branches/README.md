# The order of tangent vector fields on a family of plane branches

Fix $n\ge4$, set $m=2n-1$, and put $R=\mathbb C[[t^n,t^m+t^{m+2}]]\subset\mathbb C[[t]]$. Every nonzero vector field $a(t)\partial_t$ on the normalization that preserves $R$ has $\operatorname{ord}_t a\ge2n$. At $n=4$ the least order is exactly eight. This gives a family of multiplicity $n$ with an explicit obstruction even at order $n+1$. [Context on logarithmic vector fields and the valuation bound, Proposition 4.4](https://arxiv.org/html/2608.20509v1).

Write $x=t^n$ and $y=t^m+t^{m+2}$. The conjugates of $y$ under $t\mapsto\zeta t$, $\zeta^n=1$, are distinct because $\gcd(m,n)=1$. Their monic characteristic polynomial has coefficients in $\mathbb C[[x]]$ and reduces to $Y^n$ modulo $x$. Weierstrass division expresses each element of $R$ uniquely as $\sum_{j=0}^{n-1}b_j(x)y^j$. The nonzero summands have distinct valuations modulo $n$. The value semigroup is therefore $\langle n,m\rangle$ and its conductor is $(n-1)(m-1)$. In particular all series of that order or higher belong to $R$, by successive cancellation and completeness.

Let $D=a(t)\partial_t$ and $r=\operatorname{ord}_t a$. The orders of $D(x)$ and $D(y)$ are $n+r-1$ and $2n+r-2$. For $r=0$ the first is a gap. For $2\le r<n$ the first lies strictly between $n$ and $m$. For $r=n$ the second is $3n-2$, a gap. For $n+2\le r<2n$ the first lies from $2n+1$ to $3n-2$, all gaps. This leaves $r=1,n+1$.

Scale the leading coefficient of $a$ to one and write $a=t^r(1+\alpha t+\beta t^2+\cdots)$. At $r=1$, subtract $nx$ from $D(x)$. The gaps $n+1,n+2$ force $\alpha=\beta=0$. Now $D(y)-my$ has initial term $2t^{2n+1}$, again a gap. At $r=n+1$, subtract $nx^2$ from $D(x)$. The gaps $2n+1,2n+2$ again force $\alpha=\beta=0$. This time $D(y)-mxy$ has initial term $2t^{3n+1}$, a gap since $n\ge4$.

For $n=4$ take $a=t^8+t^{10}$. Then $D(x)=4xy$ and $D(y)=7y^2+2x^4+2t^{18}$. Here $18$ is the conductor of $\langle4,7\rangle$, so both images belong to $R$. This proves sharpness for this branch.
