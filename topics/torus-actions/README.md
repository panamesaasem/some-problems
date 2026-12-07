# A torus centralizer on a determinant hypersurface

Over an algebraically closed field $K$ of characteristic zero, take coprime integers $0<p<q$ and positive $k,b$ with $kb=q-p$. Give

$$A=K[x,y,z,w,u]/(xy-zw-u^b)$$

weights $(q,-p,q,-p,k)$. Computing the centralizer of this one-dimensional torus amounts to finding degree-preserving automorphisms of $A$. The hypersurface and weights occur in [Batyrev and Haddad, Theorem 1.7](https://arxiv.org/abs/0803.2504).

## Birational coordinates and a finite regularity test

Pick integers $r,s$ with $qr-ps=1$. Put $t=z^ry^s$, $\lambda=z^py^q$, $\rho=w/y$, $v=u/t^k$. The variable $t$ has weight one. Its other three companions are invariant. The inverse change is

$$y=\lambda^r t^{-p},\quad z=\lambda^{-s}t^q,\quad w=\rho y,\quad u=vt^k,\quad x=(\rho\lambda^{-s}+v^b\lambda^{-r})t^q.$$

It follows that the fraction field is $F(t)$ with invariant field $F=K(\rho,v,\lambda)$. Every equivariant field automorphism is given by an automorphism $\sigma$ of $F$ and $t\mapsto ht$ with $h\in F^\times$. The inverse parameters are $\sigma^{-1}$ and $\sigma^{-1}(h^{-1})$. To extend the transformation to the hypersurface, test the images of the five generators in both directions. Each image is homogeneous and thus of the form $Gt^n$.

1. Require $G\in K[\rho,v,\lambda^{\pm1}]$. This gives regularity where $yz\ne0$.
2. For every nonzero term $\rho^i v^j\lambda^l$ of $G$, require $pl+r(n-kj)\ge0$. This is its $z$-order on $y\ne0$, whose coordinate ring is $K[y^{\pm1},z,w,u]$.
3. Expand $G(\eta-v^b\lambda^{s-r},v,\lambda)$ and combine like terms. For each surviving $\eta^iv^j\lambda^l$ require $ql+s(n-kj)\ge0$. Here $\eta=x/z$ and the chart $z\ne0$ has coordinates $z^{\pm1},x,y,u$.

In each chart the monomials under the invertible rational change of coordinates are distinct Laurent monomials, so cancellation is accounted for by collecting equal terms. The two charts omit the codimension-two locus $y=z=u=0$. The hypersurface is normal: it is Cohen–Macaulay, and the Jacobian criterion gives a smooth variety for $b=1$ and only an isolated singular point for $b\ge2$. Hence the two chart tests suffice globally. For instance $1/y$ passes the test on $y\ne0$ but fails on $z\ne0$.

## Explicit subgroups

Let $X=(x,z)^\top$ and $Y=(y,-w)^\top$. Every equivariant transformation that is linear on the five generators has the form $X\mapsto MX$, $u\mapsto cu$, $Y\mapsto c^bM^{-\top}Y$ with $M\in\operatorname{GL}_2(K)$, $c\in K^\times$. The three weights are distinct. The identity $X^\top Y=u^b$ then forces the matrices on the two double weight spaces to be inverse transposes up to $c^b$.

A nonlinear family fixes $y,z,w$. For $c^b=1$ and $f\in K[y,z,w]$ homogeneous of weight $p+k$, send $u$ to $cu+yf$ and $x$ to $x+((cu+yf)^b-u^b)/y$. The difference in the numerator is divisible by $y$. Substitution with $u\mapsto c^{-1}(u-yf)$ inverts the map.

## A separate maximal-rank question

For a projective module $E$ over a connected affine base with trivial torus action, a torus acting linearly on $E$ splits it into projective weight summands. Suppose every projective module of rank one or two on the base is free and $E\simeq R^5\simeq P\oplus R^2$ with $P$ indecomposable of rank three. Five line scalings give rank five. Independent scalar actions on $P$ and two lines give a rank-three torus maximal among base-linear tori: a larger commuting torus preserves these three summands, and a weight decomposition of $P$ can have only one summand. Any faithful rank-four torus on $E$ has at least four distinct nonzero weights. Hence its weight summands all have rank at most two, and splitting them into lines extends the torus to rank five. This proves a gap for the **base-linear group under the stated module hypotheses**. Extending it to all automorphisms of an affine variety requires controlling nonlinear actions and automorphisms moving the base. See [*Non-cancellative varieties, maximal tori, and the Makar-Limanov invariant*](https://arxiv.org/abs/2607.13593) for the geometric problem.
