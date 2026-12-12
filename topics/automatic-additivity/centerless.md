# The bracket determines addition in every centerless Lie ring

[Arzhantsev, *Uniqueness of addition in Lie algebras revisited*, Problem 2](https://hrcak.srce.hr/file/485508#page=4) asks whether a Lie ring with trivial center can fail to have unique addition. The answer is **no**. In fact the argument works for arbitrary abelian groups with biadditive alternating brackets. It uses neither the Jacobi identity nor division by two.

**Theorem.** Let $R,S$ be Lie rings and $\varphi:R\to S$ a bijection satisfying
$$
 \varphi([x,y])=[\varphi(x),\varphi(y)].
$$
If $Z(R)=0$, then $\varphi$ is additive.

We use the term **UA-Lie ring** for a Lie ring from which every bracket-preserving bijection to any Lie ring is additive. This quantifier over bijections matters. An injection into a larger Lie ring need not have an inverse on the defects used below.

**Proof.** Write the defect in the source by taking its preimage as a single element,
$$
 d(a,b)=\varphi^{-1}\bigl(\varphi(a+b)-\varphi(a)-\varphi(b)\bigr).
$$
We have $\varphi(0)=0$ and $d(0,b)=0$. Biadditivity of both brackets gives
$$
 T(x,a,b):=[x,d(a,b)]=d([x,a],[x,b]).
 \tag{1}
$$
Indeed applying $\varphi$ to the left side gives
$[\varphi(x),\varphi(a+b)-\varphi(a)-\varphi(b)]$, which is the defining defect for the pair $[x,a],[x,b]$. Compare [Sosnov, §4, identity (2)](https://arxiv.org/pdf/2611.16812#page=8).

The first description in (1) makes $T$ additive in $x$. The second gives $T(a,a,b)=0$. Therefore
$$
 T(x,a,b)=T(x-a,a,b)=T(x-a,x,b)=-T(a,x,b).
$$
The middle equality uses $[x-a,a]=[x-a,x]$. Thus $T$ is additive in its second argument as well. Since $d$ is symmetric, $T$ is symmetric in its last two arguments, so it is additive in all three.

It follows that
$$
 [x,d(a+a',b)-d(a,b)-d(a',b)]=0
$$
for every $x$. Triviality of the center makes $d$ biadditive. Now expand the second description in (1) at $x+y$ and use the first to cancel the pure terms. This gives
$$
 d([x,a],[y,b])+d([y,a],[x,b])=0.
$$
Taking $y=b$ yields $d([b,a],[x,b])=0$ for all $a,b,x$. By changing the sign of the second argument, (1) now gives $[b,d(a,x)]=0$ for every $b$. Triviality of the center gives $d=0$, proving the theorem.

## Consequences

1. [Problem 4 in the same paper](https://hrcak.srce.hr/file/485508#page=6) has a positive answer. Its nine-dimensional example has zero center, as verified there. The common-centralizer condition is unnecessary.
2. More generally, if $Z(R/Z(R))=0$, then every bracket-preserving bijection from $R$ is a central map in the sense of [Sosnov, Definition 4.7](https://arxiv.org/pdf/2611.16812#page=8). Indeed two elements belong to the same coset of the center precisely when their adjoint maps coincide. Hence the bijection descends to a bracket-preserving bijection of central quotients, which is additive by the theorem. Its original defects therefore lie in $Z(S)=\varphi(Z(R))$. In particular this applies to every perfect Lie ring, since $[x,R]\subseteq Z(R)$ implies $[x,[R,R]]=0$ by Jacobi.

**Finite-dimensional corollary.** Over an algebraically closed field of any characteristic, every finite-dimensional Lie algebra of bracket width one is a UA-Lie ring. Indeed such an algebra is perfect, so the second consequence makes each bracket-preserving bijection central. Now apply the [finite-dimensional theorem on central maps](central-maps.md). The [infinite-dimensional example](central-counterexample.md) shows that the dimension hypothesis in this corollary matters even over $\mathbb C$.

## How far from central can a defect be?

For every Lie ring $R$, put $Z_2(R)=\{u\in R\mid [R,u]\subseteq Z(R)\}$. With the same bijection as above, one always has
$$
 d(a,b)\in Z_2(R),\qquad 2[x,d(a,b)]=0.
$$
Indeed the proof that $T$ is triadditive used no center hypothesis. It gives biadditivity of $d$ modulo $Z(R)$. Performing the same expansion at $x+y$ modulo $Z(R)$ and setting $y=b$ gives $T(b,a,x)\in Z(R)$. Furthermore the two adjacent transpositions of the arguments of $T$ act by $-1$ and $+1$ respectively. Their braid relation forces $T=-T$. In particular the bijection is central whenever $Z(R)$ has no nonzero elements of order two.

If $R$ is a Lie algebra over a field with more than two elements, $T$ is actually trilinear over that field by its first description and the transposition identities, even though no scalar structure on $S$ was assumed. Thus
$$
 \lambda T(x,a,b)=T(\lambda x,a,b)=
 d(\lambda[x,a],\lambda[x,b])=T(x,\lambda a,\lambda b)
 =\lambda^2 T(x,a,b).
$$
Choosing $\lambda\notin\{0,1\}$ proves $T=0$. Hence **every** bracket-preserving bijection from such a Lie algebra is central, with no dimension or perfectness hypothesis. In these conclusions $d(a,b)\in Z(R)$ is equivalent to the original defect lying in $\varphi(Z(R))$ by the definition of $d$.

## A sharp exception of order 128

**Theorem.** The least possible order of a Lie ring admitting a bracket-preserving bijection with some noncentral defect is $128$. An involution of a seven-dimensional Lie algebra over $\mathbb F_2$ realizes this order.

### Lower bound

A noncentral defect gives $t=T(x_1,x_2,x_3)\ne0$ for some triple. By the preceding result $t$ is central of order two. It is also a single bracket, so reversing the two bracket arguments shows $\varphi(t)=-\varphi(t)$. In particular $d(t,t)=0$.

For $\{i,j,k\}=\{1,2,3\}$ put $d_i=d(x_j,x_k)$. Since $T$ vanishes for repeated arguments and permutations change its values by at most a sign,
$$
 [x_i,d_j]=\delta_{ij}t.
$$
All $2^7$ sums with coefficients zero or one in the list
$$
 x_1,\ x_2,\ x_3,\ d_1,\ d_2,\ d_3,\ t
$$
are distinct in the additive group. Indeed suppose two sums coincide and write $v=\sum_i\epsilon_i x_i$ for the difference of the first three terms, with $\epsilon_i\in\{0,1,-1\}$. By the equality, $v$ is an integral combination of the $d_i$ and $t$. Thus each $[v,x_j]$ is zero or $t$. Consequently
$$
 \epsilon_i t=T(v,x_j,x_k)=d([v,x_j],[v,x_k])=0
$$
for distinct $i,j,k$. Hence all $\epsilon_i$ vanish. Bracketing the remaining equality with each $x_i$ shows that the coefficients at the $d_i$ agree as well. The final coefficients at $t$ must agree. This proves the bound for arbitrary Lie rings.

### Construction

Take $U=\mathbb F_2^3$ and $W=\bigwedge^2 U$ in the ordered basis $e_2\wedge e_3,e_3\wedge e_1,e_1\wedge e_2$. Let $K$ act on the three coordinates of $W$ by $(p_1,p_2,p_3)\mapsto(p_3,p_1,p_2)$. Use the ordinary dot product of coordinate triples in the indicated bases. On $U\oplus W\oplus\mathbb F_2$ define
$$
 [(u,p,s),(v,q,t)]=(0,u\wedge v,u\cdot Kq+v\cdot Kp).
$$
The bracket is alternating and bilinear. The Jacobi sum on three vectors in $U$ is the alternating trilinear form with value $\operatorname{tr} K=0$ on the basis triple. A triple involving an element of $W\oplus\mathbb F_2$ gives zero directly. The center is the last line since $K$ is invertible.

Set $P(u)=(u_2u_3,u_3u_1,u_1u_2)$, so $P(u+v)=P(u)+P(v)+u\wedge v$. Define $H:W\to\mathbb F_2$ by
$$
 H(u\wedge v)=u\cdot P(v)+v\cdot P(u).
$$
Every bivector in three dimensions is decomposable. The expression is zero on dependent pairs. For a nonzero bivector the presenting pairs are the ordered bases of its plane. Swapping the two vectors or replacing $v$ by $v+u$ leaves the expression unchanged, since $u\cdot(u\wedge v)=0$. These moves generate all basis changes over $\mathbb F_2$.

Now put
$$
 \varphi(u,p,s)=
 \big(u,\ p+K^{-1}P(u),\ s+\mathbf 1_{\{u=0\}}H(p)\big).
$$
This is an involution, since for fixed $u$ it changes only $p$ when $u\ne0$ and only $s$ when $u=0$. In a bracket of two images the correction in the last coordinate is exactly $H(u\wedge v)$, so the bracket is preserved. The middle component of the defect on $(u,0,0),(v,0,0)$ is $K^{-1}(u\wedge v)$, which is noncentral for independent $u,v$.

Run `python3 check_order_128.py` in this directory with assertions enabled to reproduce the [exhaustive check](check_order_128.py). The script checks biadditivity and Jacobi on all 2,097,152 ordered triples. Among the 16,384 ordered pairs it verifies bracket preservation in every case and finds 10,752 noncentral defects.
