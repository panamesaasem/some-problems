# Normal additive hypersurfaces with unbounded complement moduli

Let $r\ge2$, $n=2r$, $a=r+1$, $p=n+1$ and $d=2n-2$. In the power series ring over $\mathbb C$ let

$$h=x^p+y^p+x^{p-1}y,\quad t=xy,\quad f=h+t^a,\quad A=\mathbb C[[x,y]]/(f_x,f_y).$$

The following argument gives a length-$4r^2$ algebra, all of whose socle complements give normal projective additive hypersurfaces. Their rational quotient by $\operatorname{Aut}(A)$ has dimension at least $r-2$ even though the embedding dimension of $A$ stays two. The argument uses the [complement dimension formula](README.md) and a published sufficient criterion for normality.

## Associated graded ring and socle

Set $\alpha=-n/(n+1)$, $\beta=\alpha^{n+1}/n$. The initial partial derivatives, after scaling, are $x^n-\alpha x^{n-1}y$ and $y^n-(\alpha/n)x^n$. They have no common projective zero: $x=0$ forces $y=0$, and $x=\alpha y$ forces $(1-\beta)y^n=0$, with $\beta<0$. These initial forms constitute a regular sequence. Thus they generate the initial ideal of the Jacobian ideal (a cancellation of initial terms is a multiple of their Koszul syzygy, which lifts). The graded quotient has Hilbert series $(1+z+\cdots+z^{n-1})^2$. Both the filtered and graded rings are zero-dimensional complete intersections with one-dimensional socle in order $d$.

To detect the socle monomial, define a functional on degree $d$ by its moments $c_i$ on $x^iy^{d-i}$. Set $c_i=\alpha^{i+2}/n$ for $0\le i\le n-2$, and $c_i=\alpha^{i-n+1}$ for $n-1\le i\le d$. For $0\le j\le n-2$ the moments satisfy $c_{n+j}=\alpha c_{n-1+j}$ and $c_j=(\alpha/n)c_{n+j}$. These are precisely the relations on multiples of the two generators. Since $c_{n-1}=1$, the class of $t^{n-1}$ spans the socle. Each $t^j$ for $0\le j\le n-1$ survives in the associated graded and hence has order $2j$ in $A$.

## Differential constants

The Euler identity modulo the partials gives $p h+(p+1)t^a=0$, so $f=-t^a/p$ in $A$. Since $df=0$ there, $d(t^a)=0$. The Leibniz rule gives $d(t^j)=0$ for every $j\ge a$. The classes $1,t^a,\ldots,t^{n-1}$ have distinct orders, hence contribute $r$ independent constants. The complement formula gives the claimed lower bound.

## Squarefree boundary form

Write $(X,Y)$ for tangent coordinates from $(x,y)$ and normalize the socle functional by its value $1$ on $t^{n-1}$. The degree-$d$ form obtained by taking the $d$th power of a tangent vector is

$$P(X,Y)=\sum_{i=0}^d {d\choose i}c_iX^iY^{d-i}.$$

Terms involving any vector in $\mathfrak m^2$ vanish in the $d$th product, so this same form works for every complementary hyperplane. Set $w=\alpha X/Y$, $Q(w)=\sum_{i=0}^{n-2}{d\choose i}w^i$ and $H=(1+w)^d+(\beta-1)Q(w)$. The moment formulas give $\alpha^{n-1}P(X,Y)=Y^d H(w)$. Consecutive binomial coefficients cancel to yield

$$(1+w)H'-dH=-(\beta-1)n{d\choose n-2}w^{n-2}.$$

A repeated affine root would have to be zero, whereas $H(0)=\beta\ne0$. Its leading coefficient is one, so the binary form has no root at infinity. Squarefreeness of this top form implies normality of each additive completion by [Corollary 1 of the normality criterion](https://arxiv.org/abs/2404.18484). This gives unbounded rational quotient dimension as $r$ varies. Determining its exact value for a given $r$ entails computing the full space of differential constants.

[Exact rational check of the moments and the squarefreeness identity](check_moments.py) for $2\le r\le 15$. Run it with Python 3. The displayed identities give the argument for arbitrary $r$.
