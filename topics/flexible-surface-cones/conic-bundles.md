# Two sections of a polar cylinder pencil on a degree-two del Pezzo surface

Work over an algebraically closed field of characteristic zero. Let $S$ be a smooth del Pezzo surface of degree two, let $\beta:S\to\mathbb P^1$ be a conic bundle with fiber class $B$, and set $H_a=-K_S+aB$. An $H_a$-polar cylinder is an open subset isomorphic to $\mathbb A^1\times Z$ with $Z$ an affine curve, whose complement supports an effective real divisor numerically equivalent to $H_a$. Closing the affine-line fibers gives the cylinder pencil. Its base completes to $\mathbb P^1$ since $S$ is rational. A tacnodal pair for $\beta$ consists of two $(-1)$-sections meeting at a single point with intersection multiplicity two.

**Theorem.** For $0<a\le 1$ the following are equivalent.

1. The conic bundle admits a tacnodal pair.
2. There is an $H_a$-polar cylinder whose pencil has an ample general member $F$ and six pairwise disjoint smooth curves avoiding its base point and becoming sections on resolution.
3. There is an $H_a$-polar cylinder with ample general pencil member and at least two pairwise disjoint smooth curves avoiding its base point and becoming sections on resolution.

More precisely, suppose there is no tacnodal pair and an $H_a$-polar cylinder has ample general pencil member and base point $p$. Every smooth curve avoiding $p$ that becomes a section on resolution is a component of a reducible $\beta$-fiber. At most one such curve exists.

**Corollary without a section hypothesis.** If the pair does not exist and $0<a\le1$, any $H_a$-polar cylinder must satisfy $B\cdot F\ge11$ (see §7).

The implication 1 $\Rightarrow$ 2 is [Jang, Kim and Perepechko, Proposition 5.3](https://arxiv.org/pdf/2612.13538v1#page=12), and 2 $\Rightarrow$ 3 is immediate. The reverse implication below has no bound on $B\cdot F$. It addresses the six-section case of [their Remark 5.15](https://arxiv.org/pdf/2612.13538v1#page=18). Write $K=K_S$.

## 1. Two fibers and nine curves

Suppose that there is no tacnodal pair. Consider any $H_a$-polar cylinder with ample general pencil member $F$. It has a base point because $F^2>0$. Denote the unique proper base point by $p$. Use the minimal sequence of point blow-ups $\psi:W\to S$ resolving it, and write $\varphi:W\to\mathbb P^1$ for the resulting ruling. We recall the geometry from [Jang, Kim and Perepechko, §2 and Lemma 2.10](https://arxiv.org/pdf/2612.13538v1#page=5).

The exceptional divisor $R$ is a tree with a unique horizontal component, the last exceptional curve $E$, a section. Each center after the first lies on the preceding exceptional curve. Indeed the general member has only one place at infinity, as it contains an affine line, and the proper and infinitely near base points follow that place. Thus each exceptional component other than $E$ has square at most $-2$. There are at least two blow-ups, since one would give $F^2=1$ and $-K\cdot F=3$ by the blow-up formulas, whereas $K+F$ is nef and big by [Proposition 4.4](https://arxiv.org/pdf/2612.13538v1#page=9). The last exceptional curve $E$ meets one or two components of $R-E$.

Each nonexceptional fiber component meets $R$. Otherwise its image would be disjoint from a general pencil member, contrary to ampleness. The union of $R$ and any finite selection of whole fibers has a tree as its dual graph, as can be seen by including also the fibers containing vertical components of $R$. Indeed each fiber support is a tree and $E$ meets it once at a smooth point. Consequently every nonexceptional component is a leaf attached to $R$ and these leaves are pairwise disjoint on $W$. Their images all pass through $p$ and are disjoint away from $p$. Every reducible fiber contains a vertical exceptional curve, since a fiber with only leaves attached to $E$ has just one component. Each connected component of $R-E$ lies in one fiber and meets $E$ once. Thus at most two fibers are reducible. In a reducible fiber the component meeting $E$ belongs to $R-E$.

Choose two distinct fibers containing all reducible fibers among them. Denote the pushforwards by
$$
F_0=\sum_{i\in I} n_i C_i,\qquad F_\infty=\sum_{i\in J} n_i C_i.
$$
There are nine curves $C_i$. In fact, for $N$ blow-ups, $\rho(W)=8+N$. A ruled surface blown up in fibers has $\sum_f(\#\operatorname{Irr}(f)-1)=\rho(W)-2$, so the two fibers contain $8+N$ components in total. Exactly $N-1$ of these are exceptional. The nine classes span $\operatorname{Pic}(S)_{\mathbb R}$, since a section and all fiber components generate $\operatorname{Pic}(W)$ by the ruled surface description, and we can push forward, with $E$ mapping to a point and all other fibers equivalent to $F_0$.

We may take an effective representative
$$
D=\sum x_i C_i\equiv H_a,\qquad x_i>0,
$$
whose complement is a cylinder. Indeed the original boundary components are vertical on resolution. First delete the parameters of the two chosen fibers from the cylinder base whenever present. This preserves polarity by [Lemma 4.1](https://arxiv.org/pdf/2612.13538v1#page=8). Now all the nonexceptional components in the chosen fibers occur in the boundary. All other boundary fibers are irreducible, and their coefficients can be redistributed onto the chosen fibers by linear equivalence. The new complement is the restriction of the ruling to the base minus two points with the section removed, hence a cylinder. Indeed a projective-line bundle with a section removed is an affine-line bundle, trivial over $\mathbb G_m$ by vanishing of the Picard group and of $H^1(\mathcal O)$.

Because the classes span and the coefficients are positive, we can decrease $a$ slightly if necessary. Henceforth $0<a<1$. Moreover
$$
0<x_i<1,\qquad x_i<a\quad\text{if }B\cdot C_i=0. \tag{1}
$$
The weak bounds follow from [Lemmas 4.3 and 3.5](https://arxiv.org/pdf/2612.13538v1#page=7) in the absence of a tacnodal pair. Both signs of a sufficiently small multiple of $F_0-F_\infty$ can be added without changing support, giving strictness.

## 2. A section avoiding the base point must be vertical for the conic bundle

Let $T$ be any smooth curve on $S$ avoiding $p$ and becoming a section. We have $F\cdot T=1$, so $T$ is a $(-1)$-curve since nefness of $K+F$ forces $-K\cdot T=1$ and adjunction gives $T^2=-1$. In each chosen fiber it meets exactly one multiplicity-one leaf with intersection number one, since it avoids $p$. Write $C,G$ for these two images and $x,y$ for their coefficients. With $b=B\cdot T$ we obtain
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

## 3. Two sections and their boundary curves

Take two distinct sections $T_1,T_2$ as in §2. They are components of distinct reducible $\beta$-fibers. Indeed both components of the same fiber cannot have $F$-degree one, since this would give $B\cdot F=2$, excluded by [Proposition 5.7](https://arxiv.org/pdf/2612.13538v1#page=14). In particular $T_1,T_2$ are disjoint.

Each $T_i$ meets a pair of boundary curves, one in each chosen fiber of $\varphi$, with weights summing to one. The pairs are distinct, since otherwise the $T_i$ would have identical intersections with nine spanning classes and hence with themselves and each other. A $\beta$-vertical endpoint of a pair can only be the other component of the $\beta$-fiber containing $T_i$. As that endpoint contains $p$, at most one pair has such an endpoint. This possibility concerns only the fiber through $p$, and even for that fiber we allow both endpoints to be horizontal.

The pairs must overlap. If all four endpoints were distinct and horizontal, they would already contribute at least two to $D\cdot B=2$, with further horizontal terms remaining since at most two boundary curves are vertical. If all four were distinct and one vertical, both chosen fibers would be reducible. By the interchange of endpoints proved in the first three paragraphs of §4, that vertical endpoint could then be paired with either of two distinct opposite endpoints to give two distinct sections avoiding $p$. Both would be vertical by §2 and meet the same vertical endpoint. Only its partner in the same $\beta$-fiber could do so.

Thus there is a common endpoint $C$, necessarily horizontal since it meets two distinct vertical sections. Write $1-t$ for its weight and $t$ for the weight of each outer endpoint, with $0<t<1$.

### Excluding a vertical outer endpoint

Suppose the outer endpoints are a vertical curve $V$ and a horizontal curve $G$, labelled so that $T_1$ meets $G$ and $T_2$ meets $V$. Put $b=B\cdot C$. Then $b\ge2$ because $B\equiv V+T_2$, $C\cdot T_2=1$ and $C$ meets $V$ at $p$. The degree bound
$$
2=D\cdot B>b(1-t)+t(B\cdot G)
$$
forces $B\cdot G=1$. Thus $G$ is a smooth $\beta$-section and meets $V$ transversely at $p$.

Contract the six components meeting $G$, including $V$ and $T_1$. Write $\bar G\sim s+v f$, $\bar C\sim b s+u f$ on $\mathbb F_e$ as in §2, so $v\ge3$. No other contracted component $A$ meets $C$. Indeed $A$ cannot belong to the boundary since it lies on a different $\beta$-fiber from $V$ and would have to contain $p$. If $A$ met $C$, then $D\cdot A=1$ would be exhausted by $C,G$. Its intersections with all nine classes would equal those of $T_1$, impossible. Thus the image of $C$ has multiplicities $b-1$ and one at the centers of $V$ and $T_1$, respectively, and avoids the other centers.

Choose a minimal section avoiding the centers, possible as in [Lemma 2.4](https://arxiv.org/pdf/2612.13538v1#page=4). Its transform avoids $p\in V$ and hence is outside the boundary. Intersecting with it yields
$$
(v-e)t+(u-eb)(1-t)\le 2-e+a<3-e,\qquad 0\le u-eb\le 2-e.
$$
The last bound uses $v\ge3$ and integrality. The intersection and genus formulas give
$$
C\cdot G=u+(v-e-1)b\ge(v-1)b,\qquad
2p_a(C)=(b-1)(2u-(e+1)b)\le 2(b-1).
$$
The curve $C$ has one branch at $p$ since its strict transform meets the exceptional tree in just one point. Choose regular parameters $x,y$ with $G=(x=0)$ and $V=(y=0)$. Their orders along this branch are $C\cdot G\ge2b$ and $C\cdot V=b-1$, since all intersections are at $p$. For $b\ge3$, blowing up twice along $G$ gives local parameters $x/y^i,y$ for $i=1,2$. Hence the first two multiplicities of $C$ are $b-1$ and the third is at least two. This gives
$$
2p_a(C)\ge2(b-1)(b-2)+2>2(b-1),
$$
a contradiction.

Thus $b=2$ and $C$ is smooth at $p$ and away from $p$. Both chosen fibers are reducible, since one contains $G,V$ and $C$ cannot be a whole member by Proposition 5.7. The square argument of §4 applies to $G,V$, using only smoothness of $C$ and the two pairs. The square of $\widetilde V$ is at most $-2$ since $V$ is a $(-1)$-curve through $p$. Hence $\widetilde G^2=-1$. As both $C,G$ are smooth with disjoint transforms, their intersection is at most the number of centers on $G$, so
$$
2(v-1)\le C\cdot G\le G^2+1=2v-e-5,
$$
which is impossible.

### The two horizontal pairs

Write $G_1,G_2$ for the two outer endpoints. Now $B\cdot C=1$, since otherwise these three curves contribute at least $2(1-t)+2t=2$ to $D\cdot B$, leaving further horizontal components. Both chosen fibers are reducible. One contains $G_1,G_2$, and the other contains $C$, which cannot be the whole fiber since $F\cdot B\ge2$ by ampleness and the existence of reducible $\beta$-fibers.

## 4. Two descriptions of the blow-ups

Contract each reducible fiber of $\varphi$ to its component meeting $E$, keeping that component and contracting the others. Such a contraction to a smooth ruling exists for any chosen multiplicity-one component. Indeed in a construction by point blow-ups of a smooth fiber, one can retain the original component, or switch it when a smooth point on it is blown up, by contracting its old transform instead. Inductively, if the desired component was created in the last blow-up, the center was a smooth point of a multiplicity-one component. Retain the latter in the previous surface and perform this elementary transformation, since the center avoids all other components. For an older desired component just undo the last blow-up first.

No contracted curve meets $E$, so the result is $\mathbb F_1$ with $E$ its negative section. The next arguments use only the incidence of the two pairs and smoothness of their common endpoint in the square calculation. They apply also to the mixed case in §3, with the same labels for the two outer endpoints. Denote the retained fibers by $L,M$, with $C$ over $L$ and the $G_i$ over $M$. A section $T_i$ maps to a section disjoint from $E$, of square one. Thus exactly two blow-up centers in the construction of $W$ from $\mathbb F_1$ lie on it. It must pass through at least one center on each of $L,M$, because the retained components are exceptional for $\psi$ and the $T_i$ avoid $R$. So it passes through just one proper center on each fiber. Its two endpoint leaves are precisely the strict transforms of the first exceptional curves over these centers.

Conversely, any two such endpoints on opposite sides, even from different pairs, give a section avoiding $p$. Blow down $E$ on $\mathbb F_1$ to the plane. The line joining the two proper centers misses the image of $E$ since the centers are on distinct ruling fibers. Its transform meets the two first exceptional curves away from their intersections with the retained components. No later blow-up can affect those two points. Indeed each of the two first exceptional curves ends as a leaf, so no blow-up can have occurred at a smooth point of it away from the rest of the fiber, as this would permanently increase its valency. The transformed line therefore avoids $R$, as claimed.

**At least one of $G_1,G_2$ has square $-1$ on $W$.** To see this, write $P$ for the strict transform of $M$, an exceptional curve of $\psi$ meeting $E$. Each $G_i$ whose strict transform has square at most $-2$ requires a further blow-up at the crossing of its first exceptional curve with $M$. In the final fiber the path from $P$ to this leaf therefore starts with a vertical exceptional curve of $\psi$. Different such leaves give different neighbors of $P$, since they lie over distinct proper centers of $M$.

Suppose two such neighbors occur. In the sequence resolving the pencil over $p$, the next center after the creation of $P$ must lie on $P$ and all subsequent centers lie on the most recent exceptional curve. Thus among the neighbors of $P$ in $R$ only one can be younger than $P$. Indeed later blow-ups meeting $P$ after that next center must subdivide the edge to its sole younger neighbor. This younger neighbor is $E$. The two other neighbors must have been present at the creation of $P$, so the center creating it was a crossing of older exceptional curves. The next center was on $P$ away from both older neighbors, since otherwise one of the two adjacencies would have been lost. All older curves remain on the $P$ side of $R-E$, since blowing up a point or subdividing an edge preserves their connectedness to $P$ after deleting the final vertex $E$ adjacent to $P$.

A smooth curve on $S$ cannot follow a blow-up sequence through a center at the intersection of two exceptional curves. Its strict transform remains transverse to the last exceptional curve it meets and avoids exceptional crossings. In particular it cannot meet $P$ or any later exceptional curve here, as all later centers lie over this crossing. But the smooth curve $C$ must meet $R$ on the $L$ side, where all exceptional components were created later than $P$. This contradiction proves the assertion.

## 5. The complementary section

Contract the six components of reducible $\beta$-fibers meeting the section $C$ and again write $Y=\mathbb F_e$ and $\overline C\sim s+v f$, where $v\ge3$. The minimal section avoids the six centers when $e=1$, since its transform would otherwise have square at most $-2$. For $e=0$ choose a general minimal section avoiding the centers. Its transform $C_0$ has
$$
C_0^2=-e,\qquad C+C_0\equiv-K+qB,\qquad C\cdot C_0=2+q,\qquad q=v-e-2\ge0.
$$
For any leaf $G$ attached directly to $P$, its fiber multiplicity is one and its square on $W$ is $-1$, by intersection with the full fiber since $P$ has multiplicity one. It comes from a first blow-up over $M$ and can be paired with $C$ as in §4. Hence its coefficient is $t$ by §2. Moreover $G$ is $\beta$-horizontal. Otherwise the resulting section would be the other component $T$ of the same $\beta$-fiber, giving $1=C\cdot B=C\cdot T+C\cdot G\ge2$.

Let $m_j(G)$ be the multiplicities of $G$ at the successive blow-up centers over $p$. Adjunction on $W$ and disjointness of the strict transforms give
$$
-K\cdot G=1+\sum_j m_j(G),\qquad
C\cdot G=\sum_j m_j(C)m_j(G)\le\sum_j m_j(G),
$$
since $C$ is smooth. Thus
$$
C_0\cdot G=1+q(B\cdot G)+\sum_j (1-m_j(C))m_j(G)\ge1+q. \tag{2}
$$

The contributions of all leaves attached directly to $P$ to $D\cdot C_0$ must total strictly less than $(2+q)t$. Indeed, if $q=0$, then $e=1$, $v=3$ and $C^2=-1$. The curve $C_0$ is absent from the boundary by the no-tacnode assumption, just as in §2. The contribution remaining after $C$ is
$$
1+a-2(1-t)<2t.
$$
If $q\ge1$, the only possible negative contribution is from $C_0$ itself, bounded below by $-e$ by (1). Thus the available amount is at most
$$
2-e+a+e-(2+q)(1-t)=(2+q)t+a-q<(2+q)t.
$$

By §4 at least one of $G_1,G_2$ is attached directly to $P$. By (2) exactly one leaf in the entire fiber is so attached. Call it $G$, and write $G'$ for the other of $G_1,G_2$. Since $1+q\le C_0\cdot G<2+q$, equality holds in (2). Also $q\le1$, because for $q\ge2$ the bound $(2+q)t+a-q$ is less than $(1+q)t$ as $a,t<1$. In particular
$$
r=C^2=2q+e-2\le1.
$$

## 6. The last chain of blow-ups

Write $E_j$ for the exceptional curve created at the $j$-th center over $p$, always taking strict transforms, so $E_N=E$. Suppose $C$ passes through the first $h$ centers. It has multiplicity one there and zero afterwards. These centers are free, in the sense that after the first they lie on just one exceptional curve, and $C$ attaches to $E_h$. By equality in (2), $G$ passes through no center after $h$. Its attachment $P$ must be $E_\ell$ with $\ell<h$, since the two leaves are in different fibers. Here and below a leaf attaching to $E_j$ has its last center at index $j$, as it meets the exceptional tree in just one point.

Since $P$ meets $E_N$, every center after $\ell$ must be on the successive transforms of $P$. Once a center is off $P$ all later ones are off it as well. Hence $\ell=h-1$, and after the free center creating $E_h$ the remaining $w=N-h\ge1$ blow-ups are all at crossings of $P$ with the latest exceptional curve. The $L$ side of the tree is therefore the chain
$$
E_{N-1}, E_{N-2},\ldots,E_h
$$
of length $w$, all of square $-2$. On the $M$ side we have $E_1,\ldots,E_{h-2},P$, all of square $-2$ except $P$, whose square is $-(w+2)$.

On either chain let the multiplicities refer to the full $\varphi$-fiber. At a vertex of square $-2$, twice its multiplicity equals the sum of neighboring chain multiplicities plus the multiplicities of all attached leaves. This is just the intersection with the fiber, taking missing neighbors to have multiplicity zero. Starting the $L$ chain at $E_{N-1}$, the multiplicity is one there, since it meets $E$. Hence the successive differences, starting from zero before the chain, are at most one. At $E_h$ the multiplicity is $h-r$, since the attached leaf $C$ has multiplicity one and square $r-h$ on $W$. Therefore
$$
w\ge h-r\ge h-1.
$$

On the other side $G'$ attaches to some $E_j$ with $1\le j\le h-2$, so in particular this chain before $P$ is nonempty. Put $u_i$ equal to the multiplicity of $E_i$ there and $u_0=0$. Since $P$ has multiplicity one and its only attached leaf is $G$ of multiplicity one, intersection with $P$ yields
$$
u_{h-2}=w+1\ge h.
$$
But $G'$ is smooth on $S$. Its strict transform meets $E_j$ once transversely and all the first $j$ centers are free. Blowing down in reverse order therefore keeps it smooth, with multiplicity one at each of these centers. As its fiber multiplicity is one and $(G')^2\ge-1$ on $S$, we have
$$
u_j=-\widetilde{G'}^{\,2}=j-(G')^2\le j+1.
$$
The integer differences $u_i-u_{i-1}$ are nonincreasing up to $j$ and drop by at least one immediately after $j$ because of the attached leaf. Their value at $j$ is at most $(j+1)/j\le2$, so all later differences up to $h-2$ are at most one. This gives $u_{h-2}\le h-1$, the desired contradiction.

## 7. A degree bound without a section hypothesis

**Corollary.** Assume $0<a\le1$ and that $\beta$ admits no tacnodal pair. Then every $H_a$-polar cylinder has an ample pencil with $B\cdot F\ge11$.

By [Theorem 4.5 and Proposition 5.7 of Jang, Kim and Perepechko](https://arxiv.org/pdf/2612.13538v1#page=10) the pencil is ample and $k=B\cdot F\ge7$. Let $m=m_1$ be its first multiplicity and put $s_0=\sum_j m_j$. In each reducible $\beta$-fiber choose the component $A_i$ of smaller $F$-degree, breaking ties arbitrarily. Sort $c_i=F\cdot A_i$ in increasing order.

We refine the proximity estimate in [their proof of Proposition 5.7, equations (5.9)–(5.12)](https://arxiv.org/pdf/2612.13538v1#page=14). The identities $F^2=\sum m_j^2$, $-K\cdot F=2+s_0$ and $(K+F)^2=\sum m_j(m_j-2)-2>0$ force $m\ge3$. The $\beta$-fiber through $p$ gives $m\le k$. The last multiplicity is one. Each earlier $m_i$ is the sum of the later multiplicities at centers on $E_i$, by intersecting the resolved general member with this vertical curve. Beyond the next center these contributions total $\delta_i=m_i-m_{i+1}\ge0$. Every center is on at most one exceptional curve older than the immediately preceding one. Thus
$$
r_i=\sum_{j\ge i+2}m_j-(m_i-1)\ge0,
$$
since $m_i-1=\sum_{\ell=i}^{N-1}\delta_\ell$ counts exactly the multiplicities of those centers with $j\ge i+2$ on an older exceptional curve $E_\ell$ with $i\le\ell\le j-2$. In particular $s_0\ge2m$ by taking $i=1$ and using $m_2\ge1$.

We have
$$
\begin{aligned}
U&=2k(k-1)-\sum_{i=1}^6 c_i(k-c_i)
   =ks_0-F^2\\
 &= (k-m)s_0+m(m-1)+\sum_{i<N}\delta_i r_i.
\end{aligned}
$$
The first equality with $ks_0-F^2$ follows by substitution on the ruled model below. For the last, expand
$\sum_j m_j(m-m_j)=\sum_{i<N}\delta_i\sum_{j>i}m_j$
and telescope using $\delta_i(m_{i+1}+m_i-1)=m_i(m_i-1)-m_{i+1}(m_{i+1}-1)$.

In fact $\sum_{i<N}\delta_i r_i$ cannot be one. Whenever $\delta_i>0$, the center $i+2$ lies on $E_i$, since leaving $E_i$ prevents all later centers from returning to it. This center is the crossing of $E_i$ and $E_{i+1}$. No subsequent center can lie on a curve older than $E_i$. Thus for each strict drop $r_i$ counts exactly the sum of multiplicities of free centers among $j\ge i+2$. These sums are nonincreasing over the strict drops. If the total were one, the first strict drop at some $i$ would satisfy $\delta_i=r_i=1$. Then $m_i=m$, $m_{i+1}=m-1$ and $m_{i+2}=1$, because $m_{i+2}\le\delta_i$. As $m\ge3$, the next drop is also strict. Its sum $r_{i+1}$ equals $r_i$ because center $i+2$ is a crossing. This gives another positive contribution, a contradiction.

Any $(-1)$-curve of $F$-degree one misses $p$ since $m\ge3$, and becomes a section. Thus by §§2–6 it is vertical for $\beta$, and at most one such curve exists. In particular $c_2\ge2$.

Contract all $A_i$ to $Y=\mathbb F_e$ and write $F\equiv ks+bf-\sum c_i A_i$ using pullback notation. Then
$$
s_0=2b+(2-e)k-2-\sum c_i,\qquad
F^2=2kb-ek^2-\sum c_i^2.
$$
For $e=1$ the negative section misses the centers. Its transform has $F$-degree $b-k\ge2$, as it is horizontal for $\beta$. For $e=0$ the opposite ruling through each center avoids the other centers, since otherwise its transform would have square at most $-2$. Its transform is a horizontal $(-1)$-curve and therefore $b-c_i\ge2$. Also $b\ge m$ by intersecting the image of the general member with the opposite ruling through the image of $p$. The multiplicity of the image there is at least $m$ even if $p$ is on a contracted component, since multiplicities cannot increase under point blow-ups.

It follows that $s_0\ge V$ where
$$
V=\max\left(2m,\ \min\left(2\max(m,c_6+2)+2k-2,\ 3k+2\right)-\sum c_i\right).
$$
For $k=7,8,9,10$ the maxima of $U-(k-m)V-m(m-1)$ are respectively $-11,-10,-6,1$. The accompanying [integer check](check.py) enumerates all nondecreasing six-tuples with $1\le c_i\le\lfloor k/2\rfloor$, $c_2\ge2$, and all $3\le m\le k$. It also verifies that the only nonnegative case is $k=m=10$ with $c=(1,2,2,2,2,2)$. In this case $(k-m)V=(k-m)s_0=0$ and $U=91$, forcing $\sum\delta_i r_i=1$, already excluded. This proves the bound.

## Scope and sources

Without a tacnodal pair this leaves the unrestricted existence problem for pencils of $B$-degree at least eleven having zero or one section avoiding the base point. The implication from two sections uses only the geometric argument in §§1–6.

The originating question, the positive construction, and the geometric inputs cited above are from S. Jang, J. Kim and A. Perepechko, [*Polar Cylinders of Conic Bundle Type on Smooth Del Pezzo Surfaces of Degree Two*, arXiv:2612.13538v1](https://arxiv.org/abs/2612.13538v1), especially Definition 5.1, Propositions 5.3 and 5.7, and Remark 5.15. Their coefficient bound in Lemma 3.5 uses I. Cheltsov, J. Park and J. Won, [*Cylinders in del Pezzo surfaces*](https://doi.org/10.1093/imrn/rnw063), Theorems 1.2.3 and 5.2.3.
