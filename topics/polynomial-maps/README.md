# Polynomial graph restrictions of a three-dimensional Keller map

Over $\mathbb C$ put $u=1+xy$ and consider Alpöge's polynomial map $F=(A,B,C)$ with

$$A=u^3z+y^2u(4+3xy),\quad B=y+3xu^2z+3xy^2(4+3xy),\quad C=2x-3x^2y-x^3z.$$

It has Jacobian determinant $-2$ and identifies $(0,0,-1/4)$ and $(1,-3/2,13/2)$. The question addressed here is whether restricting $F$ to a coordinate graph and then applying a rank-two affine linear projection could give a noninvertible plane map with constant nonzero Jacobian. For background on the three-dimensional construction see [van den Essen](https://arxiv.org/abs/2609.17795).

**Claim with argument.** Among all three choices of polynomial graph $z=h(x,y)$, $y=h(x,z)$, $x=h(y,z)$, this procedure can have constant nonzero Jacobian only on the plane $x=0$. On that plane the result is an automorphism.

For polynomials $P,Q$ in $s$ with coefficients in $\mathbb C[t]$, write $r,k$ for their degrees and $p,q$ for their leading coefficients. The coefficient of $s^{r+k-1}$ in their Jacobian in $(t,s)$ is $kp'q-rpq'$. We may row-reduce the two target coordinates by constant row operations. Set $m=2-3xy-x^2z$; direct expansion gives

$$x^2A=u+u^2-mu^3,\qquad xB=2+4u-3mu^2,\qquad C=xm.$$

Run [check_keller_map.py](check_keller_map.py) with Python 3 and SymPy to verify these identities, the Jacobian determinant and the explicit collision.

1. On $z=h(x,y)$, the degree $d$ of $m$ in $y$ is positive since the linear coefficient in $y$ equals $-3x$ modulo $x^2$. The respective degrees of $A,B,C$ in $y$ are $d+3,d+2,d$, with leading coefficients $-D,-3D,D$ for $D=x\,\mathrm{lc}_y m$. Two row-reduced coordinates have distinct leading degrees and their Jacobian has leading coefficient proportional to $DD'$, nonzero since $D$ is a nonzero multiple of $x$.
2. On $x=h(y,z)$, suppose first that $h$ has positive $z$-degree $e$ and leading coefficient $L(y)$. All three coordinates have degree $3e+1$ and leading vector $L^3(y^3,3y^2,-1)$. Two independent projections of this vector have nonzero Wronskian after removing $L^3$, so the Jacobian has positive degree. For $x=h(y)\ne0$ the coefficients of $z$ are $h^3(w^3,3w^2,-1)$ where $w=y+1/h$ is nonconstant. The same Wronskian test applies. At $x=0$ the restricted triple is $(z+4y^2,y,0)$ and every projection of nonzero Jacobian restricts to an invertible affine change of its two nonconstant coordinates.
3. On $y=h(x,z)$ with $h=h(x)$ the same test applies to $x^3(w^3,3w^2,-1)$ with $w=h(x)+1/x$. Otherwise write $e=\deg_z h\ge1$, $L=\mathrm{lc}_z h$, $d=\deg_z m$ and $D=x\,\mathrm{lc}_z m$. The leading terms for $A,B,C$ have degrees $d+ie$ and coefficients $c_iDL^i$ for $(i,c_i)=(3,-1),(2,-3),(0,1)$. This also holds if $d=0$ since $m(0,z)=2$ and the remaining $u^2$ term has lower degree. For distinct leading indices the top Jacobian coefficient can vanish only if $D^e/L^d$ is constant, by logarithmic differentiation. If $e>1$, then $d=e$ and $D=-3x^2L$. If $e=1$ and $3L+x\ne0$, then $d=1$ and $D=-x^2(3L+x)$; a constant $D/L=k\ne0$ would require $(3x^2+k)L=-x^3$, impossible at a nonzero root of $3x^2+k$. In the remaining case $e=1,L=-x/3$ we have $d=0$ and $D=x(2-3xh(x,0))$ is nonconstant. In every case the surviving Jacobian term has positive degree.

The obstruction for graphs $z=h(x,y)$ also appears in the published online notes on the three-dimensional example, with a different choice of leading terms. The argument here covers the three coordinate directions. Other embeddings and nonlinear projections are outside its scope. [Polynomial graphs and linear target projections](https://nasqret.github.io/jacobian-counterexample/book/plane-descent-obstructions.html#polynomial-graphs-and-linear-target-projections).
