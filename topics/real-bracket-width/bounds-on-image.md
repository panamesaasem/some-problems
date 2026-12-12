# A uniform norm bound on the image of the bracket

Let $\mathfrak g$ be a finite-dimensional real semisimple Lie algebra with a Euclidean norm. Write $\mathcal B$ for the image of the Lie bracket. We ask for the estimate of [Glutsyuk, Definition 7.11](https://arxiv.org/pdf/math/0409556#page=40) restricted to elements admitting a single bracket.

**Theorem.** The following conditions are equivalent.

1. There is a constant $C$ such that every $X\in\mathcal B$ has a presentation $X=[A,B]$ with $\|A\|=\|B\|\le C\sqrt{\|X\|}$.
2. The set $\mathcal B$ is closed.
3. Each simple factor has width one or is isomorphic to $\mathfrak{su}(2,1)$.

Indeed, condition 1 implies 2 by extracting convergent subsequences of bounded pairs. The equivalence of 2 and 3 is the [closedness classification](closedness.md). Bounds pass to direct sums by equivalence of norms and reciprocal rescaling of the factors in a bracket. The [width-one estimate](README.md#3-quantitative-single-brackets) therefore leaves just $\mathfrak{su}(2,1)$.

## A bounded system of coordinates

Write $X=iD$, where $D$ is traceless and self-adjoint for the Hermitian form $h$ of signature $(2,1)$. Put $d(v)=h(v,Dv)$. It suffices to find bounded factors locally on the unit sphere, for those elements of the sphere in $\mathcal B$. Compactness then gives a uniform bound. Rescaling and balancing yield condition 1.

Near each point of the sphere choose a fixed nonzero $h$-null vector $e_3$ for which $d(e_3)$ stays away from zero. Such a choice exists. If $d$ vanished on all null vectors, in diagonal coordinates for $h$ it would vanish on every $(u,1)$ with $u\in\mathbb C^2$ of norm one. Comparing $(u,1)$ and $(-u,1)$ shows that the mixed block vanishes, and constancy on the unit sphere forces the first block to be scalar. Thus $d$ would be a multiple of $h$, contradicting trace zero and $D\ne0$.

Divide $D$ by $d(e_3)$, a bounded change of scale with bounded inverse locally. Now $h(e_3,De_3)=1$. Set

$$
 a=\tfrac12 h(De_3,De_3),\qquad e_1=De_3-ae_3.
$$

Then $e_1$ is null with $h(e_1,e_3)=1$. Complete the pair by a positive unit vector $e_2$ in its orthogonal complement. This can be done continuously locally by projecting a fixed vector and normalizing it. In this basis self-adjointness, the last column and the trace give

$$
 H=\begin{pmatrix}0&0&1\\0&1&0\\1&0&0\end{pmatrix},
 \qquad
 D=\begin{pmatrix}a&0&1\\ c&-2a&0\\ b&\bar c&a\end{pmatrix},
 \qquad a,b\in\mathbb R,\quad c\in\mathbb C.
$$

The coordinates and both changes of basis are bounded after shrinking the neighborhood. Write $\beta=b-a^2$. The form is now

$$
 d(v)=|v_3+av_1|^2+\beta|v_1|^2-2a|v_2|^2
       +2\operatorname{Re}(c v_1\bar v_2).
$$

Since $X$ is a bracket, $d$ cannot be positive definite by the [unitary criterion](unitary-image.md).

## An explicit pair

For $x,p,r\in\mathbb R$ and $u,z\in\mathbb C$ put

$$
 M(x,p,u,z,r)=
 \begin{pmatrix}
  x+ip & u & 0\\
  z&-2x&\bar u\\
  r&\bar z&x-ip
 \end{pmatrix}.
$$

These matrices are traceless and self-adjoint for $H$. Given auxiliary parameters $x,p\in\mathbb R$, $z\in\mathbb C$, set

$$
 R=M\bigl(x,p,1,z,-2(\operatorname{Re}c+3ax)\bigr),\qquad
 S=M\bigl(-p/6,3x/2,i/2,i(z/2-a),\operatorname{Im}c+ap\bigr).
$$

Direct multiplication gives $[iR,iS]=iD$ whenever

$$
 \beta=-|z-a|^2+2a|3x+ip|^2+
             2\operatorname{Re}\bigl((3x-ip)c\bigr). \tag{1}
$$

In fact $i[R,S]$ agrees with $D$ in every entry except possibly $(3,1)$, where it equals $a^2$ plus the right side of (1). The [interpolation check](check_pair.py) verifies this identity independently. Run `python3 check_pair.py` in this directory. After clearing the denominator six, each entry of the difference has degree at most three in each of the seven real parameters, so vanishing on the four-point grid in every coordinate proves the polynomial identity by successive univariate interpolation.

When $\beta\le0$, take $x=p=0$ and $z=a+\sqrt{-\beta}$. All entries remain bounded.

## Two complementary choices when $\beta>0$

If $a=0$, then $e_2$ itself is a positive unit vector with $d(e_2)=0$, and we use the positive-vector construction below. Assume $a\ne0$. Then

$$
 \Delta=|c|^2+2a\beta\ge0,
$$

since otherwise the displayed form for $d$ would be positive definite by the two-by-two determinant test. Set

$$
 L=|c|+\sqrt{\Delta},\qquad s=\frac{\beta}{L},\qquad t=\frac{2|a|}{L}.
$$

Here $L>0$. We have $st\le1$, because $L^2\ge 2|a|\beta$ using $\Delta\ge0$ for $a<0$ and $\Delta\ge2a\beta$ for $a>0$. Choose a local bound $|a|\le K$ with $K\ge1$.

* If $s\le2\sqrt K$, put $z=a$ and choose $3x+ip$ of modulus $s$ with the phase of $c$ (any phase if $c=0$). Equation (1) holds since $2as^2+2|c|s=\beta$.
* Otherwise $t<1/(2\sqrt K)$. Choose $w$ with $|w|=t$ and $\operatorname{Re}(cw)=\operatorname{sign}(a)|c|t$. Then $v=(w,1,-aw)$ satisfies

$$
 d(v)=\beta t^2-2a+2\operatorname{sign}(a)|c|t=0,\qquad
 h(v,v)=1-2at^2\ge\tfrac12 .
$$

Thus in the second case, and also when $a=0$, we have a positive $d$-null unit vector of bounded Euclidean norm after normalization.

To conclude, the set of positive $h$-unit vectors with this uniform Euclidean bound is compact. Its vectors can be completed to $h$-orthonormal bases with uniformly bounded changes of basis and inverses. Indeed such completions exist continuously near every vector by indefinite Gram–Schmidt starting with a fixed completion at that point, and a finite cover suffices. The construction in [the unitary image theorem](unitary-image.md#from-a-positive-subspace-to-a-bracket) now uses only compact rotations on the remaining coordinates to place $X$ in the image of $\operatorname{ad}A_0$ for a fixed regular semisimple $A_0$ with eigenvalues $0,1,-1$. Applying a fixed linear right inverse on this image gives bounded factors. Undoing all bounded transformations proves the local claim and the theorem.
