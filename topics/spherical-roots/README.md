# Canonical subgroups and the cost of computing spherical roots

## The result

Fix the standard parabolic, Levi and positive roots in Avdeev's construction.
For each component of the SM-decomposition, the full algorithm of [A, §6.3]
returns **the same subgroup of the original group** for every permitted sequence
of choices. Consequently the shorter algorithm of [B, §3.5] returns the same
pair after reduction of the ambient group. These are the assertions conjectured
in [A, Remark 6.11] and [B, Remark 3.9], respectively.

The key is to compare two splittings at each degeneration. One splits the
whole weight lattice, the other splits the lattice attached to the summands
outside the chosen component. They remove exactly the same line. This gives
an integral projection formula for every surviving highest weight. We also
derive an integral direct sum over all output subgroups and a rule for reading
the component of each spherical root from the input module.

The short algorithm exhibits two different complexity bounds. With
$r$ spherical roots, the worst case over all allowed choices takes
$\Theta(r^2)$ degenerations. Giving last priority to one kind of choice
in type $B$ gives a uniform linear bound of $474r$. Here the order of growth
concerns the number of degenerations in separate runs for the
components, following [A, Remark 6.12 and §6.5].

### Sources and conventions

* **[A]** Roman Avdeev, [Degenerations of spherical subalgebras and spherical
  roots](https://arxiv.org/abs/1905.01169v3), *Communications in Contemporary
  Mathematics* **26** (2024), no. 6, 2350029,
  [journal version](https://doi.org/10.1142/S0219199723500293).
  Numbering follows [arXiv v3, especially pp. 30–31 and 34–40](https://arxiv.org/pdf/1905.01169v3#page=30).
* **[B]** Roman Avdeev, [On computing the spherical roots for a class of
  spherical subgroups](https://arxiv.org/abs/2604.07056v1),
  [§§3.1–3.5, especially pp. 12–13](https://arxiv.org/pdf/2604.07056v1#page=12).
  Algorithm C of [B] is Algorithm D of [A]. We call it the **short algorithm**.
  The **full algorithm** here is Algorithm C of [A].
* **[L]** Andrew S. Leahy, [A Classification of Multiplicity Free Representations](https://doi.org/10.5802/jolt.151),
  *Journal of Lie Theory* **8** (1998), 367–391,
  [Theorem 2.5 and §6](https://www.heldermann-verlag.de/jlt/jlt08/LEAHYLAT.PDF#page=20).

Work over an algebraically closed field $k$ of characteristic zero. We use [A]
over the complex numbers. We explain scalar extension after Corollary 2.

Let $G$ be connected semisimple, $T\subset B$ a maximal torus and Borel,
$B^-$ the opposite Borel, and $P\supset B^-$ a parabolic with standard Levi
$L$. Let $H=L\ltimes H_u$ be spherical, with $H_u\subset P_u$, where
the subscript $u$ denotes the unipotent radical. This is the common-Levi case of [A, §6], [B, §3]. For $C=Z(L)^\circ$ let
$\Phi^+$ be the nonzero restrictions of positive roots to $C$, and
$\mathfrak g(\mu)$ the $C$-weight space of weight $\mu$ in $\mathfrak g$.
Put

$$
\Psi=\{\mu\in\Phi^+\mid \mathfrak g(-\mu)\not\subset\mathfrak h\},
\qquad
U=\bigoplus_{\mu\in\Psi}\mathfrak g(\mu)
\simeq(\mathfrak p_u/\mathfrak h_u)^* .
$$

Write $b_\mu=\widehat\mu$ for the highest $T$-weight of the simple
$L$-module $\mathfrak g(\mu)$. The SM-decomposition
$\Psi=\bigsqcup_{i=1}^p\Psi_i$ groups summands into connected components
by joining two summands when some simple factor of $L'$ acts nontrivially
on both. Equivalently, different components use disjoint sets of simple
factors and each component is indecomposable after allowing independent
scalar multiplications on its simple summands [A, §6.1]. Write
$U_i=\bigoplus_{\mu\in\Psi_i}\mathfrak g(\mu)$.

For an $L$-variety $X$ let $\Lambda_L(X)$ denote the lattice of weights of
rational $B\cap L$-eigenfunctions, with the usual action on functions.
All lattices below sit in $X(T)$ via the same torus, even when the Levi
changes. Set

$$
\Lambda=\Lambda_G(G/H)=\Lambda_L(U^*),\qquad
D_i=\Lambda_L((U/U_i)^*).
$$

The identification with the module lattice is [A, Proposition 3.16].
In particular $b_\mu\in\Lambda$ by the degree-one part of
$k[U^*]=\operatorname{Sym}U$. For a terminal subgroup $H_i$ of the full
algorithm put $\Lambda_i=\Lambda_G(G/H_i)$ and
$\Sigma_i=\Sigma_G(G/H_i)$, using primitive spherical roots.

### The two algorithms

The support of a central root $\mu$ means the simple-root support of
$b_\mu$. The support of a component is the union over its summands.
At any stage let $\Upsilon_i$ consist of the outside active central
roots whose supports are contained in the support of the component
being followed. A member $\lambda$ of a set of active central roots is
upper in that set if no other member minus $\lambda$ is in $\Phi^+$.

A degeneration at $\lambda$ takes the limit of the current Lie algebra
in the Grassmannian under the root subgroup for $-\delta$, with
$\delta=b_\lambda$, as the parameter tends to infinity. It replaces
the subgroup by the connected normalizer of the limit. The new Levi
retains the current Levi simple roots orthogonal to $\delta$. The target
component is followed by the shift of [A, Proposition 6.3]. All data
are recomputed at each step.

We recall the root-space rule used in §§3–4. With respect to an invariant
nondegenerate form on $\mathfrak g$, one has
$\mathfrak h^\perp=\mathfrak p_u\oplus U$. On each ordinary $\delta$-string
away from the line of $\delta$, the occupied root spaces of
$\mathfrak h^\perp$ move in order to the same number of lowest positions.
To get the next module, follow the spaces from $U_0$, the complement in
$U$ by root spaces of the highest line $\mathfrak g_\delta$ and its
images under the negative Levi root spaces
$\mathfrak g_{-\gamma}$ with $\langle\gamma^\vee,\delta\rangle>0$.
This is [A, §5.5, Proposition 5.11 and §6.2], or [B, §§2.3 and 3.3].

* The full algorithm chooses upper elements of $\Upsilon_i$ until this
  set is empty, then upper elements of the whole outside set until no
  outside summand remains.
* In the short algorithm, C1 deletes all outside summands other than
  $\Upsilon_i$ by enlarging the subgroup at fixed Levi. If any remain,
  one chooses an upper element among them, degenerates and returns to C1.
  Otherwise the subgroup is returned. Reduction of the ambient group is
  a separate final operation.

## 1. Two splittings and a projection

**Theorem 1.** For any full run at $i$ there is an internal direct sum

$$
\Lambda=\Lambda_i\oplus D_i,\qquad
\Lambda_i=\Lambda\cap\operatorname{span}_{\mathbb Q}\Sigma_i .
\tag{1}
$$

The terminal highest weight corresponding to $\mu\in\Psi_i$ is
$\pi_i(b_\mu)$, where $\pi_i$ is projection onto $\Lambda_i$ along $D_i$.
The projection and the subgroup $H_i$ are independent of the run.

**Proof.** Write $H^{(0)}=H,\ldots,H^{(m)}=H_i$ for a run of the full
algorithm. Both phases in [A, §6.3] choose an active root *outside* the
component being followed. At step $s$ write $L^{(s)}$ for the current
Levi, $U^{(s)}$ for the current module, $A^{(s)}$ for the component being
followed, and $\delta_s$ for the highest weight of the chosen summand.
Use the notation

$$
\Lambda^{(s)}=\Lambda_G(G/H^{(s)}),\qquad
D^{(s)}=\Lambda_{L^{(s)}}((U^{(s)}/A^{(s)})^*).
$$

The continuation of the component and the bijection of its simple summands
are given by [A, Proposition 6.3]. Theorem 5.12(d) and Lemma 6.5 of [A],
respectively, give

$$
\Lambda^{(s)}=\Lambda^{(s+1)}\oplus\mathbb Z\delta_s,\qquad
D^{(s)}=D^{(s+1)}\oplus\mathbb Z\delta_s .
\tag{2}
$$

At the end $A^{(m)}=U^{(m)}$ by [A, Proposition 6.10(a)], so $D^{(m)}=0$.
Iterating (2) gives $D_i=\bigoplus_{s<m}\mathbb Z\delta_s$ and the first
equality of (1). In particular $\Lambda_i$ is saturated in $\Lambda$.
The spherical roots span $\mathbb Q\Lambda_i$ by [A, Propositions 3.1
and 3.23], since $N_G(H_i)^\circ=H_i$ in the common-Levi case. This gives
the second equality of (1).

The disjoint union theorem [A, Theorem 6.13] applies to **any** collection
of outputs, one for each component. The runs have separate inputs
$(H,\Psi_j)$ and impose no compatibility condition on one another.
Hold the other $p-1$ runs fixed. Then

$$
\Sigma_i=\Sigma_G(G/H)\setminus\bigcup_{j\ne i}\Sigma_j
$$

is fixed. Hence (1) fixes $\Lambda_i$ and $\pi_i$. This uses the disjoint
union theorem alone for the independence of the sets of roots. It does
not assume that the subgroups producing them are unique.

By [A, Proposition 6.3(3)] each tracked highest weight changes at step $s$
by an integral multiple of $\delta_s$. Its terminal value belongs to
$\Lambda_i$ by the degree-one observation above. It is therefore the
unique representative in $\Lambda_i$ of the class of $b_\mu$ modulo $D_i$.

Finally the simple roots of the terminal Levi $L_i$ are

$$
\Pi_{L_i}=\{\alpha\in\Pi_L\mid
\langle\alpha^\vee,d\rangle=0\text{ for every }d\in D_i\}.
\tag{3}
$$

Indeed each step keeps exactly the current Levi simple roots orthogonal
to $\delta_s$ [A, §5.5 and Remark 6.11], and (2) lists a basis of $D_i$.
Restrict the projected highest weights to $Z(L_i)^\circ$. The resulting
set is exactly $\Psi(H_i)$. For the positive central roots $\Phi_i^+$
of this Levi the Lie algebra is forced to be

$$
\mathfrak h_i=\mathfrak l_i\oplus
\bigoplus_{\nu\in\Phi_i^+\setminus\Psi(H_i)}
\mathfrak g(-\nu).
$$

Here each nonzero central weight space is simple for the Levi
[B, Proposition 2.1(a)]. The subgroup is connected and determined by
this Lie algebra, equivalently by $L_i$ and the indicated root subgroups.
This proves the assertion. $\square$

**Corollary 2.** The short algorithm has a unique reduced pair $(G_i,K_i)$.

**Proof.** By [A, Proposition 6.15] the reduction of each short output equals
the reduction of some full output for the same input. By Theorem 1 these
full outputs agree. The reduction in [A, §5.3], [B, §3.2] takes the derived
group of the standard Levi on the union of supports of the terminal highest
weights, then intersects that group with the terminal subgroup. Both operations
are canonical in the fixed standard data. $\square$

The choice-independence statements hold over every algebraically closed
field of characteristic zero as in [B]. Indeed the based root datum and
the subset of central roots defining $\mathfrak h$ give the same split
model over $\overline{\mathbb Q}$, using a Chevalley basis. Sphericity is
preserved and reflected by algebraically closed scalar extension, as one
can test for an orbit of full dimension by the ranks of the infinitesimal
action. The algorithm uses root spaces and their brackets, limits along
root subgroups, and connected normalizers. The limits commute with scalar
extension by taking the highest nonzero coefficient in Plücker coordinates,
and the Lie algebra of a normalizer is obtained by linear equations.
The nonzero choice of root vector merely rescales the degeneration parameter.
Thus any two runs can be compared on the common model after extension to
$\mathbb C$, and equality descends and extends again. The same applies to the counts
below. The weight lattices of the modules are unchanged because the
highest weight spaces in each symmetric power are kernels of the same
linear systems after scalar extension. The description of the spherical
roots and the disjoint union in [B, Theorems 3.8 and 4.5–4.7] use just
this root data and the reduced outputs. Hence the same sets of spherical
roots apply in §2.

## 2. Simultaneous integral splitting and a component test

The complement $D_i$ in (1) is defined by the **input** module. A different
statement concerns all the output lattices together.

Write $h(\mu)$ for the sum of the coefficients of $b_\mu$ on the simple
roots outside $\Pi_L$. Equivalently this is the height of $\mu$ in the basis
of restrictions of those simple roots to $C$, over $\mathbb Q$. Define
$d:\Lambda\to\mathbb Z^\Psi$ by taking the multidegree of a highest weight
polynomial in $\operatorname{Sym}U$, graded by the summands
$\mathfrak g(\mu)$, and extending by differences. Let $S_i$ be the product
of the simple factors of $L'$ acting nontrivially on $U_i$.

**Theorem 3.** There is an internal direct sum

$$
\Lambda=\bigoplus_{i=1}^p\Lambda_i.
\tag{4}
$$

For any $\sigma\in\Sigma_G(G/H)$ the following rule determines its unique
component $\Sigma_i$.

* If $d(\sigma)\ne0$, take any $\mu$ of largest $h(\mu)$ among the nonzero
  coordinates of $d(\sigma)$. Then $\mu\in\Psi_i$.
* If $d(\sigma)=0$, then $\operatorname{Supp}\sigma\subseteq\Pi_{S_i}$.

**Proof.** The coordinate ring is multiplicity free. Each highest weight
line is therefore multihomogeneous, and multiplication adds its weights and
degrees. Equality of differences of weights implies equality of the
corresponding differences of degrees by cross multiplication. This proves
that $d$ is well defined since polynomial weights generate the lattice
[A, Proposition 3.2]. It is onto, with $d(b_\mu)=e_\mu$, the coordinate
vector at $\mu$.

Set $E_i=\Lambda_L(U_i^*)$. The simple factors acting on different $U_i$
are disjoint. Thus highest weight vectors in the tensor product of the
polynomial rings are spanned by products of highest weight vectors from
the individual rings. Indeed the maximal unipotent of each simple factor
acts on only one tensor factor. This gives
$\Lambda=\sum_i E_i$, and analogously $D_i=\sum_{j\ne i}E_j$.
These sums are direct. In a relation $\sum_i x_i=0$ with $x_i\in E_i$,
each $d(x_i)$ vanishes by disjoint coordinate supports. Any such $x_i$
belongs to $\mathbb Z\Pi_{S_i}$, since a weight of multidegree $a$ differs
from $\sum_\mu a_\mu b_\mu$ only by roots of $S_i$. Disjoint simple-root
supports now force all $x_i=0$.

Put $F_i=E_i\cap\ker d$ and $F=\ker d=\bigoplus_i F_i$. We claim
$F_i\subseteq\Lambda_i$. By [A, Propositions 6.3 and 6.10] the terminal
summands are isomorphic to the input summands as $S_i$-modules, with exactly
the same active simple factors. On each summand the weights thus change
by the fixed character difference $b_\mu^*-b_\mu$, where
$b_\mu^*=\pi_i(b_\mu)$. More explicitly, weights below the highest weight
are obtained by subtracting the same $S_i$-roots on either side. An
$S_i$-equivariant identification of summands therefore carries a highest
weight polynomial of multidegree $a$ to one with weight changed by
$\sum_{\mu\in\Psi_i}a_\mu(b_\mu^*-b_\mu)$. In a difference of equal
multidegrees this change cancels, proving the claim. In particular (1)
and the input direct sum give

$$
\Lambda_i=\pi_i(E_i)=F_i+\sum_{\mu\in\Psi_i}\mathbb Z b_\mu^*.
\tag{5}
$$

To compute $d(b_\mu^*)$, put $\Xi=\mathbb Q\Sigma_L(U^*)$.
Then $\Xi\subseteq\mathbb Q F$. Indeed by [A, Proposition 3.3] it is
spanned by differences $\lambda+\rho-\eta$ for which the simple summand of
weight $\eta$ occurs in the product of those of weights $\lambda,\rho$.
The multigrading makes each such difference have degree zero.
Proposition 6.10(c) of [A] now gives

$$
d(b_\mu^*)=e_\mu-\sum_{\nu\notin\Psi_i}c_{\mu\nu} e_\nu,
\qquad c_{\mu\nu}\in\mathbb Z_{\ge0}.
\tag{6}
$$

Integrality also follows directly by taking coordinates. Restricting the
weight relation to the original center gives
$b_\mu^*|_C=\mu-\sum_\nu c_{\mu\nu}\nu$ since $\Xi$ is supported on
$\Pi_L$. The left side is the restriction of a positive root, hence has
nonnegative coefficients. Consequently $c_{\mu\nu}>0$ implies
$h(\nu)<h(\mu)$. Equality of heights would force a single coefficient
one and $\nu=\mu$, excluded by $\nu\notin\Psi_i$.

Thus (6) is unitriangular in order of increasing height. Its columns
form a basis of $\mathbb Z^\Psi$. Together with (5) and
$F=\bigoplus_i F_i$ this proves (4). In an integral combination of the
columns for a fixed $i$, the terms of largest height with nonzero
multipliers survive unchanged and all belong to $\Psi_i$. If the degree
is zero the weight belongs to $F_i\subseteq\mathbb Z\Pi_{S_i}$. Applying
these observations to the disjoint union in [A, Theorem 6.13] proves the
rule. $\square$

In particular the partition of a given set of spherical roots and the
projection (1) can be recovered from the input weight data. This is a
reconstruction statement taking $\Sigma_G(G/H)$ as given.

## 3. The number of degenerations can depend quadratically on the choices

The introduction of [B, p. 2] suggests linear complexity. We measure cost
as in [A, Remark 6.12 and §6.5], counting executions of the degeneration
step, summed over separate runs for all components. Let
$r=|\Sigma_G(G/H)|$. We count neither the cost of a single degeneration nor
the time needed to read the input.

**Theorem 4.** For the short algorithm the worst case over inputs and
permitted choices is $\Theta(r^2)$. In type $B_{m+n}$ for every
$m\ge1,\ n\ge3$ there is an input of rank $r=m+n$ on which the minimum
and maximum counts are respectively

$$
m+1 \qquad\text{and}\qquad m(1+\lfloor n/2\rfloor).
\tag{7}
$$

Thus a uniform linear bound for arbitrary choices fails. This distinction
matters even for the subgroup before reduction in the short algorithm.

**Proof.** Each degeneration lowers the rank by one by (2). The deletion
in step C1 of [B] replaces the module by a sum of some of its simple
summands for the same Levi, so its lattice is contained in the previous one.
The terminal rank is positive. Since $p\le r$ by [A, Theorem 6.13], the
count is at most $r(r-1)$.

Take $G=\mathrm{SO}_{2(m+n)+1}$ with positive roots
$\varepsilon_a$ and $\varepsilon_a\pm\varepsilon_b$ for $a<b$,
where short roots are indexed by all $a$. The chain of simple roots
is $\alpha_a=\varepsilon_a-\varepsilon_{a+1}$ ending in
$\alpha_{m+n}=\varepsilon_{m+n}$. Let $P$ have standard Levi

$$
L=\mathrm{GL}_1^m\times\mathrm{GL}_n
$$

on the first $m$ singleton coordinates and the final block $V$. Write
$x_1,\ldots,x_m,z$ for the restrictions of the corresponding coordinate
characters to the connected center, using $z$ on $V$. Specify

$$
\Psi=\{x_1,\ldots,x_m,z,2z\}.
\tag{8}
$$

These data define a subgroup by taking the Levi and all negative
non-Levi root spaces except those with opposite weight in (8). Indeed
all short roots are active and the other active ordinary positive roots
are the sums of two distinct final-block coordinates. In a sum of
two positive central roots equal to a weight in (8), at least one summand
is active. For a short weight the only splittings are a difference plus
a short weight. For $2z$ the only splitting is $z+z$, since the earliest
nonzero singleton coordinate of a positive central root, if present, is
positive. Hence the included negative root spaces are closed under brackets.
They form a Levi-stable nilpotent subalgebra and exponentiate inside $P_u$.

The module is

$$
U=\bigoplus_{a=1}^m k_{x_a}\ \oplus\ V\ \oplus\ \bigwedge^2 V .
$$

The last two summands form a spherical $\mathrm{GL}_n$-module of rank $n$
[B, Theorem 4.6 and Table 2, row 1, with Remark 4.8]. One can check this
directly on the dual module. The upper triangular Borel moves a general
covector to the first coordinate covector. Its stabilizer there is the
upper triangular Borel on the remaining $n-1$ coordinates. For this
stabilizer $\bigwedge^2 V^*$ is the direct sum of the dual standard
module and its exterior square in dimension $n-1$. Induction from
dimension one gives trivial general stabilizer and an open orbit, since
the Borel and the module have equal dimension. All Borel characters
thus occur as rational eigenweights. The two summands form one component
since $\mathrm{SL}_n$ acts on both for $n\ge3$. The other summands have
independent scalar actions. Thus $H$ is spherical by [B, Proposition 2.7]
and $r=m+n$. The final-block component costs zero steps because its
support contains none of the supports of the $x_a$.

Fix the target $x_i$, $1\le i\le m$. The first deletion keeps the short
weights $x_i,\ldots,x_m,z$ and $2z$. This uses the full ordinary support
$\operatorname{Supp}\varepsilon_i=\{\alpha_i,\ldots,\alpha_{m+n}\}$.
At any subsequent stage before the target shifts, the last $n$ positions
have been split into $t$ consecutive pairs followed by a residual block
$R$ of size $s=n-2t$, omitted when empty. The module consists of the
surviving short weights, one standard module on each pair and on $R$,
and $\bigwedge^2 R$ if $s\ge2$.

To check this description inductively suppose $s\ge2$, and denote the
central character of $R$ by $z_R$. The choice $2z_R$ is upper even in
the entire current active set. Indeed subtracting $2z_R$ from any short
weight gives no positive central root. Its highest root is
$\delta=\varepsilon_b+\varepsilon_{b+1}$ for the first two positions of $R$.
For $R=E\oplus R'$ with $E$ the first pair, the new Levi splits off
$\mathrm{GL}(E)$ and the subspace removed in forming $U_0$ of [A, §5.5]
is exactly

$$
\mathfrak g_\delta+[\mathfrak q_u^-,\mathfrak g_\delta]
=\bigwedge^2 E\oplus(E\wedge R').
$$

Indeed the negative off-block matrices replace either of the first two
vectors in their wedge by a vector of $R'$. Since the chosen weight is
upper in the entire set, [A, Lemma 6.1] gives no shifts on $U_0$.
This leaves all the short roots and $\bigwedge^2 R'$. The assertion
includes $s=2$, when the removed space is a line and the Levi stays
unchanged. All remaining supports lie in the unchanged target support,
so the next deletion discards none of them.

Among the outside short weights only the first one can be upper, since
the difference of the first and any later one is a positive central
root. The first is upper unless it belongs to the residual block carrying
the active double weight. The exception occurs exactly for $i=m,t=0$.
Indeed a double weight on a different block minus this first short weight
cannot be a central root. Thus whenever a short choice is available its
highest root is $\delta=\varepsilon_{i+1}$.

This choice ends the run after the next deletion. In the $\delta$-string

$$
\varepsilon_i-\varepsilon_{i+1},\quad
\varepsilon_i,\quad
\varepsilon_i+\varepsilon_{i+1}
$$

only the middle root space belongs to the current $\mathfrak h^\perp$.
All three roots are positive non-Levi, and both long ones are inactive.
By [B, Proposition 2.2 and §3.3] the middle space shifts to the first.
It is the new tracked summand by [A, Proposition 6.3], with support
$\{\alpha_i\}$. No other positive root has support contained there, so
C1 leaves just this component.

It follows that there may be as many as $\lfloor n/2\rfloor$ consecutive
double choices followed by one short choice, independently for each $i$.
The earliest short choice costs one step for $i<m$ and two for $i=m$.
This proves (7). Taking $m=\lfloor r/2\rfloor$ gives the quadratic lower
bound. $\square$

For example take $i<m$ and $n\ge3$. The immediate short choice retains
the final $\mathrm{GL}_n$ in the Levi. Taking a double choice first splits
it into $\mathrm{GL}_2\times\mathrm{GL}_{n-2}$, a change preserved by
the ensuing short choice. Thus the short algorithm really can give
different subgroups in $G$. Both reduce to the same pair on $\{\alpha_i\}$
as required by Corollary 2.

## 4. A linear bound with a choice rule

Here we give a positive counterpart to Theorem 4. The constant in the
bound is deliberately loose. This section is independent of the integral
splitting in §2.

**Theorem 5.** At each step of the short algorithm in a simple factor
of type $B$ with Levi consisting entirely of general linear blocks,
defer the weight $2z$ of the exterior square of the **last** block
whenever any other upper element is available. In every other case
choose any upper element. This rule takes at most $474$ degenerations
per component, hence at most $474r$ in total.

**Proof.** Each component uses just one simple factor of $G$, since
ordinary roots belong to individual factors and the Levi simple factors on
different factors of $G$ are disjoint. The first deletion discards everything
else. For an exceptional simple factor the maximal torus has dimension
at most eight. The rank of the module remaining after the first deletion
is therefore at most eight, which bounds the number of steps.
We treat a classical factor. Central isogenies do not affect the root-space
calculation. In type $A$ we use general linear coordinates, on which the
extra scalar acts trivially.

### 4.1. The input after the first deletion

Write $D$ for the sum of all summands outside the tracked component
immediately after the first C1. Call these other summands
outside summands. We will use the following observations.

1. The target has at most two simple summands. Any simple factor of the
   derived Levi acts nontrivially on at most two summands in total. Both
   facts follow from the bound on strictly indecomposable spherical modules
   in [L, Theorem 2.5 and §6], recalled in [B, §2.5]. No such factor acts on both target and outside.
2. At every step the current outside space is a sum of ordinary root
   spaces in the original $D$. Indeed the choice is upper in the entire
   current outside set after C1. By [A, Lemma 6.1] the part of that space
   surviving the passage to $U_0$ shifts to itself. Proposition 6.3 of [A]
   tracks the target separately. Further deletions only shrink the outside
   space. In particular every chosen highest root $\delta$ is an ordinary
   root in the original $D$.
3. The chosen $\delta$ belong to $\Lambda_L(D^*)$ and are linearly
   independent over $\mathbb Q$.
   This follows from the second splitting in (2), since at a deletion
   the new outside lattice is contained in the old one by pullback of
   polynomial functions. Here $L$ is the initial Levi.
4. If an ordinary positive root $\beta$ is active, meaning
   $\mathfrak g_{-\beta}\not\subseteq\mathfrak h$, then in every splitting
   $\beta=\gamma+\eta$ into positive roots at least one summand is active.
   Otherwise the bracket of the two negative root spaces gives a
   contradiction. This applies to every current subgroup.

Use the usual signed coordinates $\varepsilon_j$ for classical roots.
The Levi consists of consecutive general linear blocks $V_v$ of sizes
$n_v$, and possibly a terminal orthogonal or symplectic factor with natural
module $W$. In type $D$ one may interchange the fork nodes by the diagram
automorphism before writing the Levi in this way. A terminal orthogonal
plane is treated as a general linear singleton. In type $B$ with no
nontrivial terminal factor put $\dim W=1$. In types $C,D$ with no terminal
factor put $W=0$. The list of positive non-Levi root spaces grouped by
central character is as follows, with $z_v$ the block characters.

| Central weight | Simple module |
| --- | --- |
| $z_v-z_w$, $v<w$ | $V_v\otimes V_w^*$ |
| $z_v+z_w$, $v<w$ | $V_v\otimes V_w$ |
| $z_v$ | $V_v\otimes W$ |
| $2z_v$ | $\bigwedge^2 V_v$ in $B,D$, or $\operatorname{Sym}^2 V_v$ in $C$ |

Only the first row occurs in type $A$, and zero modules are omitted.
This list follows by grouping the roots $\varepsilon_a-\varepsilon_b$,
$\varepsilon_a+\varepsilon_b$, and, when present, $\varepsilon_a$ or
$2\varepsilon_a$. For example, pairs of distinct indices in a block
give the exterior square, with repeated indices also allowed in type $C$.
Say a summand meets a block when its character involves that block.

Let $J$ be the set of general linear blocks met by the target. Thus
$|J|\le4$. An initial block in $J$ of size greater than two meets no outside
summand, since all its occurrences in the table use its special linear
factor nontrivially. Call a block outside $J$ that meets $D$ a free block.

**Claim 1.** Each free block $v$ has an outside summand $P_v$ of one of
the following forms.

* It joins $v$ to a block in $J$ of size at most two, by one of the
  first two rows.
* It is $V_v$ in type $B$ with $\dim W=1$.

To see this, the support of the highest root of a summand meeting $v$
contains a simple root involving a coordinate of $v$, since the root
has a nonzero coordinate there. By C1 some target highest root $\beta$
contains that simple root in its support. Neither endpoint of $\beta$
is in $v$. For any coordinate $w$ in $v$ there is a splitting using $w$,
as seen in the following list.

$$
\begin{aligned}
\varepsilon_a-\varepsilon_b
  &=(\varepsilon_a-\varepsilon_w)+(\varepsilon_w-\varepsilon_b),\\
\varepsilon_a+\varepsilon_b
  &=(\varepsilon_a-\varepsilon_w)+(\varepsilon_w+\varepsilon_b),\\
2\varepsilon_a
  &=(\varepsilon_a-\varepsilon_w)+(\varepsilon_w+\varepsilon_a),\\
\varepsilon_a&=(\varepsilon_a-\varepsilon_w)+\varepsilon_w .
\end{aligned}
$$

In the first line $a<w<b$, and in the remaining lines $a<w$, taking
$a<b$ in the second. These inequalities follow from the consecutive
blocks and the simple-root expansions. In type $D$ both fork simple
roots use only the last two coordinates, and a sum root starts at its
smaller index, so the same inequality applies there. Both pieces are
non-Levi. One is active by observation 4. It cannot be a target summand
since it meets $v$. If the second endpoint of $\beta$ lies in a nontrivial
$W$, a piece joining $v$ to $W$ cannot be active since it would share
a simple factor with the target. This proves Claim 1.

Fix one such $P_v$ for each free block. They are distinct. Call all other
outside summands extra.

**Claim 2.** There are at most 21 extra summands.

At most eight act nontrivially on special linear factors of size-two
blocks in $J$, and at most two use a nontrivial $W$, by observation 1.
At most three are double weights on nonsingleton free blocks. Indeed if
$2z_v$ is active then each later general linear block $w$ forces
$z_v-z_w$ or $z_v+z_w$ to be active by their sum and [B, Lemma 3.1].
When $n_v>1$ this allows at most one later block if the double weight
uses the special linear factor. Even if $n_v=2$ and the double weight
is a determinant, at most two later blocks are allowed.

For each remaining extra summand $Q$ we construct a vector of
$\Lambda_L(D^*)$ supported on the coordinates of blocks of $J$ of size at
most two. Its multidegree has coefficient one at $Q$ and zero at all
other extras. This gives at most eight more extras by linear independence.
The multidegree is defined as in §2 by multiplicity freeness. We work in $\operatorname{Sym}D$,
so the degree-one vectors transform according to the displayed table.

Start with a highest vector of $Q$, allowing the contractions below.
For a free singleton met by $Q$, subtract an integral multiple of the
highest weight of $P_v$ to cancel its coordinate. At a nonsingleton free
block with a single standard or dual occurrence in $Q$, subtract the
highest weight of $P_v$ if the two signs agree. For opposite signs use
the invariant tensor in $V_v\otimes V_v^*$ in the product of the two
distinct summands. This cancels that block with multidegrees $+1,+1$.
Such contractions at distinct endpoints can be performed simultaneously,
by tensoring the invariant tensors and taking highest vectors on the
other factors. The tensor product of distinct summands embeds as the
corresponding multihomogeneous piece of the symmetric algebra. Formal
subtractions are taken afterwards. This completes the proof of Claim 2.

### 4.2. Steps on blocks meeting just one summand

Call a free block $v$ ordinary in this subsection if $P_v$ is its only
outside summand and $P_v$ either joins it to a singleton of $J$ or is a
short weight with $\dim W=1$. At most $2\cdot21+8=50$ free blocks are
not ordinary. Indeed an extra meets at most two free blocks, and at most
eight chosen $P_v$ use size-two members of $J$.

Until a choice from $P_v$ is made, the block stays intact. The chosen
roots elsewhere have zero coordinates on it by observation 2, the Levi
simple roots inside it stay orthogonal to them, and no
tracked highest root can acquire a coordinate there by [A, Proposition
6.3]. The whole of $P_v$ consequently survives as a simple module unless
deleted. A choice from $P_v$ removes the entire standard or dual module
in the passage to $U_0$.

At the moment of such a choice, put $\delta$ equal to its highest root and
take for $w$ the coordinate of $v$ occurring in $\delta$. Apply the
splitting argument of Claim 1 to the **current** target. For clarity,
the support of $\delta$ supplies a simple root involving a coordinate
of $v$ and C1 puts this simple root in some current target highest root
$\beta$. The target still avoids $v$. Both pieces of the displayed
splitting at $w$ involve $v$. An active piece has to be in the original
$P_v$ by observations 2 and 4, so it is $\delta$, the unique root of
$P_v$ using $w$. The other piece $\beta-\delta$ is inactive because its
sign at $w$ is opposite. It is positive non-Levi, since $v$ is still
a separate block. Thus the $\delta$-string has a vacant position
immediately below $\beta$ in $\mathfrak h^\perp$. The rule of
[B, Proposition 2.2] shifts $\beta$ by a strictly positive multiple
of $-\delta$.

To bound the number of these shifts, encode every positive classical root
as a sum of two signed coordinates, using $0$ for the second summand of
a short root of $B$. Sort the two symbols in the order

$$
1<\cdots<N<0<-N<\cdots<-1,
$$

where $N$ is the number of coordinates. At any shift of a tracked highest
root both positions weakly increase in this order. Indeed nonnegative
simple-root differences imply weak decrease of every prefix sum of the
coordinate vector. This is immediate in $B$, and the simple roots of
$A,C,D$ have nonnegative prefix sums as well. For two positive symbols the
prefix sums count the symbols already seen, for a short root they count
one, and for a difference root they indicate an interval. Thus the first
positive index cannot decrease, a second positive index can only move
right or pass to zero or a negative symbol, and in the difference case
the interval can only shrink.

Every choice just considered loses at least one occurrence of the signed
singleton of $J$ appearing in $\delta$, or loses the zero symbol in the
short case. Indeed the singleton occurs with the same sign in $\beta$ by
the splitting, and its coefficient is diminished in that sign. As a
positive root cannot contain a cancelling pair of signed coordinates,
its multiplicity with that sign drops. In the short case the splitting
must be the last one in Claim 1, so $\beta$ is short and becomes a difference. Hence one of the
two positions strictly leaves a symbol in a fixed set of size at most
$2|J|+1$. There are at most two tracked roots. These choices cost at
most $4(2|J|+1)\le36$ steps.

### 4.3. Large blocks and double weights

We record restrictions on the outside representation to bound the number
of remaining choices. Two nonsingleton free blocks cannot be joined by an
outside summand. Otherwise that summand and the two distinct $P_v$ at
its ends give three summands in one component.

If $W$ has a nontrivial semisimple group, an outside $V_v\otimes W$
must have $n_v\le2$. Only the case of a nonsingleton free $v$ needs
checking. Such a summand has support meeting the terminal simple roots.
By C1 some target highest root meets that part of the diagram. A target
using $W$ is excluded by observation 1. Thus there is a target with
central weight $z_a+z_b$ or $2z_a$. Splitting into the two short central
weights forces some $z_a$ or $z_b$ active, by [B, Lemma 3.1].
This gives a third summand in the component of $V_v\otimes W$ and $P_v$,
a contradiction. Here every simple factor of a nontrivial terminal
classical group acts nontrivially on its natural module, including in
orthogonal dimension four.

Suppose an outside double weight $2z_v$ has $d=n_v\ge9$. The block
must be free. Only $P_v$ besides this double weight can meet $v$.
The Borel of $\mathrm{GL}_d$ has dimension $d(d+1)/2$ and the other
endpoint of $P_v$ contributes at most three more dimensions to its
Borel. Sphericity of the two-summand submodule therefore rules out
$\operatorname{Sym}^2 V_v$ and also rules out
$\bigwedge^2 V_v$ when $P_v$ has dimension $2d$.
Indeed $d(d-1)/2+2d>d(d+1)/2+3$.
Thus only the exterior square with a singleton partner or a short weight
remains. A nontrivial $W$ would force $z_v$ active by $2z_v=z_v+z_v$,
contradicting Claim 1 and the two-summand bound.

We exclude type $D$ with $W=0$. The support of the exterior square
includes both fork nodes, since its highest root uses the first two
positions of a block of size at least nine. Thus a target sum root
$\varepsilon_a+\varepsilon_b$ with $a<b$ is needed for the last simple
root. Its first endpoint precedes $v$ if it is to involve a coordinate
cut at $v$. More explicitly, there is at most one block after $v$ by
the splitting of $2z_v$ in Claim 2. If present, this block must be the
singleton partner of $P_v$. So two target endpoints cannot both lie
after $v$. If both precede $v$, split the sum at a coordinate in $v$
in the two ways obtained by swapping $a,b$. Each splitting must use
$P_v$, impossible since the singleton partner would have to be both
$a$ and $b$ with the same sign at $v$. If just $b$ follows $v$, it is
the final singleton and the splitting forces $P_v$ to have weight
$z_v+z_b$, writing $z_b$ for that singleton character. To cover the
other fork node one now needs either a sum with both endpoints before
$v$, already excluded, or a difference ending at that last singleton.
The latter requires $z_v-z_b$ active by splitting at $v$, also impossible.

We are left with type $B$, $\dim W=1$. Here $2z_v$ forces $z_v$ active,
so $P_v=V_v$ and no later general linear block is possible. There is
at most one such large exterior square. The only outside roots involving
the block are its short roots and its internal sums. No target sum root
can occur, since splitting one at a coordinate of this last block
would require an active cross-block root. Thus every target root extending
to the end of the diagram is short.

**Claim 3.** With the stated priority at most one double choice is made
from this large exterior square, followed by at most one choice from
the short roots of its block.

Before the first such double choice, no shift can introduce a target
coordinate in the block. The short weight there is blocked by its double
whenever the block survives C1, since both supports extend to the end and
a target covering the short support starts before this block. As in
Theorem 4, the double choice splits off the first pair and leaves on that
pair the standard module, on the rest the standard module and its exterior
square. Indeed the double is upper even with respect to the target, since
no target uses these coordinates. Until a further choice in this block,
the pair and remainder stay intact unless discarded. The short weight
of the pair survives C1 whenever the remaining exterior square does,
because any target reaching the last simple root is still short and
starts before the pair.

Whenever the pair survives, ascend from its short weight by successive
positive central-root differences in the outside set until reaching an
upper element. This ascent terminates because central height increases. It cannot be the residual double. Indeed twice the last
block character minus the pair character has a negative first nonzero
coefficient in block order, whereas any sum of positive central roots
has a positive first nonzero coefficient.
Consequently no new choice on the residual exterior square occurs while
the pair survives. A choice of the short weight on the pair sends every
target short root $\varepsilon_j$ to
$\varepsilon_j-\varepsilon_b$ where $b$ is the first position of the
pair. Both cross-block neighbors were inactive, just as in Theorem 4.
All target differences already ended before the pair. C1 therefore
discards the rest of the block. This proves Claim 3.

### 4.4. A bound for the remaining choices

On restricting the initial outside module to any general linear block of
size at least nine other than the exceptional final block just considered,
there are at most four nontrivial copies of standard or dual modules. Indeed it
meets at most two summands, with no double weight and with partner
dimension at most two, by §4.3 and Claim 1. Similarly the terminal
classical factor, if nontrivial, acts on at most four copies of $W$.

We justify the resulting coordinate bound on $\Lambda_L(D^*)$.
For an upper triangular Borel of $\mathrm{GL}_d$ acting on $a$ vectors
and $b$ covectors with $a+b\le4$ and $d\ge9$, a general tuple can be
moved so the vectors are supported on the last $a$ coordinates and
the covectors on the first $b$ and last $a$. Clear the vector entries
above the last $a$ rows using the invertible bottom minor, then use
upper triangular operations on the first $d-a$ coordinates to clear
the covectors beyond their first $b$ positions in that part. The
diagonal torus on the middle positions fixes the resulting tuple.

For the orthogonal or symplectic factor on $q\le4$ vectors the bound
is automatic if its rank is at most four. Otherwise choose a standard
isotropic $q$-plane $E$ and write $W=E\oplus W_0\oplus E^\vee$ with
$E^\vee$ the opposite isotropic plane. A general tuple projects to a
basis on $E^\vee$. The unipotent radical of the standard parabolic fixing $E$ clears its
$W_0$ coordinates. Indeed its Lie algebra contains the strictly upper
block matrix with arbitrary block $X:E^\vee\to W_0$, the negative
adjoint block $W_0\to E$ prescribed by the form and zero elsewhere.
Its exponential adds $X$ times the last coordinates to the middle
ones. The diagonal torus of $W_0$ then fixes the tuple.

A rational Borel eigencharacter is trivial on a general stabilizer
by evaluation at a point of finite nonzero value, and is invariant
under Borel conjugation. Thus the coordinates of the entire lattice
are confined to a fixed set of at most four positions on each of
these large blocks, and at most four on the terminal factor.
Small general linear blocks have at most eight positions anyway.

All choices still to count use only the at most 50 nonordinary free
blocks, the at most four members of $J$, and possibly $W$, by observation
2. No outside summand meets a member of $J$ of size greater than two.
The exceptional large block in Claim 3 has already been counted
separately and has no other incident outside summand. Hence the span
available for these remaining choices has dimension at most
$8(50+4)+4=436$. Observation 3 bounds their number by the same value.
Adding 36 and two gives the asserted bound of 474 steps.
This finishes the proof. $\square$

## Scope and reproducibility

The statements concern spherical subgroups sharing the standard Levi of
their parabolic, with the fixed positive system and the choices permitted
by the specified algorithms. The connected center of a reductive ambient group is contained
in the common Levi. Quotienting by that center reduces the spherical-root
calculation to the semisimple setting [B, §3.1]. No conclusion here covers arbitrary smaller Levi
subgroups of $H$. The cost bounds count degenerations only. They do
not estimate bit complexity, matrix operations or the cost of the
classification tables. The numerical constant in Theorem 5 is not
claimed to be optimal. Theorems 1 and 3 and Corollary 2 do not use
either cost estimate.

Run [check.py](check.py) with Python 3.10 or later. This standard-library
check constructs the type $B$ roots and central fibers and applies the
root-string rule. For all 45 inputs of (8) with $4\le m+n\le12$ it
enumerates the choices of the short algorithm for 165 singleton targets.
It tests the full range of costs in §3, the reduced simple root, and
that the priority rule attains the minimum on this family. It also checks
that the final-block component stops at C1. In ranks at most eight it
checks all full runs for the singleton targets for equality of terminal
root and Levi, and the step count. The computation is a finite check on
one family. The general proofs are independent of it.
