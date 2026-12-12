# An obstruction to extending shifted-coordinate actions on Koras–Russell cylinders

[Asok, Dubouloz, Wendt and Wittich, Theorem 2.3.7](https://arxiv.org/pdf/2612.13509v1#page=39) prove flexibility for the cylinder over $x+x^2y+z^2+t^e=0$. One action in their proof fixes a function $v$ determined by replacing $z$ with $z+xw$ and writing $xv+(z+xw)^2+t^e=0$. For $e=3$ see also [Poloni](https://arxiv.org/abs/2609.14090). ADWW [§2.8](https://arxiv.org/pdf/2612.13509v1#page=65) ask about flexibility for the other threefolds of the first kind. A nonflexible cylinder would rule out an isomorphism with affine four-space for that threefold.

The following obstruction concerns the **stabilizers of the shifted functions**. The argument covers arbitrary polynomial shift coefficients subject to the restriction below. It does not settle flexibility or threefold cancellation.

## Statement

Take $n,m,e\ge2$ and $r\ge0$. Work on the smooth complex variety

$$X=\{x+x^ny+z^m+t^e=0\}\times\mathbb A^r,\qquad C=V(x,z,t)\subset X$$

with extra coordinates $w_1,\dots,w_r$. The Koras–Russell case of the first kind has $\gcd(m,e)=1$. No coprimality is needed for the following result.

For $q,p\in\mathcal O(X)$ put

$$v=1+x^{n-1}y-\frac{(z+xq)^m-z^m+(t+xp)^e-t^e}{x}.$$

This is regular by the binomial theorem and $xv+(z+xq)^m+(t+xp)^e=0$. Write $q_0,p_0$ for restrictions to $C$. Every connected algebraic group acting on $X$ and fixing $v$ preserves $C$ in each of these cases.

1. $m,e\ge3$ and both $q_0,p_0$ are nonzero as polynomials.
2. $m\ge3$, $q_0\ne0$ and $p=0$ identically on $X$.
3. The symmetric version of case 2 with $z,m,q$ and $t,e,p$ interchanged.

The condition in case 2 is stronger than $p_0=0$. The argument below does not require the nonzero restrictions to be units at every point of $C$.

More precisely, $C$ is an irreducible component of the singular locus of the reduced fiber $v=1$. At a general point of $C$, the Milnor number of a plane section with $y,w_i$ fixed is

* $(m-2)(e-2)$ in case 1,
* $(m-2)(e\min(n-1,m-1)-1)$ in case 2, and the symmetric number in case 3.

## Proof

At the generic point of $C$ the completed local ring is $K[[z,t]]$ for $K=\mathbb C(y,w_1,\ldots,w_r)$. Indeed $1+nx^{n-1}y$ is a unit there. The identity

$$x(1+x^{n-1}y)=-(z^m+t^e)$$

shows that $x$ has the same weighted initial form as $-z^m-t^e$ for positive weights, taking the **lowest** terms. Put $G=v-1$. We compute a squarefree weighted initial form $G_0$ with an isolated critical point at the origin.

### Two shifts

Use weights $e-1,m-1$ on $z,t$. Both possible terms of lowest weight in $x$ have weight greater than $(m-1)(e-1)$. The terms with at least two shift factors in either binomial expansion have higher weight than its first derivative term. Thus

$$G_0=-m q_0z^{m-1}-e p_0t^{e-1}.$$

The derivatives are nonzero scalar multiples of $z^{m-2}$ and $t^{e-2}$.

### One shift

Let $a=\min(n-1,m-1)$ and give $z,t$ weights $ea,m-1$. Since $ma>m-1$, the initial form of $x$ is $-t^e$. If $n<m$ the weight of $x$ exceeds that of $z$, and

$$G_0=(-t^e)^{n-1}y-mq_0z^{m-1}.$$

If $n\ge m$, then $z$ and $x$ have the same weight. With $T=-t^e$ we get

$$G_0=\mathbf 1_{n=m}\,yT^{m-1}-\frac{(z+Tq_0)^m-z^m}{T}.$$

This binary form in $(z,T)$ has degree $m-1$ and nonzero coefficient at $z^{m-1}$. On setting $z=Tq_0 s$ and dividing by $T^{m-1}$, the equation becomes

$$q_0^m((s+1)^m-s^m)=\mathbf 1_{n=m}\,y.$$

For $n>m$ the $m-1$ solutions are $s=1/(\zeta-1)$ for nontrivial $m$-th roots of unity $\zeta$. For $n=m$ a repeated root would force $y=c q_0^m$ for a constant $c\in\mathbb C$, since all critical values of $(s+1)^m-s^m$ are constants. This is impossible by the order at $y=0$ in $\mathbb C[y,w_1,\ldots,w_r]$. After extension of $K$ the form therefore factors into distinct factors $z-c_i t^e$. It is reduced, and its only critical point is the origin by the weighted Euler identity.

### From the initial form to the singular locus

Let the weights be $u_1,u_2$ and the weighted degree of $G_0$ be $D$. Its two partials have no common factor, hence are a regular sequence. They generate the initial ideal of the Jacobian ideal $(G_z,G_t)$ for the weight filtration. Indeed, cancellation of the lowest terms in $A G_z+B G_t$ is a syzygy of the two initial partials. It is a multiple of their Koszul relation. Subtract the corresponding multiple of $(G_t,-G_z)$ from $(A,B)$ to increase the lowest weight of the two summands. For a nonzero sum this process stops by its actual weight.

The graded quotient thus has Hilbert series

$$\frac{(1-s^{D-u_1})(1-s^{D-u_2})}{(1-s^{u_1})(1-s^{u_2})}.$$

Evaluating at $s=1$ by a limit gives the length $(D/u_1-1)(D/u_2-1)$. In the two cases $D=(m-1)(e-1)$ and $D=ea(m-1)$, respectively. This gives the stated numbers. The same calculation holds on each plane section over the nonempty open subset where the displayed coefficients and discriminants remain nonzero.

In particular the transverse Jacobian ideal has finite colength and $G$ is reduced at the generic point of $C$. Also $G\in I_C^2$, so the whole of $C$ lies in the singular locus of the fiber near that generic point. The derivatives in $z,t$ alone already cut out a zero-dimensional scheme after localization and completion there. Consequently $C$ is a component of the singular locus of the reduced fiber. A connected algebraic group fixing $v$ cannot permute these finitely many components nontrivially. This proves the assertion.

## Consequence for attempts at flexibility

For $m,e\ge3$ the subgroup generated by **all** the additive actions covered above, even with different $q,p$, preserves $C$. So do translations in $w_i$ and the standard triangular actions with derivations

$$x^n\partial_z-mz^{m-1}\partial_y,\qquad x^n\partial_t-et^{e-1}\partial_y.$$

Their combined tangent directions cannot span $T_PX$ at any $P\in C$, where $C$ has codimension two. A proof of flexibility needs an action outside this collection. In the quadratic case $m=2$, $q=w_1$, $p=0$, the transverse linear term is $-2w_1z$, so the fiber is generically smooth along $C$. This explains exactly why the singular-locus obstruction disappears for the shift used in ADWW.
