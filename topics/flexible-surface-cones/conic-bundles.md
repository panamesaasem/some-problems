# Five sections of a polar cylinder pencil on a degree-two del Pezzo surface

Work over an algebraically closed field of characteristic zero. Let $S$ be a smooth del Pezzo surface of degree two, let $\beta:S\to\mathbb P^1$ be a conic bundle with fiber class $B$, and set $H_a=-K_S+aB$. A tacnodal pair for $\beta$ consists of two $(-1)$-sections meeting at a single point with intersection multiplicity two.

**Theorem.** For $0<a\le 1$ the following are equivalent.

1. The conic bundle admits a tacnodal pair.
2. There is an $H_a$-polar cylinder whose pencil has an ample general member $F$ and six pairwise disjoint smooth curves avoiding its base point and becoming sections on resolution.
3. There is such a cylinder with at least five pairwise disjoint sections in this sense.

The implication 1 $\Rightarrow$ 2 is [Jang, Kim and Perepechko, Proposition 5.3](https://arxiv.org/pdf/2612.13538v1#page=13), and 2 $\Rightarrow$ 3 is immediate. The reverse implication below has no bound on $B\cdot F$. It addresses the six-section case of [their Remark 5.15](https://arxiv.org/pdf/2612.13538v1#page=18). We use their definition of polarity with effective real divisors and numerical equivalence. Write $K=K_S$.

## 1. Two fibers and nine curves

Assume 3 and suppose that there is no tacnodal pair. Let $p$ be the base point of the pencil. Use the minimal sequence of point blow-ups $\psi:W\to S$ resolving it, and write $\varphi:W\to\mathbb P^1$ for the resulting ruling. We recall the geometry from [Jang, Kim and Perepechko, §2 and Lemma 2.10](https://arxiv.org/pdf/2612.13538v1#page=5).

The exceptional divisor $R$ is a tree with a unique horizontal component, the last exceptional curve $E$, a section. Each center after the first lies on the preceding exceptional curve. Indeed the general member has only one place at infinity, as it contains an affine line, and the proper and infinitely near base points follow that place. Thus each exceptional component other than $E$ has square at most $-2$. There are at least two blow-ups, since one would give $F^2=1$ and $-K\cdot F=3$ by the blow-up formulas, whereas $K+F$ is nef and big by [Proposition 4.4](https://arxiv.org/pdf/2612.13538v1#page=9). The last exception $E$ meets one or two components of $R-E$.

Each nonexceptional fiber component meets $R$. Otherwise its image would be disjoint from a general pencil member, contrary to ampleness. The union of $R$ and any finite selection of whole fibers has a tree as its dual graph. Indeed each fiber support is a tree and $E$ meets it once at a smooth point. Consequently every nonexceptional component is a leaf attached to $R$ and these leaves are pairwise disjoint on $W$. Their images all pass through $p$ and are disjoint away from $p$. Every reducible fiber contains a vertical exceptional curve, since a fiber with only leaves attached to $E$ has just one component. Hence there are at most two reducible fibers.

Choose two distinct fibers containing all reducible fibers among them. Denote the pushforwards by
$$
F_0=\sum_{i\in I} n_i C_i,\qquad F_\infty=\sum_{i\in J} n_i C_i.
$$
There are nine curves $C_i$. In fact, for $N$ blow-ups, $\rho(W)=8+N$. A ruled surface blown up in fibers has $\sum_f(\#\operatorname{Irr}(f)-1)=\rho(W)-2$, so the two fibers contain $8+N$ components in total. Exactly $N-1$ of these are exceptional. The nine classes span $\operatorname{Pic}(S)_\mathbb R$, since a section and all fiber components generate $\operatorname{Pic}(W)$ by the ruled surface description, and we can push forward, with $E$ mapping to a point and all other fibers equivalent to $F_0$.

We may take an effective representative
$$
D=\sum x_i C_i\equiv H_a,\qquad x_i>0,
$$
whose complement is a cylinder. Indeed the original boundary components are vertical on resolution. A component of a reducible fiber lying over an interior point of the cylinder base would have to meet $R$. The component meeting the affine-line fiber there is the only one that could survive in the cylinder. To avoid any issue with such fibers, first delete all their parameters from the cylinder base, together with the parameters of the two chosen fibers if necessary. This preserves polarity by [Lemma 4.1](https://arxiv.org/pdf/2612.13538v1#page=8). All remaining boundary fibers outside the chosen two are irreducible, and their coefficients can be redistributed onto the chosen fibers by linear equivalence. The new complement is the restriction of the ruling to the base minus two points with the section removed, hence a cylinder. Indeed a projective-line bundle with a section removed is an affine-line bundle, trivial over $\mathbb G_m$ by vanishing of the Picard group and of $H^1(\mathcal O)$.

Because the classes span and the coefficients are positive, we can decrease $a$ slightly if necessary. Henceforth $0<a<1$. Moreover
$$
0<x_i<1,\qquad x_i<a\quad\text{if }B\cdot C_i=0. \tag{1}
$$
The weak bounds follow from [Lemmas 4.3 and 3.5](https://arxiv.org/pdf/2612.13538v1#page=7) in the absence of a tacnodal pair. Both signs of a sufficiently small multiple of $F_0-F_\infty$ can be added without changing support, giving strictness.

## 2. A count of multiplicity-one leaves

Call a leaf simple if $n_i=1$, and write $\widetilde C_i$ for its strict transform. We need the inequality
$$
\#\{i:n_i=1,\ \widetilde C_i^2\le-2\}\ \le\ \#\{i:n_i>1\}. \tag{2}
$$

In a reducible fiber there is a multiplicity-one exceptional component meeting $E$. In fact $E$ meets the connected exceptional part of that fiber by connectedness of $R$, and a section meets a multiplicity-one component. Every connected cluster of components of multiplicity greater than one joins exactly two multiplicity-one vertices and contains a curve of square $-1$. To check this, start with a smooth fiber and perform point blow-ups. A new cluster starts when an intersection of two multiplicity-one components is blown up. All later blow-ups touching that cluster keep the same two endpoints, since multiplicities add at crossings and stay unchanged at smooth points. No two clusters can merge. The last blow-up creating a component of the cluster supplies a $(-1)$-curve.

A simple leaf of square at most $-2$ is adjacent to a component of multiplicity at least two, by intersecting the leaf with the full fiber. Two such leaves cannot be the two endpoints of the same cluster, since there would then be no path to the multiplicity-one exceptional component. Each cluster contributes a nonexceptional $(-1)$-curve, because the vertical exceptional curves have square at most $-2$. This proves (2). In an irreducible chosen fiber its sole component has square zero on $W$ and does not affect the count.

## 3. A section avoiding the base point must be vertical for the conic bundle

Let $T$ be one of the given sections on $S$. We have $F\cdot T=1$, so $T$ is a $(-1)$-curve by nefness of $K+F$ and adjunction. In each chosen fiber it meets exactly one simple leaf with intersection number one, since it avoids $p$. Write $C,G$ for these two images and $x,y$ for their coefficients. With $b=B\cdot T$ we obtain
$$
x+y=1+ab.
$$
Suppose $b>0$. By (1) both curves are horizontal for $\beta$. They cannot both meet the same component $A$ of a reducible $\beta$-fiber. Indeed
$$
1=D\cdot A\ge x+y-\operatorname{coeff}_A D>1,
$$
using $A^2=-1$ and (1). Here intersection is counted with multiplicity, so the argument also applies at $p$.

Thus in each reducible fiber they meet complementary components. At least one of $C,G$ has $B$-degree one, since $2=D\cdot B$ and $x+y>1$. Say $C$ is that section. Contract the six components meeting $C$ to obtain $Y=\mathbb F_e$, $e\in\{0,1\}$, by [Lemma 2.4](https://arxiv.org/pdf/2612.13538v1#page=4). Use the minimal section and fiber classes $s,f$, where $s^2=-e$. The image of $C$ is $s+vf$ and passes through all six centers, so $2v-e-6=C^2\ge-1$ and $v\ge3$.

Write the images of $G,T$ as $l s+u f$ and $b s+h f$, respectively. The former avoids all centers. If $l\ge2$, irreducibility gives $u\ge el$ and
$$
1=T\cdot G=l h+(u-el)b.
$$
Since $h\ge0$, this forces $h=0$. Thus the image of $T$ is a minimal section, with $b=1$. It passes simply through $1-e$ centers since $T^2=-1$. This gives $C\cdot T=v-e-(1-e)=v-1\ge2$, a contradiction. Hence $l=1$.

Now $C+G\equiv -K+(m-2)B$, where $m=C\cdot G$, by the ruled surface formula for $-K_Y$ and the six complementary incidences. Intersecting with $T$ gives $(m-2)b=1$, hence $m=3$ and $b=1$. Squaring gives $C^2+G^2=0$. If both squares were zero, the effective nonzero divisor $D-xC-yG$ would have anticanonical degree $2+2a-2(x+y)=0$. Thus we can relabel to have $C^2=-1$, $G^2=1$. Every other boundary curve meets $C$ at $p$, so
$$
0<(D-xC-yG)\cdot C=1+a+x-3y=2(x-y).
$$
But $C^*\sim-K-C$ is a $(-1)$-section. Indeed Riemann–Roch gives effectiveness, and its anticanonical degree is one, forcing an integral curve, smooth by adjunction. It is absent from the boundary, since otherwise $C\cdot C^*=2$ would be concentrated at $p$, giving a tacnodal pair. Consequently
$$
x+y=1+a=D\cdot C^*\ge 2x,
$$
a contradiction. This proves $b=0$.

## 4. The incidence graph

Choose five of the disjoint sections $T_1,\ldots,T_5$. By §3 these are components of five distinct reducible $\beta$-fibers. Make a bipartite graph on $I\sqcup J$ with an edge for each $T_i$ joining the two simple leaves it meets. The two endpoint weights sum to one. The five incidence rows are linearly independent. Indeed any dependence would give a linear combination of the $T_i$ orthogonal to all nine classes, hence numerically trivial by §1, and intersecting with each $T_i$ gives zero coefficients. Thus the graph has neither repeated edges nor cycles, and at least six vertices are incident to edges. In particular at most three leaves have multiplicity greater than one.

At most one edge has a $\beta$-vertical endpoint, since such an endpoint would be the other component of the fiber containing $T_i$ and would contain $p$. Call the remaining edges good. Two good edges cannot have disjoint endpoints. Otherwise their four horizontal endpoints would already contribute at least two to $D\cdot B=2$. There are at most two vertical curves in the entire boundary since all pass through $p$, so there would still be further horizontal curves. Thus the good edges form a star, as pairwise intersecting edges in a simple bipartite graph have a common endpoint. Call its center $C$, of weight $1-t$, and its distinct outer vertices $G_i$, of weight $t$. Here $0<t<1$. The center has $B$-degree one, since otherwise the good edges alone contribute at least $2(1-t)+4t>2$.

At least two of the $G_i$ have square $-1$ on $W$. Indeed by (2) at most three simple leaves have square at most $-2$. If all five edges are good this suffices. If only four are good, the vertical endpoint of the remaining edge already accounts for one such leaf, since it is a $(-1)$-curve passing through $p$ on $S$. The fiber containing the $G_i$ is reducible and all its components have negative square.

## 5. The complementary section

Contract the six components of reducible $\beta$-fibers meeting the section $C$ and again write $Y=\mathbb F_e$ and $\overline C\sim s+v f$, where $v\ge3$. The minimal section avoids the six centers when $e=1$, since its transform would otherwise have square at most $-2$. For $e=0$ choose a general minimal section avoiding the centers. Its transform $C_0$ has
$$
C_0^2=-e,\qquad C+C_0\equiv-K+qB,\qquad C\cdot C_0=2+q,\qquad q=v-e-2\ge0.
$$
For each of the two outer vertices $G$ with $\widetilde G^2=-1$, let $m_j(G)$ be its multiplicities at the successive blow-up centers. Adjunction on $W$ and disjointness of the strict transforms give
$$
-K\cdot G=1+\sum_j m_j(G),\qquad
C\cdot G=\sum_j m_j(C)m_j(G)\le\sum_j m_j(G),
$$
since $C$ is smooth. Thus
$$
C_0\cdot G\ge 1+q(B\cdot G)\ge1+q.
$$

In particular $G\ne C_0$, since $C_0^2\le0$. If $q=0$, then $e=1$, $v=3$ and $C^2=-1$. The curve $C_0$ is absent from the boundary by the no-tacnode assumption, just as in §3. Hence
$$
1+a=D\cdot C_0\ge 2(1-t)+2t=2,
$$
which contradicts $a<1$. If $q\ge1$, the only possible negative contribution is from $C_0$ itself, bounded below by $-e$ by (1). We get
$$
2-e+a=D\cdot C_0\ge (2+q)(1-t)+2(1+q)t-e=2+q+qt-e,
$$
again impossible. This proves the theorem.

## Scope and sources

The reverse implication uses the five curves as actual disjoint sections avoiding the proper base point. It gives no bound on the number of such sections carried by an arbitrary pencil. The case without that hypothesis remains open here.

The originating question, the positive construction, and the geometric inputs cited above are from S. Jang, J. Kim and A. Perepechko, [*Polar Cylinders of Conic Bundle Type on Smooth Del Pezzo Surfaces of Degree Two*, arXiv:2612.13538v1](https://arxiv.org/abs/2612.13538v1), especially Definition 5.1, Propositions 5.3 and 5.7, and Remark 5.15. Their coefficient bound in Lemma 3.5 uses I. Cheltsov, J. Park and J. Won, [*Cylinders in del Pezzo surfaces*](https://doi.org/10.1093/imrn/rnw063), Theorems 1.2.3 and 5.2.3.
