# Exact semisimple width for all two-step brackets of weights +1, -1, 0

Working note over the complex numbers.

## Result and scope

Let X,Y,Z be finite-dimensional vector spaces and let B:X tensor Y -> Z be a surjective linear map. Give the two-step Lie algebra X+Y+Z the bracket [x,y]=B(x tensor y), with Z central; a one-dimensional torus has weights +1,-1,0. Let G_B be the resulting semidirect product. This note proves a complete formula for the semisimple length of every element of this class. It additionally obtains the sharp dimension cost of a prescribed width, and uniqueness of the smallest-dimensional group attaining it.

The universal case is proved in the [matrix model](matrix-model.md).

## 1. Coordinates

Use the coordinates and multiplication of the universal matrix model, with its central matrix replaced by z in Z:

$$
(t,x,y,z)(s,a,b,c)=(ts,ta+x,b+sy,tc+B(x,b)+sz).
\tag{1}
$$

Here B(x,b) means B(x tensor b). These are the matrix-style coordinates, **not** exponential coordinates for the displayed Lie algebra. In these coordinates the central subgroup is (1,0,0,z). Formula (1) is the quotient of the associative universal matrix law and so defines an algebraic group. It has the stated torus weights and Lie bracket.

Set
$$
r_B(z)=\min\{\operatorname{rank}M:B(M)=z\},\qquad R_B=\max_{z\in Z}r_B(z).
\tag{2}
$$

The minimum exists: the possible ranks belong to the finite set 0,...,min(dim X,dim Y). Equivalently r_B(z) is the least number of simple brackets B(u_i,v_i) summing to z. This equivalence uses ordinary matrix rank, not higher-order tensor rank.

For x in X, y in Y define
$$
L_{x,y}=B(X,y)+B(x,Y),\quad Z_{x,y}=Z/L_{x,y}.
$$
There is a well-defined surjection
$$
\overline B_{x,y}:(X/\mathbb Cx)\otimes(Y/\mathbb Cy)\longrightarrow Z_{x,y}.
\tag{3}
$$
The convention is C0=0.

## 2. The precise length formula

Write ell(g) for semisimple length, with ell(1)=0. Then
$$
\boxed{
\ell(t,x,y,z)=
\begin{cases}
0,&g=1,\\
1+r_B\bigl(z-B(x,y)/(1-t)\bigr),&t\ne1,\\
2+r_{\overline B_{x,y}}(\overline z),&t=1,\ g\ne1.
\end{cases}}
\tag{4}
$$

In particular, if Z is nonzero,
$$
\boxed{\operatorname{sw}(G_B)=R_B+2.}\tag{5}
$$

There are exactly these degenerate exceptions: if Z=0 but X+Y is nonzero, the width is 2; if X=Y=Z=0, the group is a torus and the width is 1. Thus there is no exception for R_B=1: every nonzero center with R_B=1 gives width 3.

### Lifting lemma

For any surjective morphism pi:H -> G of linear algebraic groups over C,
$$
\ell_G(g)=\min_{h\in\pi^{-1}(g)}\ell_H(h).
\tag{6}
$$
Indeed, algebraic group morphisms preserve Jordan decompositions. Given a semisimple s in G and an arbitrary preimage h, write h=h_s h_u. Then pi(h_s)=s and pi(h_u)=1. Consequently every semisimple factor of a product in G lifts to a semisimple factor in H. The reverse inequality follows by projecting a factorization. This proof also applies if the lengths are infinite.

### Proof of (4)

Let V=X tensor Y and K=ker B. The universal group G_id surjects onto G_B by
$$
(t,x,y,M)\longmapsto(t,x,y,B(M)).
$$
Its kernel is the central vector subgroup K. Its exact length, proved in the matrix model, is 1+rank(M-xy/(1-t)) for t != 1 and 2+rank(q(M)) for nonidentity elements with t=1, where
$$
q:V\to(X/\mathbb Cx)\otimes(Y/\mathbb Cy).
$$
Applying (6) proves the t != 1 case immediately.

For t=1, the rank minimization over B(M)=z equals the rank minimization over all N satisfying overline B(N)=overline z. To see the nontrivial inclusion, lift such an N arbitrarily to M. Then z-B(M) lies in L_{x,y}=B(ker q). Choose A in ker q with B(A)=z-B(M). The matrix M+A is an exact lift of z and still has q(M+A)=N. Thus both minima coincide. Identity lifts can only occur when g=1, which has already been separated. This proves (4).

For every quotient (3), r_overline B(overline z) <= r_B(z), by projecting any rank-minimal lift. Formula (4) gives the upper bound R_B+2; a nonzero central z with r_B(z)=R_B attains it. This proves (5).

## 3. Sharp bounds in terms of dimension

Theorem 1 of [de Seguins Pazzis, Large affine spaces of matrices with rank bounded below, LAA 437 (2012), 499–518](https://arxiv.org/html/1102.4027v3) states that an affine matrix space whose matrices all have rank at least r has codimension at least r(r+1)/2. Over C this bound was proved earlier by [Meshulam, On Two Extremal Matrix Problems, LAA 114/115 (1989), 261–271, Theorem 2](https://meshulam.net.technion.ac.il/files/2021/06/4.pdf).

Apply that theorem to a fiber B^{-1}(z) of lower rank R_B. Its codimension is dim Z. Hence, writing c=dim Z,
$$
\boxed{R_B(R_B+1)/2\le c},\qquad
\boxed{\operatorname{sw}(G_B)\le2+\left\lfloor\frac{\sqrt{8c+1}-1}{2}\right\rfloor}
\tag{7}
$$
when Z != 0. Also dim X,dim Y >= R_B. Therefore, width w=r+2 with r>=1 requires
$$
\boxed{\dim G_B\ge 1+2r+\frac{r(r+1)}2
=\frac{w^2+w-4}{2}.}\tag{8}
$$

### Simultaneous sharpness

Take X=Y=C^r, let N_r be the subspace of strictly upper-triangular r by r matrices, and set
$$
Z=M_r(\mathbb C)/N_r,\qquad B:M_r(\mathbb C)\twoheadrightarrow Z.
\tag{9}
$$
Every matrix in the fiber I_r+N_r is invertible, so r_B(B(I_r))=r. Conversely every r by r matrix has rank at most r. Thus R_B=r and
$$
\operatorname{sw}(G_B)=r+2,\qquad
\dim Z=r(r+1)/2,\qquad
\dim G_B=1+2r+r(r+1)/2.
\tag{10}
$$

Equivalently, B remembers exactly the diagonal and the entries below it. The first values (width, smallest group dimension) are (3,4), (4,8), (5,13), (6,19), (7,26). The former universal square-center example had dimension (r+1)^2; (9) reduces that dimension and is optimal in the entire present class.

For each fixed group dimension n>=2, the largest possible width within this class is therefore
$$
\boxed{\max_{\dim G_B=n}\operatorname{sw}(G_B)
=\left\lfloor\frac{\sqrt{8n+17}-1}{2}\right\rfloor.}\tag{11}
$$
For n=1 the maximum is 1. To attain every dimension between consecutive thresholds in (8), add weight +1 generators on which B vanishes. These increase the group dimension by one each and leave R_B unchanged. For n=2,3 use a nontrivial abelian radical, giving width 2.

## 4. Rigidity at the smallest possible dimension

For each w>=3, the group (9) is, up to algebraic-group isomorphism, the unique group of smallest dimension within the specified class having width w.

Proof: put r=w-2. Equality in (8) forces dim X=dim Y=r and dim Z=r(r+1)/2. Choose a fiber A+K of lower rank r; it is an affine space of invertible r by r matrices of dimension r(r-1)/2. Theorem 2 of [de Seguins Pazzis](https://arxiv.org/html/1102.4027v3) classifies such spaces. Over C, every anisotropic quadratic form has dimension at most one, so that classification gives A+K equivalent under left and right matrix multiplication to I_r+N_r. Taking translation spaces gives K equivalent to N_r. Left and right multiplication are precisely independent changes of bases in X and Y, and a change of basis in Z identifies the quotient maps. These maps induce isomorphic two-step Lie algebras compatibly with the torus, hence isomorphic algebraic groups. For r=1 this is immediate without the classification theorem.

The classification theorem is external; the present rigidity statement is its application to semisimple width.
