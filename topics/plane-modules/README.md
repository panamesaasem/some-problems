# A determinant bound on finite modules over the plane

Let $G$ be a finite-dimensional $\mathbb C[x,y]$-module and let $M$ be an $r$ by $r$ matrix over this ring. Then

$$
\dim\operatorname{coker}(M:G^r\to G^r)\ \ge\ \dim G/(\det M)G .
$$

In particular, when the determinant kills $G$, the rank of the induced complex matrix is at most $(r-1)\dim G$. A separate [semilinear lifting estimate](lifting-derivations.md) concerns changes of coordinates acting on finite modules.

**Reduction.** Write $d=\det M$. By the adjugate identity $dG^r\subseteq M G^r$, so the cokernel is unchanged on passing to $G/dG$. Decompose this module by its finitely many support points and translate one point to the origin. It suffices to prove the rank bound there when $dG=0$. The scalar case is an equality.

**An integral determinant curve.** For $r\ge2$ choose $N\ge4$ with $(x,y)^N G=0$, and truncate the entries of $M$ to total degree less than $N$, obtaining $M_0$. Add to $M_0$ a matrix $H$ with diagonal $x^N$, superdiagonal $y^N$, bottom left entry $y^{N+1}$ and all other entries zero. The resulting $\widetilde M$ acts just as $M$ on $G$, so $f=\det\widetilde M$ annihilates $G$.

Give $x,y$ weights $rN+1,rN$, respectively, and write $W=N(rN+1)$. The diagonal entries of $H$ have weight $W$, those above the diagonal have weight $W-N$, and the bottom left entry has weight $W+(r-1)N$. Each monomial in $M_0$ has weight at most $W-(rN+1)$. Thus any determinant term using $M_0$ has weight strictly below $rW$, even if it uses the heavy bottom left entry. Only the diagonal and the full cycle use exclusively $H$. The top form is $x^{rN}+(-1)^{r-1}y^{rN+1}$. Its exponents are coprime, so it is irreducible. Positive weights then give irreducibility of $f$. The projective closure $C$ of this affine plane curve is integral.

**Specialization on the curve.** Put $h=\dim G$ and choose a surjection $\mathcal O_C^a\to G$, regarding $G$ as a sheaf supported at the origin. In the length-$h$ Quot scheme of $\mathcal O_C^a$, quotients supported on $h$ distinct smooth points are dense. This holds for integral projective curves locally embedded in a smooth surface. [Rego, Theorem 2.5 and Remark 2.1](https://doi.org/10.1007/BF02565859).

Restrict to the open set where the support lies in the affine chart. Pushing forward the universal quotient along its finite support gives a vector bundle of rank $h$. Multiplication by the entries of $\widetilde M$ gives a map between its $r$-fold sums. At a quotient supported on distinct smooth points this map is the direct sum of $h$ scalar matrices with zero determinant. Its rank is at most $(r-1)h$ there. The same rank bound holds on the closure by the determinantal equations, hence at $G$.
