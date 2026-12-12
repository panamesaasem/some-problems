# The image of the Lie bracket in odd quaternionic orthogonal rank

Let $n=2m+1\ge 3$. In the [matrix realization](classical.md#the-odd-quaternionic-orthogonal-case) of $\mathfrak g=\mathfrak{so}^{*}(2n)$ put

$$
H=\operatorname{diag}(I_n,-I_n),\qquad h(u,v)=u^*Hv,\qquad
J(z,w)=(\bar w,-\bar z).
$$

Thus $J$ is antilinear, $J^2=-I$ and $h(Ju,Jv)=-\overline{h(u,v)}$. The algebra consists of the $h$-skew-adjoint complex-linear operators commuting with $J$. This is the odd quaternionic series listed after [Akhiezer, Theorem 1.4](https://arxiv.org/pdf/1501.02934#page=2).

For $X=iD\in\mathfrak g$ write $d(u,v)=h(u,Dv)$. The operator $D$ is $h$-self-adjoint and satisfies $DJ=-JD$.

**Theorem.** The following are equivalent.

1. $X=[A,B]$ with $A,B\in\mathfrak g$.
2. There is a vector $v$ with $h(v,v)=1$, $h(v,Jv)=0$ and $d(v,v)=0$.
3. $X=[A,B]$ with $A$ regular semisimple in the fixed conjugacy class constructed below.

We give the proof including the nilpotent case of the first factor.

## From a bracket to a positive vector

Suppose $X=[A,B]$ and $C=-iA$, so $D=[C,B]$, $C$ is $h$-self-adjoint and $CJ=-JC$. We use the [orthogonal chains and the odd positive chain lemma](unitary-image.md#from-a-bracket-to-positive-vectors). That lemma only needs a nondegenerate chain for a real eigenvalue whose Gram matrix is antidiagonal with positive sign and whose length is odd. It yields an $h$-positive vector $u$ on the chain such that $d(u,u)=0$.

Here is why a chain of this kind exists. Write $E_t$ for the generalized $t$-eigenspace of $C$. Self-adjointness gives $E_t\perp E_s$ unless $s=\bar t$. Also $J E_t=E_{-\bar t}$. The sum of the upper half-plane spaces is $J$-invariant and has even complex dimension, since an antilinear operator $z\mapsto M\bar z$ with square $-I$ in dimension $a$ satisfies $|\det M|^2=(-1)^a$. The lower half-plane has the same dimension by the nondegenerate pairing. Thus the real generalized eigenspaces have total complex dimension $2$ modulo $4$.

Suppose all chains for real eigenvalues had even length. The spaces $E_t$ and $E_{-t}$ for real $t>0$ would contribute a multiple of four together, being of equal even dimension. On $E_0$ all kernels of powers of $C$ are $J$-invariant, hence even dimensional. Consecutive dimension differences count blocks of length at least a given integer, so every length occurs with even multiplicity. With only even lengths this also contributes a multiple of four, a contradiction.

There is therefore an odd chain. In an orthogonal decomposition as in the unitary proof, each odd chain contributes the sign of its antidiagonal to the signature difference, whereas even chains and nonreal conjugate pairs contribute zero. Since $h$ has signature $(n,n)$, a positive odd chain must occur. The lemma gives the desired $u$.

It remains to impose the extra condition $h(v,Jv)=0$. We have

$$
 d(Ju,Jw)=\overline{d(u,w)},\qquad d(u,Ju)=0,
$$

by $DJ=-JD$, $J^2=-I$ and Hermitian symmetry. Hence $d$ vanishes identically on the plane spanned by $u,Ju$. In those coordinates $h$ has matrix $\begin{pmatrix}a&b\\\bar b&-a\end{pmatrix}$ with $a>0$. Take a positive eigenvector of this matrix and normalize it to $h(v,v)=1$. Its $J$-partner is orthogonal to it for the ordinary coordinate inner product, hence for $h$ as well. This gives condition 2.

## A regular first factor

Given $v$ as in condition 2, complete $e_0=v$, $f_0=-Jv$ to an $h$-orthonormal basis $e_0,\ldots,e_{n-1},f_0,\ldots,f_{n-1}$ with $f_j=-Je_j$. Indeed, in the $J$-invariant orthogonal complement choose a positive vector $w$ and repeat the two-dimensional diagonalization above on the span of $w,Jw$.

In these coordinates

$$
X=\begin{pmatrix}P&B\\-\bar B&\bar P\end{pmatrix},
\qquad P^*=-P,\qquad B^{\mathsf T}=-B,\qquad P_{00}=0 .
$$

Act on the other $n-1$ positive coordinates by a unitary matrix, and on their partners by its conjugate. Diagonalizing the corresponding compression of $P$ and applying the normalized Fourier matrix makes its diagonal constant.

Let $C_0$ act by $i,-i$ on $e_0,f_0$. Pair the remaining positive indices as $(2j-1,2j)$ for $1\le j\le m$. On each quartet, ordered with positives first, write

$$
E=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad
K=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
C_j=\begin{pmatrix}iE&0\\0&-iE\end{pmatrix},\qquad
T_j=\begin{pmatrix}0&z_jK\\-\bar z_jK&0\end{pmatrix}.
$$

Choose $|z_j|=1$ so that $\operatorname{Re}(\bar z_j B_{2j-1,2j})=0$ and extend each operator by zero elsewhere. These matrices belong to $\mathfrak g$ and commute, since $EK=-KE$. The diagonal conditions give $\operatorname{tr}(XC_j)=0$ for $0\le j\le m$ and $\operatorname{tr}(XT_j)=4\operatorname{Re}(\bar z_j B_{2j-1,2j})=0$.

Set

$$
A=C_0+\sum_{j=1}^m(j C_j+T_j).
$$

Its eigenvalues are $\pm i$ and $\pm 1\pm ij$ with independent signs for each $j$. Indeed $T_j$ is a traceless involution on each of the two eigenspaces of $C_j$ in the quartet. The spectrum is simple. The $n$ independent commuting generators span its Lie algebra centralizer. To see the upper bound, complexify to the orthogonal algebra of the nondegenerate symmetric form $h(Ju,v)$. A commuting matrix is diagonal on the eigenlines, which pair under that form only at opposite eigenvalues. Skew-adjointness leaves one free entry per opposite pair.

The trace form on this real orthogonal algebra is nondegenerate by complexification. Since $X$ is orthogonal to the centralizer of $A$, invariance gives $X\in[A,\mathfrak g]$. The phases $z_j$ can be removed by multiplying each positive pair by a common unit scalar and the negative pair by its conjugate. All basis changes preserve both $h$ and $J$. Thus the conjugacy class is fixed under the group of complex-linear isometries of $h$ commuting with $J$. This proves 3, and 3 implies 1.
