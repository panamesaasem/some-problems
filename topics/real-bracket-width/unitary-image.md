# Which elements of the real Lie algebra su(p,q) are single brackets?

The width problem for real simple Lie algebras includes the unitary family in [Akhiezer's list after Theorem 1.4](https://arxiv.org/pdf/1501.02934#page=2). For this family the individual elements also admit a geometric test. This refines the [classification by simple factors](README.md).

Let $p\ge q\ge 1$, $H=\operatorname{diag}(I_p,-I_q)$ and $h(u,v)=u^*Hv$. Write $X=iD\in\mathfrak{su}(p,q)$, so $D$ is traceless and self-adjoint for $h$. Set $d(u,v)=h(u,Dv)$ and $r=p-q$.

**Theorem.** The following are equivalent.

1. $X=[A,B]$ for $A,B\in\mathfrak{su}(p,q)$.
2. There are $r$ mutually $h$-orthogonal vectors $u_j$ with $h(u_j,u_j)=1$ and $d(u_j,u_j)=0$ for every $j$.
3. Some $r$-dimensional $h$-positive subspace $W$ has $\operatorname{tr}(\pi_WD|_W)=0$, where $\pi_W$ is $h$-orthogonal projection.
4. $X=[A,B]$ with $A$ regular semisimple and having exactly $r$ purely imaginary eigenvalues, counted with multiplicity.

In condition 4 one may fix the conjugacy class of $A$ in advance as described below. When $p=q$, the empty family and the zero plane are allowed, hence every element is a single bracket. For $p>q$ the open cone where $HD$ is positive definite misses the image.

## From a positive subspace to a bracket

Condition 2 implies 3 by taking the span. Conversely, diagonalize the Hermitian compression on $W$ in an orthonormal basis and apply the normalized Fourier matrix of order $r$ if $r>0$. Each new diagonal entry is the mean of the old ones, hence zero. This proves 2.

Complete the $u_j$ by an orthonormal basis of the complementary space of signature $(q,q)$. In the positive and negative parts of that complement, independently diagonalize the two skew-Hermitian diagonal blocks of $X$ and apply the normalized Fourier matrix of order $q$. Each block now has constant diagonal. The two constants add to zero by the trace condition on $X$. Pair corresponding positive and negative coordinates.

On the first $r$ lines put $A u_j=i t_j u_j$ with fixed distinct real $t_j$ summing to zero. On the $k$-th mixed plane put

$$
A_k=\begin{pmatrix}0&s_k e^{i\theta_k}\\s_k e^{-i\theta_k}&0\end{pmatrix},
\qquad \operatorname{Re}(e^{-i\theta_k}b_k)=0,
$$

where $b_k$ is the upper right entry of the compression of $X$ to that plane and the $s_k$ are fixed distinct positive numbers. Then $A$ is traceless and $h$-skew-adjoint, and has simple spectrum $it_j,\pm s_k$. Its full complex matrix centralizer is spanned by the projections onto these lines and planes together with the $A_k$ extended by zero. The trace pairing of $X$ with the projections vanishes by construction, and its pairing with $A_k$ is $2s_k\operatorname{Re}(e^{-i\theta_k}b_k)=0$. Thus $X$ belongs to the image of $\operatorname{ad}A$ in $\mathfrak{su}(p,q)$ by invariance and nondegeneracy of the trace form. Nondegeneracy follows by complexification to $\mathfrak{sl}_{p+q}(\mathbb C)$.

The phases are removed by diagonal unitary conjugation. All changes of orthonormal basis belong to $\mathrm U(p,q)$ and can be multiplied by a scalar of unit modulus to have determinant one without changing the conjugation. This proves 4 with a single fixed $\mathrm{SU}(p,q)$-conjugacy class, and 4 implies 1.

## From a bracket to positive vectors

Suppose $X=[A,B]$ and write $C=-iA$. Then $C$ is $h$-self-adjoint and $D=[C,B]$. We prove 2 even when $C$ has nontrivial Jordan blocks.

### Orthogonal chains

Generalized eigenspaces of $C$ for $\lambda,\mu$ are orthogonal unless $\mu=\bar\lambda$. Indeed, move a sufficiently high power of $C-\lambda I$ across the pairing and use invertibility of $C-\bar\lambda I$ on the second space. Thus nonreal conjugate pairs contribute equal positive and negative dimensions. Each real generalized eigenspace is nondegenerate.

On a real generalized eigenspace let $N=C-\lambda I$. It admits an orthogonal decomposition into Jordan chains with

$$
Ne_j=e_{j-1},\qquad e_0=0,\qquad
h(e_a,e_b)=\varepsilon\delta_{a+b,n+1},\quad \varepsilon\in\{1,-1\},
$$

where $n$ denotes the length of the chain. For completeness, if $n$ is the nilpotence index, choose $v$ with $h(v,N^{n-1}v)\ne0$ by polarization and normalize that value to $\varepsilon$. Successively for $j=1,\ldots,n-1$ replace $v$ by $v+cN^jv$ with $c$ real. This changes $h(v,N^{n-1-j}v)$ by $2c\varepsilon$ and preserves the higher moments. Making all lower moments zero gives the stated chain $e_a=N^{n-a}v$. Its nondegenerate orthogonal complement is invariant, so induction finishes the decomposition.

Even chains are neutral. An odd chain has signature difference $\varepsilon$. There are therefore at least $r$ odd chains with $\varepsilon=1$. We will find a positive $d$-isotropic vector in each of them, meaning a vector with $h(u,u)>0$ and $d(u,u)=0$.

### One odd positive chain

Fix such a chain of length $n=2k+1$. The compression $D_0$ of $D$ to it is $[N,B_0]$, with $B_0$ the compression of $B$, because the chain and its orthogonal complement are $C$-invariant. In particular

$$
\operatorname{tr}(N^\ell D_0)=0\qquad(0\le \ell<n).
$$

Write $d_{ab}=d(e_a,e_b)$. Since $h$ has antidiagonal Gram matrix and $N$ is the upper shift, the trace identity says

$$
\sum_{a+b=n+1-\ell} d_{ab}=0
$$

with indices between $1$ and $n$.

Suppose $d(u,u)\ne0$ for every $h$-positive $u$ on the chain. The positive vectors form a connected set, as is seen in diagonal coordinates by shrinking the negative component to zero. After replacing $d$ by $-d$ if needed, assume $d(u,u)>0$ there.

For $1\le j\le k$ we claim inductively that

$$
d(e_j,\cdot)=c_j h(e_j,\cdot),\qquad c_j\in\mathbb R,\quad c_j\ge0 .
$$

Indeed, the trace equation for $a+b=2j$ gives $d_{jj}=0$. All other terms have a smaller index and vanish by the previous rows and Hermitian symmetry, since $2j<n+1$. For any positive $u\in e_j^\perp$ the vector $u+t e_j$ stays positive for all $t\in\mathbb C$. As $d_{jj}=0$, positivity of $d$ forces $d(e_j,u)=0$. These $u$ span $e_j^\perp$ because they form a nonempty open subset there, containing $e_{k+1}$. This proves proportionality. Applying positivity to $e_j+t e_{n+1-j}$ for $\operatorname{Re}t>0$ and taking the linear term as $t$ approaches zero along each such ray gives $\operatorname{Re}(c_jt)\ge0$ on the right half-plane. Hence $c_j$ is real and nonnegative.

Now the trace equation for $a+b=n+1$ gives

$$
d_{k+1,k+1}=-2\sum_{j=1}^k c_j\le0,
$$

contradicting $h(e_{k+1},e_{k+1})=1$. This argument includes $k=0$ with an empty sum. Normalizing one resulting vector from each of $r$ orthogonal chains proves condition 2 and completes the proof.
