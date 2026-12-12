# Central maps from Lie algebras of bracket width one

[Sosnov, *Uniqueness of addition in Schrödinger algebras*, Question 4.12](https://arxiv.org/pdf/2611.16812#page=9) asks whether every central map from a perfect Lie algebra of bracket width one is additive. We prove this for all finite-dimensional Lie algebras over algebraically closed fields of characteristic zero. The result also holds in positive characteristic provided the bracket morphism is generically separable. Neither semisimplicity nor a preferred basis is required. In contrast, the [infinite-dimensional counterexample](central-counterexample.md) gives a negative answer to the unrestricted question even over the complex numbers.

A **central map** $\varphi:\mathfrak g\to S$ to a Lie ring means a map preserving the bracket whose additive defect
$\varphi(x+y)-\varphi(x)-\varphi(y)$ belongs to $\varphi(Z(\mathfrak g))$ for every $x,y$. See [Sosnov, Definition 4.7 and Lemma 4.8](https://arxiv.org/pdf/2611.16812#page=8). The argument below works even when all defects are only assumed to commute with the image.

**Theorem.** Let $k$ be algebraically closed and $\mathfrak g$ a finite-dimensional Lie algebra over $k$ in which every element is a single bracket. Suppose either $\operatorname{char} k=0$ or the morphism $(x,y)\mapsto[x,y]$ is generically separable. Every central map $\mathfrak g\to S$ to an arbitrary Lie ring is additive.

In positive characteristic the separability condition holds, for example, if
$[x,\mathfrak g]+[y,\mathfrak g]=\mathfrak g$ for some pair $x,y$, by taking the differential there.

## 1. A linear consequence of surjectivity on points

The following argument is about alternating maps of vector spaces. Let $V,W$ be finite-dimensional $k$-spaces and let $L:\bigwedge^2_k V\to W$ be linear. Assume the alternating map $p(x,y)=L(x\wedge y)$ is surjective on points and generically separable. Then

$$
 \ker L=
 \operatorname{span}_k\{x\wedge y-u\wedge v \mid p(x,y)=p(u,v)\}.
 \tag{1}
$$

To prove this take a linear functional $\ell$ on $\bigwedge^2 V$ annihilating the displayed differences. Set $h(x,y)=\ell(x\wedge y)$. This polynomial takes the same value at any two points in the same fiber of $p$. We claim $h$ is the pullback of a linear function on $W$.

Put $A=k[W]$, $R=k[V\times V]$, $K=\operatorname{Frac}A$, $F=\operatorname{Frac}R$, viewing $A$ as a subring of $R$ by dominance. On the fiber product the element

$$
 h\otimes1-1\otimes h\in R\otimes_A R
$$

vanishes at all closed points, so is nilpotent by the Nullstellensatz. Its image in $F\otimes_K F$ is zero. Indeed the latter ring is reduced by separability. For an elementary verification take a separating transcendence basis $t$ of $F/K$. The ring $F\otimes_K K(t)$ is a localization of a polynomial ring over $F$. Extending its second factor from $K(t)$ to $F$ makes a finite free algebra that embeds after passage to the fraction field of the first ring, where it is a product of fields by finite separability.

The tensor equality implies $h\in K$. Otherwise $1,h$ would be linearly independent over $K$, and applying a $K$-linear functional taking $1$ to zero and $h$ to one in the first factor gives a contradiction. Write $h=p^*(P/Q)$ for coprime polynomials $P,Q$ on $W$. Every zero of $Q$ is a zero of $P$, since each has a preimage under $p$ and $P(p)=hQ(p)$. Over an algebraically closed field this forces $Q$ to be constant by unique factorization and the Nullstellensatz.

Thus $h=p^*f$ for a polynomial $f$ on $W$. Scaling $x$ alone gives $f(tw)=tf(w)$ for all $w,t$, using surjectivity. Since $k$ is infinite, $f$ is linear. Therefore $\ell=f\circ L$ on all decomposable wedges and hence on the entire exterior square. The annihilator of the span in (1) is precisely the annihilator of $\ker L$, proving (1).

## 2. Applying the lemma without scalars in the target

Let $B(x,y)=\varphi([x,y])$. Since $\varphi$ preserves brackets and its defects commute with its image, $B$ is biadditive. For instance

$$
 B(x+x',y)
 =[\varphi(x+x'),\varphi(y)]
 =[\varphi(x)+\varphi(x'),\varphi(y)].
$$

It is balanced over $k$ since $[\lambda x,y]=[x,\lambda y]$. Also $\varphi(0)=0$ and $B(\lambda x,x)=0$. Consequently $B$ induces a homomorphism of additive groups

$$
 b:\bigwedge^2_k\mathfrak g\longrightarrow (S,+),\qquad
 b(x\wedge y)=\varphi([x,y]).
$$

The map $b$ kills each difference in (1) for the bracket map $L$. It kills each scalar multiple of such a difference as well, because the scalar can be inserted simultaneously into the first arguments $x,u$ without destroying equality of brackets. Therefore $b$ vanishes on $\ker L$ and factors through an additive map on $\mathfrak g$. This map agrees with $\varphi$ on every single bracket, hence everywhere. This proves the theorem.

The field and dimension assumptions enter only through (1). In particular this argument does not assume any regularity of $\varphi$ or divisibility in $S$. The finite-dimensional case over arbitrary fields is left open here.

## 3. An exact linear obstruction in arbitrary dimension

For a Lie algebra $\mathfrak g$ of bracket width one over a field $k$, write $L$ for the bracket on its exterior square and let $D$ be the span of the differences on the right of (1). Also let $J$ be the span of the Jacobi expressions
$$
 [x,y]\wedge z+[y,z]\wedge x+[z,x]\wedge y.
$$
Both spaces lie in $\ker L$. Define
$$
 Q(\mathfrak g)=\ker L/(J+D).
$$
This is a quotient of the second Lie homology with trivial coefficients.

**Criterion.** If $|k|>2$, then every central map from $\mathfrak g$ to any Lie ring is additive if and only if $Z(\mathfrak g)=0$ or $Q(\mathfrak g)=0$.

Indeed in the centerless case the definition already implies additivity. In general the homomorphism $b$ above also kills $J$ by Jacobi in the target, including all scalar multiples since the defining expression is trilinear. Thus vanishing of the quotient suffices.

Conversely, suppose the center and the quotient are nonzero. Lift a nonzero functional on $Q(\mathfrak g)$ to $\ker L$ and extend it linearly to a functional $\ell$ on the whole exterior square. Then
$$
 F([x,y])=\ell(x\wedge y)
$$
defines a function on all of $\mathfrak g$ because $\ell(D)=0$. This function is homogeneous of degree one by scaling one argument. It cannot be additive, since otherwise it would be linear and $\ell=F\circ L$ would vanish on $\ker L$.

Choose $0\ne c\in Z(\mathfrak g)$ with $1+F(c)\ne0$, possible by rescaling since $|k|>2$. On the underlying vector space of $\mathfrak g$ define a new bracket
$$
 \{x,y\}=[x,y]+\ell(x\wedge y)c .
$$
Here $\ell(c\wedge x)=F(0)=0$ for all $x$. Thus $c$ remains central, and Jacobi follows from $\ell(J)=0$. The map
$$
 \varphi(x)=x+F(x)c
$$
to this new Lie algebra satisfies $\{\varphi(x),\varphi(y)\}=\varphi([x,y])$. All its defects lie in $kc$, and this line is the image of $kc$ under $\varphi$ by the choice of $c$. This is a nonadditive central map, proving the criterion.

The construction in this section does not require bijectivity. The [companion example](central-counterexample.md) achieves bijectivity as well by keeping track of the central coordinate separately.
