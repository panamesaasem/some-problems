# Maximal tori of ranks two and three on a cancellative variety's cylinder

Work over an algebraically closed field $k$ of characteristic zero. All tori are algebraic, act regularly and are maximal by inclusion when called maximal. The automorphism group is the full group of regular automorphisms.

## The example and the classification

Let $D$ be the affine curve obtained by identifying $0$ and $1$ in the affine line. Explicitly,

$$
k[D]=k+t(t-1)k[t].
$$

Set $Y=D\times\mathbb G_m\times\mathbb A^1$ and $X=Y\times\mathbb A^1$. Write $s$ for the invertible coordinate.

**Theorem.** The ranks of maximal tori of $X$ are exactly $\{2,3\}$. Their conjugacy classes are parametrized as follows.

| Rank | Parameters |
| --- | --- |
| $2$ | the positive integers |
| $3$ | $k^\times$ modulo $c\sim c^{-1}$ |

Moreover, $Y$ is cancellative. In particular, even the conjunction of infinitely many conjugacy classes of maximal tori and different maximal ranks on a cylinder does not imply non-cancellation of its base.

This answers [Gaifullin and Petrov, Question 11.5](https://arxiv.org/pdf/2607.13593v1#page=46) affirmatively and rules out $(2)\Rightarrow(1)$ and $(3)\Rightarrow(1)$ in their Question 11.8. The fourfold is rational, irreducible and nonnormal. The construction uses no counterexample to cancellation for affine space.

We prove the result for an arbitrary number $r\ge 1$ of nodes. Fix disjoint pairs $(a_i,b_i)$ of distinct points of $\mathbb A^1$, with all $2r$ entries different. Replace $k[D]$ by

$$
R=\{f\in k[t]\mid f(a_i)=f(b_i)\text{ for all }i\}.
$$

The rank set and cancellation assertion remain unchanged. The classification below describes both kinds of tori with arbitrarily many parameters as $r$ grows.

## 1. The base is intrinsic

Write $B=D\times\mathbb G_m$. The normalization of $X$ is

$$
\widetilde X=\mathbb A^1_t\times\mathbb G_{m,s}\times\mathbb A^2_{x,y}.
$$

Indeed $p=\prod_i(t-a_i)(t-b_i)$ satisfies $p k[t]\subset R$. The polynomial algebra $k[t]$ is finite over $k[p]$, so $R$ is finite over $k[p]$ as well. The rings $R$ and $k[t]$ have the same fraction field. The description of the normalization now follows also after adjoining $s^{\pm1},x,y$. The original ring consists of the functions with equal values at the paired sections, as polynomials in the other variables. Polynomial interpolation shows that precisely those pairs are identified. The normalization is an isomorphism off $p=0$.

Every automorphism lifts to the normalization. An algebraic torus or additive group action lifts as an action by the universal property of normalization applied to the product with the group, with the identities checked on a dense open set. The lift permutes the divisors above the nodes, preserving their pairing. It sends $s$ to $\lambda s^{\pm1}$ by the description of units modulo constants. It sends $t$ to $\alpha t+\beta$ with $\alpha\in k^\times$ and $\beta\in k$. In fact, for two different marked values $d,e$ the pullbacks of $t-d,t-e$ are units times $t-d',t-e'$ for distinct marked values $d',e'$. Subtraction forces the two units to be equal and constant. Consequently every automorphism descends to an automorphism of $B$ of the displayed form.

A connected group as above fixes $t$. An additive group fixes $s$ too, and a torus acts on $s$ by a character. A torus fixing $s$ will be called vertical. The rank of a vertical torus is at most two, by its faithful action on the generic plane. In general the rank is at most three.

## 2. Diagonalizing the plane over a factorial base

We use [Kuroda, *Subgroups of polynomial automorphisms with diagonalizable fibers*, Theorem 2.3](https://arxiv.org/pdf/1410.3181v1#page=5). For a PID over $k$, an action of a diagonalizable group on the polynomial plane over that PID, trivial on the base, admits a pair of eigenvector coordinates. This is the formulation for a subgroup of a split torus in Kuroda's terminology, applied to the character grading. In particular it applies to finite diagonalizable groups in our setting. For the case of a factorial affine curve over the complex numbers see also [Kraft and Russell, Theorem 4](https://arxiv.org/pdf/1204.3196#page=2).

**Lemma.** Let $A$ be a factorial finitely generated $k$-domain. Any action of a torus over $A$ on $A[x,y]$ is diagonal in some polynomial coordinates over $A$.

**Proof.** Write $F=\operatorname{Frac} A$. Use Kuroda over $F$ to obtain eigenvector coordinates $u,v$ with weights $\gamma,\delta$. If both weights vanish the action is trivial. Three cases remain.

* If a cocharacter pairs positively with both weights, its grading on $A[x,y]$ is nonnegative with degree-zero part $A$, by injection into $F[u,v]$ and $F\cap A[x,y]=A$. The ideal $I$ of positive degrees defines a section, so $I/I^2$ is free of rank two over $A$ (translate the section to the origin). Its torus weight decomposition consists of one free summand or two projective lines, which are free by factoriality. Lift a homogeneous basis to torus eigenvectors in $I$. Induction on the positive degree shows that they generate the algebra, since the error after lifting lies in $I^2$. They are independent by transcendence degree.
* If the two weights are nonzero and on opposite rays, each choice of eigenvector coordinates over $F$ is unique up to scaling and ordering. Indeed any eigenvector of positive weight for a cocharacter separating the two weights is divisible by the positive variable, and an eigenvector coordinate is irreducible. The negative variable is treated the same way. Clear denominators and divide by contents to make $u,v$ primitive in $A[x,y]$. At every height-one prime Kuroda gives eigenvector coordinates over the DVR. By uniqueness over $F$ they agree with the primitive pair up to units and ordering, since a coordinate over a DVR stays nonconstant upon reduction. Thus the expressions of $x,y$ in $F[u,v]$ have coefficients in every height-one localization, hence in $A$.
* If $u$ has weight zero and $v$ nonzero, the invariant ring over $F$ is $F[u]$. A different such pair is $a u+b,c v$ with $a,c\in F^\times$ and $b\in F$, by the invariant ring and irreducibility. First subtract the constant term of $u$ in $x,y$, and then make both coordinates primitive as above. At each DVR normalize the invariant coordinate to have zero constant term as well. The translation ambiguity disappears, and the same intersection argument applies.

These cases exhaust the weight pairs. $\square$

The lemma is used for the vertical actions on the normalization, with $A=k[t,s^{\pm1}]$. It makes no assertion about finite groups over arbitrary factorial bases.

## 3. Equivariant changes at the nodes

Let $C$ be $k$ or $k[s^{\pm1}]$. Suppose a diagonalizable group $H$ acts diagonally on a plane over $C$, trivially on $C$. Let $h$ be a polynomial plane automorphism over $C$ commuting with $H$ and of Jacobian determinant one.

**Interpolation lemma.** There is a diagonal matrix $d=\operatorname{diag}(z,z^{-1})$ with $z\in C^\times$ and a polynomial family $P_w$ of equivariant automorphisms over $C[w]$ with $P_0=1$, $P_1=d h^{-1}$.

**Proof.** The vector $h(0)$ is fixed by $H$. Removing it gives $g=h-h(0)$ with linear part $M\in\mathrm{SL}_2(C)$. The family $w^{-1}g(w\,\cdot)$ is polynomial with polynomial inverse obtained in the same way from $g^{-1}$. Its value at zero is $M$. Consequently $h M^{-1}$ is connected to the identity by a polynomial family, using also translation by $w h(0)$. If the two characters differ then $M$ is diagonal and we take $d=M$. If the characters coincide then $H$ acts by scalars. Take $d=1$ and connect $M$ to the identity by writing it as a product of elementary matrices and multiplying every off-diagonal entry in these factors by $w$. This factorization follows by the Euclidean algorithm over $k$ or the Laurent polynomial ring in one variable (remove powers of $s$ before polynomial division). Products and inverses of these families give the asserted endpoints. $\square$

Here is the application. Start with an action over $C[t]$ diagonalized by a plane coordinate change $F_t$ on the normalization. In the new coordinates the gluing from $a_i$ to $b_i$ is

$$
h_i=F_{b_i} F_{a_i}^{-1}.
$$

Each $h_i$ commutes with the diagonal action and has Jacobian one, because the Jacobian of $F_t$ is a unit of $C[t]$, independent of $t$. Use the lemma with $w$ a polynomial in $t$ equal to one at $b_i$ and zero at all other marked points. Composing all these changes makes every gluing diagonal,

$$
d_i(s)=\operatorname{diag}(z_i(s),z_i(s)^{-1}).
$$

For $C=k$ the entries are constants. Conversely, every such list defines a variety isomorphic over the base to the original product. Indeed, each $d_i$ is a product of elementary matrices. Interpolating from the identity to each $d_i$ as above gives a single change of coordinates over $C[t]$ taking the identity gluings to $d_i$. All descents here can equally be checked by the description of the coordinate ring as functions agreeing on identified pairs.

## 4. Every torus occurs in the list

For $z=(z_i)$ with $z_i=c_i s^{m_i}$, $c_i\in k^\times$, $m_i\in\mathbb Z$, use the diagonal gluings of Section 3. In this model let $V_z$ scale the two plane coordinates independently. If every $m_i=0$, let $W_z$ also scale $s$ independently. These define tori on $X$ up to conjugacy, since any two identifications of the model with $X$ differ by an automorphism.

Every vertical torus is contained, after such a change of model, in some $V_z$. Indeed it acts over $k[t,s^{\pm1}]$ on the normalization. Apply Sections 2 and 3.

Now let $T$ act on $s$ through a nontrivial character $\chi:T\to\mathbb G_m$. Put $H=\ker\chi$, possibly disconnected. On the slice $s=1$ we have an $H$-action over $D$. On the normalization of the slice Kuroda applies over $k[t]$. Section 3 with $C=k$ therefore identifies the slice equivariantly with a plane model with constant gluings and diagonal $H$-action.

Both plane characters of $H$ extend to characters of $T$, since $X^*(H)=X^*(T)/\mathbb Z\chi$, including its torsion. Denote the resulting diagonal representation by $\rho$. Write $F$ for the equivariant identification of the slice. On a point of the form $g\cdot p$ with $g\in T$ and $s(p)=1$, the formula

$$
g\cdot p\ \longmapsto\ (\chi(g),\rho(g)F(p))
$$

gives a $T$-equivariant isomorphism to the product of $\mathbb G_m$ and the constant-gluing slice, where $\rho$ acts only in the plane. The formula is independent of the choice of $g$ by $H$-equivariance. For regularity in both directions, pull back along $\chi$ on the $s$-factor. This map is faithfully flat, since in torus coordinates it is projection followed by a nonzero power map. On this cover both formulas are regular by the action and its inverse. They agree on overlaps and descend (equivalently, use the equalizer for faithfully flat extensions of affine coordinate rings).

Thus every nonvertical torus lies in a $W_z$ with constant gluings, up to conjugacy. In particular the finite kernel case for a one-dimensional torus introduces no additional maximal tori.

## 5. Maximality and conjugacy

The $W_z$ are maximal by the rank bound. A $V_z$ with constant gluings is properly contained in $W_z$. Suppose some $m_i\ne0$. Any element of a torus containing $V_z$ commutes with both independent coordinate scalings. On the normalization, in the chosen model, it must have the form

$$
(t,s,x,y)\longmapsto(t,\lambda s,A(t,s)x,B(t,s)y).
$$

The coefficients are units of $k[t,s^{\pm1}]$, hence independent of $t$. Compatibility at the nodes now gives $z_i(\lambda s)=z_i(s)$ for all $i$. The possible $\lambda$ form a finite group, so the containing torus is vertical and equals $V_z$. This proves the rank assertion.

For completeness, conjugacy within each row is determined by the following rule. Take an affine transformation of $t$ preserving the marked pairs as unordered pairs, with induced permutation $\pi$ and orientation signs $\epsilon_i$ ($+1$ for preserved order). Take also $\lambda\in k^\times$ and $\eta,\sigma\in\{1,-1\}$. Then the lists $z,z'$ are equivalent precisely when such choices give

$$
z'_{\pi(i)}(\lambda s^\eta)^{\epsilon_i}=z_i(s)^\sigma
\qquad\text{for all }i.
$$

Indeed a conjugating map takes the vertical torus to the vertical torus, since the latter is the kernel on the intrinsic base in both models. Its lift must act on the two plane coordinates by units times a permutation. To see this, both components are eigenvectors for the two independent scalings, hence monomials times base functions. The inverse forces the exponents to give a permutation matrix and the coefficients to be units. These units are independent of $t$, and checking the gluing gives the formula, with $\sigma=-1$ for interchanging the coordinates. Conversely the indicated base map and permutation alone realize the conjugacy when the formula holds.

For a single node this leaves $|m|$ in rank two, since rescaling $s$ absorbs the nonzero constant for $m\ne0$. In rank three it leaves $c$ up to inversion. With $r$ nodes the rank-three parameters have only finite identifications, and for a fixed nonzero exponent vector the rank-two constants have at most a one-dimensional rescaling and finitely many discrete identifications. The interpolations of Section 3 may be made algebraic in the constants by using the identity

$$
\begin{pmatrix}0&z\\-z^{-1}&0\end{pmatrix}
=E_{12}(z)E_{21}(-z^{-1})E_{12}(z)
$$

and multiplying by the analogous matrix at $-1$ to get $\operatorname{diag}(z,z^{-1})$. Here $E_{ij}(a)=I+a e_{ij}$.

## 6. Cancellation for the base of the cylinder

Suppose $X\simeq Z\times\mathbb A^1_w$ with $Z$ affine. The translations of $w$ fix $k[B]$ by Section 1. Thus $k[B]\subset k[Z]$, and the scaling of $w$ is a vertical torus. By Sections 2–4 it is diagonal in a model with gluings $\operatorname{diag}(z_i,z_i^{-1})$.

Its fixed locus is $Z$, of dimension three. Hence precisely one plane weight is zero. After switching coordinates if needed, this torus fixes the $x$ direction and scales the $y$ direction. The fixed locus is the line model glued with multipliers $z_i$. Its conormal line bundle in $X$ is trivial, being generated by $w$. On the normalization of the fixed locus, a generator is therefore represented by $A(t,s,x)\,dy$ in the normal coordinate, where $A$ is a unit of $k[t,s^{\pm1},x]$ and hence depends only on $s$. Equivalently, the pullback of the equation $w$ generates the ideal $(y)$, because both define the fixed section in the transverse line. Indeed the diagonal model is a direct sum of two line bundles over $B$ by Section 3, and its fixed subbundle is defined by the vanishing of the moving summand. Compatibility of the generator at $a_i,b_i$ forces $z_i^{-1}=1$ for each $i$. Thus the fixed line model is trivial and $Z\simeq B\times\mathbb A^1=Y$. $\square$

The argument treats the full regular automorphism group of a particular nonnormal affine fourfold. It gives no assertion about normal examples for Question 11.5, or about the two undecided ranks of maximal tori on complex affine space.
