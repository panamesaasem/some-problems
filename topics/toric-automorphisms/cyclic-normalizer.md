# Tangent Lie algebra of a cyclic normalizer in the affine plane

For $d>1$ and $1\le e<d$ coprime to $d$, take the diagonal cyclic action with weights $(e,1)$, and let $e'$ be the inverse of $e$ in $[1,d-1]$. Write $N$ for the normalizer of the cyclic image $G$ in the polynomial automorphism group over an algebraically closed field of characteristic zero. All tangent spaces here refer to **reduced** ind-groups.

[Question 2 of Arzhantsev and Zaidenberg](https://arxiv.org/pdf/2510.17223v4#page=21) asks when the tangent Lie algebra of $N$ equals the invariant part of the tangent Lie algebra of the origin stabilizer. The proposed answer is exactly $ee'\in\{1,d+1\}$. The positive cases are in Example 5.13 and Proposition 5.16 of that paper.

## The missing direction

Give $x,y$ weights $e,1$ and discard monomials of weight at least $ee'$. If $ee'>d+1$, the triangular generators preserve the line spanned by the class of $y$ in this finite quotient. The possible coordinate swap is separated from the identity by its linear part. The condition on the line therefore holds infinitesimally. The invariant Hamiltonian vector field of bidegree $(1,d-e)$ sends $y$ to $-2xy^{d-e+1}$ of weight $d+1$, violating that condition.

## All bidegrees

For $e>1$, an invariant bidegree $a,b\ge 0$, $a+b>0$, occurs precisely when

$$a=-n+e'm+dL,\qquad b=en-m+dK,\qquad n,m\ge1,\quad K,L\ge0$$

with integer parameters. Tracking monomial supports through substitutions gives necessity. Ordering the corresponding root vectors into a nonzero nested bracket gives sufficiency. The codimension is finite. For $e=d-1$ and $d\ge3$ it is $\binom{d+1}{3}-2d+2$. At $(4,3)$ the missing weights are $(1,1),(4,0),(0,4),(3,3)$.

[Full working proof in Russian](cyclic-normalizer.tex) · [Finite cross-check](check_normalizer.py). Run `python3 check_normalizer.py` for all coprime pairs with $1<e<d\le40$ through total bidegree 100. The script compares a direct bracket search with the residue test in the proof. The distinction from complete holomorphic flows is illustrated by [Kutzschebauch, Leuenberger and Liendo, Theorem 5.4](https://arxiv.org/pdf/1402.2227#page=12).
