# Unique addition without bracket width one over the complex numbers

**Theorem.** Over an algebraically closed field $k$ of characteristic different from two there is a twenty-dimensional indecomposable perfect Lie algebra $R$ with a one-dimensional center such that

* every bracket-preserving bijection from $R$ to any Lie ring is additive,
* some bracket-preserving injection into another Lie algebra is nonadditive,
* the bracket width of $R$ is exactly two.

The closure of the set of elements which are not single brackets has codimension four. Each coset of the center contains at most one such element, and some cosets actually have a missing point.

For the terminology UA and iUA and a finite-field precedent see [Sosnov, *Uniqueness of addition in Schrödinger algebras*, Theorem 1.1 and Proposition 4.4](https://arxiv.org/pdf/2611.16812#page=1). His exceptional example $\mathfrak{sch}_1(\mathbb F_3)$ separates the two properties. Here the separation holds in particular over $\mathbb C$ with nonzero center. We use the [codimension-two criterion](missing-brackets.md) for the positive assertion.

## 1. A nine-dimensional algebra with two central coordinates

Write $U=k^2$, $\delta(u,v)=u_1v_2-u_2v_1$ on column vectors, and $\mathfrak s=\mathfrak{sl}(U)$. Use the vector space
$$
 G=\mathfrak s\oplus U\oplus U\oplus kc\oplus kd .
$$
The Levi algebra acts in the standard way on each $U$ and trivially on $c,d$. The last two lines are central. For $u=(u_1,u_2)$ and $v=(v_1,v_2)$, now with the indices denoting copies of $U$, put
$$
 [u,v]=\delta(u_1,v_1)c+
 \big(\delta(u_1,v_2)+\delta(u_2,v_1)\big)d.
$$
This defines a Lie algebra by invariance of the determinant pairing and centrality of the values. Its center is $kc+kd$ by taking $\mathfrak s$-invariants, and it is perfect since both central directions are brackets.

Consider a desired output
$$
 (X,w_1,w_2,t c+s d).
$$
We determine exactly when it is a single bracket. The equations for the two arguments with Levi entries $A,B$ and vector entries $u_i,v_i$ are
$$
 [A,B]=X,\qquad A v_i-Bu_i=w_i,\qquad
 t=\delta(u_1,v_1),\quad s=\delta(u_1,v_2)+\delta(u_2,v_1).
 \tag{1}
$$

### Zero Levi coordinate

If $X=0$ and $w_1\ne0$, take $A$ invertible traceless and $B=0$. Then $v_i=A^{-1}w_i$. Since $v_1\ne0$ we can first solve for $u_1$ to get $t$, and then for $u_2$ to get $s$. If $w_1=0$, take $A$ nilpotent of rank one with $w_2$ in its image and $B=0$. Choose $0\ne v_1\in\ker A$ and $A v_2=w_2$, then solve for $u_1,u_2$ in the same order. Thus every output with $X=0$ occurs.

### Invertible Levi coordinate

For any $X\ne0$ there is an invertible traceless $A$ orthogonal to $X$ for the trace form. Indeed $X^\perp$ is two-dimensional and cannot be totally isotropic for the nondegenerate three-dimensional form, and $\operatorname{tr}(A^2)=-2\det A$. The centralizer of $A$ in $\mathfrak s$ is its line, so $[A,\mathfrak s]=A^\perp$ and we may choose $[A,B]=X$.

Set $v_i=A^{-1}(w_i+Bu_i)$. With
$$
 f(u)=\delta(u,A^{-1}(w_1+Bu))
$$
the last equations of (1) read
$$
 t=f(u_1),\qquad s=\delta(u_1,A^{-1}w_2)+df_{u_1}(u_2).
 \tag{2}
$$
Write $A^2=aI$. By $AB+BA=\operatorname{tr}(AB)I$ the quadratic part of $f$ is $\delta(u,Xu)/(2a)$. For invertible $X$ this is a nondegenerate binary quadratic form. Over $k$ an affine change of coordinates makes $f$ a constant plus the product of two coordinates. Every level has a point where $df\ne0$, including the level through the critical point. Thus (2) realizes every $t,s$.

### Nonzero nilpotent Levi coordinate

By simultaneous change of basis in $\operatorname{SL}(U)$ we can assume
$$
 X=e=\begin{pmatrix}0&1\\0&0\end{pmatrix}.
$$
Every pair with $[A,B]=e$ lies in $e^\perp$, the trace-zero upper triangular matrices. Any such pair is a basis of that plane and differs from the pair
$$
 A=\operatorname{diag}(1,-1),\qquad B=e/2
$$
by a change of determinant one, since the bracket of a pair transforms by the determinant. Making this change on the two **whole** arguments preserves the output. The fixed pair therefore suffices to test necessity as well as sufficiency.

Write $w_1=(p,q)^t$, $w_2=(r,l)^t$, $u_1=(a,b)^t$. Then
$$
 t=f(a,b)=-qa-pb-b^2/2,\qquad
 s=-la-rb+df_{(a,b)}(u_2).
$$
If $q\ne0$ the differential never vanishes. For $q=0$ it vanishes only at $b=-p$, corresponding to $t=p^2/2$. Every other $t$ is attained with nonzero differential. At the exceptional level $s=-la+rp$ with $a$ free. Thus the missing points are exactly
$$
 \boxed{q=l=0,\qquad t=p^2/2,\qquad s\ne rp.}
 \tag{3}
$$

For fixed $X=e$ the missing set has dimension three, with free parameters $p,r,s$ subject to one inequality. The nonzero nilpotent orbit has dimension two. Hence the missing set in $G$ has dimension five and its closure has codimension four. On a line in direction $c$ at most one point is missing. In the full two-dimensional center of $G$ many points can be missing in one coset. The next step makes precisely $kc$ the center.

## 2. A module that removes one central direction

Let $T=k\oplus U\oplus k$. The formula
$$
 \rho(X,u_1,u_2,tc+sd)(a,v,b)
 =
 \big(\delta(u_1,v)+s b,\ Xv+b u_2,\ 0\big)
$$
defines a representation of $G$. In block matrices the middle diagonal block is $X$. The top right block of a commutator is $\delta(u_1,v_2)-\delta(v_1,u_2)$, precisely the coefficient of $d$. The other two off-diagonal blocks transform by the standard action and its dual, identified by $\delta$. In particular $\rho(c)=0$ and $\rho(d)\ne0$.

Take a second standard space $U'=k^2$ and $\mathfrak s'=\mathfrak{sl}(U')$. With $M=T\otimes U'$ abelian, set
$$
 R=(G\oplus\mathfrak s')\ltimes M,\qquad
 (P,A')\cdot m=(\rho(P)\otimes I+I\otimes A')m .
$$
This has dimension $9+3+8=20$. It is perfect, since the base is perfect and $[\mathfrak s',M]=M$. A central element has no module component by the absence of $\mathfrak s'$-invariants on $M$. Its base component must belong to $kc+kd$ and act trivially on $M$, leaving exactly $kc$.

**Lifting all bracket values.** An element $(Y,X',m)$ of $R$ is a single bracket exactly when $Y$ is a single bracket in $G$. Necessity follows by projection. Conversely write $Y=[P,Q]$ and pick $[A',B']=X'$ with $A'$ invertible, using the trace-form argument above, or $B'=0$ when $X'=0$. Replacing $(A',B')$ by $(\lambda A',\lambda^{-1}B')$ preserves this bracket. For some $\lambda\in k^\times$,
$$
 D_\lambda=\rho(P)\otimes I+I\otimes\lambda A'
$$
is invertible, because its determinant as a polynomial in $\lambda$ has nonzero leading coefficient. Now
$$
 [(P,\lambda A',0),(Q,\lambda^{-1} B',D_\lambda^{-1}m)]
   =(Y,X',m).
$$
Thus the missing set in $R$ is the product of the one in $G$ with an affine space of dimension eleven. It has dimension sixteen. By (3) it meets each coset of the actual center of $R$ in at most one point. The [codimension-two argument](missing-brackets.md) proves UA.

### Indecomposability

The solvable radical $\mathfrak r$ is the preimage of zero under $R\to\mathfrak s\oplus\mathfrak s'$, since this kernel is solvable and both factors of the quotient are simple. A decomposition into two nonzero ideals would have to split the two simple factors between the ideals. Indeed each summand is perfect and cannot be solvable, and its image commutes with the image of the other.

In such a decomposition $\mathfrak r$ is the direct sum of the two radicals. On every simple $R$-module composition factor of $\mathfrak r$ at least one of the two ideals must act trivially. But in the submodule $M$, the filtration induced by the upper block triangular representation on $T$ has middle subquotient $U\otimes U'$, on which the radical acts trivially and both simple factors act nontrivially. It is simple because the standard matrices of each $\mathfrak{sl}_2$ generate the full two-by-two matrix algebra under products and sums. This is a contradiction.

## 3. Exact width and failure for injections

For example take $X=e$, $w_1=w_2=0$, $t=0$, $s=1$ and zero remaining components. The resulting element $y_0$ is missing by (3). Every missing element is a sum of two brackets, since adding a nonzero multiple of $c$ moves it to a bracket and the entire line $kc$ consists of brackets. Therefore the width is two.

Let $kz$ be a new central line. The injection into the direct product $R\oplus kz$ given by
$$
 x\longmapsto x+\mathbf 1_{\{x=y_0\}} z
$$
preserves the bracket since $y_0$ is never a bracket. It is nonadditive, for instance on the two brackets summing to $y_0$. This last argument is the usual missing-bracket obstruction for injections. The point of the construction is that bijections are still forced to be additive.

## 4. Prescribing finite sets of missing points

Here is a variation over $\mathbb C$ illustrating why the threshold of one missing point matters. For each integer $r\ge1$ there is a finite-dimensional perfect Lie algebra with one-dimensional center $kc_*$ such that

* every line parallel to $c_*$ has at most $r$ missing points,
* every subset $F\subset k$ of cardinality at most $r$ occurs as $\{a:y+a c_*\text{ is missing}\}$ for a suitable $y$,
* the missing set still has closure of codimension four.

Take $G^r$, the direct sum of $r$ copies of Section 1, and put $c_*=\sum_i c_i$ for the sum of their first central generators. By Ado's theorem take a faithful finite-dimensional representation of $G^r/kc_*$ and pull it back to a $G^r$-module $T_*$. Apply the construction of Section 2 with $G^r,T_*$ and the same second $\mathfrak{sl}_2$. The proofs of perfectness, the center calculation and the lifting of every bracket value apply verbatim, since the representation has kernel $kc_*$. We do not need indecomposability for this variation.

In $G^r$ a tuple is a bracket if and only if each coordinate is one. Thus the missing set is a finite union of products with a single missing-set constraint, giving codimension four also after lifting. A line in direction $c_*$ has at most one forbidden parameter in each coordinate. To forbid $a_i$, use $(e,0,0,-a_i c_i+d_i)$ in coordinate $i$ and apply (3). Use zero in unused coordinates. This realizes every indicated set. For $r\ge2$ these algebras fail UA by transposing two missing points on one central line. In particular high codimension of the missing set alone does not ensure unique addition.

## Checking the formulas

Run `python3 check_missing_example.py` in this directory with assertions enabled. The [script](check_missing_example.py) checks the structure constants of Section 2 over $\mathbb Q$. It checks the alternating law, all 1,140 triples of distinct basis elements for Jacobi, the derived dimension 20 and the one-dimensional center generated by $c$. It also substitutes all 3,125 tuples $(p,r,a,g,h)\in\{-2,-1,0,1,2\}^5$ into the normalized nilpotent slice with $u_1=(a,-p)$, $u_2=(g,h)$ and $q=l=0$, checking $t=p^2/2$ and $s=rp$. The claims about all field elements and all bijections use the proofs above.
