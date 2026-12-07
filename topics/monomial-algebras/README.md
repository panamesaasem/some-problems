# Derivations of monomial and binomial quotients

Let $A=k[x_1,\ldots,x_e]/I$ be a nonzero finite local algebra over a characteristic-zero field with residue field $k$ at the origin. Write $d=\dim_k A$. The following arguments give a computable lower bound even when the ordinary Jacobian is too large to construct. All ranks below are ranks **over $k$** of the indicated multiplication maps.

## Diagonal derivations in fixed coordinates

Take ideal generators $f_1,\ldots,f_r$. A derivation with $D(x_i)=x_i a_i$ descends precisely when the vector $(a_i)$ lies in the kernel of the $A$-linear matrix $J=(x_i\partial_i f_j)_{ji}$. Sending that kernel to derivations has kernel $\prod_i\operatorname{Ann}_A(x_i)$. Thus the subspace obtained has dimension

$$\beta=\sum_i\dim_k(x_i A)-\operatorname{rank}_k(J:A^e\longrightarrow A^r).$$

A different system of variables can change this subspace.

## The staircase proof and equality

For monomial $I$, let $B$ be the set of monomials outside $I$. Each Euler derivative of a monomial relation is a multiple of that relation, so $J=0$. Draw an edge from each $m\in B$ to each $x_i m\in B$. Edges with label $i$ end at the distinct basis monomials of $x_iA$. The total edge count therefore equals $\beta$. The graph is connected by successive division, which gives $\dim_k\operatorname{Der}(A)\ge d-1$.

Suppose equality holds and $d\ge2$. The graph must be a tree. A standard monomial divisible by two distinct variables gives a square in this graph. After deleting variables that vanish, the surviving monomials therefore lie on disjoint pure-power chains $x_i,\ldots,x_i^{h_i}$. If there are two chains, sending $x_j$ to the top of a different chain and the other generators to zero defines a derivation. Its value lies in the socle and outside $x_jA$. This gives one extra dimension beyond the edge count. Thus equality forces $A=k[t]/(t^d)$, where the image of $t$ may be any multiple of $t$ and equality indeed holds.

## A criterion for several binomials

Suppose the presentation consists of monomials and binomials $x^{a_i}-c_i x^{b_i}$ with $c_i\ne0$, distinct terms and both terms in the maximal ideal. In a monomial basis obtained by choosing one surviving representative per proportionality class, products of basis terms are zero or a scalar times a basis term. This follows by viewing the monomials as vertices with relations between pairs of proportional vertices. A connected component contributes at most one dimension, and an incompatible cycle or a zero vertex kills it.

Let $T_i$ be the set of basis directions in $x^{b_i}A$ and let $d(v)$ count how many of the ideals $x_jA$ contain the basis direction $v$. Each nonconstant direction has $d(v)\ge1$. Each $v\in T_i$ has $d(v)\ge2$: take one divisor variable of each side of the binomial with distinct indices. The only obstruction is that both sides are pure powers of the same variable. In that case the smaller power is killed by a unit relation, so $T_i$ is empty.

The row of $J$ from the $i$th binomial takes values in $x^{b_i}A$. Hence $\operatorname{rank}J\le\sum_i|T_i|$. If the $T_i$ are pairwise disjoint, counting the extra incoming indices gives $\sum_j\dim x_jA\ge d-1+\sum_i|T_i|$ and the same lower bound $\beta\ge d-1$. Overlapping target sets can count a single direction repeatedly. This proof supplies no general bound in that case.

For an example, $k[x,y]/(xy,x^2-y^2)$ has basis $1,x,y,x^2$. Both principal ideals have dimension two and $J$ has rank one, so $\beta=3$. The full derivation space has dimension four: $D(x)=ax+by+cx^2$ and $D(y)=-bx+ay+fx^2$.

**Status.** The proofs here cover monomial staircases and the disjoint-target binomial subclass. For background on binomial relations see [Eisenbud and Sturmfels, *Binomial Ideals*](https://arxiv.org/abs/alg-geom/9401001).

Run the [independent Jacobian rank computation](check_staircases.py) with Python 3 to compare the full derivation dimension with the edge count on all 270 plane staircases of lengths 2 through 12.
