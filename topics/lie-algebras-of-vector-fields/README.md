# Finite generation by homogeneous Laurent vector fields

Let $a,b\in\mathbb Z^n$ and $u,v\in\mathbb C^n$. Put $D(a,u)=x^a\sum_i u_ix_i\partial_i$ on the algebraic torus. Applying the fields to a character $x^m$ gives

$$[D(a,u),D(b,v)]=D(a+b,(u\cdot b)v-(v\cdot a)u).$$

The lattice grading records whether repeated brackets give distinct independent fields. For polynomial derivations the homogeneous locally nilpotent and homogeneous non-locally-nilpotent cases have established finiteness criteria. See [*On finite-dimensional homogeneous Lie algebras of derivations of polynomial rings*](https://arxiv.org/abs/2408.05627).

## A certificate for a single infinite chain

Put $A=u\cdot a$, $B=u\cdot b$, $C=v\cdot a$ and $P_j=\prod_{i=0}^{j-1}(B+iA)$. For $k\ge1$ the $k$th iterated bracket with $D(a,u)$ applied to $D(b,v)$ is

$$D\!\left(b+ka,\;P_{k-1}((B+(k-1)A)v-kCu)\right).$$

For the induction, if the current coefficient is $r_ku+s_kv$, the next coefficients are $s_{k+1}=(B+kA)s_k$ and $r_{k+1}=(B+(k-1)A)r_k-Cs_k$. These recurrences prove the formula even when a product vanishes. For independent $u,v$, $C\ne0$, and $a\ne0$, the chain is infinite precisely when $B+jA\ne0$ for every nonnegative integer $j$. For instance on the line put $E_d=x^{d+1}\partial_x$. From $[E_i,E_j]=(j-i)E_{i+j}$, the pair $E_1,E_2$ gives all $E_j$ for $j\ge1$, whereas $E_{-1},E_1$ generate only the span of $E_{-1},E_0,E_1$.

## Graph test for several generators

The following is a research criterion for a finite set of nonzero homogeneous generators $D(a_p,u_p)$. The preceding bracket calculation is one component of its proof. The full multigenerator implication is recorded as a claim for independent verification.

1. Discard degree-zero generators, which act diagonally on every degree and together add at most $n$ dimensions. If $u_p\cdot a_p\ne0$, normalize $v_p=-u_p/(u_p\cdot a_p)$ and group equal vectors into active classes. Among the remaining generators group proportional directions into passive classes and fix one nonzero representative $v_i$ for each.
2. Require $v_i\cdot a_p=0$ for every passive class $i$ and every generator $p$. For every active $i$ and every $p$ outside class $i$, require $v_i\cdot a_p$ to be a nonnegative integer.
3. If the last pairing is positive, draw the edge $i\to c(p)$ with label $a_p$, where $c(p)$ denotes the class containing $p$. Keep parallel edges. Require the sum of labels around each directed cycle to vanish in the original lattice. This can be checked by solving $h_{c(p)}-h_i=a_p$ separately on each strongly connected component.

The claim is that the generated Lie algebra is finite dimensional exactly when all these requirements hold. Projection to a smaller lattice can erase a nonzero cycle sum.

## Enveloping algebras

PBW gives an elementary obstruction relevant to the Noetherian question. For $H\subseteq L$, extend an ordered basis of $H$ to one of $L$, putting new basis elements first. Then $U(L)$ is free as a right $U(H)$-module, with a basis including $1$. A strictly increasing chain of left ideals in $U(H)$ extends to a strictly increasing chain in $U(L)$ by faithful flatness. In particular an infinite-dimensional abelian subalgebra obstructs left Noetherianity. Another obstruction is a positive Witt subalgebra, by [Sierra and Walton](https://arxiv.org/abs/1304.0114).

Three broader research claims to verify separately are that left Noetherianity of $U(L)$ forces $\dim L<\infty$ when (i) $L$ is homogeneous for the full lattice grading of Laurent vector fields, (ii) $L\subseteq\operatorname{Der}_{\mathbb C}K$ for a finitely generated field $K/\mathbb C$ of transcendence degree at most two, or (iii) $L$ satisfies $\sum_{\sigma\in S_4}\operatorname{sgn}(\sigma)\operatorname{ad}(x_{\sigma(1)})\cdots\operatorname{ad}(x_{\sigma(4)})y=0$. The PBW argument proves the descent step in each proposed approach. A proof for an entire class must also produce an obstruction in an appropriate subalgebra or quotient.
