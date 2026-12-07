# Differential constants and the associated graded map

Let $A=\mathbb Q[[x,y]]/(f_x,f_y)$ with $f=x^9+y^9+x^3y^7+x^4y^6$. Use the maximal ideal filtration on $A$, and give $dx,dy$ degree one, so $F^q\Omega_A=\mathfrak m^{q-1}\Omega_A$ for $q\ge1$. The ordinary universal differential and the induced map $\operatorname{gr}(d):\operatorname{gr}A\to\operatorname{gr}(\Omega_A)$ have kernels of dimensions **8** and **9**, respectively. Thus the filtered upper bound for the number of constants can be strict. [Kreuzer and Long, Theorem 3.14 and the question in §3.3](https://arxiv.org/html/2609.34819v1).

**Exact calculation.** The initial forms $9x^8,9y^8$ of the two relations are a regular sequence. Thus the $64$ monomials $x^iy^j$, $0\le i,j\le7$, form a filtered basis and $\mathfrak m^{15}=0$. Normal forms use

$$
x^8=-x^2y^7/3-4x^3y^6/9,\qquad
y^8=-7x^3y^6/9-2x^4y^5/3 .
$$

Each substitution increases degree. In $V=A\,dx\oplus A\,dy$ the relations $R$ are spanned by all basis multiples of the two Hessian rows. For $D$ the span of the differentials of the basis monomials, the ordinary rank is $\dim(R+D)-\dim R$. For each degree $q$ take the images of the degree-$q$ basis monomials in $V/(R+F^{q+1}V)$ and sum their ranks. This computes the rank on the associated graded of the actual module of differentials.

| $\ell A$ | $\dim R$ | $\dim\Omega_A$ | $\operatorname{rank}d$ | $\operatorname{rank}\operatorname{gr}(d)$ |
| ---: | ---: | ---: | ---: | ---: |
| 64 | 32 | 96 | 56 | 55 |

The [rank calculation](check_differentials.py) implements these two rank formulas with rational row reduction. Run it from this directory.

~~~sh
python3 check_differentials.py
~~~

**Tensor powers.** For finite local augmented algebras over $\mathbb Q$, the maximal ideal filtration on their tensor product is the convolution of the two filtrations. The module of differentials splits as $(\Omega_A\otimes B)\oplus(A\otimes\Omega_B)$, also with the convolution filtration in each summand. The two components of the differential are $d_A\otimes 1$ and $1\otimes d_B$. Their kernels intersect in $\ker d_A\otimes\ker d_B$, as follows by splitting each vector space over the field. Taking associated gradeds gives the same intersection formula for the associated graded maps. Hence the two kernel dimensions for $A^{\otimes r}$ are $8^r$ and $9^r$. Their ratio is unbounded among Artin complete intersections.

There is also a [two-variable family with an unbounded additive gap](filtered-plane-family.md).
