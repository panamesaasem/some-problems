# Moduli of socle complements

Work over an algebraically closed field $k$ of characteristic zero. Let $A$ be a finite local commutative Gorenstein algebra of length at least two, with maximal ideal $\mathfrak m$ and socle $S=ks$. Complements $U$ to $S$ in $\mathfrak m$ parameterize normalized linear functionals $\ell$ on $\mathfrak m$ with $\ell(s)=1$. They form an affine space $H$ of dimension $\dim A-2$. These complements enter the local-algebra description of additive hypersurfaces. For the geometric setting see [Fels and Kaup](https://arxiv.org/abs/1101.3088) and the [normality criterion for additive hypersurfaces](https://arxiv.org/abs/2404.18484).

## An orbit dimension from linear algebra

Let $C$ be the subspace of $\mathfrak m$ killed by every $k$-derivation of $A$. For $U=\ker\ell$ the following formulas hold:

$$\operatorname{codim}_H(\operatorname{Aut}(A)\cdot U)=\dim(U\cap C),\qquad
\operatorname{trdeg}_k k(H)^{\operatorname{Aut}(A)}=\max\{\dim C-1,0\}.$$

Extend $\ell$ to $A$ by $\ell(1)=0$. The form $(u,v)\mapsto\ell(uv)$ is perfect, since each nonzero ideal contains the socle. The tangent space to $H$ is the space of functionals on $\mathfrak m$ vanishing on $s$, identified with $U^*$. A derivation $D$ gives tangent value $-\ell\circ D$ on $U$ after renormalizing the functional. Thus $b\in U$ annihilates the tangent orbit if $\ell(Db)=0$ for every $D$. Applying this to $aD$ for all $a\in A$ gives $Db=0$ by perfectness. Characteristic zero identifies the tangent orbit dimension with the orbit dimension. A general normalized functional cuts $C$ in codimension one whenever $C\ne0$. Rosenlicht's rational quotient theorem now gives the second formula.

Equivalently, if $\kappa=\dim_k\ker(d:A\to\Omega_{A/k})$, the quotient has dimension $\max\{\kappa-2,0\}$. Indeed the Frobenius pairing identifies $A$ with its $k$-dual as an $A$-module. Consequently $\operatorname{Hom}_A(\Omega,A)$ separates points of $\Omega$ and $\ker d=k\oplus C$. Furthermore, transitivity holds exactly when $C\subseteq S$: then each orbit is open in the irreducible $H$. Any $b\in C\setminus S$ belongs to some socle complement and its orbit has positive codimension.

## Applications

* For a positively graded algebra with $A_0=k$, the Euler derivation acts invertibly on $\mathfrak m$. Thus $C=0$ and all complements form one orbit.
* For the local Jacobian algebra of $f_r=x^{2r+1}+y^{2r+1}+x^{2r}y+(xy)^{r+1}$, $r\ge2$, the quotient dimension is at least $r-2$ while all associated hypersurfaces are normal. The length is $4r^2$. [Proof and explicit socle moments](unbounded-family.md).

* For the [Avdeev–Zaitseva series](avdeev-zaitseva.md), the whole orbit space of complements is described by one invariant. The same note computes automorphism and derivation dimensions in every characteristic.

## Singularity test from a blowup

For every socle degree $d\ge5$ two standard graded algebras of the same Hilbert function attain different thresholds. The degree-five pair has length 14 and thresholds $1$ and $19/20$. [Algebras, valuations and threshold proofs](equal-hilbert-functions.md).

Set $d=\max\{j:\mathfrak m^j\ne0\}$, $e=\dim\mathfrak m/\mathfrak m^2$. In homogeneous coordinates $[z:v]$, $v\in\mathfrak m$, the associated degree-$d$ hypersurface is defined by the homogenized truncated logarithm

$$\sum_{j=1}^d(-1)^{j-1}z^{d-j}\ell(v^j)/j=0.$$

For $d\ge2$ the center $\mathbb P(\mathfrak m^2)$ has codimension $e+1$ in the ambient projective space. Write $v=v_1+v_2$, with $v_2\in\mathfrak m^2$ and $v_1$ in a complement. A monomial using $h$ copies of $v_1$ and $j-h$ copies of $v_2$ vanishes if $2j-h>d$. Its order in the center ideal $(z,v_1)$ is $d-j+h$, at least $\lceil d/2\rceil$. For the sharper bound, use the weighted valuation with weight two on $z$, weight one on each $v_1$ and zero along the center. Each term has weight $2(d-j)+h\ge d$ while the ambient log discrepancy is $2+e$. Thus log canonicity of the ambient pair requires $d\le e+2$. The calculation supplies a necessary test. Sufficiency requires control of further valuations.
