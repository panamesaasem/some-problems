# When is the real bracket image closed?

**Theorem.** For a finite-dimensional real semisimple Lie algebra the set of single brackets is closed in the Euclidean topology if and only if every simple factor either has width one or is isomorphic to $\mathfrak{su}(2,1)$.

For direct sums the image is the Cartesian product of the images, each containing zero. Width-one factors give the entire algebra. By the [classification](README.md) only three non-tube families remain. We use $e_j,f_j$ for the standard positive and negative basis vectors in signature $(p,q)$, $h$ for the defining Hermitian form, and $d(u,v)=h(u,Dv)$ for $X=iD$ in the algebra. Write $d(v)=d(v,v)$.

**A consequence for norm bounds.** In any case with nonclosed image, no single constant $c$ in [the Solovay–Kitaev bound](README.md#3-quantitative-single-brackets) works even if we only ask for the estimate on elements already known to be brackets. Otherwise, along a convergent sequence of brackets we could choose bounded pairs of factors and pass to a convergent subsequence of pairs. Its limit would represent the limiting element. The [restricted estimate](bounds-on-image.md) does hold for $\mathfrak{su}(2,1)$, completing the equivalence.

## Unitary algebras

Let $p>q$ and $r=p-q$. The [unitary criterion](unitary-image.md) asks for an $h$-positive $r$-plane on which the compression of $D$ has trace zero. The trace on such a plane is the sum of $d(v)$ over any $h$-orthonormal basis.

### The closed case

When $(p,q)=(2,1)$, a missing bracket has $d$ strictly positive or strictly negative on all $h$-positive vectors, by connectedness of this set. After changing sign assume the former. Then $d$ is positive definite.

Indeed, for any $h$-negative unit vector $w$ extend it to an $h$-orthonormal basis $u,v,w$. The trace condition gives $d(w)=d(u)+d(v)>0$. Continuity now gives $d\ge0$ on all vectors. If a nonzero $h$-null vector $z$ were also $d$-null, positive semidefiniteness would give $d(z,\cdot)=0$. Complete $z$ to a null pair $z,z'$ with $h(z,z')=1$ and choose a positive unit vector $u$ orthogonal to that pair. The trace condition in this basis would give

$$
0=\operatorname{tr}D=d(z,z')+d(z',z)+d(u)=d(u)>0.
$$

This proves the claim. Conversely, positive or negative definiteness precludes a positive zero. The missing brackets therefore form two open cones, and the image is closed.

### At least two negative directions

For $q\ge2$ take $D$ diagonal with entries $1$ on all positive coordinates, $1$ on $f_1$, and $-(p+1)/(q-1)$ on the remaining negative coordinates. It has trace zero and $d(v)\ge h(v,v)$ for all vectors. Thus there is no bracket.

For $\epsilon>0$ increase the entry on $f_1$ by $\epsilon$ and decrease that on $f_2$ by $\epsilon$. Put $v_t=\cosh(t)e_1+\sinh(t)f_1$. The positive plane with orthonormal basis $v_t,e_2,\ldots,e_r$ has perturbed trace $r-\epsilon\sinh^2(t)$, which vanishes for a suitable $t$. Thus brackets converge to the missing element.

### One negative direction and $p\ge3$

Set $b=2/(p-1)$ and define the Hermitian form by its quadratic values on $v=(x_1,\ldots,x_p,y)$,

$$
 d(v)=-h(v,v)+(b+1)\sum_{j=2}^p |x_j|^2+|x_1-y|^2 .
$$

It gives a traceless $D$, since $\operatorname{tr}D=-(p+1)+(b+1)(p-1)=0$. For every $h$-unit positive vector we have $d(v)>-1$, because equality would force $v$ to be $h$-null. If also $x_1=0$ then $d(v)\ge b$. Every positive $(p-1)$-plane has at least $p-2$ orthonormal vectors with $x_1=0$. Consequently the trace on the plane is strictly greater than

$$
 (p-2)b-1=\frac{p-3}{p-1}\ge0 .
$$

Again the element is missing. Perturb $d$ by subtracting $\epsilon(|x_2|^2+|y|^2)$, preserving trace zero. On the positive plane spanned by $v_t=\cosh(t)e_1+\sinh(t)f_1$ and $e_2,\ldots,e_{p-1}$ the perturbed trace is

$$
 (p-2)b-1+e^{-2t}-\epsilon\cosh^2(t).
$$

For sufficiently small positive $\epsilon$ it is positive at zero and eventually negative. By the criterion every such perturbation is a bracket.

## Odd quaternionic orthogonal algebras

In the [quaternionic notation](quaternionic-image.md), let $n\ge3$ be odd and

$$
 L=\operatorname{span}_{\mathbb C}\{e_1+f_2,e_2-f_1\}\subset\mathbb C^{2n}.
$$

This plane is $J$-invariant and totally isotropic for $h$. Let $M$ be orthogonal projection onto the complement of $L$ for the standard positive definite inner product. The matrices $M_\epsilon=M-\epsilon I$ are Hermitian and commute with $J$, which is antiunitary. Hence $D_\epsilon=HM_\epsilon$ is $h$-self-adjoint and anticommutes with $J$. Its trace is real by self-adjointness and equals the negative of its conjugate by anticommutation, so $iD_\epsilon\in\mathfrak{so}^*(2n)$.

For $\epsilon=0$ the only zeros of $d$ are in $L$, so the element is missing. For $0<\epsilon<1/2$ test $v_t=\cosh(t)e_1+\sinh(t)f_2$. We have $h(v_t,v_t)=1$, $h(v_t,Jv_t)=0$ and

$$
 v_t^*M_\epsilon v_t=\tfrac12e^{-2t}-\epsilon\cosh(2t).
$$

This vanishes for some $t\ge0$, so $iD_\epsilon$ is a bracket. Thus the image is not closed.

## EIII

For $\mathfrak g=\mathfrak e_{6(-14)}$ use the notation and orbit formula of [the exact image theorem](image.md). We give a point in $\overline{\mathcal B}\setminus\mathcal B$ using only the ordinary root counts from the [classification](README.md).

For a positive noncompact root $\alpha$ put $P_\alpha=JX_\alpha$. The real root triple has compact generator $T_\alpha$ and

$$
 \exp(t\operatorname{ad} X_\alpha)T_\alpha
 =\cosh(2t)T_\alpha-\sinh(2t)P_\alpha.
$$

Put $N_\alpha^\pm=T_\alpha\pm P_\alpha$. Since $Z-\tfrac12 T_\alpha$ commutes with the triple, both $N_\alpha^\pm$ lie in the closure of the positive multiples of the orbit of $Z$, by letting $t\to\mp\infty$ in the formula and rescaling. Every $U=gY$ belongs to the invariant cone $\mathcal C$ constructed in the classification. Hence

$$
 B(U,g' N_\alpha^\pm)\le0\qquad (g'\in G),\qquad B(U,T_\alpha)\le0.
$$

If $B(U,T_\alpha)=0$, then both inequalities at $g'=1$ are equalities. Differentiating at these maxima gives $B(U,[V,N_\alpha^\pm])=0$ for every $V\in\mathfrak g$. By nondegeneracy and invariance, $U$ commutes with both $N_\alpha^\pm$, in particular with $T_\alpha$.

Choose a positive noncompact root $\gamma$ with $\gamma(Y)\ne0$. Such a root exists since otherwise $Y$ would centralize $\mathfrak p$, which generates $\mathfrak g$ by simplicity. Let $\Omega$ be the set of positive noncompact roots orthogonal to $\gamma$, and set

$$
 X=\sum_{\beta\in\Omega}T_\beta .
$$

There are exactly five roots in $\Omega$, and they are linearly independent. Indeed, the 32-dimensional real space $\mathfrak p$ gives 16 positive noncompact roots. Using the Killing form and the orthogonal projection of $Z$ onto $\mathbb R T_\gamma$, we obtain

$$
 2\sum_{\beta\ {\rm positive\ noncompact}}\beta(H_\gamma)
 =-B(Z,T_\gamma)=\tfrac12\cdot48=24 .
$$

The term for $\gamma$ is two. All others are zero or one, since the system is simply laced and the sum of two positive noncompact roots cannot be a root. Thus ten others have value one and five have value zero. No two roots of $\Omega$ can be orthogonal. Otherwise, with $\gamma$ they would give three mutually orthogonal coroot directions, on each of which the projection of $Z$ has squared norm $48/4=12$, contradicting $-B(Z,Z)=32$. With root lengths squared equal to two, the Gram matrix of $\Omega$ therefore has diagonal entries two and off-diagonal entries one. It is positive definite. The corresponding $T_\beta$ span $T_\gamma^\perp\cap\mathfrak t$.

Suppose $X\in\mathcal B$. By the orbit formula $B(X,U)=0$ for some $U=gY$. Each summand is nonpositive, so $U$ is orthogonal to and commutes with every $T_\beta$ for $\beta\in\Omega$. The common centralizer of their span in $\mathfrak g_{\mathbb C}$ is $\mathfrak t_{\mathbb C}$ together with the two root spaces for $\pm\gamma$, since only these roots vanish on that hyperplane. Orthogonality to the hyperplane therefore puts $U$ in the real root triple for $\gamma$.

This is impossible. A nonzero semisimple element of this triple is conjugate over $\mathbb C$ within its root $\mathrm{SL}_2$ to a nonzero multiple of $H_\gamma$. The nonzero eigenvalues of its adjoint action on $\mathfrak g_{\mathbb C}$ have two distinct absolute values, coming from pairings of absolute values one and two. But the [root calculation for $Y$](image.md) gives $\alpha(2Y)/i\in\{-1,0,1\}$ for every root, hence a single nonzero absolute value. Thus $X\notin\mathcal B$.

Finally $Y-cT_\gamma$ centralizes the triple for $c=\gamma(Y)/(2i)\ne0$. Using the same exponential formula, nonzero scalar multiples of orbit elements of $Y$ converge to $N_\gamma^+$. Since $X$ is orthogonal to $T_\gamma$ and $P_\gamma$, it is orthogonal to $N_\gamma^+$. The limiting hyperplane description in [the exact image theorem](image.md) gives $X\in\overline{\mathcal B}$, as required.
