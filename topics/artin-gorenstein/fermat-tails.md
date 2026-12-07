# A finite test for apolar algebras with a fixed tail

Over $\mathbb C$ fix $e\ge2$ and a polynomial $G(X_1,\ldots,X_e)$ of degree $d\ge2$. Put $X_i^{[q]}=X_i^q/q!$, $F_s=\sum_i X_i^{[s]}+G$ and let $A_s$ be its apolar algebra, the quotient of the differential operator ring $P=\mathbb C[[x_1,\ldots,x_e]]$ by $\operatorname{Ann}F_s$. For $s\ge\max(d+2,2d-2)$ put $\Delta_s=\dim\operatorname{Der}A_s-\ell A_s+1$. The minimum over all these $s$ is attained in **any** set of $2+e\max(d-3,0)$ different allowed degrees. For homogeneous $G$ one degree suffices.

Let $E=\sum_i X_i\partial_i$ and use $P\circ f$ for the span of all derivatives including $f$. Define

$$
L=\langle 1,\ X_i^{[q]}\ (1\le q\le d),\ DG\ (D\text{ a mixed monomial differential operator})\rangle,\quad
V=L+\sum_i X_i L,\quad u=\dim L.
$$

Here mixed means involving at least two variables. Then

$$
\ell A_s=u+e(s-d-1)+1,\qquad
\Delta_s=eu+1-\dim\big(V+P\circ((E-s)G)\big).
$$

**Proof of the dimension formulas.** Put $H=P\circ F_s$, $I=\operatorname{Ann}F_s$ and $T=H+\sum_i X_i H$. The finite-jet apolar pairing gives $I^\perp=H$. The annihilator of $T$ consists exactly of $g\in I$ whose partial derivatives all belong to $I$, because multiplication by $X_i$ is dual to differentiating $g$. Thus the Jacobian map $I\to A_s^e$ has image dimension $\dim T-\dim H$. Its cokernel is $\Omega_{A_s}$. Gorenstein duality identifies the lengths of this module and its dual of derivations. This gives $\Delta_s=e\dim H+1-\dim T$.

Write $L'$ for $L$ using pure powers only up to $d-1$, and $V'=L'+\sum X_iL'$. Then $H$ contains $L'$: the pure derivatives $\partial_i^{s-q}F_s$ with $q\le d-1$ have a correction of degree at most $2d-1-s\le1$, and $1,X_i$ themselves are pure derivatives of orders $s,s-1>d$. Mixed derivatives yield exactly the corresponding $DG$. Complete these generators of $H$ by $h_{iq}=\partial_i^{s-q}F_s$ for $d\le q<s$ and $F_s$. Their distinct pure leading terms and the final Fermat form are independent above degree $d-1$. This gives the length formula.

In $T$ the $e$ products $X_j F_s$ are independent in degree $s+1$ and can be set aside. Project the rest to degrees at least $d+1$. In each degree $d+1\le q\le s$ its image has basis the $e$ pure powers and the $e(e-1)$ monomials $X_i^{[q-1]}X_j$, $i\ne j$, from $X_j h_{i,q-1}$. Each mixed leading monomial occurs once. For $q=s-k<s$ the difference between the two occurrences of a pure leading term is

$$
X_i\partial_i^{k+1}G-(s-k)\partial_i^kG
\equiv\partial_i^k((E-s)G)\pmod{V'} .
$$

The discarded summands contain mixed derivatives. At $q=s$ the single dependence gives $(E-s)G$ itself. The generators projecting to zero belong to $V'$, including the terms of $h_{i,d}$, whose correction has degree at most two. All quadrics lie in $V'$. Mixed derivatives of $(E-s)G$ lie there too by commuting derivatives past $E$. The remaining pure derivatives of order at least $s-d$ have degree at most two. This accounts for the complete kernel, $V'+P\circ((E-s)G)$. Passing from $V'$ to $V$ adds exactly $e^2$ independent monomials in degree $d+1$. Consequently $\dim T=e+e^2(s-d-1)+\dim(V+P\circ((E-s)G))$, as required.

**Number of evaluations.** Modulo $V$ only the identity and the pure derivatives of orders $1$ through $d-3$ can contribute to the last span. Their coordinates form a matrix affine-linear in $s$ with at most $m=1+e\max(d-3,0)$ columns. If its generic rank is positive, a nonzero maximal minor has degree at most $m$. Among any $m+1$ distinct inputs at least one therefore achieves generic rank, the maximum. If the generic rank is zero all inputs have rank zero. For homogeneous $G$, $(E-s)G=(d-s)G$ throughout the range. The resulting test is for one fixed $G$ at a time.

The [rational check](check_fermat_tails.py) compares both formulas with full apolar spaces for 17 choices of degree in four families. Run `python3 check_fermat_tails.py` from this directory. For the cubic tail $XYZ$ in three variables it gives surplus two, and the homogeneous-tail formula extends this value to every $s\ge5$.

## Tails of degree at most four

For every $e\ge2$ and $s\ge6$, an arbitrary tail of degree at most four gives $\dim\operatorname{Der}A_s\ge\ell A_s+e-2$. In the preceding formulas take $d=4$ as an upper bound. Let $L_0$ consist of the constant and all pure powers through degree four, and put $V_0=L_0+\sum_i X_i L_0$. Modulo $L_0$, the only additional elements of $L$ are the mixed quadratic parts of $\partial_i\partial_j G_4$ for $i\ne j$, where $G_4$ is the degree-four part. Write $r$ for the dimension they span. All quadrics are already in $V_0$. New classes of $V$ over $V_0$ thus come only from multiplying those mixed quadrics by variables, modulo the cubics already there. Only squarefree cubic positions are missing. Consequently $b=\dim V/V_0\le\min(er,\binom e3)$.

Put $h=\dim((V+P\circ((E-s)G))/V)$. Only the polynomial itself and its first derivatives can contribute, and the latter have at most $\binom e3-b$ available cubic positions. Thus $h\le 1+\min(e,\binom e3-b)$. Counting $V_0$ in degrees zero through five gives $1,e,\binom{e+1}2,e^2,e^2,e^2$. The dimension formula becomes $\Delta_s=\binom e2+er-b-h$.

For $e\ge5$ use $er-b\ge0$ and $h\le e+1\le\binom{e-1}{2}$. For $2\le e\le4$ and $r\ge1$ use $er-b-h\ge e-1-\binom e3$, which gives $\Delta_s\ge e-1$ in each case. If $r=0$, a quartic monomial other than $X_i^4$ or $X_i^3X_j$ would yield a mixed quadratic under some mixed second derivative. With that derivative fixed, no other input monomial can cancel its coefficient. Thus $G_4$ and its first derivatives belong to $V_0$, leaving at most one class from the cubic part of $(E-s)G$. For $e=2$ even that class vanishes. This again gives $\Delta_s\ge e-1$.
