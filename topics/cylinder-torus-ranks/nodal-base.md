# Maximal tori of ranks two and three with no maximal torus of rank one

Work over an algebraically closed field $k$ of characteristic zero. We consider algebraic tori acting regularly. Maximality means maximality by inclusion. The automorphism group is the full group of regular automorphisms.

Two independent examples answer [Gaifullin and Petrov, Question 11.5](https://arxiv.org/pdf/2607.13593v1#page=46). Sections 1–6 classify the maximal tori on a cylinder over a cancellative base, with infinitely many conjugacy classes in each rank. Section 7 gives a higher-dimensional rank formula. Section 8 gives an example in the least possible dimension, three, with a single conjugacy class in each rank. Both constructions use nonnormal affine varieties.

## The cylinder and its classification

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

This answers [Gaifullin and Petrov, Question 11.5](https://arxiv.org/pdf/2607.13593v1#page=46) affirmatively and rules out $(2)\Rightarrow(1)$ and $(3)\Rightarrow(1)$ in their Question 11.8. Removing the factor $\mathbb G_m$ also rules out $(2)\Rightarrow(3)$, as explained in Section 6. The fourfold is rational, irreducible and nonnormal. The construction uses no counterexample to cancellation for affine space.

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

A connected group as above fixes $t$. An additive group fixes $s$ too, and a torus acts on $s$ by a character. A torus fixing $s$ will be called vertical. The rank of a vertical torus is at most two, by its faithful action on the generic plane. Indeed, finitely many nonzero weight functions with characters generating the character lattice remain nonzero after localization in the base, and on their common nonvanishing locus the stabilizer is trivial. In general the rank is at most three.

## 2. Diagonalizing the plane over a factorial base

We use [Kuroda, *Subgroups of polynomial automorphisms with diagonalizable fibers*, Theorem 2.3](https://arxiv.org/pdf/1410.3181v1#page=5). For a PID over $k$, an action of a diagonalizable group on the polynomial plane over that PID, trivial on the base, admits a pair of eigenvector coordinates. This is the formulation for a subgroup of a split torus in Kuroda's terminology, applied to the character grading. In particular it applies to finite diagonalizable groups in our setting. For complex factorial affine curves see also [Kraft and Russell, *Families of Group Actions, Generic Isotriviality, and Linearization*, Theorem 4 in the preprint](https://arxiv.org/pdf/1204.3196#page=2).

**Lemma.** Let $A$ be a factorial finitely generated $k$-domain. Any action of a torus over $A$ on $A[x,y]$ is diagonal in some polynomial coordinates over $A$.

**Proof.** Write $F=\operatorname{Frac} A$. Use Kuroda over $F$ to obtain eigenvector coordinates $u,v$ with weights $\gamma,\delta$. All diagonalizing coordinate pairs have the same unordered weights. Indeed, at any fixed point the weights are those on its cotangent space, as seen by subtracting the values of the eigenvectors there. We use weights on functions with the convention $f(gp)=\gamma(g) f(p)$. If both weights vanish the action is trivial. Three cases remain.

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

Each $h_i$ commutes with the diagonal action and has Jacobian one, because the Jacobian of $F_t$ is a unit of $C[t]$, independent of $t$. Use the lemma with $w$ a polynomial in $t$ equal to one at $b_i$ and zero at all other marked points. The resulting change multiplies $h_i$ on the left by $d_i h_i^{-1}$ and leaves every other gluing unchanged. Composing all these changes makes every gluing diagonal,

$$
d_i(s)=\operatorname{diag}(z_i(s),z_i(s)^{-1}).
$$

For $C=k$ the entries are constants. Conversely, every such list defines a variety isomorphic over the base to the original product. Indeed, each $d_i$ is a product of elementary matrices. Interpolating from the identity to each $d_i$ as above gives a single change of coordinates over $C[t]$ taking the identity gluings to $d_i$. All descents here can equally be checked by the description of the coordinate ring as functions agreeing on identified pairs.

## 4. Containing an arbitrary torus in a listed action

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

**Explicit action in the original coordinates.** For the node $0\sim 1$, let

$$
J_t(z)=E_{12}(tz)E_{21}(-tz^{-1})E_{12}(tz),
\qquad F_t(z)=J_t(z)J_t(-1).
$$

Then $F_0=I$ and $F_1(z)=\operatorname{diag}(z,z^{-1})$. For $z=c s^m$ the action on the original product is given on the normalization by

$$
(t,s,v)\longmapsto
\left(t,\lambda s,F_t(\lambda^m z)^{-1}
\operatorname{diag}(a,b) F_t(z)v\right),\qquad v=(x,y)^{\mathsf T}.
$$

The normalized matrices at $0,1$ are $\operatorname{diag}(a,b)$ and $\operatorname{diag}(a\lambda^{-m},b\lambda^m)$ respectively. They agree precisely when $\lambda^m=1$. Taking the identity component gives $V_z$ for $m\ne 0$ and $W_z$ for $m=0$. The optional [exact check](check.py) verifies the frame, both node values and the action law in a Laurent polynomial ring. It does not test maximality.

## 6. Cancellation for the base of the cylinder

Suppose $X\simeq Z\times\mathbb A^1_w$ with $Z$ affine. The translations of $w$ fix $k[B]$ by Section 1. Thus $k[B]\subset k[Z]$, and the scaling of $w$ is a vertical torus. By Sections 2–4 it is diagonal in a model with gluings $\operatorname{diag}(z_i,z_i^{-1})$.

The fixed locus is $Z$, of dimension three. Its inverse image in the normalization is exactly the fixed locus upstairs, since the torus is connected and normalization has finite fibers. Hence precisely one plane weight is zero. After switching coordinates if needed, this torus fixes the $x$ direction and scales the $y$ direction. The pullback of $w$ has weight one. Thus the weight of $y$ is one and

$$
w=A(t,s,x)y.
$$

The zero set upstairs is exactly $y=0$, so $A$ is a unit and depends only on $s$. Compatibility at $a_i,b_i$ now forces $z_i^{-1}=1$ for each $i$. Thus the gluings are trivial, and $Z\simeq B\times\mathbb A^1=Y$. $\square$

**The cylinder without an invertible coordinate.** For $X'=D\times\mathbb A^2$, the normalization argument still fixes $t$ under every torus and additive action. All tori are now vertical. Kuroda over $k[t]$ and Section 3 with $C=k$ place every torus inside the two plane scalings in a constant-gluing model. The rank bound is two. The conjugacy argument in Section 5 with no $s$ gives the same parameter $c\in k^\times$ up to inversion for a single node. The argument with $w$ above works with constant units and proves that $D\times\mathbb A^1$ is cancellative. Thus infinitely many conjugacy classes in Question 11.8(2) can coexist with a single maximal rank, even for a cancellative base.

## 7. Several invertible coordinates

There is a higher-dimensional version in which the possible exception to the classification is confined to a finite cyclic group problem. Let $Q=\mathbb G_m^q$, $q\ge1$, and put

$$
X_{q,r}=D\times Q\times\mathbb A^2
$$

for the curve with $r$ nodes above. For $r$ characters $m_i\in X^*(Q)=\mathbb Z^q$ and constants $c_i\in k^\times$, put $z_i(s)=c_i m_i(s)$ and $Q_m=(\bigcap_i\ker m_i)^\circ$. Use the same diagonal gluings as before. Let $T_z$ be the product of the two independent plane scalings and translations by $Q_m$ on $Q$.

**Proposition.** Every $T_z$ is maximal. Its rank is

$$
q+2-\operatorname{rank}_{\mathbb Q}\langle m_1,\ldots,m_r\rangle.
$$

Up to conjugacy these are all maximal tori whose kernel on $D\times Q$ has positive dimension. In particular every rank in $[q+2-\min(q,r),q+2]$ occurs. Any additional maximal torus has rank $d\le q-1$ and would yield a non-diagonalizable action of a nontrivial finite cyclic group on the polynomial plane over $k[t,u_1^{\pm1},\ldots,u_{q-d}^{\pm1}]$, with both generic plane characters faithful. The base $D\times Q\times\mathbb A^1$ is cancellative for every $q$.

**Proof.** Section 1 applies with any number of units. On $Q$ each automorphism is a translation followed by a lattice automorphism, by the description of units on the normalization. For a torus only translations occur, as is also seen by pulling the units back to the product with the acting torus. The argument in Section 5 now says that a torus containing $T_z$ must project into $Q_m$. Its kernel has rank at most two, giving maximality and the formula. Existence uses the elementary matrix identity there, which works over any Laurent polynomial ring.

Let $T$ be an arbitrary maximal torus, $P\subset Q$ its image, $H$ its kernel on the base. Choose a splitting $Q=P\times U$ by splitting the character lattices. On the slice at $1\in P$, the group $H$ acts faithfully, since an element acting trivially there acts trivially on every $T$-translate. On the normalization of the slice we have an action on a polynomial plane over $A=k[U][t]$.

Assume first that this action is diagonalizable over $A$. Apply Section 3 with $C=k[U]$. Only the step using the Euclidean algorithm could need a change. When the two characters coincide, every linear matrix commutes with $H$. For the particular $h_i$ in that section the derivative at the plane origin of

$$
F_{a_i+w(b_i-a_i)} F_{a_i}^{-1}
$$

is already a polynomial path in $\mathrm{SL}_2(C)$ from the identity to the linear part of $h_i$. This suffices. We obtain diagonal gluings by units of $k[U]$. Extend the two characters to $T$ and use the descent in Section 4 with the surjection $T\to P$ (a product of power maps and projections in suitable bases). It follows that $T$ is contained in $T_z$ with characters $m_i$ pulled back from $U$. Maximality gives equality.

If $H^\circ$ has positive dimension, diagonalization over $A$ always holds. Apply Section 2 to $H^\circ$. In the positive grading case use the entire diagonalizable group $H$ to decompose $I/I^2$ and lift its weight basis, since $H$ commutes with the grading. In the opposite-ray case every element commuting with $H^\circ$ acts diagonally by the coordinate uniqueness in Section 2. In the zero-weight case such elements send $u,v$ to $a u+b,c v$ with $a,c\in A^\times$, $b\in A$, where $u,v$ now denote the plane coordinates. On the invariant line the finite component group has a fixed section obtained by taking the average of the orbit of zero under these affine maps. Translate that section to zero. In both of the last two cases the diagonal multipliers are characters over $k$. Indeed, choose a finite subgroup splitting $H\to H/H^\circ$ using the structure theorem for finitely generated abelian character groups. Its multipliers are torsion units, hence constants, while $H^\circ$ already acts by characters.

It remains to consider finite $H$. If $P=Q$, the slice ring $A=k[t]$ is a PID, so this case was covered by diagonalization. Otherwise $d=\dim T=\dim P\le q-1$. The generic action is diagonal by Kuroda over the fraction field. If either generic weight fails to generate $X^*(H)$, [Kuroda, Theorem 1.1(i)(2)](https://arxiv.org/pdf/1410.3181v1#page=2) gives diagonalization over the regular factorial ring $A$. Indeed the two generic weights generate the character group by faithfulness, and the subgroup generated by the other weight after removing a suitable one is proper. Thus an exception requires a nontrivial cyclic $H$ with two faithful generic weights and failure of diagonalization over $A$.

Finally Section 6 applies unchanged, since the torus obtained from a line factor is vertical and the argument with $A(t,s,x)$ uses only the description of units. $\square$

For example, with just one node and any $q$, rank $q$ cannot be maximal, while $q+1$ and $q+2$ occur. A rank below $q$ on this particular variety would give an internal gap and would require the finite cyclic obstruction above. We do not assert that it exists. With $r\ge q$, all ranks from $2$ through $q+2$ already occur over a cancellative base.

## 8. A minimal-dimensional example with just two conjugacy classes

The following construction is independent of the nodal example. Work over $k=\mathbb C$ in this section. Put $S=k[t,x,y]$, $A=k[x,y^3]$, and take the $A$-module

$$
M=k[x]+x^2 y k[x]+y^2 k[x,y]\subset k[x,y].
$$

In other words, the only missing monomials of $M$ are $y,xy$. Define

$$
R_0=A+t M+t^2 S,\qquad Z=\operatorname{Spec} R_0.
$$

**Theorem.** The affine threefold $Z$ has precisely two conjugacy classes of maximal algebraic tori, one of rank three and one of rank two. In particular dimension three is the least possible dimension for an affirmative answer to Question 11.5.

The variety is nonnormal. It has a dense torus orbit since its ring is monomial and localizing at $t y^3 x$ gives the Laurent ring. The theorem concerns the full automorphism group. It shows that two different maximal ranks need not entail infinitely many conjugacy classes for arbitrary affine varieties. The threefold is not a cylinder, so this last observation does not settle $(3)\Rightarrow(2)$ in Question 11.8.

### 8.1. The distinguished plane

The module property of $M$ gives closure of $R_0$ under multiplication. The ring contains $k[t,x,y^3]$, over which $S$ is finite, and $R_0[t^{-1}]=S[t^{-1}]$. Thus $R_0$ is finitely generated and $S$ is its normalization. Over $t=0$ the normalization map identifies the points with equal $(x,y^3)$, while off $t=0$ it is an isomorphism. The closure of the locus of points in non-singleton fibers upstairs is exactly the plane $t=0$. Consequently every automorphism lifts and takes $t$ to a constant multiple of $t$.

The induced plane automorphism preserves $A$ by reduction modulo $t$, and preserves $M$ by looking at elements divisible by $t$ modulo $t^2$. The map $(x,y)\mapsto(x,y^3)$ has ramification line $y=0$, so this line is preserved. Thus the automorphism sends $y$ to $b y$ and $x$ to $a x+P(y^3)$ with $a,b\ne 0$. Indeed the first assertion follows from the principal prime ideal of the line, and the second from invertibility in the one variable $x$ and preservation of $A$. Applying it to $x^2y\in M$ shows $P(0)=0$. These triangular maps all preserve $A$ and $M$ in both directions. In particular every automorphism fixes the image of the origin, which excludes an affine line factor by translations.

### 8.2. Diagonalization keeping the parameter

For a torus acting on $Z$, consider its lift to $S$. We need polynomial coordinates over $k[t]$ in which this action is diagonal, allowing $t$ itself to have nonzero weight. If $t$ is fixed, use Kuroda's theorem as in Section 2. Otherwise on $t\ne 0$ we have two eigenvector coordinates over $k[t,t^{-1}]$ by the slice argument of Section 4 with the plane at $t=1$. The kernel acts diagonally there after a plane coordinate change by Kuroda over $k$.

For precision, here is the extension argument of [Kraft and Russell, Lemma 3, pp. 6–7](https://arxiv.org/pdf/1204.3196#page=6) specialized to tori. We only need existence of a weight pair, which may change when dividing by $t$. Take eigenvectors $u,v\in S$ generating after inverting $t$, by clearing denominators. Their relative Jacobian is $c t^e$ for $c\in k^\times$, $e\ge0$. If their reductions are algebraically independent, then $S=k[t,u,v]$. Indeed, if $t^n x\in k[t,u,v]$ with $n>0$ minimal, reduction gives a nonzero relation, and the same argument applies to $y$.

If either reduction is constant, subtract it and divide that coordinate by $t$. This preserves homogeneity since a nonzero constant reduction has trivial weight. If both are nonconstant but dependent, their irreducible relation $F(U,V)$ is a plane coordinate. To see this, choose $n>0$ minimal with $t^n x=B(t,u,v)$ for $B\in k[t,U,V]$, interchanging $x,y$ if necessary. Such a choice exists since otherwise the reductions would generate the plane. Here we have chosen $x\notin k[t,u,v]$ after the possible interchange. The polynomial $B$ is a coordinate over $k(t)$ in $U,V$, and $B(0,U,V)$ is a nonzero multiple of $F$. By [Kuroda, Lemma 4.1 and the argument following it](https://arxiv.org/pdf/1410.3181v1#page=10), a consequence of [Sathaye, Theorem 3](https://doi.org/10.1007/BF01388536), the reduction of $B$ is a polynomial in a plane coordinate. Over the algebraically closed residue field every irreducible factor is then a coordinate. This proves the assertion.

The relation ideal is homogeneous for the weights of $u,v$, so $F$ is an eigenvector. There is a homogeneous companion. Indeed, for any companion $G$, every translate of $G$ is $aG+P(F)$ with $a\in k^\times$, since the action preserves $k[F]$. The coefficient $a$ defines a character on the line spanned by $G$ modulo $k[F]$. Taking that weight component of $G$ gives another companion. Replace the pair by $F(u,v),G_{\rm hom}(u,v)$ and divide the first by $t$. Each division lowers $e$ by one, so the procedure terminates and gives the required coordinates.

We can take the conjugating ring automorphism $C$ of $S$ over $k[t]$ taking the torus to diagonal form to have reduction preserving $A,M$. Indeed the original action on the plane is triangular as in Section 8.1. It is diagonalized by a change preserving $A,M$. Keep $y$ and take the weight component of $x$ mapping to $x$ modulo $y^3 k[y^3]$, where the quotient is taken in $k x+y^3 k[y^3]$. This is $x+P(y^3)$ with $P(0)=0$. If $C_0$ is the reduction of an initial diagonalization and $L$ this triangular diagonalization, compose $C$ on the left with the constant change $L C_0^{-1}$. It still diagonalizes, since it intertwines the two diagonal actions on the plane and is independent of $t$.

### 8.3. Two coefficients determine the extension of a torus

Write $\widetilde C_0$ for the constant extension of the reduction of the adjusted $C$. We have $C(R_0)=(C\widetilde C_0^{-1})(R_0)$, since $\widetilde C_0$ preserves $R_0$. We use $C\widetilde C_0^{-1}$ only to compute the image ring. The torus is still conjugated by $C$. The substitution $C\widetilde C_0^{-1}$ is the identity modulo $t$. Modulo $t^2$ it adds a derivation multiplied by $t$ on $k[x,y]$. The correction to $y^3$ lies in $tM$ since it is divisible by $t y^2$. The correction to $x$ is determined modulo $tM$ by the two missing monomials. Consequently the image ring is

$$
R_{a,b}=\{f+t((ay+bxy) f_x+m)+t^2 h\mid
             f\in A,\ m\in M,\ h\in S\}
$$

for some $a,b\in k$. Here $f_x$ is the partial derivative, and $R_{0,0}=R_0$. This is equality of rings since the substitution preserves $t^2 S$ and is the identity on $t M$ modulo $t^2 S$.

For a diagonal torus with characters $\tau,\xi,\upsilon$ on $t,x,y$, preservation of $R_{a,b}$ requires

$$
a\ne0\implies \tau\upsilon=\xi,\qquad
b\ne0\implies \tau\upsilon=1.
$$

This follows by applying the torus to $x+t(ay+bxy)$ and comparing the classes of $y,xy$ modulo $M$. The conditions suffice since the algebra modulo $t^2$ is generated by that element, $y^3$ and $tM$. If $a\ne0$, the shear $x\mapsto x-tay$ commutes with the torus and carries $R_{a,b}$ to $R_{0,b}$. Constant rescaling of $t$ normalizes nonzero $b$ to one and also commutes with the torus.

Thus every torus is contained, in one of two models, either in the full diagonal torus of $R_0$ or in

$$
T_*\colon\quad (t,x,y)\longmapsto (\lambda t,\mu x,\lambda^{-1}y)
\quad\text{on }R_{0,1}.
$$

To see explicitly that the second model occurs, decompose

$$
H=xy^2/2=((x+y)^3+(x-y)^3-2x^3)/12.
$$

For each cubic summand $d\ell^3$ with $\ell=u x+v y$, the substitution $(x,y)\mapsto(x,y)+3td\ell^2(v,-u)$ is an automorphism because it fixes $\ell$. Compose the three substitutions. Modulo $t^2$ their corrections add to $t(H_y,-H_x)=t(xy,-y^2/2)$. The resulting automorphism of $S$ takes $R_0$ onto $R_{0,1}$.

Finally any larger torus containing $T_*$ lifts to the normalization, fixes the divisor $t=0$ and centralizes $T_*$. Its elements send $t$ to a constant multiple of $t$. The weight spaces of $x$ and $y$ in $S$ for $T_*$ are $x k[ty]$ and $y k[ty]$. Irreducibility of the images of $x,y$ forces both multipliers to be constants. The condition $\tau\upsilon=1$ then leaves exactly $T_*$. The rank-three torus is maximal by dimension. All identifications with a fixed model differ by automorphisms, so there is exactly one class in each rank. Any variety as in Question 11.5 must admit rank at least three, proving minimality. $\square$

### 8.4. A family with a prescribed number of rank-two classes

More generally, for an integer $h\ge1$ replace $M$ by

$$
M_h=k[x]+x^{h+1}y k[x]+y^2 k[x,y].
$$

**Proposition.** The resulting threefold has one rank-three class, exactly $h$ rank-two classes, and rank-one classes parametrized by polynomials

$$
P(x)=\sum_{j=1}^h b_j x^j
$$

with at least two nonzero coefficients, modulo $P(x)\sim \alpha P(\beta x)$ with $\alpha,\beta\in k^\times$. In particular $h=2$ gives exactly four maximal torus classes, of ranks $3,2,2,1$.

**Proof.** Denote the rings with first-order correction $P$ by

$$
R(P)=\{f+t(y P(x) f_x+m)+t^2 g\mid f\in A,\ m\in M_h,\ g\in S\}.
$$

The plane, its distinguished origin and the triangular form in Section 8.1 persist for every model, since reduction at $t=0$ gives $A$ and the coefficient space for elements divisible by $t$ is $M_h$. For the origin use $x^{h+1}y$ in place of $x^2y$. Every $R(P)$ is isomorphic to $R(0)$. In the shear construction take $H=P(x)y^2/2$ and decompose each homogeneous part of degree $n$ into a sum of powers $d\ell^n$. This is possible by expanding $(x+c y)^n$ at $n+1$ distinct constants and inverting a Vandermonde matrix. The shears now add $ntd\ell^{n-1}(v,-u)$ for $\ell=ux+vy$, and their composite adds $t y P(x)$ to $x$ modulo $t^2$.

Sections 8.2–8.3 apply verbatim with the missing monomials $x^j y$, $0\le j\le h$. First one obtains a polynomial of degree at most $h$ possibly with constant term. The same commuting shear removes that term. For each remaining nonzero coefficient the diagonal characters must satisfy

$$
\tau\upsilon\xi^{j-1}=1.
$$

These are also sufficient. With only one term, rescale it to one. The resulting rank-two torus is maximal, since its $x$ and $y$ weight spaces are respectively $x k[t y x^{j-1}]$ and $y k[t y x^{j-1}]$, by comparing nonnegative exponents modulo the single relation $(1,j-1,1)$. The irreducibility argument of Section 8.3 applies. Distinct indices give nonconjugate tori. Indeed any conjugacy of their models preserves the line $k t$, the plane $t=0$ and its ramification line $y=0$. On that plane the ideal of the line has generator $y$ unique up to a constant, and on the line $x$ changes by a constant multiplier since the origin is fixed. Thus all three characters are identified, recovering $j$ from the relation.

With at least two terms the identity component of the displayed diagonal subgroup is

$$
T_0\colon (t,x,y)\mapsto(\lambda t,x,\lambda^{-1}y).
$$

Any conjugacy between these subgroups on two models $R(P),R(Q)$ lifts to $S$ and fixes the parametrization, by the character on $t$. It sends $t$ to $a t$ and $y$ to $b y$, since the latter weight space is $y k[x,ty]$ and $y$ is irreducible. It therefore takes $x$ to $c x+D(ty)$ for $a,b,c\in k^\times$ and $D(0)=0$, by polynomial invertibility in the one remaining variable and preservation of the origin. Applying this substitution to $x+t y P(x)$ and comparing coefficients of $ty$ through degree $h$ in $x$ gives

$$
D'(0)+ab P(cx)=c Q(x).
$$

Thus $D'(0)=0$ and the asserted equivalence follows. Conversely the indicated rescalings give isomorphisms conjugating the tori.

For $Q=P$, the two distinct exponents force $c$ to lie in a finite group and then determine $ab$. On any connected torus containing $T_0$ it follows that $c=ab=1$. The kernel of the remaining multiplier $a$ acts by translations $x\mapsto x+D(ty)$. It is trivial on a torus, since a diagonalizable group has no nontrivial homomorphism to a vector group (apply this to each coefficient). This proves maximality and completes the list. $\square$

## Scope

Both answers to Question 11.5 use nonnormal varieties. The rank set $\{2,3\}$ omits rank one and has no internal gap. The examples do not decide Question 11.5 for normal varieties or the ranks $N-2,N-3$ on complex affine space.
