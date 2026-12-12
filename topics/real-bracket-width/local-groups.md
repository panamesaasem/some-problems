# Local commutators in real semisimple Lie groups

Let $G$ be a finite-dimensional real Lie group with semisimple Lie algebra $\mathfrak g$. Denote the group commutator by $K(A,B)=ABA^{-1}B^{-1}$. A map is **open at a point** if it sends every neighborhood of the point onto a set containing a neighborhood of its value there.

**Corollary.** The map $K$ is open at $(1,1)$ precisely when $\mathfrak g$ has no simple ideal isomorphic to any of

$$
 \mathfrak{su}(p,q)\ (1\le p<q),\qquad
 \mathfrak{so}^{*}(4m+2)\ (m\ge1),\qquad
 \mathfrak e_{6(-14)} .
$$

In these surjective Lie algebra cases one can take both group factors at distance $O(\sqrt{\|\log U\|})$ from the identity for every sufficiently small target $U$. In the other cases there is an open cone of $Z$ such that $\exp Z$, for $Z$ small in that cone, has no presentation by a pair in a fixed neighborhood of $(1,1)$. This last assertion concerns the size of the two factors. It leaves the global group commutator problem separate.

## The local change of variables

The local equivalence for openness is already given in [D’Andrea and Maffei, *Commutators of Small Elements*, §2, in particular Remark 2.6](https://www.heldermann-verlag.de/jlt/jlt26/andla2e.pdf#page=5). We spell out the change of variables from their proof to keep track of the size of both factors. Their [Lemma 2.3 and Proposition 2.4](https://www.heldermann-verlag.de/jlt/jlt26/andla2e.pdf#page=4) use Rouvière’s identity with analytic maps $P,Q$ taking $(0,0)$ to the identity,

$$
 \exp(a+b)=P\exp(a)P^{-1}Q\exp(b)Q^{-1},
 \qquad P=P(a,b),\quad Q=Q(a,b).
$$

Take $a=x$, $b=-e^{\operatorname{ad}y}x$. Set

$$
 A=P\exp(x)P^{-1},\qquad B=Q\exp(y)P^{-1}.
$$

Then

$$
 K(A,B)=\exp(x-e^{\operatorname{ad}y}x)
       =\exp([\phi(\operatorname{ad}y)x,y]),\qquad
 \phi(t)=\frac{e^t-1}{t},\quad\phi(0)=1.
$$

The map $(x,y)\mapsto(\phi(\operatorname{ad}y)x,y)$ has identity differential at zero. In logarithmic coordinates $(x,y)\mapsto(A,B)$ has differential $(u,v)\mapsto(u,v+Lu)$ for a fixed linear $L$, because the differential of $(a,b)$ is $(u,-u)$. Both maps are analytic local diffeomorphisms. Composing with an inverse gives an analytic local diffeomorphism $F$ from a neighborhood of $(0,0)$ to one of $(1,1)$ with

$$
 \log K(F(x,y))=[x,y].
$$

In particular each change of coordinates and its inverse are locally Lipschitz for any fixed Euclidean norm and smooth Riemannian metric.

## Applying the width theorem

If no listed ideal occurs, the [classification and norm bound](README.md#3-quantitative-single-brackets) give every small $Z$ as $[x,y]$ with both norms bounded by $c\sqrt{\|Z\|}$. Applying $F$ proves the assertion. If a listed ideal occurs, the [open cone obstruction](README.md) excludes a whole cone from the image of the bracket. Use the same identity on a fixed neighborhood where $F^{-1}$ and the logarithm are defined. This proves the converse.

Even in the obstructed cases every sufficiently small target is a **product of two** small commutators. This openness statement is also in the cited Remark 2.6. For the quantitative version, write $Z=Z_1+Z_2$ with $Z_1=[A_1,D_1]$ and $Z_2=[A_2,D_2]$ using the [two fixed first factors](classical.md#the-upper-bound-and-the-centralizer-test). A linear right inverse gives $\|D_j\|\le c\|Z\|$. By reciprocal rescaling, each pair has both norms $O(\sqrt{\|Z\|})$. Apply $F$ to obtain commutators for $\exp Z_1,\exp Z_2$, then apply Rouvière’s identity to their product with the indicated conjugations by $P(Z_1,Z_2)$ and $Q(Z_1,Z_2)$. Conjugating both entries of each pair preserves the bound and gives the exact target $\exp Z$.

## On targets whose logarithm is attainable

Write $\mathcal B$ for the image of the Lie bracket. The [estimate restricted to this image](bounds-on-image.md) gives a sharper distinction. When $\mathcal B$ is closed, every sufficiently small $Z\in\mathcal B$ has $\exp Z=K(A,B)$ with both entries at distance $O(\sqrt{\|Z\|})$ from the identity. Conversely, if this assertion holds, the inverse change of coordinates gives the restricted estimate on all sufficiently small $Z\in\mathcal B$. Homogeneity extends it to all of $\mathcal B$, forcing closedness.

There is also a set-theoretic version. For any open identity neighborhood $U\subset G^2$ with compact closure in the coordinate chart of $F$, the positive dilations of $\log K(U)$ cover exactly $\mathcal B$ by homogeneity. The sets $\log K(U)$ and $\mathcal B$ themselves agree near zero precisely when $\mathcal B$ is closed. Sufficiency follows from the estimate. Otherwise, take $Z_j\in\mathcal B$ converging to $Z\notin\mathcal B$. If the sets agreed near zero, for one fixed sufficiently small $\lambda>0$ the elements $\lambda Z_j$ would be brackets of pairs in the bounded set $F^{-1}(U)$. Passing to a convergent subsequence of pairs gives $\lambda Z\in\mathcal B$, a contradiction.

In particular for $\mathfrak{su}(2,1)$ the local answer is exact. Inside the chart of the change of variables, all sufficiently small logarithms $X$ are attainable by small group commutators except those with $-iHX$ definite, where $H=\operatorname{diag}(1,1,-1)$. This follows from the [closed case of the unitary calculation](closedness.md#the-closed-case).
