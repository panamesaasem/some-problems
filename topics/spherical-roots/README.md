# Canonical subgroups in Avdeev's algorithm for spherical roots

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

Work over an algebraically closed field of characteristic zero. We use [A]
over the complex numbers. For the extension of the choice-independence
statements to other such fields see below.

Let $G$ be connected semisimple, $T\subset B$ a maximal torus and Borel,
$B^-$ the opposite Borel, and $P\supset B^-$ a parabolic with standard Levi
$L$. Let $H=L\ltimes H_u$ be spherical, with $H_u\subset P_u$. This is
the common-Levi case of [A, §6], [B, §3]. For $C=Z(L)^\circ$ let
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

The first equality with the module lattice is [A, Proposition 3.16].
In particular $b_\mu\in\Lambda$ by the degree-one part of
$\Bbbk[U^*]=\operatorname{Sym}U$. For a terminal subgroup $H_i$ of the full
algorithm put $\Lambda_i=\Lambda_G(G/H_i)$ and
$\Sigma_i=\Sigma_G(G/H_i)$, using primitive spherical roots.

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
In the proof of [A, Theorem 6.13], formula (6.2) and Proposition 6.10
are applied to each branch separately, with the original simple factors fixed.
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
$\mathbb C$, and equality descends and extends again.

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
reconstruction statement. It does not presuppose a new way to compute
$\Sigma_G(G/H)$ itself.
