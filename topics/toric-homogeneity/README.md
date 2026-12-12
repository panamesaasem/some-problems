# Smooth complete toric varieties homogeneous in codimension $k$

Work over an algebraically closed field of characteristic zero. A variety is homogeneous in codimension $k$ when its full automorphism group has an open orbit with complement of codimension at least $k+1$. The codimension of the empty set is taken to be infinity.

[Arzhantsev and Shakhmatov, Problem 1](https://arxiv.org/pdf/2609.09051#page=2) ask for a classification of smooth complete toric varieties homogeneous in codimension one. We give a parametrization up to isomorphism for every $k\ge1$. The input consists of a lower-dimensional smooth complete fan, some additional lattice vectors and positive integers. The integers satisfying explicit lower bounds are free parameters. We also obtain a list in dimension four and a sharp threshold for nonprojectivity.

For $k=1$ the root criterion itself appears in [Arzhantsev and Shakhmatov, Proposition 6](https://arxiv.org/pdf/2609.09051#page=14). The construction without additional vectors is the familiar iterated canonical extension, also called a simplicial multiwedge. See [Choi and Park, *Wedge operations and torus symmetries*, p. 19, (4.3)](https://arxiv.org/pdf/1305.0136#page=19) and the earlier work cited there. We use the open-orbit criterion of [Arzhantsev and Shakhmatov, Theorem 5](https://arxiv.org/pdf/2609.09051#page=13). The steps below give an intrinsic reduction by equal divisor classes, a unique inverse construction including the additional vectors, and the precise multiplicities required for homogeneity.

For singular fans see [the general parametrization and orbit chains](orbit-chains.md). For actions of unipotent subgroups see [the modality formula and parameter tori](unipotent-modality.md).

## 1. The parameters

Choose a smooth complete fan $\Delta$ in a lattice $L$ of rank $d$. Allow the fan of a point. Write $I$ for the indices of its rays and $v_i$ for their primitive generators. Choose a disjoint finite set $J$ and vectors $v_j\in L$ for $j\in J$. These additional vectors may repeat and may be zero. Their indices are never treated as rays of $\Delta$. Put $B=I\sqcup J$ and $M=L^\vee$.

Require the following separation condition on the data. There are no distinct $i,h\in B$ and $u\in M$ satisfying

$$
u(v_i)=-1,\qquad u(v_h)=1,\qquad u(v_l)=0\quad(l\notin\{i,h\}).
\tag{1}
$$

For each $i\in I$ form the finite set

$$
R_i=\{u\in M\mid u(v_i)=-1,\quad u(v_l)\ge0\ \text{for all }l\in B\setminus\{i\}\}.
$$

These are the ordinary Demazure roots at $i$ of the smaller fan that are nonnegative on the additional vectors. Finiteness follows since a linear form nonnegative on all rays of a complete fan is zero, so the defining polyhedron has trivial recession cone. Set $A=\{i\in I\mid R_i=\varnothing\}$.

Choose the multiplicities $b_l$ independently subject to

$$
b_j\ge2\quad(j\in J),\qquad
b_i\ge k+1\quad(i\in A),\qquad
b_i\ge1\quad(i\in I\setminus A).
\tag{2}
$$

Identify two sets of data exactly when a lattice isomorphism carrying the first fan to the second, together with a bijection of the additional indices, respects all vectors and multiplicities.

**Classification theorem.** These data modulo the stated equivalence parametrize the isomorphism classes of smooth complete toric varieties $X$ homogeneous in codimension $k$. The dimension and Picard number are

$$
\dim X=d+\sum_{l\in B}(b_l-1),\qquad \rho(X)=\rho(X_\Delta)+|J|.
\tag{3}
$$

The variety $X$ is projective exactly when $X_\Delta$ is projective. Moreover

$$
|A|\ge \rho(X_\Delta),\qquad
\dim X\ge d+k\rho(X_\Delta)+|J|.
\tag{4}
$$

In particular, for a prescribed positive dimension $n$ one uses smaller fans of dimension at most $n-k$ whenever $d>0$, with at most $n$ rays. The case $d=0$ gives precisely the products of projective spaces, including the empty product.

## 2. Building the fan

In the lattice

$$
N=L\oplus\bigoplus_{l\in B}\mathbb Z^{b_l-1}
$$

write $e_{l,s}$ for the extra basis vectors, $1\le s<b_l$. Introduce a block of rays with generators

$$
p_{l,0}=v_l-\sum_{s=1}^{b_l-1}e_{l,s},
\qquad p_{l,s}=e_{l,s}\quad(1\le s<b_l).
\tag{5}
$$

Thus $\sum_s p_{l,s}=v_l$. For a singleton block the generator is the original ray of $\Delta$. All these vectors are primitive and distinct.

For each maximal cone $\sigma$ of $\Delta$, use the following rule to form maximal cones of $\Sigma$.

* For every $i\in I$ whose ray belongs to $\sigma$, take its whole block.
* In each remaining block, including every block indexed by $J$, omit exactly one generator. Use all choices independently.

Include all faces. Temporarily assume only $b_i\ge1$ on $I$ and $b_j\ge2$ on $J$.

Every listed maximal cone is unimodular. In a full block replace its zeroth vector by its block sum. The resulting sums are a basis of $L$. In each remaining block the extra components of the chosen vectors are a lattice basis of the corresponding extra summand.

Here is a direct check of both completeness and intersections. Given $(y,(c_{l,s}))\in N_{\mathbb R}$, set

$$
a_{l,0}=\max(\{0\}\cup\{-c_{l,s}\mid 1\le s<b_l\}),
\qquad a_{l,s}=a_{l,0}+c_{l,s}\quad(s>0).
$$

This is the unique nonnegative coefficient vector in each block with minimum zero and the prescribed extra components. Write

$$
y-\sum_l a_{l,0}v_l=\sum_{i\in I}\lambda_i v_i
$$

using the unique minimal cone of $\Delta$ containing the left side, with coefficients zero outside its rays. Set $\lambda_j=0$ for $j\in J$. Adding $\lambda_l$ to every coefficient of block $l$ gives a nonnegative expression for the original point in a listed cone. Conversely, in any expression in a listed cone, subtracting the minimum in each block recovers the $a_{l,s}$. The subtracted minima are supported on the rays of a single cone of $\Delta$, so they recover precisely the $\lambda_l$. Thus the coefficients are unique among all expressions supported on listed cones. Two cones intersect in the face spanned by their common generators. Every generator occurs in some cone, by the lower bound on $b_j$ for $j\in J$. This proves that $\Sigma$ is smooth and complete. Counting dimensions and rays gives (3).

## 3. Recovering the data

For a smooth complete fan write $D_p$ for the invariant prime divisor of a primitive ray generator $p$. By the toric divisor sequence, two different rays $p,q$ have equal divisor classes exactly when there exists a lattice linear form with values $1,-1$ there and zero on all other rays.

Partition the rays of any smooth complete fan into blocks of equal divisor class. Every maximal cone misses at most one ray of each block. Indeed, missing a pair would put the whole cone in the kernel of the corresponding nonzero form. Also any transposition within a block preserves the collections of rays of maximal cones. To see this, consider a cone containing $p$ and missing $q$. Its facet obtained by dropping $p$ lies in the kernel of this form. The other maximal cone along that facet must use $q$, the only ray on the opposite side. Cones containing both have unchanged ray sets.

Label the rays in each block $p_{l,0},\ldots,p_{l,b_l-1}$. The set of all $p_{l,s}$ with $s>0$ spans a cone $F$. Indeed, starting from any maximal cone we can arrange by the transpositions that all omitted rays have index zero. For $s>0$ take the character $u_{l,s}$ with value $1$ on $p_{l,s}$, value $-1$ on $p_{l,0}$ and zero elsewhere. These characters split the lattice as

$$
N=L\oplus\bigoplus_{l\in B}\bigoplus_{s=1}^{b_l-1}\mathbb Z p_{l,s},
\qquad L=\bigcap_{l\in B}\bigcap_{s=1}^{b_l-1}\ker u_{l,s},
$$

where the sum ranges over every block $l$ and every positive index $s$ in it. The sums $v_l=\sum_s p_{l,s}$ lie in $L$, giving (5).

The quotient fan of cones containing $F$, in $N/\mathbb Z F\simeq L$, is a smooth complete fan $\Delta$. Here $\mathbb Z F$ is the lattice spanned by its generators. Its rays correspond exactly to those blocks $i$ that occur in full in some maximal cone. Indeed, such a cone can be permuted to contain $F$ while retaining that whole block. The image of its zeroth generator is $v_i$, primitive by smoothness. The usual star construction gives one distinct quotient ray for each such extension of $F$ by one generator. All other blocks form $J$. Their sizes are at least two since every ray occurs in some maximal cone. The maximal cones containing $F$ are now known, and all others are obtained by the independent permutations above. This is precisely the construction in Section 2.

To verify separation, in the fan (5) all rays of a given block have equal class, by the extra coordinate forms. Two different blocks have equal class precisely when a character as in the forbidden pattern (1) exists. For necessity sum the entries of a character witnessing equality over each block and restrict the character to $L$. For sufficiency extend $u$ by zero on the extra summands and compare the two zeroth rays. This proves that (1) is exactly the condition that the displayed blocks are maximal classes of equal divisors.

The sublattice $L$ is the common kernel of all characters comparing two rays within a block, independently of the zeroth labels. The block sums and the sets of blocks occurring in full in maximal cones are intrinsic. This proves uniqueness of the recovered fan and additional vectors. Conversely an equivalence of the data induces a fan isomorphism by (5). This also classifies abstract varieties. For a complete toric variety the acting torus is maximal in the connected linear algebraic automorphism group. Conjugacy of maximal tori turns an abstract isomorphism into an equivariant one, and a translation adjusts the identity of the dense torus.

## 4. The open orbit and the lower bounds

Let $w_l$ denote the common divisor class in block $l$. The monoid $S$ generated by the $w_l$ in $\operatorname{Pic}(X)$ has no nontrivial relation summing effective classes to zero. Such a relation would give a nonzero effective principal divisor on a complete variety. In particular its cone is pointed and admits an integral grading positive on every generator. Call a nonzero element of $S$ an atom if it is not the sum of two nonzero elements. Induction on the positive grading shows that the atoms generate $S$, and every generating set contains all atoms.

Since the $w_l$ are distinct, $w_i$ fails to be an atom exactly when it is a nonnegative integral combination of the other $w_l$. Indeed positivity rules out using $w_i$ in any proper decomposition of itself. Via the divisor sequence such a combination is equivalent to an integral form on $L$ taking value $-1$ at $v_i$ and nonnegative values at every other vector. One direction follows by representing the relation using the zeroth ray in each block and restricting the witnessing character. The other follows by extending a form by zero on the extra coordinates. Condition (1) rules out a relation to a single other generator. For $j\in J$ such a form cannot exist, since it must be nonnegative on all rays of the complete fan $\Delta$.

Thus the atoms are precisely the classes indexed by $A\sqcup J$. Their number is at least the rank of the Picard group, since the divisor classes generate that group. Formula (3) gives $|A|\ge\rho(X_\Delta)$.

By [Arzhantsev and Shakhmatov, Theorem 5 and the description of $\Gamma(\sigma)$ on p. 13](https://arxiv.org/pdf/2609.09051#page=13), the torus orbit of a cone lies in the open automorphism orbit $O$ if and only if the classes of rays outside that cone generate $S$. This holds exactly when no atom block lies entirely in the cone. A block indexed by $J$ never occurs in full. For $i\in A$, its full block spans a cone $\tau_i$ of dimension $b_i$. Hence

$$
X\setminus O=\bigcup_{i\in A} V(\tau_i),
\qquad \operatorname{codim}_X(X\setminus O)=\min_{i\in A} b_i,
\tag{6}
$$

with the empty minimum interpreted as infinity. Here $V(\tau_i)$ denotes the corresponding torus orbit closure. The displayed irreducible closed sets are pairwise incomparable, so this also gives the irreducible components of the boundary. Equations (2) and (4) follow, proving the classification.

### Sharp dimension bound at fixed Picard number

For each $\rho\ge2$ the least dimension of a nonhomogeneous example of Picard number $\rho$ satisfying the codimension condition is $\rho+k$. Indeed a nonhomogeneous example has $d>0$ and $\rho(X_\Delta)\ge1$. By (3) and (4),

$$
 n\ge \rho+d+(k-1)\rho(X_\Delta)\ge \rho+k .
$$

Equality forces $d=1$, so $\Delta$ is the fan of $\mathbb P^1$. The $\rho-1$ additional vectors must include a nonzero vector by (1). Both signs cannot occur, since that would make both rays belong to $A$ and cost at least another $k$ dimensions. Up to changing signs, the additional vectors are therefore arbitrary integers

$$
 0\le c_1\le\cdots\le c_{\rho-1},\qquad c_{\rho-1}>0 .
$$

The positive ray has multiplicity $k+1$, the negative ray has multiplicity one, and all additional indices have multiplicity two. Conversely every such choice satisfies (1) and (2) and gives equality. At Picard number one a smooth complete fan is the simplex fan, which yields a homogeneous projective space.

## 5. Projectivity

Assign real heights $h_{l,s}$ to the rays of $\Sigma$ and set $H_l=\sum_s h_{l,s}$. Use the strict convexity convention that the linear form of a maximal cone takes a strictly smaller value than the height at each ray outside the cone. For a maximal cone lying over $\sigma$, its linear form restricts to the unique form $f_\sigma$ on $L$ with $f_\sigma(v_i)=H_i$ on the rays of $\sigma$. In a block with one omitted ray the required strict inequality at that ray is equivalent, by summation, to

$$
f_\sigma(v_l)<H_l.
$$

For $l\in I$ these are precisely the strict inequalities for the smaller fan. For $j\in J$ one can always take $H_j$ greater than every $f_\sigma(v_j)$. Heights with prescribed sums exist, and rational heights suffice by openness. The strictly convex support function criterion proves the projectivity assertion in both directions.

## 6. The first nonprojective example in every codimension

**Corollary.** For $k\ge1$ the least dimension of a nonprojective smooth complete toric variety homogeneous in codimension $k$ is $4k+3$. In that dimension the nonprojective example is unique up to isomorphism.

Indeed, the smaller fan must be nonprojective. Thus $d\ge3$ and $\rho(X_\Delta)\ge4$ by projectivity of complete toric surfaces and the Kleinschmidt–Sturmfels theorem, as recalled in [Fujino and Sato, Remark 1.6](https://arxiv.org/pdf/2412.02392#page=3). Equation (4) gives the bound. Equality forces $d=3$, $\rho(X_\Delta)=4$ and $J=\varnothing$.

Oda's classification leaves a unique nonprojective fan in this case, type $[7\text{-}5]$. See [Fujino and Sato, Example 4.1 and the uniqueness statement on p. 8](https://arxiv.org/pdf/2412.02392#page=7). Its rays are the three coordinate vectors followed by

$$
v_4=(-1,-1,-1),\quad v_5=(-1,-1,0),\quad
v_6=(0,-1,-1),\quad v_7=(-1,0,-1).
$$

The maximal triples are

$$
123,\ 127,\ 136,\ 167,\ 235,\ 257,\ 356,\ 456,\ 457,\ 467.
$$

At each of the first three rays the negative coordinate functional is a root. At any of the last four rays a root would have all coordinates nonnegative. At $v_4$ the inequalities at $v_5,v_6,v_7$ then force it to be zero. At $v_5,v_6,v_7$ the inequality at $v_4$ suffices. Thus $A=\{4,5,6,7\}$. Separation holds, since only the first three indices have roots and a difference of two coordinate functionals does not vanish on all the last four vectors.

The only multiplicities attaining the bound are

$$
(b_1,\ldots,b_7)=(1,1,1,k+1,k+1,k+1,k+1).
$$

They work by the theorem. In particular the first nonprojective case for Problem 1 occurs in dimension seven.

## 7. Explicit list in dimension four for $k=1$

In addition to the products of projective spaces, the following data give the entire list up to isomorphism. In the first two rows the smaller fan is the fan of $\mathbb P^1$ with rays $+1,-1$ in that order. Additional indices come last.

| Smaller fan | Additional vectors | Multiplicities |
| --- | --- | --- |
| $\mathbb P^1$ | $b>0$ | $(3,1,2)$, $(2,2,2)$ or $(2,1,3)$ |
| $\mathbb P^1$ | $0\le a\le b$, $b>0$ | $(2,1,2,2)$ |
| $\mathbb P^2$ | $(a,b)$ with $0<a<b$ | $(1,2,1,2)$ |

In the last row use rays $(1,0),(0,1),(-1,-1)$ in that order.

To check exhaustiveness, apply (4). In dimension one the smaller fan needs at least one nonzero additional vector for separation. If there are vectors of both signs then both indices are in $A$ and the total dimension is at least five. Otherwise choose the sign so the additional vectors are nonnegative. Only the positive ray belongs to $A$. The dimension formula gives the first two rows.

If $d=2$, then $\rho(X_\Delta)+|J|\le2$. A smooth complete surface fan of Picard number two has four rays and violates separation without an additional vector. Indeed after a lattice change its cyclically consecutive generators are $(1,0),(0,1),(-1,c),(a,-1)$, with $ac=0$ by smoothness. One of the coordinate forms witnesses (1). A fan of Picard number one is the projective space fan, which also violates separation without extra vectors. Hence the only possibility is $\mathbb P^2$ with one additional vector. Its coefficients relative to the three rays are defined up to adding the same integer to each. Condition (1) makes the three coefficients distinct, so a permutation and translation normalize them uniquely to $(a,b,0)$ with $0<a<b$. The roots of the projective plane fan compare two coefficients. Only the largest coefficient gives an index in $A$, which yields the last row.

Finally $d=3$ would force Picard number one and no additional vector, excluded by separation. This completes the list.

## Reproducing the finite checks

Run `python3 check_fans.py` in this directory with assertions enabled. [The script](check_fans.py) checks the root sets relevant to the multiplicities, the determinant of every maximal cone and the number of maximal cones incident to each facet. It uses 60 fourfold examples from the table with $b\le6$ and the four Oda extensions for $1\le k\le4$. The latter have respectively 58, 198, 508 and 1090 maximal cones. Completeness, uniqueness and the claims for unrestricted parameters follow from the proofs above.
