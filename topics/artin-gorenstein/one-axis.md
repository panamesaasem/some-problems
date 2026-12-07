# Inverse systems with one tail direction

**Working proof.** Let $P=\mathbb C[[x_1,\ldots,x_e]]$ act on $\mathbb C[X_1,\ldots,X_e]$ by $x_i=\partial_{X_i}$. Let $F=F_s+G(\lambda)$ where $F_s$ is homogeneous of degree $s$, $\lambda=\sum u_iX_i\ne0$, and $G$ is a nonzero polynomial of degree $t<s$. Assume the presentation $A=P/\operatorname{Ann}F$ is minimal and $e\ge3$. Then for $n=\ell A$,

$$
\dim\operatorname{Der} A\ \ge\ n+\binom{e-1}{2}.
$$

## Length and Euler defect

Let $H=P F$, $M=P F_s$, $N=P G(\lambda)=\mathbb C[\lambda]_{\le t}$ denote spaces of derivatives. Set $I_s=\operatorname{Ann}F_s$, and let $r$ be the least degree of a homogeneous $f\in I_s$ with $f(u)\ne0$. Write $R=\min(r,t+1)$ and $E=\sum X_i\partial_{X_i}$. Then

$$
q:=\dim((H+EH)/H)=\min(R,t-R+1),\qquad n=\dim M+\max(t+1-2R,0).
$$

Indeed $P/(I_s+\operatorname{Ann}G)\simeq\mathbb C[z]/z^R$ by $x_i\mapsto u_i z$. Apolar duality gives $M\cap N=\mathbb C[\lambda]_{<R}$. The space of pairs $(b F_s,b G)$ has dimension $\dim M+t+1-R$ by the exact sequence for the two annihilator ideals. Its addition map has image $H$. A pair $(v,-v)$ with $v\in M\cap N$ of degree $j$ occurs just when the two lifting operators agree modulo $z^R$. On $F_s$ a lift has order at least $s-j$ by homogeneity. On $G$ a lift has first nonzero coefficient at order $t-j$ after substitution on the axis. Since $s-j>t-j$, compatibility is equivalent to $t-j\ge R$. Counting degrees gives the stated length.

For every derivative of multi-order $\alpha$,
$(E-s+|\alpha|)\partial^\alpha F=\partial^\alpha (E-s)G$.
The right sides span $N$, since $(E-s)G$ has degree $t$. Thus $H+EH=H+N=M+N$. This gives the formula for $q$ and $H\cap N=\mathbb C[\lambda]_{\le t-q}$, by stability under differentiation on the axis.

## Counting syzygies

Write $XH=\sum X_iH$, $k_H=\dim\ker(H^e\to XH)$ for the multiplication map, and $\Delta=\dim\operatorname{Der} A-n+1$. The orthogonal complement of $H+XH$ is
$J=\{f\in I:\partial_i f\in I\ \forall i\}$ for $I=\operatorname{Ann}F$, since differentiation in $x_i$ is adjoint to multiplication by $X_i$. The Jacobian map $I\to A^e$ has kernel $J$ and cokernel $\Omega_A$. As $A$ is Frobenius, $\dim\operatorname{Der} A=\ell\Omega_A$. It follows that
$\Delta=en-\dim(H+XH)+1$.

Since $EH\subset XH$, the Euler identity places every derivative of $F$ of order less than $s$ in $N+XH$, and the derivatives of order $s$ are constants. The subspace $XH\cap N$ contains the powers $\lambda,\ldots,\lambda^{\min(t,t-q+1)}$. Consequently
$\Delta\ge k_H-\max(0,q-1)$. Minimality puts all linear forms in $H$. The vectors $X_i\mathbf e_j-X_j\mathbf e_i$ give $\binom e2$ independent linear syzygies. This suffices when $q\le2$.

Assume $q\ge3$ and change coordinates to $\lambda=X_1$. Then $q\le r$ and $q\le t-r+1\le s-r$. For $j\le s-q$, polarizing $F$ to degree $j$ produces the desired polar of $F_s$ plus a univariate error of degree at most $t-s+j\le t-q$. Thus $M_j\subset H$ throughout that range.

Let $B_d$ be the span of transverse gradients $(\partial_2 f(u),\ldots,\partial_e f(u))$ for $f\in(I_s)_d$ and $0\le d\le q-1$. These spaces form a flag by multiplication by $x_1$. If $v$ annihilates $B_d$ with $d\ge1$ and $\mu=\sum_{i>1}v_iX_i$, apolar duality gives $X_1^{d-1}\mu\in M_d$. Also $X_1^d\in M_d$ because $d<r$. Differentiation therefore gives syzygies
$X_1^j(X_1\mathbf v-\mu\mathbf e_1)$ for $0\le j<d$. The terms with $j>0$ are independent for distinct degrees and for independent $v$ at a fixed degree.

If $B_{q-1}$ is proper this supplies $q-2$ new syzygies, giving $\Delta\ge\binom e2-1$. Otherwise choose gradients of forms $f_i$ of degrees $d_i$ giving a basis adapted to the flag. The dual vectors annihilate $B_{d_i-1}$. With $b=\sum_i(d_i-1)$ this yields $k_H\ge\binom e2+\sum_i\max(0,d_i-2)\ge\binom e2+b-(e-1)$.

Finally write $f_i=\sum_{j>1}g_{ij}x_j$, possible since $f_i(u)=0$. Then $v_0=\det(g_{ij})$ has degree $b$, $v_0(u)\ne0$, and $v_0 x_j\in I_s$ for all $j>1$ by the adjugate identity. If $v_0\in I_s$ then $b\ge r\ge q$. Otherwise in the homogeneous Gorenstein algebra $P/I_s$ its nonzero degree-$b$ class annihilates the transverse variables. Perfect socle pairing implies that $(P/(I_s,x_2,\ldots,x_e))_{s-b}$ is nonzero. This quotient equals $\mathbb C[x_1]/(x_1^r)$, so $b\ge s-r+1\ge q$. The estimates give $\Delta\ge\binom e2-e+2$ in either case. Subtracting one gives the claimed excess above $n$.

For $F=X^6+Y^6+Z^6+(X+Y+Z)^3$, direct apolar ranks give $\dim H=17$ and $\dim(H+XH)=50$, hence $\dim\operatorname{Der} A=4\cdot17-50=18$. This is equality in three variables. The length formula distinguishes ordinary powers here from coefficients in a divided-power basis.
