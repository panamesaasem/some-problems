# Punctual strata and an apolar prolongation

Two different dimension questions arise in the deformation theory of finite algebras. The first concerns images of families in a punctual Hilbert scheme. The second asks for ranks of product spaces of a homogeneous apolar ideal. They occur as Problems III and XVIII in [Jelisiejew's survey](https://arxiv.org/abs/2307.08777v2).

## A family that misses the curvilinear dimension

Fix the origin in affine three-space over an algebraically closed field of characteristic zero, with maximal ideal $\mathfrak m$. If $\mathfrak m^4\subset I\subset\mathfrak m^3$, the ideal is determined by the subspace $I/\mathfrak m^4$ of the ten-dimensional vector space of cubic forms. Multiplication by $\mathfrak m$ kills this choice modulo $\mathfrak m^4$, so there are no further equations. For Hilbert function $(1,3,6,h)$ and length $d=10+h$ the parameter space is a Grassmannian of dimension $h(10-h)$.

The curvilinear locus has dimension $2(d-1)$: three truncated power series with zero constant terms define a surjective map to $k[t]/(t^d)$ when one has order one. Reparametrizing $t$ removes $d-1$ coefficients. For $h=2,3,4,5,6,7$ the excess of the Grassmannian dimension over this is respectively $-6,-3,-2,-3,-6,-11$. Thus this dimension comparison cannot exhibit an extra component for these families. Filtered algebras with nonzero degree-four terms lie outside this argument. Ordinary smoothability and specialization within the punctual curvilinear closure are separate conditions.

## A product rank that implies the next one

Let $S=k[x_1,\ldots,x_n]$ act on $P=k[y_1,\ldots,y_n]$ by differentiation, $F\in P_j$ homogeneous and squarefree, $j>2$. Put $I=\operatorname{Ann}(F)$ and $J=I^2$. Orthogonals below use the perfect pairing in each homogeneous degree. If $(J_{j+1})^\perp=P_1F$, then $J_{j+2}=S_{j+2}$.

For $G\in(J_{j+2})^\perp$, differentiation gives $\partial_iG=\ell_i F$ for linear forms $\ell_i$. Euler's formula gives $G=QF$ with $Q=(\sum_i y_i\ell_i)/(j+2)$. Consequently $F\mid Q\partial_iF$ for every $i$. For each irreducible factor $f$ of the squarefree $F$, some $\partial_iF$ survives modulo $f$, so $f\mid Q$. It follows that $F\mid Q$ and hence $Q=0$ by degree. Perfectness of the pairing proves the assertion. The same calculation for arbitrary $F$ forces $\operatorname{rad}(F)\mid Q$; in particular squarefreeness can be relaxed to $\deg\operatorname{rad}(F)>2$.

For odd $j=2k+1$, if $F$ is compressed then $I_i=0$ for $i\le k$. The first product space is $J_{j+1}=I_{k+1}^2$. Once its orthogonal is exactly $P_1F$, the lemma gives $I_{k+1}I_{k+2}=S_{j+2}$. The first rank is the unresolved step in this reduction. Replacing the catalecticant kernel by an arbitrary subspace of the same dimension changes the problem.

## Further results and checks

* The dimension count extends to **all** filtered embedding-dimension-three algebras with $\mathfrak m_A^4=0$. In lengths 12 through 17 their largest embedded dimensions are $20,21,24,25,24,21$. Quartic single-generator and pencil strata give different bounds, and one-step flags have positive-dimensional fibres. [Cubic and quartic strata](cubic-and-quartic-strata.md).
* A codimension-one extension of a planar Gorenstein subalgebra containing $\mathfrak m_A^2$ admits an explicit punctual deformation to planar algebras. [Proof using the relative socle](planar-socle-extension.md).
* Graded conormal duality identifies every negative tangent weight. An exact prolongation formula reduces the full question to one product rank for any concise compressed odd form in at least three variables. Two explicit quintics have the same catalecticant rank and different product ranks modulo $1009$. [Proof and reproducible calculation](negative-tangents.md).
