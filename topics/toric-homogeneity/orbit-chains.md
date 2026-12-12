# Complete toric varieties by divisor classes and the length of orbit chains

Work over an algebraically closed field of characteristic zero. All toric varieties are normal. Write $G=\operatorname{Aut}^0(X)$ and $F=\operatorname{Aut}(X)$. A complete toric variety has a unique open orbit $O$ for either group. We call it homogeneous in codimension $k$ if $\operatorname{codim}(X\setminus O)\ge k+1$, assigning infinite codimension to the empty set. It is *uniform* if $O=X^{\rm reg}$.

[Arzhantsev and Shakhmatov, Theorem 1 and Problem 1](https://arxiv.org/pdf/2609.09051#page=2) classify the complete toric threefolds homogeneous in codimension one and pose the smooth classification problem. Here we extend the [equal-class construction for smooth fans](README.md) to **all complete fans**, allowing torsion in the class group and cones which are not simplicial. The classification has the following consequences.

* For either $G$ or $F$, every maximal chain of orbit closures has exactly $d$ strict inclusions, where $d$ is the dimension of the center of a Levi subgroup of $G$. Section 5 gives the explicit list with exactly two orbits. Section 7 classifies equality in the lower bound of $d+1$ connected orbits by a divisibility condition on a matrix.
* For a fixed base fan and indexed vectors, homogeneity in codimension $k$ amounts to linear inequalities on the block sizes. If $k\ge1$ and the boundary is nonempty, this condition forces the base dimension to be at most $n-k$ for an $n$-fold. Uniformity has a separate lattice test. Section 9 lists all fourfolds for $k=1$.
* For every $k\ge1$ the first nonprojective dimension is $3k+3$. Already in that dimension there are infinitely many singular $\mathbb Q$-factorial examples, both uniform and nonuniform.
* A finite nonempty boundary consists of one singular point. Such varieties are exactly the nonlinear projective cones over Segre–Veronese embeddings of products of projective spaces. Section 8 derives this from the classification of varieties with the longest chains at fixed dimension and codimension bound.

The orbit criterion and the description of individual connected orbit closures are due to [Bazhov, Theorem 1 and Theorems 3.6–3.7](https://arxiv.org/pdf/1110.4275#page=7). Our orbit result concerns the grading of the entire poset. For related constructions see [Choi and Park, (4.3)](https://arxiv.org/pdf/1305.0136#page=19) on the canonical extension and [Monahan, Proposition 3.19 and Theorems 5.19, 5.25](https://arxiv.org/pdf/2305.13558) on toric cases and coloured fans in the classification of horospherical embeddings. For the case of semisimple connected automorphism group see also [Barría Galland, Theorem 1.2](https://arxiv.org/pdf/2511.20375#page=1). The proof here uses ordinary fans and gives the equivalence relation for **abstract** varieties without a chosen group action. We use the standard fan, orbit and divisor results of [Cox, Little and Schenck, *Toric Varieties*, Chapters 3–4 and Theorem 6.1.14](https://doi.org/10.1090/gsm/124).

## 1. Parameters and classification

Take a complete rational polyhedral fan $\Delta$ of strongly convex cones in $L_{\mathbb R}$ for a lattice $L$ of rank $d$, allowing $d=0$. Choose a finite index set $B=I\sqcup J$, vectors $v_i\in L$ and positive integers $b_i$ for $i\in B$.

1. The *active* indices $i\in I$ have $v_i\ne0$. Each ray of $\Delta$ contains at least one active vector. Active vectors can also lie in the relative interiors of higher-dimensional cones. The vectors indexed by $J$ are arbitrary, including zero.
2. If $b_i=1$, then $i\in I$ and $v_i$ is the primitive generator of a ray carrying no other active vector.
3. For distinct $i,h\in B$ there is no $u\in L^\vee$ with
   $$
   u(v_i)=-1,\qquad u(v_h)=1,\qquad u(v_l)=0\quad(l\notin\{i,h\}).
   \tag{1}
   $$

Identify data by lattice isomorphisms carrying the fans to each other together with bijections preserving the partition, the vectors and the sizes. For $\tau\in\Delta$ set
$$
 I_\tau=\{i\in I:v_i\in\tau\},\qquad
 c(\tau)=\dim\tau+\sum_{i\in I_\tau}(b_i-1).
$$
For $i\in I$ let $\tau_i$ be the unique cone containing $v_i$ in its relative interior. Put
$$
 A=\{i\in I:\ \nexists u\in L^\vee\ \text{with }u(v_i)=-1,\ u(v_l)\ge0\ \forall l\in B\setminus\{i\}\}.
 \tag{2}
$$

**Theorem 1.** The above data up to equivalence parametrize the isomorphism classes of complete toric varieties. They give
$$
 n=\dim X=d+\sum_{i\in B}(b_i-1),\qquad
 \operatorname{Cl}(X)=\mathbb Z^B/\{(u(v_i))_{i\in B}:u\in L^\vee\}.
 \tag{3}
$$
Projectivity is equivalent to projectivity of $X_\Delta$. Homogeneity in codimension $k$ is equivalent to
$$
 c(\tau_i)\ge k+1\qquad (i\in A).
 \tag{4}
$$
Uniformity holds exactly when **no** $i\in A$ is the unique active index on a ray of $\Delta$ with $v_i$ its primitive generator. For $k=1$ the inequalities simply say $b_i\ge2$ for all $i\in A$.

In the uniformity test, indices of $J$ lying on the same ray do not count as active. Omitting the distinction between active and inactive vectors, or replacing all active vectors by primitive generators, loses information.

## 2. Constructing the fan and recovering the parameters

In the lattice
$$
 N=L\oplus\bigoplus_{i\in B}\mathbb Z^{b_i-1}
$$
write $e_{i,s}$ for the extra basis vectors, $1\le s<b_i$. Define the $i$-th block by
$$
 p_{i,0}=v_i-\sum_{s=1}^{b_i-1}e_{i,s},\qquad
 p_{i,s}=e_{i,s}\quad(1\le s<b_i).
 \tag{5}
$$
For each maximal cone $\sigma$ of $\Delta$, take all generators of each block in $I_\sigma$ and omit exactly one generator from each other block. Use all choices of omissions independently. Take their positive hulls and all faces.

### The fan property

Here is a description including the lower-dimensional cones. For $\tau\in\Delta$ take all blocks in $I_\tau$ in full and an arbitrary proper subset, possibly empty, of each other block. Denote the resulting cone by $D$. Write $C_\tau$ for the case where every proper subset is empty.

Given $x=(y,(z_{i,s}))\in N_{\mathbb R}$, for each block put
$$
 a_{i,0}=\max(\{0\}\cup\{-z_{i,s}:1\le s<b_i\}),\quad
 a_{i,s}=a_{i,0}+z_{i,s}\quad(s>0),\qquad
 r(x)=y-\sum_i a_{i,0}v_i .
$$
The $a$'s are the unique nonnegative coefficients giving the extra coordinates with minimum zero in each block. All nonnegative expressions for $x$ in the generators (5) arise by adding a constant $\lambda_i\ge0$ to every entry in block $i$, subject to $r(x)=\sum_i\lambda_i v_i$. Consequently
$$
 x\in D\quad\Longleftrightarrow\quad
 r(x)\in\tau\ \text{and every positive }a_{i,s}
 \text{ is attached to a chosen generator}.
 \tag{6}
$$
Indeed, the full block sums generate $\tau$ by condition 1. This argument requires no uniqueness of the $\lambda_i$. It proves coverage by the maximal cones, since every block has a zero entry. It also shows $D\cap L_{\mathbb R}=\tau$. Intersections are obtained by intersecting the base cones and the chosen generator sets, since $I_{\tau\cap\tau'}=I_\tau\cap I_{\tau'}$.

To check faces, the values of a linear form restricting to $f$ on $L_{\mathbb R}$ can be prescribed on each block subject only to having sum $f(v_i)$. A linear form nonnegative on $D$ restricts to a nonnegative form on $\tau$. The full blocks in its zero face are exactly those in $I_{\tau\cap\ker f}$. Conversely, for a face $\eta\preceq\tau$ and any allowed choice of subsets over $\eta$ contained in the original choice, take $f$ exposing $\eta$ in $\tau$. In full blocks outside $I_\eta$ distribute $f(v_i)>0$ positively among precisely the entries to be removed. In originally partial blocks prescribe zero on retained entries and positive values on removed entries, using an originally absent entry to adjust the sum. Thus all the specified subcones are faces. The cone $D$ is pointed since the same construction at $\eta=0$ gives strict positivity on all its generators. Every such $D$ is contained in a listed maximal cone by extending $\tau$ and the chosen sets.

Each generator in a block of size at least two spans a face by taking $\tau=0$ and just that generator. For a singleton use condition 2 and the cone of its ray. These vectors are primitive and distinct by (5) and condition 2. The span of $C_\tau$ is the direct sum of $\operatorname{span}(\tau)$ and the extra spaces for $I_\tau$. Every chosen partial block contributes as many further dimensions as its chosen size, by projection onto its extra coordinates. In particular $\dim C_\tau=c(\tau)$ and the listed maximal cones are full-dimensional. This proves that the construction gives a complete fan $\Sigma$.

### Intrinsic inverse

Let $\Sigma$ now be any complete fan. Partition its primitive ray generators into blocks of equal class in $\operatorname{Cl}(X_\Sigma)$. By the divisor sequence two distinct generators $p,q$ belong to the same block if and only if a character takes values $1,-1$ there and zero on every other generator.

Every maximal cone misses at most one generator in each block, since otherwise it lies in the kernel of such a character. A transposition within a block preserves the collection of maximal ray sets. Indeed, suppose a maximal cone contains $p$ and misses $q$. Its intersection with the character kernel is the facet generated by all its rays except $p$. The other maximal cone along that facet lies on the opposite side and must contain $q$, the only generator strictly on that side. All its other rays lie on the facet. This works also for nonsimplicial cones.

Choose a zeroth ray in each block, and let $u_{i,s}$ for $s>0$ be the character comparing $p_{i,s}$ with $p_{i,0}$, positive at the former. Their values on all positive-index generators form the identity matrix. Hence their common kernel $L$ splits off integrally with complement spanned freely by those generators. The sums $v_i=\sum_s p_{i,s}$ belong to $L$, giving (5).

Intersect the cones of $\Sigma$ with $L_{\mathbb R}$ to get $\Delta$. Intersections are common faces by restriction of supporting forms. All faces of the sections occur, since the minimal face of an original cone through a relative interior point of a section face cuts out that face. More explicitly, the point lies in the relative interior of the intersection of its minimal face with $L_{\mathbb R}$, which identifies the desired face uniquely. Completeness is immediate.

Call a block active if some cone contains the entire block. For every cone $D$ of $\Sigma$ the section $D\cap L_{\mathbb R}$ is generated by the sums of its full blocks, since equal coefficients in each block are necessary to cancel the extra coordinates. In particular active sums cover all rays of $\Delta$, and they are nonzero by pointedness. Crucially, for an active index $i$ we have
$$
 v_i\in D\quad\Longleftrightarrow\quad
 \text{the whole block }i\text{ is in }D.
 \tag{7}
$$
In fact, intersect $D$ with a cone containing the entire block. If the intersection contains $v_i$, it is a face of the latter cone containing a positive sum of all the block generators and therefore contains each one. An inactive block has at least two elements, since every generator occurs in some cone. A singleton is primitive in $L$, and its ray is itself a section. No other active vector can lie on it by (7).

The section of a maximal cone has dimension $d$. Indeed the span of the maximal cone is generated by its full block sums together with $b_i-1$ chosen generators per block. The latter generators project to a basis modulo $L_{\mathbb R}$, since any $b_i-1$ projections within a block form a basis of its extra summand. Hence the sums must span $L_{\mathbb R}$. Conversely, every maximal section is the section of a maximal cone. Thus (7) determines the full blocks above every maximal section. All possible omissions occur by the independent transpositions. This recovers exactly the fan constructed above.

The divisor sequence for (5) first identifies all entries in each block, using the extra coordinate forms. The remaining relations are precisely the evaluations on $v_i$ of elements of $L^\vee$, giving (3). Thus (1) excludes exactly the mergers of distinct blocks. Conversely, for constructed data the full blocks are exactly as specified, their sums have the given values, and the sections recover $\Delta$ by (6). The kernel $L$ is independent of zeroth choices, being the common kernel of all within-block comparisons. Equivalences lift by (5), and every fan isomorphism preserves all the recovered data. Finally, abstract isomorphisms of complete toric varieties become toric after composing with an element of the target connected automorphism group by [Sancho, Moreno and Sancho, Proposition 7.6 and Corollary 7.7](https://arxiv.org/pdf/1809.09070#page=21). This proves uniqueness.

### Projectivity

Use heights with the convention that the linear form of a maximal cone is strictly below the height on each ray outside the cone. This is the strictly convex support function criterion, with a possible change of sign. Write $H_i$ for the sum of the heights in block $i$. For a maximal cone over $\sigma$, its linear form restricts to a form $f_\sigma$ on $L_{\mathbb R}$ taking the values $H_i$ on $v_i$ for $i\in I_\sigma$. These vectors span the space, so the restriction is independent of omissions. The strict condition for the omitted generator of every other block is
$$
 f_\sigma(v_i)<H_i .
$$
On choosing one active vector on each base ray, this gives a strictly convex support function downstairs. Conversely, given such a function downstairs, use its values on *all* active vectors as $H_i$, and choose $H_j>\max_\sigma f_\sigma(v_j)$ for $j\in J$. On an active vector outside $\sigma$ the inequality is strict by expressing it as a positive combination of rays of its minimal cone, at least one outside $\sigma$. Split the prescribed sums arbitrarily into heights. The blockwise extension of linear forms used in the face proof gives a form on each maximal cone with these heights, agreeing on common faces. This proves projectivity in both directions. Rational data suffice, since the equalities and strict inequalities are rational linear conditions.

## 3. Boundary and regularity

Write $w_i$ for the image of the $i$-th standard generator in (3). Let $S$ be the monoid they generate. There is an integral grading strictly positive on every $w_i$. This is vacuous for the fan of a point with no blocks. Indeed, a nonzero nonnegative integral relation summing to zero would give a nonzero effective principal divisor on a complete variety. Clearing denominators and killing torsion gives the same exclusion over the rationals modulo torsion. Rational separation of the origin from the convex hull of the images then gives the grading.

In any submonoid generated by a subset of the $w_i$, the atoms (nonzero elements admitting no decomposition as a sum of two nonzero elements) generate by induction on the grading. Every generating set contains all atoms. Because the $w_i$ are distinct, a generator fails to be an atom precisely if it is generated by the other generators. By (3), for $S$ this is equivalent to existence of the form excluded in (2). Such a form cannot exist at $j\in J$, since the active vectors positively span $L_{\mathbb R}$. Thus the atoms of $S$ are indexed by $A\sqcup J$.

For a cone $D$ above $\tau$ let $O_T(D)$ be its torus orbit and $V(D)$ its closure. The monoid of classes of rays outside $D$ is
$$
 \Gamma_\tau=\langle w_i:i\in B\setminus I_\tau\rangle_{\mathbb Z_{\ge0}} .
 \tag{8}
$$
By [Bazhov, Theorem 1](https://arxiv.org/pdf/1110.4275#page=2), two torus orbits lie in the same $G$-orbit exactly when their monoids are equal. For the open orbit see also [Arzhantsev and Shakhmatov, Theorem 5](https://arxiv.org/pdf/2609.09051#page=13). The open orbit corresponds to $S$, so a cone is outside it exactly when it contains a full block indexed by $A$. By (7) and the face description, the smallest cone containing block $i\in I$ is $C_{\tau_i}$. It follows that
$$
 X\setminus O=\bigcup_{i\in A} V(C_{\tau_i}),\qquad
 \operatorname{codim}_X(X\setminus O)=\min_{i\in A} c(\tau_i).
 \tag{9}
$$
The irreducible components correspond to the distinct inclusion-minimal cones among the $\tau_i$ with $i\in A$. The formula proves (4), including its simplification for $k=1$ by condition 2.

A cone $C_\tau$ is regular exactly when the indexed vectors $(v_i)_{i\in I_\tau}$ form part of a lattice basis of $L$. In each full block, replace its zeroth vector by its sum, an invertible integral column operation. The remaining positive-index vectors form a basis of a direct summand, proving the test. For a general cone above $\tau$ the same test works, since proper subsets in the other blocks have projections extending to bases of their own extra summands. In particular $C_{\tau_i}$ can be regular only when $\tau_i$ is a ray, $i$ is its only active index and $v_i$ is primitive. Otherwise a vector interior to a higher-dimensional cone is dependent on its ray vectors, two vectors on a ray are dependent, or the unique generator is nonprimitive. The stated conditions also suffice. Since $O$ is smooth and singularity is closed, (9) now proves the uniformity test and finishes Theorem 1.

## 4. A grading on the orbit closures

Call $\tau\in\Delta$ *reduced* if
$$
 w_i\notin\Gamma_\tau\quad\text{for all }i\in I_\tau.
 \tag{10}
$$
This includes the zero cone. Order orbit closures by reverse inclusion, starting with $X$.

**Theorem 2.** The poset of $G$-orbit closures is isomorphic to the poset of reduced cones under face inclusion. The closure indexed by $\tau$ is $V(C_\tau)$, of codimension $c(\tau)$. The poset for $F$ is the quotient by symmetries of the data. Both posets are graded by $\dim\tau$ and every maximal chain has $d$ strict steps. Here
$$
 d=\dim Z\big(G/R_u(G)\big),
 \tag{11}
$$
where $R_u(G)$ is the unipotent radical. In particular there are at least $d+1$ full automorphism orbits.

**Proof.** We first translate the closure description of [Bazhov, proof of Theorem 3.6](https://arxiv.org/pdf/1110.4275#page=7). If $i\in I_\tau$ has $w_i\in\Gamma_\tau$, (3) gives a form taking value $1$ at $v_i$ and zero on all the other active vectors in $\tau$, by writing $w_i$ using only outside indices. Its zero face on $\tau$ drops just this index, preserving the monoid. Repeat until (10) holds. The final face $\eta$ is unique because
$$
 I_\eta=\{i\in B:w_i\notin\Gamma_\tau\}
$$
and its vectors generate $\eta$. Every torus orbit with this monoid corresponds to a cone containing $C_\eta$, and $O_T(C_\eta)$ itself has the monoid. Thus the connected orbit closure is exactly $V(C_\eta)$ by (8) and Bazhov's criterion. Containment of the cones $C_\eta$ is equivalent to containment of their sections, as required.

By the isomorphism result used in Section 2, elements of $F$ act on connected orbit closures through fan symmetries. Conversely all symmetries of the data lift to the fan. A full orbit closure is the finite union of the translates of a connected orbit closure. Its irreducible components are those distinct translates, since they have the same dimension. Hence two full closures are comparable exactly when some representatives are comparable, by irreducibility. This proves the quotient assertion.

We prove the grading by checking two extension properties. Fix a reduced $\tau$ of dimension $s$, write $U=L_{\mathbb R}/\operatorname{span}(\tau)$ and let bars denote projections. Call an index $i\notin I_\tau$ decomposable here if $w_i$ is not an atom of $\Gamma_\tau$. For each such $i$, express $w_i$ as a sum of atoms of $\Gamma_\tau$. By (3) there is a form $u_i$ with
$$
 u_i(v_i)=-1,\qquad
 u_i(v_l)=0\quad(l\in I_\tau\ \text{or }l\ne i\text{ decomposable here}),\qquad
 u_i(v_l)\ge0\quad(l\ne i).
 \tag{12}
$$
Thus the $u_i$ descend to $U$, and the projected vectors of these decomposable indices are linearly independent. In particular there are at most $d-s$ of them.

Here $\prec$ denotes proper face inclusion. For an extension $\tau\prec\eta$ of dimension $s+1$, all the new vectors $v_i$ with $i\in I_\eta\setminus I_\tau$ project onto the same nonzero ray of $U$. They exist since their projections must generate this ray. If there are at least two such indices, none can be decomposable here, by (12). Whenever the new indices are all atoms of $\Gamma_\tau$, $\eta$ is reduced. Indeed passing to $\Gamma_\eta$ omits these distinct atoms, so none can be generated, and the old exclusions in (10) persist.

* If $s<d$, the star fan of $\tau$ in $U$ is complete. Its rays therefore number at least $d-s+1$ and correspond to the extensions of dimension $s+1$. The new index sets on different rays are disjoint, since their projections are nonzero. The preceding bound leaves an extension with no decomposable new index. Thus every reduced cone below dimension $d$ has a reduced extension by one dimension.
* Suppose $\tau\prec\sigma$ are both reduced. Consider just the rays of the image of $\sigma$ in $U$, corresponding to intermediate faces $\eta\preceq\sigma$ of dimension $s+1$ containing $\tau$. If every one of these rays has a decomposable new index, choose one on each. There can be no further index in $I_\sigma\setminus I_\tau$. Indeed its projection is nonzero and is a nonnegative combination of the chosen projections, with some coefficient positive. Evaluating the corresponding $u_i$ gives a negative value, contrary to (12). Here nonvanishing follows from $\sigma\cap\operatorname{span}(\tau)=\tau$. Thus passing to $\Gamma_\sigma$ would omit only decomposable generators of $\Gamma_\tau$ and preserve all its atoms. This would give equality of the monoids of two distinct reduced cones, impossible. So there is a reduced extension of dimension $s+1$ inside $\sigma$.

It follows that the covers are precisely the one-dimensional steps between comparable reduced cones, and all maximal elements have dimension $d$. These facts pass to the quotient because the symmetries preserve dimensions and every comparable pair has comparable representatives.

Finally, [Sancho, Moreno and Sancho, Theorem 7.2(c)](https://arxiv.org/pdf/1809.09070#page=20) identifies the character lattice of the connected central torus of the reductive quotient with the character lattice modulo the sublattice generated by semisimple roots. In the complete toric case a root whose negative is also a root takes values $1,-1$ on a pair of ray generators and zero elsewhere, and conversely. These are exactly the within-block comparisons, of total rank $\sum_i(b_i-1)$ by the splitting in Section 2. This gives (11). $\square$

The grading can differ from geometric codimension. For example, a reduced ray gives a single step even when many blocks have their sums on it. The connected closed orbits are products
$$
 V(C_\sigma)\simeq\prod_{i\notin I_\sigma}\mathbb P^{b_i-1}
 \quad(\sigma\text{ reduced of dimension }d).
$$
Indeed, the span of $C_\sigma$ contains $L_{\mathbb R}$ and all extra spaces of its full blocks. The quotient by its saturated span lattice leaves precisely the remaining extra summands. The star fan there consists of the independent proper subsets in these blocks, giving the product.

## 5. The complete two-orbit list

**Corollary 3.** A complete toric variety with exactly two $F$-orbits is projective. Up to isomorphism all such varieties are given by the following two lists in $L=\mathbb Z$ with the complete fan of the line. A pair $(v,b)$ specifies a vector and a block size. Each list uses multisets, with repetitions allowed subject to the given conditions. All sizes are positive integers.

For related restrictions when the semisimple roots span a hyperplane, see [Nill, Proposition 2.20](https://arxiv.org/pdf/math/0407491#page=10). The lists here also distinguish the full and connected automorphism groups.

**List I.** Take one active $(1,p)$ and a nonempty multiset of active $(-m_a,b_a)$ with $m_a\ge1$. Add any multiset of inactive $(-q_j,h_j)$ with $q_j\ge0$, $h_j\ge2$. Require
$$
 \sum_a m_a+\sum_j q_j\ge2 .
$$
Each $b_a$ is at least two, except that size one is also allowed when there is just one negative active index and $m_a=1$. The closed orbit has codimension $1+\sum_a(b_a-1)$. There are exactly two $G$-orbits as well. This list alone classifies all complete toric varieties with exactly two $G$-orbits.

**List II.** Take a nonempty multiset of positive pairs $(m_a,b_a)$ with $m_a\ge1$, and use both $(m_a,b_a)$ and $(-m_a,b_a)$ as active blocks. Require $b_a\ge2$ except that size one is allowed for a single pair with $m_a=1$. The inactive multiset $(q_j,h_j)$ has $h_j\ge2$ and is invariant under $(q,h)\mapsto(-q,h)$. Exclude the case of one positive pair with $m_a=1$ and all $q_j=0$, including an empty inactive multiset. The closed $F$-orbit consists of two disjoint closed $G$-orbits interchanged by the reflection. Both have codimension $1+\sum_a(b_a-1)$. Here there are exactly three $G$-orbits.

In either list the codimension test is $\sum_a(b_a-1)\ge k$. Uniformity fails exactly when there is just one $a$ and $m_a=1$. No identifications other than the stated multiset conventions are needed.

**Proof.** If either group has just two orbits, Theorem 2 forces $d=1$, since at $d=0$ there is only one reduced cone. A ray of this fan is reduced unless it carries a single active index $i$ with $w_i$ decomposable in $S$. Indeed several active indices on the ray must all be atoms by (12) at zero. Orient a nonreduced ray positively, if there is one. By (2) its vector is $1$ and all other vectors are nonpositive. This is List I, with the displayed sum condition precisely excluding (1). There is a negative active vector by completeness, and the positive direction is uniquely distinguished. Conversely these data give exactly one reduced ray.

If both rays are reduced, there are three connected orbits. To have two full orbits requires and suffices that reflection preserve the data. Condition 2 of Section 1 gives the stated size restrictions, and (1) fails exactly in the excluded case because there are already two nonzero active vectors. For symmetric data a nonreduced ray would force a single primitive active index on each side and every inactive vector zero, which has been excluded. The claims now follow from Theorems 1 and 2, since the base fan is projective. $\square$

For instance, take one positive pair $(m,b)$ in List II, $m,b\ge2$, and no inactive indices. The class group is $\mathbb Z\oplus\mathbb Z/m$, the two connected closed orbits are copies of $\mathbb P^{b-1}$, and the variety is uniform. In List I, taking $p=1$, at least two negative active indices and no inactive indices gives a nonsimplicial example with a single singular point. The full negative blocks give more rays than the dimension of their cone, and their orbit closure is a point by the product formula.

## 6. The least nonprojective dimension

Let $r=|\Delta(1)|-d=\operatorname{rank}\operatorname{Cl}(X_\Delta)$. This uses the rays of the base fan, not the number of active labels, and is not in general a Picard number.

**Theorem 4.** For a complete toric variety homogeneous in codimension $k\ge1$,
$$
 n\ge d+kr.
 \tag{13}
$$
In particular $d\le n-k$ unless $X$ is a product of projective spaces. The least dimension in which such a variety can be nonprojective is $3k+3$. Infinitely many pairwise nonisomorphic singular $\mathbb Q$-factorial varieties attain the bound in each of the uniform and nonuniform cases.

**Proof of the bound.** By (12) at zero, at most $d$ active indices are decomposable in $S$. At least $r$ rays of $\Delta$ therefore carry only indices in $A$. For each of these rays $\rho$, (4) gives
$$
 \sum_{i\in I_\rho}(b_i-1)\ge k.
$$
These sets of indices are disjoint, proving (13). If $d>0$, then $r\ge1$ by completeness. For $d=0$ the construction gives exactly products of projective spaces.

For clarity we give the projectivity facts needed for the stronger bound without assuming simpliciality. A complete fan of dimension at most two is projective. For a plane fan assign the Euclidean norm as height on each ray generator. The line through the two consecutive unit directions of any maximal cone has all the other unit directions strictly on the origin side, giving the required strict inequalities.

A complete fan of class group rank at most two is also projective. To see this, write $x_1,\ldots,x_m$ for its primitive generators, $W$ for the quotient of $\mathbb R^m$ by evaluations of linear forms, and $z_i$ for the images of the standard basis vectors. For every maximal cone $\sigma$ set
$$
 P_\sigma=\left\{\sum_{x_i\notin\sigma} a_i z_i:a_i>0\right\}.
$$
The intersection of the $P_\sigma$ is nonempty exactly when the fan admits strictly convex heights. In fact, a lift of a common point to $\mathbb R^m$ differs from a positive outside representative at each $\sigma$ by the evaluations of its required linear form. The converse follows by subtracting the linear forms.

These sets meet pairwise. For distinct $\sigma,\sigma'$ choose a form $f$ zero on their common face, positive on $\sigma$ off that face and negative on $\sigma'$ off it. Such a form exists since in the quotient by the face span their images are pointed and meet only at zero, so the sum of the first image and the negative of the second is pointed. The evaluation vector of $f$ is the difference of two vectors supported positively on the complements of $\sigma'$ and $\sigma$, respectively. On indices outside both cones take both entries large and positive with the required difference. The two vectors have identical image in $W$, proving the claim. In positive dimension each complement is nonempty. As in Section 3, some linear functional is positive on all $z_i$. Intersect with its level one hyperplane. When $\dim W\le2$ this gives pairwise intersecting intervals or points in dimension at most one, so the finite family has common intersection. The fan of a point is immediate.

Consequently nonprojectivity requires $d\ge3$ and $r\ge3$ by Section 2, yielding $n\ge3+3k$.

### Families attaining the bound

Use the following six primitive vectors in $\mathbb Z^3$:
$$
 x_1=e_1,\quad x_2=e_2,\quad x_3=e_3,\quad
 x_4=-e_1-e_2,\quad x_5=-e_2-e_3,\quad x_6=-e_3-e_1 .
$$
Take the maximal cones with triples
$$
 123,\quad126,\quad135,\quad156,\quad234,\quad246,\quad345,\quad456 .
 \tag{14}
$$
This is the six-ray fan whose star subdivision of $456$ at $(-1,-1,-1)$ gives the familiar Oda fan in [Fujino and Sato, Example 4.1](https://arxiv.org/pdf/2412.02392#page=7). Here is a direct check. The convex hull of the six vectors is a triangular prism since $x_5,x_6,x_4$ are the translates of $x_1,x_2,x_3$ by $(-1,-1,-1)$. The origin is interior, as $2(x_1+x_2+x_3)+x_4+x_5+x_6=0$ and the six vectors span. Triangulating its three lateral faces along $16,24,35$ gives exactly (14) by taking cones from the origin. Strictly convex heights would satisfy
$$
 h_1+h_6<h_2+h_5,\qquad
 h_2+h_4<h_3+h_6,\qquad
 h_3+h_5<h_1+h_4 .
$$
Indeed, the two sums of vectors on each quadrilateral coincide and the chosen diagonal is a cone. Summing gives a contradiction.

Take no inactive indices and take active vectors $v_i=x_i$ for $i\le3$ and $v_i=t_i x_i$ for $4\le i\le6$, with arbitrary positive integers $t_i$. The sizes are $1,1,1,k+1,k+1,k+1$. The negative coordinate forms witness decomposability at the first three indices. For the last three, any candidate form has nonnegative coordinates and nonnegative values on the other two negative vectors, forcing all coordinates to vanish. Hence $A=\{4,5,6\}$. A comparison (1) would have to involve two of the first three indices, but a difference of two coordinate forms does not vanish on all the last three vectors.

Theorem 1 gives dimension $3+3k$, boundary codimension $k+1$ and nonprojectivity. Each maximal cone is simplicial by the dimension count of Section 2, and the cone above $456$ has lattice index $2t_4t_5t_6$ by the column operation of Section 3. Thus these are singular and $\mathbb Q$-factorial. Uniformity is equivalent to all three $t_i>1$. Their unordered multiset is recovered from the lattice lengths of the size-$k+1$ active vectors. For instance $(2,2,t)$ and $(1,2,t)$ for $t\ge2$ give the two infinite families. $\square$

The bound concerns arbitrary complete toric varieties. It does not assert uniqueness at equality or classify the six-ray base fans that can occur there. The arguments give a parametrization in terms of lower-dimensional fans, not a finite enumeration of those fans.

## 7. When the connected group has the fewest possible orbits

Theorem 2 gives a lower bound of $d+1$ orbits at fixed central dimension $d$. For $G$ one can classify equality for all $d$ by a divisibility condition on a matrix. For $d=0$ we already have the products of projective spaces.

**Theorem 5.** Let $d\ge1$. The complete toric varieties having exactly $d+1$ connected automorphism orbits, equivalently those whose connected orbit closures are totally ordered, have the following parameters in Theorem 1.

* Take a primitive positive integer vector $p=(p_1,\ldots,p_d)$ with $p_1\mid p_2\mid\cdots\mid p_d$. In particular $p_1=1$. The rays of $\Delta$ in $L=\mathbb Z^d$ are $e_1,\ldots,e_d,-p$. Its maximal cones omit one ray each.
* Take one active vector $e_i$ per coordinate. Index all other blocks by a finite set $H$ partitioned into active and inactive labels. Their vectors are $-a_h$ for the rows $a_h$ of a nonnegative integral matrix. Active rows must be nonzero, and at least one must be a positive multiple of $p$.
* Write $\lambda_i=(a_{hi})_{h\in H}$ for the columns. Require that they be distinct, that every column have sum at least two, and that
  $$
  \lambda_{i+1}\ \ge\ (p_{i+1}/p_i)\lambda_i
  \quad(1\le i<d)
  \tag{15}
  $$
  coordinatewise. Use arbitrary block sizes subject to condition 2 in Section 1.

The only freedom in comparing two such presentations is a permutation of the rows respecting activity and sizes. The ordered coordinate sizes must agree as well. All these varieties are projective and have free class group.

**Proof.** By Theorem 2 equality means there is one reduced cone of every dimension. In particular there is one reduced ray. Each other ray carries precisely one active vector and this vector is decomposable in the sense of (12) at zero. There are at least $d$ other rays by completeness and at most $d$ decomposable indices by (12). The corresponding vectors are an integral basis by the dual forms in (12), so write them as $e_1,\ldots,e_d$. The last ray has primitive generator $-p$ with every coordinate of $p$ positive, since all rays positively span. The fan necessarily consists of all proper subsets of these rays. Indeed, the unique dependence has strictly positive coefficients, any $d$ rays are independent, and a point expressed with one coefficient zero and all others positive cannot be covered by any different proper subset. All other vectors are coordinatewise nonpositive by (12), giving the rows above. There must be an active vector on the last ray.

In (3) the relations eliminate the $d$ coordinate classes, giving a free class group with basis the classes of $H$, denoted $\epsilon_h$. The classes of $e_i$-blocks become precisely the columns $\lambda_i$. They are distinct and have sum at least two by separation and nonvanishing. Conversely these column conditions ensure separation, since the $\epsilon_h$ are distinct. The only decomposable generators are then the columns. The base is projective by its class group rank one.

We need only analyze cones containing $-p$, since every other nonzero cone contains just coordinate vectors as active labels and all their classes are generated by the outside basis elements. For a nonempty $R\subseteq\{1,\ldots,d\}$ let
$$
 \tau_R=\operatorname{cone}(\{-p\}\cup\{e_i:i\notin R\}),
 \qquad t_h=\max_j(a_{hj}/p_j).
$$
Set $H_R=\{h\in H:h\text{ active},\ a_{hr}=t_h p_r\ \forall r\in R\}$. The active rows in $\tau_R$ are exactly $H_R$, as seen by writing $-a_h=-t_h p+\sum_{i\notin R}(t_h p_i-a_{hi})e_i$. Hence
$$
 \Gamma_{\tau_R}=\langle\lambda_r:r\in R,\ \epsilon_h:h\notin H_R\rangle .
$$
Each $H_R$ includes a fixed row $a_{h_0}=m p$ with $m>0$. Thus for $i\notin R$,
$$
 \lambda_i\in\Gamma_{\tau_R}
 \quad\Longleftrightarrow\quad
 \exists\,q_r\in\mathbb Z_{\ge0}:\quad
 p_i=\sum_{r\in R}q_r p_r,\qquad
 \lambda_i\ge\sum_{r\in R}q_r\lambda_r.
 \tag{16}
$$
The equation follows by reading the $h_0$-entry. Conversely, for $h\in H_R$ the right side of the coordinate inequality equals $p_i\max_j(a_{hj}/p_j)$, so equality there is forced. The difference is therefore supported on the available basis elements. A cone $\tau_R$ is reduced exactly when (16) fails for every outside $i$, since omitted $\epsilon_h$ are atoms.

Order coordinate indices by $r\le_* i$ if $p_r\mid p_i$ and $\lambda_i\ge(p_i/p_r)\lambda_r$. This is a partial order by distinctness. We claim equality in the orbit bound forces this order to be total. For singleton $R=\{r\}$, (16) shows that the reduced cones correspond precisely to maximal indices. There must be a unique such index.

Inductively suppose the top $s$ indices have been removed one by one as unique maxima, and write $T$ for their set. In a finite poset a unique maximal element lies above every element. Thus each column in $T$ dominates every remaining column coordinatewise and is distinct from it. For a remaining $r$ consider $R=T\cup\{r\}$. In (16) no removed column can occur with positive coefficient, since an outside $\lambda_i$ cannot dominate that column. Thus $\tau_R$ is reduced exactly when $r$ is maximal among the remaining indices. Uniqueness in dimension $d-s$ gives a unique next maximum. This proves the claim. Ordering the coordinates increasingly gives the divisibility and inequalities (15).

Conversely, when this order is total, the reduced $\tau_R$ are exactly those for which $R$ is a nonempty terminal segment. If a larger index $i$ is outside while a smaller $r$ is inside, take $q_r=p_i/p_r$ alone in (16). For a terminal segment, every available column dominates each outside column strictly in at least one entry, ruling out (16). This gives the entire chain.

The coordinate order is determined by the unique reduced ray, its primitive vector, the basis of decomposable indices and the coefficient columns in the atom basis. This proves the uniqueness statement. $\square$

For example, the rows $(1,2)$ and $(1,3)$, both active, with $p=(1,2)$ and coordinate sizes one, row sizes two, give a nonsimplicial fourfold with three connected orbits. The second row gives a vector interior to the cone of $-p$ and $e_1$.

For a well-formed weighted projective space of positive dimension with $s$ distinct weights, $d=s-1$ and the minimum of $s$ connected orbits occurs precisely for a divisibility chain of weights. Indeed, for the weight vector $w$ the fan in $\mathbb Z^{\dim X+1}/\mathbb Z w$ has as cones the images of the proper coordinate faces of the positive orthant. The coordinate images are primitive by well-formedness, so the divisor sequence gives the classes $w_i$ in $\mathbb Z$. Every nonempty support occurs, and the monoids generated by single weights are totally ordered exactly under the stated condition. In that case every support generates the monoid of its smallest weight. This is the familiar class of [divisive weights, Definitions 2.2](https://arxiv.org/pdf/1306.1641#page=4).

Theorem 5 concerns $G$. For $F$, equality can also arise by symmetry. For example, take the fan of $\mathbb P^d$ with every primitive ray generator multiplied by a common $m\ge2$ as the active vectors, all with the same size $b\ge2$, and no inactive indices. All labels are atoms by divisibility and every cone is reduced. Thus $G$ has $2^{d+1}-1$ orbits, whereas permutations of the simplex vertices give $d+1$ full orbits.

## 8. Longest chains at fixed dimension and a finite boundary

**Corollary 6.** Fix $n>k\ge1$. Among complete toric $n$-folds homogeneous in codimension $k$, the maximum number of strict steps in a chain of orbit closures for either group is $d=n-k$. Precisely the following varieties attain it.

Choose positive integers $p_1<\cdots<p_d$ with $\gcd(p_1,\ldots,p_d)=1$. Take a nonempty multiset of pairs $(m_a,b_a)$ with $m_a\ge1$, $b_a\ge2$,
$$
 \sum_a(b_a-1)=k,\qquad p_1\sum_a m_a\ge2.
$$
For $Y=\prod_a\mathbb P^{b_a-1}$, let $R$ be its section ring for $\mathcal O_Y((m_a)_a)$, graded by the tensor power. Then
$$
 X\simeq\operatorname{Proj} R[y_1,\ldots,y_d],\qquad \deg y_i=p_i.
 \tag{17}
$$
The parameters are unique up to the indicated multiset convention. The complement of the open orbit is the irreducible subvariety $\mathbb P(p_1,\ldots,p_d)$ cut out by $R_{>0}$. These examples are uniform except when there is just one pair and $m_a=1$.

**Proof.** By (13) and Theorem 2 equality forces $r=1$ and exactly one ray carrying only atoms. The other $d$ rays give an integral basis as in Theorem 5. All of the size excess $\sum_i(b_i-1)=k$ is used on the atom ray, so all coordinate sizes are one. No inactive or interior labels are possible by condition 2. Hence the last ray is $-p$ with $p$ positive primitive, and the remaining active vectors are $-m_a p$. Their sizes are at least two by (4). In the free class group with these atom classes as basis the coordinate classes are $p_i(m_a)_a$. Separation is equivalent to distinct $p_i$ together with the lower bound on $p_1\sum_a m_a$ after sorting. Conversely these data satisfy Theorem 1 and give equality. They exist for all $n>k\ge1$, for instance with $p_i=i$ and the single pair $(2,k+1)$. Uniqueness follows from the distinguished ray and the ordered basis.

For a geometric identification take real coordinates $s_i,z_{a,j}$, $1\le i\le d$, $1\le j<b_a$, in the dual of the lattice (5). Consider the rational polytope
$$
 s_i,z_{a,j}\ge0,\qquad
 \sum_{j=1}^{b_a-1}z_{a,j}\le m_a(1-p\cdot s)\quad\text{for every }a.
$$
It is the convex hull of the product of scaled simplices at $s=0$ and the simplex at $z=0$, $p\cdot s=1$, with vertices $e_i/p_i$. This follows by splitting a point with $0<p\cdot s<1$ in the proportions $1-p\cdot s$ and $p\cdot s$. Its inward facet normals are (5). At a product vertex every coordinate block is full and just one generator in each remaining block is omitted. At $e_i/p_i$ precisely the $i$-th coordinate generator is omitted. Thus the normal fan is exactly our fan.

In the $\ell$-fold dilation, the lattice points with $s=\alpha$ correspond to monomials of $R_{\ell-p\cdot\alpha}y^\alpha$. For each factor the $z$-coordinates give all exponents except the zeroth, determined by the multidegree. This identification respects multiplication.

To see why this semigroup ring gives the normal fan, the principal opens at integral multiples of the vertices cover its Proj since a positive multiple of any positive-degree monomial exponent is a sum of such vertex exponents. The degree-zero localization at a vertex has exponent monoid the lattice points in the tangent cone there. Indeed subtracting a multiple of the vertex gives such a point, and conversely adding a sufficiently large divisible multiple of the vertex puts any given tangent lattice vector in the corresponding dilation. These are exactly the charts dual to the inward normal cones, with the same identifications on the torus. This proves (17). The face $p\cdot s=1$ has normal cone equal to the full atom blocks and gives the quotient ring by $R_{>0}$. Formula (9) identifies the boundary, and Theorem 1 gives the assertion about uniformity. $\square$

**Finite boundary.** In dimension $n\ge2$, a complete toric variety with finite nonempty complement to the open automorphism orbit has exactly one boundary point, which is singular. Such varieties are precisely the projective cones over products of positive-dimensional projective spaces in their Segre–Veronese embeddings of positive multidegrees, excluding a single factor embedded in degree one. Indeed, take $k=n-1$. The nonempty boundary forces $d>0$, so $d=1$ and (17) applies with $p_1=1$. The section ring is generated in degree one by splitting monomials in every factor, and adjoining the single variable of degree one gives the ordinary projective cone. The excluded case is precisely the one ruled out by the sum condition. Conversely the same data give a singular vertex and a single smooth open orbit. Equivalently, this classifies all singular uniform complete toric varieties whose singularities are isolated.

## 9. Explicit fourfold list for codimension one

Here is a specialization in the next dimension after the threefold list of Arzhantsev and Shakhmatov. It includes smooth as well as singular varieties. No enumeration of plane fans is needed. Blocks always mean the construction (5). In rank two the specified rays determine the fan by cyclic order.

**Corollary 7.** All complete toric fourfolds homogeneous in codimension one occur in the following disjoint cases up to the equivalences indicated.

**Rank $d=0$.** Products of projective spaces, indexed by partitions of four.

**Rank $d=1$.** Take two multisets of pairs $(v,b)$ for the active and inactive blocks on the line. The active integers are nonzero and include both signs. The inactive integers are arbitrary. Impose
$$
 \sum_{\text{all blocks}}(b-1)=3 .
$$
All sizes are at least two with one possible exception. A singleton must be active, its vector must be $1$ up to changing all signs, and in this orientation every other vector must be nonpositive. Exclude exactly the data with active integers $1,-1$ alone and all inactive integers zero. Identify simultaneous reversal of signs.

**Rank $d=2$, two decomposable block classes.** Take active coordinate vectors $e_1,e_2$. There are two possibilities.

1. For a single remaining block use an active vector $(-a,-b)$ with $2\le a<b$. All three directions are rays. The sizes in the displayed order $e_1,e_2,(-a,-b)$ are $(1,1,3)$, $(2,1,2)$ or $(1,2,2)$.
2. For two remaining blocks use vectors $-a,-b$ with $a,b\in\mathbb Z_{\ge0}^2$. Both blocks have size two, both coordinate sizes are one. Declare each row active or inactive, with active rows nonzero. The two columns $(a_i,b_i)$ for $i=1,2$ must be distinct and each have sum at least two. Besides the coordinate rays choose a subset of the distinct directions of the active negative vectors as rays. For each coordinate, some chosen direction must have a strictly negative entry there. Active vectors not on a chosen ray are allowed. Identify row permutations and coordinate permutations respecting all the choices.

**Rank $d=2$, one decomposable block class.** Take three active vectors with sizes $1,2,2$ respectively,
$$
 (1,0),\qquad (-a,b),\qquad (-c,-h),\qquad
 b,h\ge2,\quad a,c\ge0,\quad a+c\ge2.
 \tag{18}
$$
All are ray directions. Identify interchange of $(a,b)$ with $(c,h)$ and the transformations
$$
 (a,c)\longmapsto(a-tb,c+th),\qquad t\in\mathbb Z,
$$
whenever the resulting parameters satisfy (18). Equivalently, for each ordering normalize $0\le a<b$ by this transformation and take the lexicographically smaller normalized tuple $(a,b,c,h)$.

**Rank $d=3$.** Take the weighted projective spaces
$$
 \mathbb P(1,1,a,b,c),\qquad 2\le a<b<c .
$$
All varieties on the list are projective. The regularity criterion in Section 3 identifies the singular ones, and the uniformity test in Theorem 1 applies without change.

**Proof.** By (13) positive $d$ is at most three. The first two cases follow immediately from (1), (2) and (4). In rank one the only possible forbidden comparison uses opposite primitive vectors, forcing all others to be zero. In rank three, Corollary 6 with $k=1$ allows only one pair $(m,2)$. The section ring of $\mathbb P^1$ in degree $m$ is the $m$-th Veronese ring of the two-variable polynomial ring. Hence (17) is the Proj of the $m$-th Veronese of the weighted polynomial ring with weights $1,1,mp_1,mp_2,mp_3$. Passing to this Veronese preserves Proj. Conversely recover $m=\gcd(a,b,c)$.

For $d=2$ the total excess is two. Each atom contributes at least one to the excess by (4) and condition 2. There are at least three active labels on rays and at most two decomposable classes by (12). If there are two, their vectors are a lattice basis by (12). All other vectors are coordinatewise nonpositive. As in Section 7, separation and decomposability of the coordinate labels mean that the two columns are distinct with sums at least two. With one remaining label both entries of its vector must be strictly negative by completeness, and sorting them gives case 1. In case 2 the chosen directions together with the coordinate rays positively span the plane exactly under the stated sign condition. Indeed their sum over the chosen negative directions has both entries negative, so adjoining the coordinate vectors positively spans. Conversely either missing negative coordinate would confine the fan to a half-plane. The coordinate basis is recovered up to permutation, proving precisely the identifications given.

With one decomposable class there must be exactly two atoms, so all three labels are active on distinct rays. Choose a form as in (2) witnessing decomposability and use its negative as the first coordinate, taking the decomposable vector as $(1,0)$. This gives the shape (18) with $b,h>0$ by completeness and $a,c\ge0$. Since the coordinate class is $a$ times the second class plus $c$ times the third, $a+c\ge2$ by positivity and separation. If $b=1$ then the negative second coordinate form witnesses a relation expressing the second class by the third alone. This contradicts either separation or atomicity. The positive second coordinate form likewise excludes $h=1$.

Conversely, (18) positively spans by the relation with coefficients $(ah+bc,h,b)$. A form $(u,v)$ witnessing decomposability or a comparison at the second vector would have $u\ge0$, $-cu-hv\ge0$ and $-au+bv=-1$. Thus $v\le0$, and $b\ge2$ forces $v=0$, $a=u=1$ and $c=0$, impossible. The third vector is treated by reflection. No comparison can remain, since either sign of a comparison can be used. The first vector is decomposable by the negative first coordinate form. Any isomorphism fixes the distinguished vector $(1,0)$ and is a shear, possibly followed by reflection, giving exactly the stated equivalence. Normalizing $a$ uses $t=\lfloor a/b\rfloor$. If $t>0$ the new $c$ is at least $h\ge2$, so the restrictions persist. Uniqueness under shears for each ordering follows from the unique remainder. Projectivity follows from Theorem 4. $\square$

## Reproducing the finite checks

Run `python3 check_orbit_chains.py` with assertions enabled. [The script](check_orbit_chains.py) uses only the Python standard library. The following counts are finite checks of the indicated calculations.

* For seven fans it enumerates faces from supporting hyperplanes, checks facet incidence, recovers the blocks from opposite roots, and constructs the connected orbits by the root moves of [Bazhov, Lemmas 2.4 and 2.6](https://arxiv.org/pdf/1110.4275#page=4). It checks the grading, boundary codimension and regularity by minors. These examples include torsion, an inactive zero vector, repeated directions, interior active vectors and a nonsimplicial base.
* It tests the grading and the divisibility criterion on all 5,050 well-formed nondecreasing tuples of length 3 through 7 with weights from 1 through 8.
* It tests Theorem 5 by direct bounded monoid generation on 10,222 two-row data sets, of which 434 attain the minimum. The rows are $2p$ and $a$ for $2\le d\le4$, primitive nondecreasing $p$ with entries from 1 through 4, and $a$ with entries from 0 through 3. Columns are distinct. The first row is active and both allowed choices of activity for the second are used.
* It tests (18) on 1,728 triples of vectors with $0\le a,c\le6$, $a+c>0$ and $1\le b,h\le6$. Direct character enumeration admits 1,150 triples, giving 485 normalized representatives in this range.
* It verifies the three conflicting diagonals of (14), maximal determinants and facet counts for $1\le k\le4$ and $(t_4,t_5,t_6)$ equal to $(1,1,1)$, $(1,2,3)$ or $(2,2,4)$, for a total of 1,296 maximal cones.

Completeness, uniqueness, the passage to the disconnected group and the unrestricted parameter ranges are proved above. No priority claim is intended.
