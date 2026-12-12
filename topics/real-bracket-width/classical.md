# Single brackets in three families of classical real Lie algebras

See the [full classification and proof for EIII](README.md).

For a real semisimple Lie algebra $\mathfrak g$, its **bracket width** is the least $m$ such that every element is a sum of at most $m$ brackets $[A,B]$ with $A,B\in\mathfrak g$. All brackets below are Lie brackets.

**Theorem.** The widths in the three classical families on the list after [Akhiezer, Theorem 1.4, p. 2](https://arxiv.org/pdf/1501.02934#page=2) are as follows.

| Real Lie algebra | Parameters | Width |
| --- | --- | --- |
| $\mathfrak{su}(p,q)$ | $p,q\ge 1$, $p\ne q$ | $2$ |
| $\mathfrak{su}(p,p)$ | $p\ge 1$ | $1$ |
| $\mathfrak{so}^{*}(2n)$ | $n=2m+1$, $m\ge 1$ | $2$ |
| $\mathfrak{so}(p,p+2)$ | $p\ge 1$ | $1$ |

In both rows of width two the complement of the set of single brackets contains a nonempty Euclidean open cone. The proofs of width one give a regular semisimple first factor.

This answers the finite-dimensional real case of the existence question in [Gordeev, Kunyavskii and Plotkin, Question 6.4(ii)](https://arxiv.org/pdf/1808.02303#page=32). The finite-dimensional problem is singled out in [Dubouloz, Kunyavskii and Regeta, Introduction, p. 2](https://arxiv.org/pdf/2102.08674#page=2) and [Sosnov, §3, p. 3](https://arxiv.org/pdf/2611.16812#page=3). Already $\mathfrak{su}(2,1)$ is absolutely simple of real dimension eight and has width two.

## The upper bound and the centralizer test

Write $Z(A)$ for the Lie algebra centralizer of $A$ in $\mathfrak g$. For the Killing form $\kappa$, invariance and nondegeneracy give

$$
[A,\mathfrak g]=Z(A)^\perp .
$$

Here is a short proof of the known bound of two. In the complexification take $A$ regular in a Cartan subalgebra and $B$ a sum of nonzero vectors from all the simple root spaces. Then $Z(A)\cap Z(B)=0$, since the simple roots span the dual of the Cartan subalgebra. This condition is the nonvanishing of some maximal minor of $U\mapsto([A,U],[B,U])$. In a real basis the minor is a real polynomial nonzero at the exhibited complex point, hence nonzero at some real point. For such a real pair,

$$
[A,\mathfrak g]+[B,\mathfrak g]=(Z(A)\cap Z(B))^\perp=\mathfrak g .
$$

For width one we also use the centralizer test with the invariant trace pairing $\operatorname{tr}(UV)$ in the defining matrix representation. It is nondegenerate on the real forms of $\mathfrak{sl}_N$ and $\mathfrak{so}_N$ used below, as one sees after complexification. Thus if $X$ is trace-orthogonal to $Z(A)$, then $X=[A,B]$ for some $B$ in the same real Lie algebra.

## A spectral obstruction

Let $H=\operatorname{diag}(I_p,-I_q)$ and use the usual model

$$
\mathfrak{su}(p,q)=
\{A\in\mathfrak{sl}_{p+q}(\mathbb C)\mid A^*H+HA=0\}.
$$

For a real Lie subalgebra $\mathfrak l\subseteq\mathfrak{su}(p,q)$ define the relatively open cone

$$
\Omega_{\mathfrak l}=\{X\in\mathfrak l\mid -iHX\text{ is positive definite}\}.
$$

**Lemma.** Suppose every $A\in\mathfrak l$ has a purely imaginary eigenvalue, allowing zero. Then no element of $\Omega_{\mathfrak l}$ is a bracket in $\mathfrak l$.

Indeed, take $Av=itv$ with $t\in\mathbb R$ and $v\ne 0$. The relation $A^*H=-HA$ gives $v^*HA=itv^*H$. Thus $v^*H[A,B]v=0$ for every $B$, whereas $-iv^*HXv>0$ for $X\in\Omega_{\mathfrak l}$.

### Unequal signatures

If $p\ne q$, put $C=-iA$ for $A\in\mathfrak{su}(p,q)$. The pencil $H(C-tI)$ is Hermitian for real $t$. For large negative $t$ its inertia is $(p,q)$, and for large positive $t$ it is $(q,p)$. It must be singular somewhere on the real axis. This gives a purely imaginary eigenvalue of $A$.

The cone contains $i\operatorname{diag}(qI_p,-pI_q)$. It even contains diagonal matrices with distinct eigenvalues, by small trace-preserving perturbations. For example,

$$
i\operatorname{diag}(1,2,-3)\in\mathfrak{su}(2,1)
$$

is regular semisimple and has bracket length two.

### The odd quaternionic orthogonal case

Let $p=q=n$, let $J_0=\begin{pmatrix}0&I_n\\-I_n&0\end{pmatrix}$ and set $Jv=J_0\bar v$. We use the realization

$$
\mathfrak{so}^{*}(2n)=
\{A\in\mathfrak{su}(n,n)\mid AJ=JA\}.
$$

This is the algebra of the quaternionic skew-Hermitian form, denoted $\mathfrak u_n^{*}(\mathbb H)$ in Akhiezer's list. To compare with [Bradlow, García-Prada and Gothen, §3.1, equation (3.1)](https://arxiv.org/pdf/1303.1058#page=7), within $\mathfrak{su}(n,n)$ the equation $AJ=JA$ is equivalent to $A^{\mathsf T}S+SA=0$ for $S=HJ_0$. The change of basis

$$
W=\frac{1}{\sqrt{2}}\begin{pmatrix}I_n&iI_n\\ I_n&-iI_n\end{pmatrix}
$$

has $W^{\mathsf T}SW=I_{2n}$ and $W^*HW=iJ_0$, giving precisely the two defining forms there.

Suppose $n$ is odd. For $A$ in this algebra, $C=-iA$ satisfies $C^*=HCH^{-1}$ and $CJ=-JC$. The eigenvalues of $C$ therefore come in conjugate pairs with equal algebraic multiplicities away from the real axis. If none were real, the sum of the generalized eigenspaces in the upper half-plane would have complex dimension $n$. But $J$ takes the generalized $\lambda$-eigenspace to the generalized $-\bar\lambda$-eigenspace, so preserves that sum. An antilinear operator squaring to $-I$ on a complex space of dimension $n$ forces $n$ even, since in coordinates $Jv=M\bar v$ gives $|\det M|^2=(-1)^n$. This contradiction proves the spectral hypothesis of the lemma.

Finally $iH$ commutes with $J$ and belongs to $\Omega_{\mathfrak l}$. This proves the claimed width and the open obstruction for odd $n\ge 3$.

## Equal signatures

Take $X\in\mathfrak{su}(p,p)$ in block form

$$
X=\begin{pmatrix}P&B\\ B^*&Q\end{pmatrix},\qquad
P^*=-P,\quad Q^*=-Q,\quad \operatorname{tr}P+\operatorname{tr}Q=0 .
$$

Independent unitary changes of basis in the two definite summands preserve the Lie algebra. Diagonalize $P$ and $Q$, then apply in each summand the normalized Fourier matrix of order $p$. All its entries have squared modulus $1/p$, so each diagonal entry becomes the mean of the corresponding block. Hence $P_{jj}+Q_{jj}=0$ for every $j$ in these coordinates.

On the plane spanned by the $j$-th positive and $j$-th negative coordinate take

$$
A_j=\begin{pmatrix}0&r_j e^{i\theta_j}\\ r_j e^{-i\theta_j}&0\end{pmatrix},
\qquad
\operatorname{Re}(e^{-i\theta_j}B_{jj})=0,
$$

where the $r_j$ are distinct positive real numbers. Such phases always exist. Then $A=\bigoplus_j A_j$ lies in $\mathfrak{su}(p,p)$ and has simple spectrum $\{\pm r_j\}$. In the full complex matrix algebra its centralizer is spanned by the identity on each plane and $A_j$ on that plane, extended by zero to the other planes. The respective trace pairings with $X$ are

$$
P_{jj}+Q_{jj}=0,\qquad 2r_j\operatorname{Re}(e^{-i\theta_j}B_{jj})=0 .
$$

The centralizer test now gives the required bracket.

## The orthogonal family

Write an element of $\mathfrak{so}(p,p+2)$ in the form

$$
X=\begin{pmatrix}P&B\\ B^{\mathsf T}&Q\end{pmatrix}
$$

with $P,Q$ real skew-symmetric. We use Euclidean orthonormal bases in the positive and negative summands separately.

Choose orthonormal vectors $w_1,w_2$ in the negative summand with $w_1^{\mathsf T}Qw_2=0$. Indeed, after choosing $w_1$, take $w_2$ orthogonal to both $w_1$ and $Qw_1$. Let $W$ be their plane and $V$ its Euclidean orthogonal complement within the negative summand.

There exist orthonormal bases $(u_j)$ of the positive summand and $(v_j)$ of $V$ with $u_j^{\mathsf T}Bv_j=0$ for every $j$. For $p\ge 2$ take a singular value decomposition of $B|_V$ and cyclically shift the right singular vectors by one. For $p=1$ choose $w_1$ above along the transpose of the row $B$ if $B\ne 0$. Then $B|_V=0$.

On each mixed plane $\langle u_j,v_j\rangle$ put the generator $T_j$ interchanging $u_j$ and $v_j$, and on $W$ put the rotation generator $R$ taking $w_1$ to $w_2$ and $w_2$ to $-w_1$. Extend each operator by zero on the other planes. The matrix

$$
A=R+\sum_{j=1}^p j T_j
$$

belongs to $\mathfrak{so}(p,p+2)$ and has distinct complex eigenvalues $\pm i,\pm1,\ldots,\pm p$. Its Lie algebra centralizer is spanned by $R,T_1,\ldots,T_p$. Indeed, commuting matrices preserve each plane by the disjoint spectra, and the skew-adjoint endomorphisms of each nondegenerate plane form a line. By construction,

$$
\operatorname{tr}(XR)=2w_1^{\mathsf T}Qw_2=0,\qquad
\operatorname{tr}(XT_j)=2u_j^{\mathsf T}Bv_j=0 .
$$

Thus $X$ is a single bracket, as required.
