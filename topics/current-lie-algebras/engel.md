# Additive Engel maps and prescribed diagonals over Dedekind domains

Let $k$ be an algebraically closed field of characteristic zero. Write

$$
\mathcal E_s(X,Y)=(\operatorname{ad}X)^sY,\qquad s\ge1.
$$

We take the inputs in $\mathfrak{sl}_n(R)$, or more generally in the trace-zero endomorphisms of a rank $n$ vector bundle. Allowing all endomorphisms gives exactly the same image, since one can subtract the scalar parts of both entries. The convention for additive Engel polynomials in [Kunyavskii, Remark 3.8](https://u.math.biu.ac.il/~kunyav/him-trim-submitted.pdf#page=12) exchanges the variables and introduces a sign $(-1)^s$, which also preserves the image. That remark proposes the surjectivity problem in both the associative and Lie settings. For $2\times2$ matrices over **complete local principal ideal rings** see [Roy and Singh, Theorems 4.4, 4.6 and Corollary 4.7](https://arxiv.org/abs/2607.21171). Here a global obstruction occurs even over $k[t]$.

## 1. An explicit counterexample over the polynomial ring

**Theorem 1.** Over $k[t]$ and $k[t,t^{-1}]$, ordinary brackets are surjective on $\mathfrak{sl}_2$, but $\mathcal E_s$ fails to be surjective for each $s\ge2$. The [explicit example and proof in §9](README.md#9-a-limit-for-iterated-brackets-in-type-a) use an ideal class of order three. The example admits a solution at every maximal localization.

Here is the elliptic interpretation. Let $f\in k[t]$ be a squarefree monic cubic, $R=k[t]$ and $S=R[z]/(z^2-f)$. Write $C$ for the smooth projective cubic with affine part $\operatorname{Spec}S$, $O$ for its point at infinity, and $\iota$ for the involution $z\mapsto-z$. For an invertible $S$-module $L$, its underlying $R$-module is free of rank two. Let $A_L$ be the matrix of multiplication by $z$ in any $R$-basis. It has trace zero and $A_L^2=fI$ by passage to the fraction field.

**Proposition 2.** In $\operatorname{Pic} S$ one has the following tests.

$$
\begin{aligned}
A_L\in\operatorname{im}\mathcal E_2
  &\ \Longleftrightarrow\ 4[L]=0,\\
A_L\in\operatorname{im}\mathcal E_s\quad(s\ge3)
  &\ \Longleftrightarrow\ 2[L]=0.
\end{aligned}
$$

**Proof.** Recall that $\operatorname{Pic} S\simeq C(k)$ via the group law with origin $O$. Indeed restriction quotients the divisor class group by $\mathbb Z[O]$, and the degree-zero part is identified with $C(k)$ by the [Abel–Jacobi isomorphism](https://math.mit.edu/classes/18.783/2022/LectureSlides23.pdf#page=13). Thus $\iota^*$ acts by $-1$ and the three nonzero classes killed by two are represented by the single points $(a,0)$ where $f(a)=0$.

The branch points therefore generate exactly the two-torsion group. Apply the criterion in [§9 of the main note](README.md#9-a-limit-for-iterated-brackets-in-type-a), or Theorem 6 below. $\square$

## 2. A determinant obstruction in every rank

**Theorem 3.** Let $R$ be the coordinate ring of a smooth integral affine curve over $k$, let $E$ be a projective module of rank $n\ge2$, and let $P$ be an idempotent on $E$ with image a line $L$. Put $A=I-nP$. For every $s\ge3$, and also for $s=2$ if $n=2$,

$$
A\in\operatorname{im}\mathcal E_s
\quad\Longleftrightarrow\quad
\det E\simeq L^{\otimes n}.
$$

**Proof.** Work first on one closed fiber and write $nP=u\varphi$ with $u$ spanning $L$ on that fiber. Suppose $A=(\operatorname{ad}X)^sY$. Put $X$ in Jordan form. On a diagonal block of size $m$ with nilpotent part $N$ having superdiagonal ones, the corresponding block of $A$ is $I_m-v\psi$ where $v,\psi$ are the respective parts of $u,\varphi$. It lies in $\operatorname{im}(\operatorname{ad}N)^s$. By trace invariance it pairs to zero with every member of $\ker(\operatorname{ad}N)^s$. Taking $I_m,N,\ldots,N^{m-1}$ gives

$$
\psi v=m,\qquad \psi N^jv=0\quad(1\le j<m).
$$

If $i$ is the last index with $v_i\ne0$, then $Nv,\ldots,N^{i-1}v$ span the first $i-1$ coordinate lines. Thus $\psi$ vanishes on those lines, and the sole nonzero diagonal entry of $v\psi$ is $m$ in position $i$.

Let $H=\operatorname{diag}(m-1,m-3,\ldots,1-m)$. The relations $[N,H]=-2N$ and the Leibniz rule put $H$ in $\ker(\operatorname{ad}N)^2$ and $H^2$ in $\ker(\operatorname{ad}N)^3$. Pairing with $H$ gives $mH_{ii}=0$. This already excludes $m=2$, sufficient in rank two. For $s\ge3$ pairing with $H^2$ also gives

$$
0=\operatorname{tr}(H^2)-mH_{ii}^2=m(m^2-1)/3.
$$

Hence every block has size one. No eigenvalue can repeat, since the entire diagonal block for a scalar eigenspace would have to vanish, whereas the identity on a space of dimension greater than one cannot equal a map of rank at most one. Moreover every eigencomponent of $u$ is nonzero by $\psi v=1$ on each line. Thus $u$ is cyclic for $X$ by the Vandermonde determinant.

Consequently the map

$$
L^{\oplus n}\longrightarrow E,\qquad
(\ell_0,\ldots,\ell_{n-1})\longmapsto
\sum_{j=0}^{n-1}X^j\ell_j
$$

is invertible on every closed fiber and hence is an isomorphism. Taking determinants gives the necessity.

Conversely, if $\det E\simeq L^{\otimes n}$, the classification of projective modules over a Dedekind domain gives $\ker P\simeq L^{\oplus(n-1)}$. Identify $E$ with $L^{\oplus n}$ so that $P$ projects onto the diagonal copy of $L$ along the kernel of summation. Then $P$ has every entry $1/n$ and $A$ has zero diagonal. For a constant traceless diagonal $X$ with distinct entries, dividing each off-diagonal entry $A_{ij}$ by $(X_{ii}-X_{jj})^s$ constructs a traceless $Y$ with $\mathcal E_s(X,Y)=A$ for every $s\ge1$. $\square$

For example, on an elliptic curve over $\mathbb C$ with its origin removed choose a line $L$ of infinite order. For every $n\ge2$ the bundle $E=L\oplus L^{-1}\oplus R^{n-2}$ is free, while $L^{\otimes n}$ is nontrivial. Thus in every rank the maps of lengths at least three fail surjectivity on this curve. These same targets are attained at every length over each local ring, by the zero-diagonal construction.

## 3. Prescribing a diagonal over a Dedekind domain

The positive result for principal ideal domains follows from existing work. Suppose $R$ is a PID containing a field of characteristic zero and $n\ge3$. For nonzero $A\in\mathfrak{sl}_n(R)$ divide by a generator of its content ideal. The resulting trace-zero matrix is nonscalar in every residue field, since $n$ is invertible. By [Stasinski, *On Fillmore's theorem over integrally closed domains*, Theorem 3.3](https://arxiv.org/pdf/2502.11636#page=4) it is $R$-similar to a zero-diagonal matrix. Multiplying back and using a constant traceless diagonal with distinct entries gives surjectivity of **all** $\mathcal E_s$. Thus over $k[t]$ the distinction between rank two and higher ranks is sharp.

We extend the prescribed-diagonal statement to Dedekind domains, including the obstruction which replaces the PID hypothesis. In this section $R$ is a Dedekind domain of dimension one with fraction field $K$, with no characteristic restriction. Let $E$ be a finitely generated projective module of rank $n\ge3$, and fix an ordered decomposition

$$
E=L_1\oplus\cdots\oplus L_n
$$

into invertible modules. Diagonal entries belong to $R$ via $\operatorname{End}(L_i)=R$. All similarities are by automorphisms over $R$. For $A\in\operatorname{End}(E)$ let $J$ be the content of its class in $\operatorname{End}(E)/R I$. Locally this ideal is generated by off-diagonal entries and differences of diagonal entries. It is the smallest ideal modulo which $A$ becomes scalar. Write $a=A_{11}$. Necessarily a prescribed diagonal $(\gamma_i)$ satisfies

$$
\sum_i\gamma_i=\operatorname{tr}A,\qquad
\gamma_i-a\in J\quad(1\le i\le n).
\tag{1}
$$

**Theorem 4.** Suppose $A_{\overline K}$ is not a scalar plus a matrix of rank at most one. Conditions (1) suffice. This holds for every ordered decomposition into lines.

We give details of the avoidance arguments because the residue fields can include $\mathbb F_2$.

**Avoidance fact.** Suppose a closed subset $Z\subset\mathbb A_R^N$ has generic codimension at least two and its complement in every closed fiber contains a rational point over the residue field. There is an integral section avoiding $Z$ everywhere, and any nonempty generic open condition may also be imposed.

To see this, induct on $N$, with $N=0$ immediate. Write the last variable as $T$. In the first $N-1$ variables let $Z_0$ be cut out by all coefficients in $T$ of a finite set of defining equations of $Z$. Its cylinder lies in $Z$, so $Z_0$ has the required generic codimension. For the primes with residue field size at most the largest $T$-degree, prescribe the first entries of good residue points. This list is finite, since all primes of a fixed residue size $q$ divide some fixed nonzero $b^q-b$ for a suitable $b\in R$. Such prescriptions are compatible with induction by substituting $x=c+Mx'$ in the first entries. First take $0\ne M$ in the prescribed primes, then choose $c$ good for $Z_0$ at every prime of $M$ by the Chinese remainder theorem, respecting the prescribed residues. The substitution is invertible on other fibers. Also impose the generic open conditions that the vertical line miss $Z_K$ and meet the specified open. These are possible by the projection dimension bound for $Z_K$ and by taking a principal open in the specified open. On the chosen line the equations thus generate the unit ideal over $K[T]$. Clearing denominators leaves only finitely many primes to handle for $T$. A good value exists by prescription for small residue fields and by the univariate degree bound elsewhere. Use the Chinese remainder theorem once more, avoiding finitely many generic values. This proves the fact.

**Proof of Theorem 4.** Set $m=n-1$. We first choose the inclusion of $L_1$ into $E$. Locally divide $A-aI$ by a generator of $J$. This gives a matrix nonscalar on every fiber. Its eigenvector condition on maps $v:L_1\to E$ is closed, including the zero map, by the two-column minors of $v$ and its image under the normalized matrix. It is independent of the chosen local generators. On the geometric generic fiber every eigenspace has codimension at least two by hypothesis. On every closed fiber a noneigenvector exists, since a map preserving every line over any field is scalar by applying it to basis vectors and their pairwise sums. Apply the avoidance fact after pulling back by a surjection from a finite free module onto $\operatorname{Hom}(L_1,E)$.

On the generic fiber also require that the image line of $v$ lie in none of the spaces $\operatorname{im}(A_{\overline K}-\lambda I)$ for eigenvalues $\lambda$. These are finitely many proper linear spaces. A nonempty open over $K$ avoiding them exists, for instance by taking norms of linear forms over a finite splitting field. We now have a line summand $v(L_1)$ and split off a complement $Q$. By the determinant classification of projective modules over a Dedekind domain we can identify $Q$ with $\bigoplus_{j=2}^n L_j$. In this decomposition write

$$
A=\begin{pmatrix}h&b\\ w&C\end{pmatrix},
\qquad w:L_1\longrightarrow Q.
$$

The saturation $W$ of the image of $w$ is a line summand of $Q$ and $w(L_1)=JW$, by the fiberwise noneigenvector condition.

Over $\overline K$ the hyperplane of covectors annihilating $W$ is **not** contained in the left eigenvector locus of $C$. Otherwise every hyperplane in $E_{\overline K}$ containing the plane $U=\langle v(L_1),Av(L_1)\rangle$ would be $A$-stable. Their intersection $U$ would then be stable and the induced map on the quotient would be scalar, say $\lambda$. This would imply $\operatorname{im}(A-\lambda I)\subseteq U$, hence equality by the rank hypothesis. This contradicts the choice of $v$.

We next vary the identification of $Q$ with the sum of its lines. Denote the resulting projections by $\alpha_j:Q\to L_j$. We require the following properties.

1. The nonzero maps $\alpha_j|_W$ have pairwise disjoint zero divisors $D_j$, all avoiding the primes of $J$.
2. At every prime of $D_j$, $\alpha_j C$ is not proportional to $\alpha_j$ on the residue space.

Here and below the zero divisor includes multiplicities. On the geometric generic fiber these failures have codimension at least two on $\operatorname{SL}(Q)$. Indeed a single row varies smoothly over the nonzero covectors by transitivity with smooth stabilizer. Vanishing on $W$ and being a left eigenvector cost at least two conditions by the preceding paragraph. Two rows vanishing on $W$ are impossible if $m=2$, and otherwise have codimension two by the smooth transitive action on independent pairs of covectors. The failures define closed conditions over $R$, using the minors of two rows for proportionality. On each closed fiber one can choose a determinant-one change making every projection of $W$ nonzero, even over a two-element field.

For completeness these group conditions can be imposed by the affine avoidance fact. Parametrize products of elementary shears between the line summands of $Q$ by affine spaces, using finitely many module generators of each $\operatorname{Hom}(L_i,L_j)$. Use one factor with all ordered pairs of shears in some order. On any residue fiber this suffices to make all coordinates of a fixed nonzero vector nonzero by using a single nonzero pivot and setting unused shears to zero. Append two independent copies of a word map with smooth generic differential at some parameter. Such a word exists over $K$ since elementary one-parameter subgroups supply all off-diagonal tangent vectors, and their conjugates by elementary matrices supply the diagonal differences as well. In matrix units, conjugating $E_{ji}$ by $I+E_{ij}$ gives $E_{ji}+E_{ii}-E_{jj}-E_{ij}$. A product of these subgroups therefore has surjective differential, and the conjugations can be included as additional variable shears, specializing to the indicated values over $K$. Every factor can also specialize to the identity over every residue field. The total product is smooth on the geometric generic fiber wherever either appended copy is smooth. Thus its nonsmooth locus has codimension at least two, and the pulled-back failures still have codimension at least two. The avoidance fact proves the two requirements, also imposing generic nonvanishing of every $\alpha_j|_W$.

Now fix this identification. For $p$ in $D_j$ work modulo the full power $p^{\operatorname{ord}_p D_j}$ in local frames, and abbreviate $\alpha=\alpha_j$. Then $\alpha$ kills $W$ in this quotient. The row $\alpha C$ takes every value on $\ker\alpha$, by property 2 and reduction modulo $p$. Choose $r\in\ker\alpha$ with

$$
\alpha C r=\gamma_j-C_{jj}.
$$

The transvection $T=I+r\alpha$ fixes $W$ pointwise and conjugation $C\mapsto T^{-1}CT$ gives diagonal entry $\gamma_j$ at $j$, because $\alpha T^{-1}=\alpha$. The prescriptions are independent since the $D_j$ have disjoint support.

These local automorphisms lift simultaneously to a determinant-one automorphism of $Q$ fixing $W$ pointwise. Indeed split $Q=W\oplus Q'$ and decompose $Q'$ into lines. In local frames the stabilizer in question consists of an arbitrary upper row off the diagonal and a determinant-one lower block acting on $Q'$. Over each local quotient this block is generated by elementary matrices by Gaussian elimination, and it is trivial in rank one. For clarity, diagonal factors $\operatorname{diag}(u,u^{-1})$ are elementary products, since

$$
\begin{pmatrix}0&u\\-u^{-1}&0\end{pmatrix}
=\begin{pmatrix}1&u\\0&1\end{pmatrix}
\begin{pmatrix}1&0\\-u^{-1}&1\end{pmatrix}
\begin{pmatrix}1&u\\0&1\end{pmatrix}.
$$

Multiply this identity by the corresponding matrix for $-1$. Lift the shear parameters between the lines by the Chinese remainder theorem, taking identity at all other prescribed primes. This also lifts the upper row. Applying this global change of coordinates leaves $w$ unchanged, and gives $C_{jj}-\gamma_j$ zero along $D_j$ for every $j$.

Finally let $w_j=\alpha_j w$ in the fixed coordinates. Its zero divisor is the sum of $D_j$ and the divisor of $J$. The difference $C_{jj}-\gamma_j$ vanishes along both, by construction and (1), and the divisors are disjoint. Thus $b'_j=(C_{jj}-\gamma_j)/w_j$ defines an integral map $L_j\to L_1$. Conjugate by the block upper unipotent matrix with row $b'=(b'_j)_{j\ge2}$, multiplying on the left by this matrix and on the right by its inverse. The lower block becomes $C-wb'$, giving all the requested entries except the first, which follows by the trace. $\square$

## 4. The exceptional rank-one case of the diagonal problem

The scalar case is immediate. Suppose instead $A=dI+B$ with $B$ of rank one over $\overline K$. Then $d\in R$. Indeed in any $K$-basis a nonzero off-diagonal entry $A_{ij}$ determines $d$ from $A_{ij}(A_{ll}-d)=A_{il}A_{lj}$ with a third index $l$, and for a diagonal matrix the assertion over $K$ is immediate. The eigenvalue is integral and $R$ is integrally closed.

Let $N$ be the saturation of $\operatorname{im} B$, let $M=\operatorname{im} B$ as an abstract line, and write

$$
B=u\theta\phi,\qquad
u:N\hookrightarrow E,\quad
\theta:M\hookrightarrow N,\quad
\phi:E\twoheadrightarrow M
$$

using the natural maps. Thus $u$ is a line summand inclusion. Put $D=\operatorname{div}\theta$, the zero divisor of this map of lines. For a line $T$ write $[T]$ for its class in $\operatorname{Pic}R$.

**Theorem 5.** Assume $\sum_i\gamma_i=\operatorname{tr}A$. A diagonal $(\gamma_i)$ is attainable if and only if there are divisors $D_i^+,D_i^-$ for $1\le i\le n$, each either effective or the symbol $\infty$ for an identically zero map, satisfying the following conditions.

* Each finite $D_i^+$ has class $[L_i]-[N]$, and each finite $D_i^-$ has class $[M]-[L_i]$.
* If $\gamma_i\ne d$, both divisors are finite and
  $\operatorname{div}(\gamma_i-d)=D+D_i^++D_i^-$. If $\gamma_i=d$, at least one of the two divisors is $\infty$.
* At each prime some $D_i^+$ has order zero and some $D_j^-$ has order zero, where $\infty$ has infinite order.

**Proof.** Necessity follows by taking the divisors of the component maps $u_i:N\to L_i$ and $\phi_i:L_i\to M$. Conversely choose maps with the indicated divisors by the identification of sections of a line with effective divisors in its class, using the zero map for $\infty$. Where the required product is nonzero, adjust by a unit so $u_i\theta\phi_i=\gamma_i-d$. The last condition makes the assembled maps $u'$ and $\phi'$ a line summand inclusion and a surjection. By the trace condition $\theta\phi'u'=\theta\phi u$ as endomorphisms of $N$, using cyclicity of the trace for maps of projective modules. Since $\theta$ is injective, $\phi'u'=\phi u$.

Any two such pairs with the same composite are equivalent under $\operatorname{Aut}(E)$. Indeed choose a splitting of $\phi$ whose image line is distinct from $u(N)$ on every fiber. Splittings vary by $\operatorname{Hom}(M,\ker\phi)$, and in each fiber coincidence either is impossible or excludes exactly one point, in dimension $n-1\ge2$. The condition is closed by the two-column minors. The avoidance fact therefore applies after taking a free parametrization. The projection of $u$ onto $\ker\phi$ now identifies $N$ with a line summand. In the resulting decomposition $E=M\oplus N\oplus P$ we have $\phi$ equal to the first projection and $u=(\phi u,I,0)^{\mathsf T}$. The isomorphism type of $P$ is determined by its rank and determinant. The same normal form for the second pair proves equivalence and hence similarity of the two operators. $\square$

One consequence is a precise extension of the universal prescribed-diagonal property in [Stasinski, Theorem 3.3](https://arxiv.org/pdf/2502.11636#page=4). For $E=R^n$ every diagonal of the correct trace occurs if and only if $J=R$ and, in the exceptional rank-one case, $N$ is free. Indeed $J=R$ is necessary by reduction and suffices in Theorem 4. For $B$ of rank one its content equals $J$, since after division by local content its nonzero rank-one reduction is nonscalar. Thus $J=R$ identifies $M$ with $N$. A prescribed entry $d+1$ forces $N$ free by Theorem 5. Conversely when $N$ is free take $u'_1=1,\ \phi'_1=\gamma_1-d$ and $\phi'_j=1,\ u'_j=\gamma_j-d$ for $j\ge2$ in compatible frames.

## 5. Consequences for Engel maps

Let $R$ now contain a field of characteristic zero. For any trace-zero $A$ as in Theorem 4, the scalar residue modulo $J$ vanishes since $n$ is invertible. Thus the zero diagonal is attainable in **every** fixed decomposition into lines, giving all Engel lengths by the constant diagonal argument. If $A$ has rank one and trace zero, its square is zero. Its image lies in a line summand which it kills, so the diagonal also vanishes in a decomposition starting with that summand. The remaining nonzero targets for $n\ge3$ are a nonzero scalar plus rank one.

In fact every trace-zero endomorphism in rank at least three is a sum of at most two values of $\mathcal E_s$ for every $s\ge1$. Choose a decomposition into lines and a constant diagonal $H$ with pairwise distinct entries and trace zero. For all but finitely many constants $c$ in the ground field both $cH$ and $A-cH$ have distinct eigenvalues over $\overline K$, by the discriminant polynomial and its leading coefficient. Both then satisfy Theorem 4. In rank two the same upper bound follows for free modules over $R$ by writing a traceless matrix as the sum of its diagonal and off-diagonal parts. The former is conjugate by a constant matrix to an off-diagonal matrix. In particular Theorems 1 and 3 give examples of exact additive width two.

## 6. The rank-two test without smoothness of the spectral curve

We give a more general form of the rank-two test. It allows arbitrary principal ideal domains $R$ with $2$ invertible, including all polynomial and Laurent polynomial rings used above. Let $A_0\in\mathfrak{sl}_2(R)$ be primitive, meaning its entries generate $R$, and write $f=-\det A_0$. If $f=0$, the image is contained in the saturated kernel line and in a basis starting with this line the matrix is strictly upper triangular. Every scalar multiple is then attained at every length. Assume henceforth that $f\ne0$. Let

$$
S=R[z]/(z^2-f),\qquad \sigma(z)=-z,
\qquad M=R^2\ \text{with }z\text{ acting by }A_0.
$$

We allow $f$ to have repeated factors or be a square. The ring $S$ can be singular or reducible. The module $M$ is an invertible $S$-module. Indeed at every prime of $R$ the reduction of $A_0$ is nonscalar, so a lift of a cyclic vector gives a local $S$-basis. Also $\sigma^* M\simeq M^{-1}$. To see this, for an $S$-basis $v$ over a base open set identify $v\otimes v^\sigma$ with $v\wedge zv$ in $S\otimes_R\det_R M$. A basis change by $h$ multiplies both by $h\sigma(h)$, the determinant of multiplication by $h$. This glues the isomorphism $M\otimes_S\sigma^*M\simeq S\otimes_R\det_R M$, and the right hand side is free.

For each prime $p\mid f$, let $D_p$ be the effective Cartier divisor cut out by $z$ over $p$ and empty away from $p$. This is well-defined because $z$ is a nonzerodivisor, invertible over the complement of the primes of $f$. Doubling $D_p$ gives the principal divisor of a generator of $p^{v_p(f)}$. Let $\mathcal B$ be the subgroup of $\operatorname{Pic} S$ generated by the $[D_p]$.

**Theorem 6.** For primitive $A_0$,

$$
A_0\in\operatorname{im}\mathcal E_s
\quad\Longleftrightarrow\quad
\begin{cases}
2[M]\in\mathcal B,&s=2,\\
2[M]=0,&s\ge3 .
\end{cases}
$$

**Proof.** By the trace identities in [§9](README.md#9-a-limit-for-iterated-brackets-in-type-a), the trace condition on $X$ and $\operatorname{tr}(XA_0)=0$ amount to a section of $\operatorname{Hom}_S(\sigma^*M,M)$ of class $2[M]$. Conversely such a section has trace zero, by conjugation by $A_0$ over the fraction field. Put $q=-\det X$. We have $q\ne0$ whenever $A_0=\mathcal E_s(X,Y)$ for $s\ge2$, since $q=0$ would force a nilpotent output. Hence the section is generically invertible and defines an effective Cartier divisor. Over $R_p$ use an $S$-basis and write $X=h\sigma$ with $h=u+vz$, so

$$
A_0=\begin{pmatrix}0&f\\1&0\end{pmatrix},\qquad
X=\begin{pmatrix}u&-vf\\v&-u\end{pmatrix},\qquad q=u^2-v^2f.
$$

For length at least three, primitivity forces $q$ to be a unit as before, and conversely an isomorphism $\sigma^*M\to M$ gives all lengths. For length two, at every prime of $q$ the double bracket formula gives $A_0\equiv bX\bmod q$ for some $b\in R_p$. Thus $bv\equiv1\bmod q$, $u\in qR_p$, and $f=(u^2-q)/v^2$ generates the same ideal as $q$ locally. It follows that $h=z(v+z u/f)$ is $z$ times a unit in $S\otimes R_p$, since $z$ lies in every maximal ideal there. The zero divisor of the section is therefore the sum of the $D_p$ over the primes of $q$.

Conversely, if $2[M]\in\mathcal B$, express it as a sum of distinct $[D_p]$ and choose a section with precisely this divisor. At a chosen prime $h$ is $z$ times a unit, hence $q$ is a unit times $f$, $v$ is a unit and $u$ is divisible by $f$. The displayed matrices give $A_0\equiv v^{-1}X\bmod q$ locally. Elsewhere $q$ is a unit. Choose $b\in R$ by the Chinese remainder theorem with $A_0\equiv bX\bmod q$ and set $Y=(A_0-bX)/(4q)$. The double bracket identity gives the result. $\square$

### Allowing arbitrary content

Here is a divisor criterion for the remaining targets $A=gA_0$ with $0\ne g\in R$. It involves only divisor classes and local data above the finitely many primes of $gf$. The local data may vary in families.

For each such prime $p$, choose $h_p=u_p+v_p z$ in $S\otimes R_p$ with $u_p,v_p$ generating $R_p$ and $q_p=u_p^2-v_p^2 f\ne0$. Let $D$ be the effective Cartier divisor of these equations at the selected primes, with no zeros elsewhere. Such equations glue as a Cartier divisor, since they are invertible on the generic fiber and one can shrink each base open set away from the other zeros and poles. Set $e_p=\operatorname{ord}_p(q_p)$, $a_p=\operatorname{ord}_p(g)$ and $c_p=\operatorname{ord}_p(f)$.

**Proposition 7.** For $s\ge2$, the target $gA_0$ is attained if and only if there are such data with $[D]=2[M]$ and the following local inequalities at every selected prime.

* If $s=2d+1$, require $d e_p\le a_p$.
* If $s=2d$, require
  $$
  (d-1)e_p\le a_p,\qquad
  d e_p\le a_p+\min\{\operatorname{ord}_p(u_p),c_p\}.
  $$
  Here $\operatorname{ord}_p(0)=+\infty$.

The tests are invariant under multiplying $h_p$ by a unit of $S\otimes R_p$. In particular the ideal $(u_p,f)$ is unchanged, as the new constant coefficient belongs to this ideal and one can use the inverse unit for the reverse inclusion.

**Proof.** In any solution divide $X$ by its content, multiplying $Y$ by the $s$-th power of that content. We may thus take $X$ primitive. We still have $X=h\sigma$ locally, with $q=-\det X\ne0$. Primitivity means exactly that the two coefficients of $h$ generate the unit ideal locally. For odd length, $(\operatorname{ad}X)^{2d+1}=(4q)^d\operatorname{ad}X$ and the image of $\operatorname{ad}X$ consists of the traceless matrices orthogonal to $X$. Indeed locally $X$ is cyclic on each fiber. Its centralizer is spanned by $I,X$, and the trace-orthogonal complement commutes with reduction since these two elements are independent on the fiber. The image fills this complement after reduction by dimension, hence integrally by Nakayama's lemma. One can subtract the scalar part of the second input. Therefore the exact odd-length condition is $q^d\mid g$.

For even length first require $q^{d-1}\mid g$. After taking out the factor $(4q)^{d-1}$ the required double-bracket target is $g'A_0$ with $g'=g/(4q)^{d-1}$. The formula for the double bracket shows that $g'A_0$ must be a scalar multiple of $X$ modulo $q$. This is also sufficient by the explicit division by $4q$ in Theorem 6. At a prime of $q$ the coefficient $v_p$ is a unit by primitivity. Inspecting the two matrices shows that this congruence is equivalent to $q\mid g'u_p$ and $q\mid g'f$ locally. These are precisely the two even-length bounds. In both cases the support of $q$ lies over the primes of $gf$.

Finally the divisor of the resulting morphism has class $2[M]$. Conversely any divisor specified in the criterion with that class supplies a section of $\operatorname{Hom}_S(\sigma^*M,M)$ with this divisor. Its equations agree with the specified ones up to local units, so its associated primitive $X$ meets the local conditions just proved. The linear equation for $Y$ is solvable over $R$ because its cokernel class vanishes at every maximal localization. $\square$

## 7. Length two and the determinant in ranks three and four

Return to the hypotheses of Theorem 3 and write $D=\det E\otimes L^{\otimes(-n)}$.

**Theorem 8.** If $n=3$, then $I-3P$ belongs to the image of $\mathcal E_2$ if and only if $D^{\otimes 2}$ is trivial. If $n=4$, triviality of $D^{\otimes 2}$ is necessary.

**Proof of necessity.** Twist everything by $L^{-1}$, which preserves the endomorphism algebra. Thus $D=\det E$ in the new notation and we can write $nP=u\varphi$ with $u$ generating a free line and $\varphi u=n$. Suppose

$$
[X,Y]=I-u\varphi,\qquad Y=[X,B].
$$

First assume $X$ has distinct eigenvalues over the algebraic closure of the fraction field. The argument in this case works for every rank. There is a nondegenerate symmetric pairing on the generic fiber for which $X$ is self-adjoint, $Y$ is skew-adjoint and $u$ represents $\varphi$. Indeed in an eigenbasis of $X$ with eigenvalues $x_i$, one has $u_i\varphi_i=1$, $Y_{ii}=0$ and $Y_{ij}=-u_i\varphi_j/(x_i-x_j)$ for $i\ne j$. The diagonal pairing with entries $\varphi_i/u_i$ has the required properties. It descends to the fraction field by uniqueness, since self-adjointness forces diagonality and $u$ has all coordinates nonzero.

This pairing is perfect over $R$. In every closed fiber the words in $X,Y$ applied to $u$ span the fiber, since on the quotient by their span the identity would be a commutator, impossible by trace. Dually the rows obtained by applying words on the right of $\varphi$ span the dual fiber, by the same trace argument on their common kernel. Thus these sets generate over $R$ by localization. The generic pairing sends the first generating set to the second, up to signs and reversing words, so identifies $E$ with $E^*$. Hence $D^{\otimes2}$ is trivial.

In the remaining case use the argument with $H$ in Theorem 3. Every Jordan block in every geometric fiber has odd size and the last nonzero coordinate of the part of $u$ on that block is the middle one. A repeated eigenvalue cannot have two singleton blocks, since their combined diagonal submatrix of $I-u\varphi$ would have to vanish. Nor can a block of size three and a singleton have the same eigenvalue. The off-diagonal column from the singleton to the triple would have to be in $\operatorname{im}N_3^2$, yet its middle entry is nonzero. Here the singleton component of $\varphi$ is nonzero by the trace identity on that block.

Therefore in ranks three and four the remaining generic type is a single triple, together in rank four with one distinct simple eigenvalue. The eigenvalues lie in the fraction field by uniqueness of their multiplicities and characteristic zero, and hence in $R$ by integrality. In rank four their difference is a unit since a collision would leave no allowable Jordan type. The primary decomposition is thus defined over $R$ by the Chinese remainder theorem, and the block sizes are constant in all fibers. On the triple summand the nilpotent part $N$ has constant Jordan type. Its kernel filtration has three line quotients identified by $N$, as seen on each fiber and by constant rank. Projection of $u$ onto this summand lies in $\ker N^2$ and generates $\ker N^2/\ker N$ in every fiber by the middle-coordinate property. Thus all three line quotients are free. The singleton summand, if present, is also generated by the corresponding projection of $u$. This proves even $D\simeq R$ in the remaining case.

**Proof of sufficiency for rank three.** Still work after twisting by $L^{-1}$. Fix an identification $D^{\otimes2}=R$, so products of elements of $D$ are scalars and $D$ identifies with its dual. Use $E=R\oplus R\oplus D$ by the determinant classification. Choose $0\ne c\in D$ and then $b\in D$ so that

$$
27b^2-4c^3r=1
$$

for some $r\in D$. In fact, at every zero of $c$ of order $m$ solve $27b^2\equiv1$ modulo the $3m$-th power of that prime. In a local frame this is a square-root equation for a unit, solvable by lifting a nonzero root over the algebraically closed residue field one order at a time. Choose $b$ by the Chinese remainder theorem and divide to define $r$, which is integral by these congruences.

In this notation set

$$
X=\begin{pmatrix}
0&0&b\\1&0&c\\0&r&0
\end{pmatrix},\qquad
Y=\begin{pmatrix}
18bc&27b^2-8c^3r&6bc^2\\
6c^2&-9bc&2c^3\\
-27b&6rc^2&-9bc
\end{pmatrix}.
$$

Each entry has the required line type. Direct multiplication using $27b^2-4c^3r=1$ gives

$$
[X,Y]=I-e_1(3,0,2c),\qquad
\operatorname{tr}Y=\operatorname{tr}(XY)=\operatorname{tr}(X^2Y)=0 .
$$

The matrix $X$ is cyclic on each fiber. If $r$ does not vanish, $e_1$ is cyclic. If $r$ vanishes then $b$ is a unit there and a generator of the third line is cyclic. Thus $Y=[X,B]$ for an integral endomorphism $B$. Indeed locally the centralizer is freely spanned by $I,X,X^2$ using a lift of a cyclic vector. Its trace-orthogonal complement commutes with reduction by independence on the fiber. The image of $\operatorname{ad}X$ fills that complement after reduction by dimension and hence integrally by Nakayama's lemma. The cokernel test at each maximal ideal gives the assertion globally.

Finally $e_1(3,0,2c)/3$ is an idempotent with free image line, conjugate to the given $P$ after twisting because both kernels have the same rank and determinant. Subtract the scalar part of $B$ and undo the twist. $\square$

The [finite checks](check.py) include the identities of §7 on all 648 parameter triples over the prime fields of orders 5, 7, 11, 13 and 17. This checks the displayed formulas only.
