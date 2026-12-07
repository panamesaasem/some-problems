# The jump in derivations when points coalesce

**Working proof.** Write $d(C)=\dim_\mathbb C\operatorname{Der}C$, $\kappa(C)=\dim\ker(C\to\Omega_C)$ for the universal differential, and $h(C)=\dim(\Omega_C/dC)$. For a finite flat family over a curve with Gorenstein special fibre $A$ and Gorenstein geometric general fibre $\prod_{i=1}^r B_i$,

$$
d(A)-\sum_i d(B_i)\ \ge\ \sum_i\kappa(B_i)-\kappa(A).
$$

Indeed $h(C)$ is upper semicontinuous. Present $\Omega_C/dC$ as the quotient of $\bigwedge^2 C$ by the span of $ab\wedge c+bc\wedge a+ca\wedge b$. The mutually inverse maps are induced by $a\wedge b\mapsto a\,db$ and $a\,db\mapsto a\wedge b$. Leibniz gives the cyclic relation, and setting two inputs equal to 1 kills $1\wedge C$. In a local basis of the family this is a cokernel of a matrix polynomial in the structure constants. Frobenius duality gives $d(C)=\ell\Omega_C=h(C)+\ell C-\kappa(C)$ on each Gorenstein fibre. All these quantities are additive on products. This proves the bound.

## A length-12 example

Consider the critical locus near the origin of

$$
F_t=xyz-\frac{x^4}{4}-\frac{y^5}{5}-\frac{z^4}{4}
+t\left(\frac{x^3}{3}+\frac{z^2}{2}\right).
$$

The special Jacobian algebra has relations $yz=x^3$, $xz=y^4$, $xy=z^3$. Write $(x_1,x_2,x_3)=(x,y,z)$ and $(s_1,s_2,s_3)=(4,5,4)$. Then $x_i^{s_i}=\sigma=xyz$. Every $x_i^2x_j$ with $i\ne j$ vanishes because three substitutions rewrite it as its product with $\prod x_l^{s_l-3}\in\mathfrak m$. In particular $\mathfrak m\sigma=0$. A basis is $1,\sigma,x_i^a$ for $1\le a<s_i$. For independence apply these operators to $X^{[4]}+Y^{[5]}+Z^{[4]}+XYZ$, with $X^{[a]}=X^a/a!$. The three Jacobian relations annihilate that polynomial and the displayed basis elements have independent images.

The derivation count follows by taking $D$ of the products $x_ix_j=x_k^{s_k-1}$ for distinct $i,j,k$. First, in the $x_j$ branch the coefficients of $x_j^a$ in $D(x_i)$ vanish for $1\le a<s_j-1$, by comparison of $x_j^{a+1}$ on both sides. Squares separate the off-diagonal linear coefficients first. After this step the remaining linear coefficients $\lambda_i$ of $x_i$ satisfy $s_i\lambda_i=L$ since the top powers agree. Comparison in the $x_k^{s_k-1}$ component gives $L(\sum_i 1/s_i-1)=0$, hence $L=0$.

Thus $D(x_i)$ is a sum of $b_{ia}x_i^a$ for $2\le a\le s_i-2$, terms $\sum_j u_{ij}x_j^{s_j-1}$, and $v_i\sigma$. The remaining relations on coefficients are $u_{ij}+u_{ji}=(s_k-1)b_{k2}$ for the three unordered pairs. They suffice by applying the Leibniz rule to the Jacobian generators. The free dimension is $\sum_i(s_i-3)+9+3-3=13$. The length of the special fibre is 12.

The relative critical germ is finite after shrinking because the special critical point is isolated. The three relative partial derivatives together with $t$ form a system of parameters in a regular local ring, hence a regular sequence. Thus the family is finite flat of rank 12 over a small disk. At the origin for $t\ne0$, eliminate $z$ with $F_z=0$. For weights $(5,3)$ on $(x,y)$ the leading part of the resulting function is $t x^3/3-y^5/5$, of weight 15. Every tail term has larger weight. Since all monomials surviving modulo $(x^2,y^4)$ have weight at most 14, each successive higher term is a multiple of the leading gradient and is removable by a formal coordinate change of higher weight. The resulting local Jacobian algebra is $\mathbb C[u,v]/(u^2,v^4)$, of length 8 and with $4+6=10$ derivations by independent choices $D(u)\in(u)$ and $D(v)\in(v)$.

There are two simple points on the $z$ axis satisfying $z^2=t$ and one on the $x$ axis satisfying $x=t$, as their Hessians are nonsingular. Their lengths together with the origin add to 11, leaving one more reduced point by flatness. The five-point general fibre therefore has 10 derivations, and coalescing them gives a jump of $13-10=3$. This rules out a universal lower bound $r-1$ on that jump. The special algebra itself satisfies the stronger numerical target.
