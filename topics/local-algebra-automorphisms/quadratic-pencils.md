# Solvability from a symmetric matrix pencil

Let $A$ be a finite local commutative $\mathbb C$-algebra with $\mathfrak m^3=0$ and $\dim\operatorname{Soc}A=2$. Set $V=\mathfrak m/\mathfrak m^2$ and $W=\mathfrak m^2$. Multiplication is a surjection $\operatorname{Sym}^2V\to W$. Choosing a complement to $W$ splits the automorphism group over the stabilizer of the dual space of forms in $GL(V)$. The kernel is the additive group $\operatorname{Hom}(V,W)$.

If $W=0$, the group is $GL_2$. If $\dim W=1$, the form has one-dimensional radical since the socle has dimension two. The stabilizer preserves that radical and induces the full similitude group on the nondegenerate quotient. Its kernel over the radical scaling and similitudes is unipotent. Thus the group is solvable exactly when the rank of the form is at most two.

## The criterion for a pencil

If $\dim W=2$, the multiplication pencil $L=W^*\subset\operatorname{Sym}^2 V^*$ has zero common radical. Write its symmetric Kronecker decomposition. Let $c_d$ count singular blocks of minimal index $d$, and $m_{\lambda,j}$ count regular blocks of size $j$ at $\lambda\in\mathbb P^1$. Let $S$ be the set of regular eigenvalues. Label each by its partition of block sizes and let $\Gamma\subset PGL_2$ preserve the labelled configuration. Then the full group $\operatorname{Aut}(A)$ is solvable exactly when all four conditions hold.

1. $S$ is nonempty.
2. Every $c_d$ is at most one.
3. Every $m_{\lambda,j}$ is at most two.
4. $\Gamma$ is solvable.

To see this, first fix both forms pointwise. View the pencil as the self-dual two-arrow representation $V\rightrightarrows V^*$. Modulo the radical of its endomorphism algebra, the endomorphisms are full matrix algebras on the multiplicity spaces of indecomposable summands. Duality exchanges the two halves of each singular block and pairs their changes of basis contragrediently, giving $GL_{c_d}$. A regular block is self-dual with symmetric multiplicity form, giving $O_{m_{\lambda,j}}$. Each factor lifts by block changes of basis. The kernel lies in one plus the algebra radical and is unipotent. A common scalar multiplier of the two forms adds only scalar similitudes. The pointwise kernel is therefore solvable exactly under conditions 2 and 3. [Symmetric pencil canonical form, Theorem 2.1](https://gauss.uc3m.es/fdopico/papers/jst2018.pdf#page=5).

Changing basis in $L$ transports the labelled points by a Möbius transformation and preserves the minimal indices. Conversely, each transformation preserving the labels preserves the canonical block data, so congruence lifts it to $GL(V)$. The projective image is $\Gamma$. With empty $S$ this is $PGL_2$. With one or two points it lies in a Borel subgroup or a torus normalizer. With at least three points it is finite, and its only nonsolvable possibility is the icosahedral group $A_5$. These assertions give both directions of the criterion. [Finite subgroups of $PGL_2$](https://arxiv.org/abs/0909.3942).

## The first disconnected exception

The least length where the identity component is solvable and the full group is not, under the displayed hypotheses, is $15$. In this case the projective image must be $A_5$. Its point stabilizers are cyclic and have order at most five, so an orbit contains at least twelve points. Each point needs a regular block. Thus $\dim V\ge12$ and $\dim A\ge15$.

Conversely, take the orbit of the twelve vertices of an icosahedron on $\mathbb P^1(\mathbb C)$, with homogeneous coordinates $[a_i:b_i]$. Give the algebra basis $1,x_1,\ldots,x_{12},w_0,w_1$, with $x_i^2=b_iw_0-a_iw_1$, $x_ix_j=0$ for $i\ne j$, and $W\mathfrak m=0$. The associated pencil is diagonal with those twelve distinct eigenvalues, all of multiplicity one. Its finite projective stabilizer contains $A_5$ and hence equals $A_5$. Its pointwise kernel has solvable identity component. This realizes length $15$.
