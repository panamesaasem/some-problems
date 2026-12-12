# Unique addition from the missing bracket values

Let $R$ be a finite-dimensional Lie algebra over an algebraically closed field $k$. We ask when every bracket-preserving bijection from $R$ to an arbitrary Lie ring preserves addition. This is the UA property in [Arzhantsev, *Uniqueness of addition in Lie algebras revisited*, pp. 180–182](https://hrcak.srce.hr/file/485508#page=2).

The [general criterion](criterion.md) uses additive subgroups of a vector space. Over an infinite field these need not be vector subspaces. In the cases below one can discard that search altogether. All statements concern **bijections**. The target need not be a Lie algebra over $k$.

Put $Z=Z(R)$, $H=R/Z$, $B=\{[x,y]:x,y\in R\}$, and $M=R\setminus B$. Consider the condition
$$
 \boxed{\quad\text{Each coset of }Z\text{ contains at most one point of }M.\quad}
 \tag{1}
$$
This is a test on the bracket of $R$ alone. The following are working results.

* If $\dim Z\ne1$, then $R$ is UA exactly when (1) holds, in **every characteristic**. The same equivalence holds whenever $\operatorname{codim}_R\overline M\ge2$.
* Suppose $\dim Z=1$ and $\operatorname{char} k=0$. Then the same equivalence holds if **any one** of the following conditions is satisfied.
  * The space $P$ below has dimension at most three. In particular it suffices that $\dim H^2(H,k)\le3$ with trivial coefficients.
  * The differences of bracket symbols over equal points of $H$ are Zariski dense in $P$.
  * The solvable radical has nilpotency class at most two. Section 6 gives a more general condition on the lower central series.

The direction UA implies (1) is immediate for a nonzero algebra over an infinite field. If two elements in a central coset are missing, their transposition preserves every bracket and fails to preserve addition. For the zero algebra the result is immediate. The substantive issue is sufficiency. A bracket-preserving bijection need not be a regular map.

## 1. The exterior square and the additive subgroup

Assume (1) and $Z\ne0$. Let $b:H\times H\to R$ be the bracket of lifts and $\bar b$ its projection to $H$. Every coset is filled except possibly at one point. Hence $\bar b$ is onto, and $b$ has dense image. Also $R$ is perfect since differences of brackets in a single coset fill $Z$.

We recall the notation of [the criterion, Sections 2–5 and 7](criterion.md). Set
$$
 E=\bigwedge_k^2 H/(J+D_R),\qquad \sigma(x,y)=\text{class of }x\wedge y.
$$
Here $J$ is spanned by the Jacobi expressions $[x,y]\wedge z+[y,z]\wedge x+[z,x]\wedge y$, and $D_R$ by differences $x\wedge y-u\wedge v$ for which $b(x,y)=b(u,v)$. Let
$$
 L:E\to R,\quad \sigma(x,y)\mapsto b(x,y),\qquad
 q:E\to H,\quad q=\operatorname{pr}_H L,\qquad
 P=\ker q,\qquad N_0=\ker L.
$$
For $t\in H$ write $\Sigma_t=\{\sigma(x,y):\bar b(x,y)=t\}$. By definition $L$ identifies $\Sigma_t$ with the brackets in the corresponding coset. The space $P$ is a quotient of the second Lie homology of $H$ with trivial coefficients, since the Jacobi expressions are the boundaries in degree two.

An additive subgroup $N\subset P$ is admissible if in each fiber over $t$ the map $\Sigma_t\to (E/N)_t$ is injective and misses the same number of points as $B$ does in that coset. As $k$ is infinite and $Z\ne0$, Case A of the criterion applies. The UA property is equivalent to uniqueness of $N_0$ among these subgroups.

## 2. Missing sets of codimension at least two

We first record a rational descent fact. For a dominant bilinear map $\beta:U\times V\to W$ of finite-dimensional spaces over $k$, a bilinear function $h$ constant on the fibers is a rational function $f$ of $\beta$ on a dense open set. Indeed $\beta$ is generically separable by the [critical-value lemma](central-maps.md). The tensor argument in Section 1 of that note only needs dominance up to the rational descent step. Explicitly, $h\otimes1-1\otimes h$ vanishes on all closed points of the fiber product, hence is nilpotent. It becomes zero in
$$
 k(U\times V)\otimes_{k(W)} k(U\times V)
$$
by separability. The equality there implies $h\in k(W)$ by applying linear functionals on the first factor over $k(W)$.

Write $f=A/B_0$ in reduced form. The polynomial identity
$$
 B_0(\beta)h=A(\beta)
$$
holds everywhere. If the complement of the image has closure of codimension at least two, a dense subset of every irreducible divisor of $W$ lies in the image. Each irreducible factor of $B_0$ would therefore divide $A$. Thus $f$ is polynomial and homogeneous of degree one by scaling one argument of $\beta$. In particular it is linear.

Apply this to $b$ and each linear coordinate of $\sigma$. If $\operatorname{codim}_R\overline M\ge2$, each coordinate factors linearly through $b$. Since the symbols span $E$, this gives $N_0=0$ and $L:E\to R$ is an isomorphism. No nonzero subgroup of $P$ can satisfy the injection test, as differences of elements of each central coset of brackets fill $Z$.

The missing set $M$ is constructible by Chevalley's theorem. By (1) its projection to $H$ has fibers of size at most one, so $\dim\overline M\le\dim H$. Thus the codimension hypothesis follows from $\dim Z\ge2$. For $Z=0$ the [centerless theorem](centerless.md) applies directly.

## 3. A central line and its secants

For the rest of the note take $\dim Z=1$ and $\operatorname{char}k=0$. Choose $0\ne c\in Z$ and linear coordinates $R=H\oplus kc$. Every element of $Z$ is a bracket, since there is a nonzero one by (1) and the set of brackets is stable under scaling. Thus $\Sigma_0=kC$ for the unique symbol $C$ over $c$. Indeed the symbol over $ac$ is $aC$ for every $a\in k$.

An admissible $N$ necessarily gives
$$
 P=kC\oplus N\quad\text{as additive groups}.
 \tag{2}
$$
This follows by applying the bijection test at $t=0$. Define the constructible cone
$$
 \mathcal D=\bigcup_{t\in H}(\Sigma_t-\Sigma_t)\subseteq P .
$$
It is constructible by projecting pairs of symbols with equal image in $H$. We have $\mathcal D\cap N=\{0\}$ by injectivity.

**If $\mathcal D$ is dense, every admissible $N$ is $k$-linear.** Indeed $\mathcal D\setminus\{0\}$ then contains a nonempty open subset of $P$, so the closure of $N$ is proper. This closure is a vector subspace. It is an additive algebraic subgroup, and the integral multiples of each nonzero point are dense in its line in characteristic zero. By (2) a proper vector subspace containing $N$ must be a hyperplane complementary to $kC$. Every element of this hyperplane has zero $kC$ component in (2), so it already belongs to $N$.

## 4. No other linear subgroup works

The following argument allows arbitrary $\dim P$. Suppose $N$ is an admissible $k$-subspace. By (2) we can identify $E/N$ with $H\oplus k$ over $H$, sending $C$ to $(0,1)$. Write $u$ for the last coordinate of the resulting linear map on $E$. Use $z$ for the last coordinate of $L$, so $L=(q,z)$ and $z(C)=1$.

On each $\Sigma_t$ both $z$ and $u$ are injective, with cofinite images. Rational descent applied to $u\circ\sigma$ and $b$ gives a homogeneous degree-one rational function $u=f(t,z)$ on the bracket symbols. The formula holds at **every** symbol where its denominator is nonzero, by the polynomial identity in Section 2.

Over $k(H)$ this function has degree one in $z$ as a rational map of the projective line. In fact for general $t$ the degree is unchanged by specialization, by coprimality and the resultant. A constant is impossible by injectivity. In characteristic zero, a rational function of degree greater than one has multiple distinct preimages of a general value, even after deleting finitely many points from its domain. Hence the degree must be one.

There is consequently an identity on all symbols
$$
 D(t)zu+A(t)z+B_1(t)u+F(t)=0,\qquad
 \Delta=A B_1-D F\ne0
 \tag{3}
$$
where the coefficients have no common nonconstant factor. The identity can be taken homogeneous. Indeed the graph is a cone and its irreducible equation comes from the reduced numerator and denominator of $f$. Thus for some $d\ge0$ the nonzero coefficients $D,A,B_1,F$ have degrees $d-1,d,d,d+1$ respectively.

Suppose $\Delta(t)=0$. If $D(t)\ne0$, equation (3) becomes
$$
 (D(t)z+B_1(t))(D(t)u+A(t))=0 .
$$
Each factor can vanish at at most one symbol in $\Sigma_t$, an impossibility. If $D(t)=0$, then $A(t)B_1(t)=0$, and the infinitely many distinct values of both $z$ and $u$ force all four coefficients to vanish. Consequently any irreducible divisor of $\Delta$ divides every coefficient. This contradicts primitivity. Hence $\Delta$ is a nonzero constant. Its degree $2d$ is zero, so $D=0$, $A,B_1$ are nonzero constants and $F$ is linear.

The relation now holds linearly on all of $E$ since the symbols span it. At $C$ it gives $A+B_1=0$. Thus $u=z$ on $P$ and $N=N_0$. This proves sufficiency under the density hypothesis in Section 3.

## 5. Why dimension three suffices

Choose a linear splitting of $q$ and read each symbol in $\Sigma_t$ as a point of the affine space with translation space $P$. By Section 2 applied coordinatewise there is a rational parametrization $\gamma(t,z)$ of these points for general $t,z$, since the symbols are constant on the fibers of $b$. We use only the rational descent part, so no codimension bound is needed. The parameter $z$ can be read off linearly after choosing the splitting inside $\ker z$. For general $t$ this parametrization describes all but finitely many points of $\Sigma_t$.

Two observations control the directions of its secants.

**Spanning.** The differences $\gamma(t,z)-\gamma(t,z')$ for general $t,z,z'$ span $P$. Otherwise choose a nonzero functional on $P$ annihilating them and extend it linearly to $E$. Its value on the generic symbol depends rationally on $t$ alone. The bracket $\bar b$ is onto, so the denominator argument of Section 2 with $\beta=\bar b$ makes this function linear. The resulting equality holds on every pair by density, and thus on all of $E$. This contradicts nonvanishing on $P$.

**Affine lines.** If the generic curve in $z$ is a line then $\dim P=1$. Indeed the coordinate $z$ is linear on the ambient space and nonconstant on the curve, so every coordinate of $\gamma$ is affine in $z$ over $k(H)$. A reduced denominator for such a coordinate is a polynomial in $t$ alone. On each irreducible component of its zero set the numerator would vanish for all covered $z$, hence identically in $z$ by (1). Thus no denominator remains. Homogeneity gives linearity in $(t,z)$, and the symbols span $E$, so $L$ is an isomorphism.

If $\dim P=1$, the line $kC$ already fills $P$. For $\dim P=2$ or $3$, consider the closure in $\mathbb P(P)$ of the directions of the general differences above. It is irreducible as the closure of a rational image. By spanning it lies in no proper projective linear subspace. This suffices when $\dim P=2$.

Let $\dim P=3$. For fixed general $t$ the curve is not a line. If it is planar, its secant directions are dense in the projective line of directions of its plane. Our irreducible closure then contains a line and cannot itself be just that line, so it is the full plane. If the curve is not planar, its secant directions are dense in the projective plane already for that $t$. To check this last fact, write $\gamma(z)=\gamma(t,z)$. Failure of density would force the differential of the direction map to have rank at most one, so
$$
 \det\big(\gamma'(z),\gamma'(w),\gamma(w)-\gamma(z)\big)=0 .
$$
Fix a general $z$ and project along $\gamma'(z)$. The projected vector $\gamma(w)-\gamma(z)$ and its derivative are proportional. In characteristic zero their coordinate ratio is therefore constant wherever defined. The projected curve lies on a line, contradicting nonplanarity of the original curve.

In each case the cone $\mathcal D$ is dense in $P$. This proves the claimed dimension bound, including the cohomological version by duality of homology and cohomology in finite dimension.

## 6. A condition on the radical

Continue to assume (1), a one-dimensional center and characteristic zero. Write $R=\mathfrak s\ltimes\mathfrak n$ with solvable radical $\mathfrak n$. By perfectness this radical is nilpotent, using the standard characteristic-zero inclusion $[R,\mathfrak n]\subseteq\operatorname{nilrad}(R)$. Write $\mathfrak n^1=\mathfrak n$, $\mathfrak n^{i+1}=[\mathfrak n,\mathfrak n^i]$. The first layer $\mathfrak n/\mathfrak n^2$ has no trivial $\mathfrak s$-summand, again by perfectness. Hence $c\in\mathfrak n^\ell\setminus\mathfrak n^{\ell+1}$ for some $\ell\ge2$.

**Claim.** If $(\mathfrak n^\ell)^{\mathfrak s}=kc$, then $R$ is UA. In particular this applies when the radical has class two, since its second layer commutes with the whole radical.

Choose $\mathfrak s$-stable complements $V_i$ of $\mathfrak n^{i+1}$ in $\mathfrak n^i$, with $c\in V_\ell$, and project $V_\ell$ equivariantly onto $kc$. The induced scalar pairing
$$
 \omega:V_1\times V_{\ell-1}\longrightarrow k
$$
from bracketing is nonzero, since $[\mathfrak n,\mathfrak n^{\ell-1}]$ spans $\mathfrak n^\ell$. It is nondegenerate between some pair of dual simple summands, both nontrivial.

Start from a general pair $X+x,Y+y$, where $X,Y\in\mathfrak s$ and $x,y\in\mathfrak n$. We may take $X,Y$ generating $\mathfrak s$. Indeed a regular Cartan element separating the roots and a sum of simple positive and negative root vectors generate by interpolation, and generation is open by the rank of finitely many Lie words. On any nontrivial simple summand $V$, we have $XV+YV=V$, since a functional annihilating this sum is killed by the generated Lie algebra.

Perturb $x,y$ by $\tau u,\tau v$ respectively in the chosen simple summand of $V_{\ell-1}$, subject to $Xv-Yu=0$. Nonzero pairs $(u,v)$ exist by dimension. The outputs in the layers below $\ell$ are unchanged. In the $kc$ coordinate the derivative at $\tau=0$ is
$$
 \omega(x_1,v)-\omega(y_1,u),
$$
where $x_1,y_1$ are the first-layer components. For each fixed generating pair a nonzero choice of $(u,v)$ makes this expression nonzero for general $x_1,y_1$ by the nondegenerate pairing. This condition on the kernel of $(u,v)\mapsto Xv-Yu$ is open by constant rank. The coordinate is a nonconstant polynomial in $\tau$, possibly quadratic for $\ell=2$, so can take every prescribed value over $k$.

Restore the other coordinates of layer $\ell$ by changes in its nontrivial summands, then restore each higher layer in turn. At layer $i$ the change modulo $\mathfrak n^{i+1}$ is $Xv_i-Yu_i$, and no lower layer changes. The hypothesis on invariants ensures that every required correction is available. Thus the whole central coset through a general bracket is filled.

These full cosets have dense constructible image in $H$ because $\bar b$ is onto. The image of $M$ in $H$ therefore has dimension at most $\dim H-1$. By (1) its fibers are finite, so $\operatorname{codim}_R\overline M\ge2$ and Section 2 applies.

## Scope

For the classes above, (1) alone is a first-order field condition on structure constants. A failure is an $x\in R$ and $0\ne c\in Z$ such that neither $x$ nor $x+c$ is a bracket. Thus quantifier elimination over algebraically closed fields applies in fixed dimension. The [twenty-dimensional example](missing-example.md) shows that the condition can hold even when some elements are missing.

[Differentiating bracket symbols](differentiating-symbols.md) gives further sufficient tests in characteristic zero for radicals of arbitrary nilpotency class, including a secant criterion organized by dual pairs of simple modules.

The remaining case in characteristic zero requires particular care. A counterexample to sufficiency of (1) would have a one-dimensional center, a divisorial closure of the missing set, $\dim P\ge4$, nondense $\mathcal D$, and an admissible subgroup which is not a $k$-subspace. The arguments here do not decide whether such a counterexample exists.
