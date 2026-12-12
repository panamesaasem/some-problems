# Finite-field generation without a uniform word bound

Alexander Borisov, Ofer Gabber and Adrian Vasiu ask in [§32.7, p. 190 of *Infinite transitivity of tame groups of automorphisms of affine spaces*](https://arxiv.org/pdf/2609.00391v2#page=190) whether the following implication holds. Suppose that three linear algebraic groups act faithfully on a reduced finite-type scheme $X$ over a finite field $K$. Write $G_i(E)$ for their images in the permutation group of $X(E)$. If

$$
G_3(E)\subseteq \langle G_1(E),G_2(E)\rangle
$$

for every finite extension $E/K$, must there be one $\ell$ such that $G_3(E)\subseteq (G_1(E)G_2(E))^\ell$ for all these extensions?

**The answer is negative.** Write $K=\mathbb F_q$, $E=\mathbb F_{q^r}$ and $Q=q^r$. Count pairs of factors, allowing identities, and compose from right to left.

* On $\mathbb A^3$ over every finite field, two copies of $\mathbb G_a^2$ generate each nonidentity element of a third group $\mathbb G_a$ in exactly $4q^{r-1}-2$ pairs on $E$-points.
* On $\mathbb A^2$ for $q>2$, three copies of $\mathbb G_a$ suffice. The first two generate $\mathrm{SL}_{2r}(K)$ on the underlying $K$-space of $E^2$. Each nonidentity element of the third needs at least $r$ pairs.
* Section 3 computes the group of permutations for any nonzero additive map in place of the Frobenius in the first plane shear, with one small exception computed separately. It also gives three one-parameter groups on the plane over $\mathbb F_2$ by using fourth powers. Section 4 gives a finite test for generation over all extensions when the first and third upper entries are additive polynomials. A uniform bound in this family exists exactly when the two polynomials are proportional.

All the group actions in Sections 1 and 2 are elementary polynomial shears. They are faithful even as group functors, since their parameters can be recovered from polynomial coefficients. They also act faithfully on the points of each indicated finite field, as one sees by testing coordinates equal to zero and one.

## 1. An exact length on affine three-space

Use coordinates $(x,y,z)$ and fix $x$ throughout. On the column $(y,z)^{\mathsf T}$ take

$$
\begin{aligned}
G_1&:\ (y,z)\longmapsto (y+a x^q z+b,z),\\
G_2&:\ (y,z)\longmapsto (y,z+c y+d),\\
G_3&:\ (y,z)\longmapsto (y+e x,z).
\end{aligned}
$$

The parameters in each row add under composition. Put $t=x^q$. On $E$-points, $t$ runs through $E$ and $x=t^{q^{r-1}}$. Thus we need to synthesize a translation by a monomial in $t$. As polynomial maps the first two actions can only produce coefficients in $E[x^q]$, which already explains why equality on points matters.

For the length computation write

$$
U(s)=\begin{pmatrix}1&s\\0&1\end{pmatrix},
\qquad L(s)=\begin{pmatrix}1&0\\s&1\end{pmatrix}
$$

and let $e_1,e_2$ be the standard columns. Write the translation by $v$ as $\tau_v$.

### Polynomial length

Work first over $k[t]$ for any field $k$, using the two groups of affine transformations with respective linear parts $U(at),L(c)$ and translation parts $b e_1,d e_2$, with parameters in $k$.

**Lemma 1.** If $f\in k[t]$ has degree $D\ge1$, the least number of pairs for $\tau_{f e_1}$ is $4D-2$.

**Upper bound.** Put $n=D-1$, $H=L(1)U(t)$. The second coordinate of $H^j e_2$ is monic of degree $j$. Indeed $H$ has trace $2+t$ and determinant one, so these coordinates satisfy $s_{j+2}=(2+t)s_{j+1}-s_j$, with $s_0=1$, $s_1=1+t$. Choose $\lambda_0,\ldots,\lambda_n\in k$ so that

$$
\sum_{j=0}^n\lambda_j s_j=\frac{f(t)-f(0)}{t}.
$$

With $T_j=\tau_{\lambda_j e_2}$ the product

$$
B=T_0 H T_1 H \cdots H T_n H^{-n}
 =\prod_{j=0}^n H^j T_j H^{-j}
$$

is a translation whose second coordinate is the displayed quotient. For $n=0$ take $B=T_0$. Expanding $H$ and merging adjacent factors of the second group gives a word starting and ending in the second group with $2n$ first-group factors and $2n+1$ second-group factors. Identity slots may be retained. Consequently

$$
\tau_{f(0)e_1}\,U(t)B U(-t)B^{-1}=\tau_{f e_1}
$$

uses $4n+2=4D-2$ pairs, since the initial translation merges with $U(t)$.

**Two degree observations.** Give a vector or matrix the maximum degree of its entries, and assign degree $-\infty$ to zero.

1. For a word with $\ell$ first-group slots and identity linear part, its translation vector has degree at most $\lfloor\ell/2\rfloor$. Indeed, each contribution is a constant column multiplied by the linear prefix $P$ to its left. If this prefix has $i$ first-group slots, then $\deg P\le i$. It also equals the inverse of the remaining linear product, so $\deg P\le\ell-i$. This argument works in any order of the slots.
2. For any product $P$ of the linear generators, the top row has degree at most one more than the bottom row. To see this, merge consecutive factors of the same kind and delete identities. Build the resulting alternating product from the right, starting with the identity. Left multiplication by a nontrivial $U(at)$ gives top degree one greater than bottom degree when the preceding two degrees are equal. A nontrivial $L(c)$ then brings the bottom degree up to the top degree. An initial $L(c)$ on the identity leaves both degrees zero. In particular the coefficient of degree $j$ in the top left entry of a product $U(a_1t)L(c_1)\cdots U(a_jt)L(c_j)$ with all parameters nonzero is $\prod_i a_i c_i$, while the bottom right degree is at most $j-1$. Indeed the degree-$j$ matrix coefficient is the product of the degree-one coefficients of the $j$ pairs, each with first row $(a_i c_i,a_i)$ and zero second row.

**Lower bound.** Let a word $W$ represent $\tau_{f e_1}$. In its translation sum some linear prefix $P$ must have top row of degree at least $D$. Its bottom row has degree at least $D-1$, hence so does $P^{-1}e_1$ by the determinant-one formula. Write $W=AB$ where $A$ has linear part $P$. The cyclically shifted word

$$
BA=A^{-1}WA=\tau_{f P^{-1}e_1}
$$

has the same number of first-group slots and translation degree at least $2D-1$. Observation 1 gives $\ell\ge 4D-2$. This proves Lemma 1.

### Passing to permutations

**Lemma 2.** Over $E$, a word with $\ell<2Q$ pairs whose linear part is the identity for every $t\in E$ has polynomial linear part $I$. Its translation vector then has degree $<Q$.

**Proof.** Write the linear part $P=I+(t^Q-t)C$ for a polynomial matrix $C$. Since $\det P=1$,

$$
\operatorname{tr} P-2=-(t^Q-t)^2\det C.
$$

The left side has degree at most $\ell$, so $\operatorname{tr}P=2$ identically. Reduce the linear word by merging consecutive factors of the same type and deleting identities. Conjugate cyclically and repeat whenever its ends have the same type. This process preserves trace and the condition of evaluating to the identity everywhere. If at least two factors remain, a cyclic shift puts the word in the last form in observation 2, whose trace has positive degree. A single nonidentity factor fails the identity test at $t=1$. Thus only the empty product is possible. The translation bound follows from observation 1. $\square$

**Conclusion.** With $e\ne0$, set $f=e t^{q^{r-1}}$. Its degree $D=Q/q$ satisfies $4D-2<2Q$ even when $q=2$. Lemma 1 gives the asserted word on points. Any shorter word agreeing on points has the same linear and translation parts at each $t\in E$, by testing $(y,z)=0,e_1,e_2$. By Lemma 2 and uniqueness of interpolation in degree $<Q$, it would already be the polynomial translation $\tau_{f e_1}$. Lemma 1 rules this out. The same proof gives the exact answer $4D-2$ for every translation $\tau_{f e_1}$ with $1\le D=\deg f\le Q/2$ on the $t$-fibres.

## 2. Three one-parameter groups on the plane

Take the actions

$$
G_1:\ (x,y)\mapsto(x+a y^q,y),\qquad
G_2:\ (x,y)\mapsto(x,y+b x),\qquad
G_3:\ (x,y)\mapsto(x+c y,y).
$$

For $q>2$ the permutation group $\Gamma$ generated by the first two on $E^2$ is exactly $\mathrm{SL}_K(E\oplus E)$. We give an elementary proof, including when the characteristic divides $r$.

First, the lower bound is independent of generation. A product of $\ell$ pairs has total degree at most $q^\ell$. If $\ell<r$, agreement with the third action on $E^2$ would imply polynomial equality by interpolation in each variable. The differential at zero of every such product is lower unitriangular. This is impossible for $c\ne0$.

### Extracting a trace map

Put $p=\operatorname{char}K$. In the ring $R=K[t]/(t^r-1)$ consider

$$
\mathcal H=\langle U(at),L(b)\mid a,b\in K\rangle\ \subseteq\ \mathrm{SL}_2(R),
\qquad S=1+t+\cdots+t^{r-1}.
$$

**Lemma 3.** For $q>2$ the group $\mathcal H$ contains $U(\lambda S)$ for some $\lambda\in K^\times$.

**Proof.** Write $r=h m$ with $h$ a power of $p$ and $p\nmid m$. Then $t^r-1=(t^m-1)^h$. We work separately modulo $(t-\alpha)^h$ for the distinct $m$-th roots of unity $\alpha$ in an algebraic closure. These reductions detect equality, by the Chinese remainder theorem. At $\alpha=1$ write $w=t-1$. The element $S$ vanishes in every other factor and equals $m^h w^{h-1}$ in the factor at $1$.

Choose $A\in\mathcal H$ so that $A(1)$ is a nonscalar matrix with repeated eigenvalue $\epsilon\in\{1,-1\}$, and $A(\alpha)$ has distinct eigenvalues at every other root.

* For odd $p$, take $A=U(t)L(-4)$. Its trace is $2-4t$, with $(\operatorname{tr}A/2)^2-1=4t(t-1)$. Here $\epsilon=-1$.
* For $p=2$, choose $a\in K\setminus\{0,1\}$ and $b=a/(a+1)$. Take $A=U(at)L(a)U(bt)L(b)$. Its trace is $(a+b)^2t+(ab)^2t^2=(ab)^2t(t+1)$, since $a+b=ab$. The matrix $A(1)$ differs from $I$ because $U(b)L(b)$ and $(U(a)L(a))^{-1}$ have distinct bottom right entries $1$ and $1+a^2$. Here $\epsilon=1$.

Choose a positive integer $M$ prime to $p$ divisible by the orders of $\epsilon$ and of all $A(\alpha)$ for $\alpha\ne1$. Such an $M$ exists since the latter matrices are diagonalizable over finite fields. Then

$$
B=A^{hM}
$$

is the identity in every factor except possibly the factor at $1$. Indeed $A^M=I+C$ with $C$ divisible by $t-\alpha$ there, and $(I+C)^h=I+C^h=I$.

Evaluation of $\mathcal H$ at $1$ gives all of $\mathrm{SL}_2(K)$ by elementary row operations. Conjugating $A$ and $B$ simultaneously by an element of $\mathcal H$, we may assume $A(1)=\epsilon I+u E_{12}$ for $u\ne0$, where $E_{ij}$ denotes a matrix unit. Indeed the nilpotent part has image equal to its kernel and one can choose a basis of determinant one with first vector on this line. All computations that follow take place modulo $w^h$ at $1$. Every product of conjugates of $B$ and their inverses remains the identity elsewhere.

If $h=1$, then $B(1)=I+M\epsilon^{M-1}u E_{12}$, which gives the claim.

For odd $p$ and $h>1$, put $j=(h-1)/2$ and $s=\operatorname{tr}A/2$. Cayley–Hamilton gives $(A-sI)^2=4t(t-1)I$, whence

$$
A^h=s^h I+(4tw)^j(A-sI).
$$

Here $s^h=-1$ modulo $w^h$. Thus $B\equiv I+v w^j E_{12}\pmod{w^{j+1}}$ for some $v\ne0$, since $M$ is prime to $p$. Choose $P\in\mathcal H$ evaluating to $\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$ at $1$. With $[g,k]=gkg^{-1}k^{-1}$ we obtain

$$
C=[B,PBP^{-1}]=I-v^2 w^{h-1}(E_{11}-E_{22}).
$$

Indeed the first possible term is the matrix bracket at order $2j=h-1$, and all higher terms vanish. Now $[U(t),C]$ is $I+2v^2 w^{h-1}E_{12}$, as desired.

For $p=2$ and $h>1$, let $s=\operatorname{tr}A$. Squaring repeatedly from $A^2=sA+I$ gives $A^h=c_0 I+s^{h-1} A$ for a scalar $c_0$ with $c_0(1)=1$. Since $s$ has a simple zero at $1$, raising to the odd power $M$ gives

$$
B=c_1 I+v w^{h-1} E_{12},\qquad c_1(1)=1,\qquad v\ne0.
$$

Choose $P\in\mathcal H$ with $P(1)=\operatorname{diag}(d,d^{-1})$ for $d\in K^\times$ with $d^2\ne1$. Then $[P,B]=I+(d^2-1)v w^{h-1}E_{12}$. This proves the claim in all cases, since $S$ is supported at $1$ with the nonzero coefficient computed above. $\square$

### From the trace to the whole special linear group

Evaluate $t$ at the $K$-linear operator $F:y\mapsto y^q$ on $E$. This defines a ring map $R\to\operatorname{End}_K(E)$ since $F^r=1$. The evaluated generators of $\mathcal H$ belong to $\Gamma$, and Lemma 3 produces the upper shear with entry $\lambda\operatorname{Tr}_{E/K}$.

Every diagonal scaling $(x,y)\mapsto(u x,v y)$ for $u,v\in E^\times$ normalizes $\Gamma$. Indeed it rescales the first parameter by $u/v^q$ and the second by $v/u$. Hence $\Gamma$ contains upper shears with all entries

$$
y\longmapsto a\operatorname{Tr}_{E/K}(b y),\qquad a,b\in E.
$$

These span $\operatorname{End}_K(E)$. The trace is a nonzero polynomial function of degree $q^{r-1}<Q$, so the map $b\mapsto\operatorname{Tr}_{E/K}(b\,\cdot)$ is injective and gives the full dual space by dimension. Upper shears add their entries. In particular $U(1)$ is available, so $U(1)L(-1)U(1)$ exchanges the two blocks up to sign and gives all lower shears as well.

Fix a $K$-basis of $E$. We now have all elementary matrices between the two blocks. For distinct indices $i,j$ within one block, commutation through an index $k$ of the other block gives

$$
[I+a E_{ik},I+E_{kj}]=I+a E_{ij}.
$$

Thus $\Gamma$ contains $\mathrm{SL}_{2r}(K)$ by elementary elimination. The reverse inclusion holds since both types of generator are block unitriangular. This proves the plane assertion.

The proof also works with any generator $\sigma$ of $\operatorname{Gal}(E/K)$ in place of $F$ in the first shear. In fact $\sum_{i=0}^{r-1}\sigma^i$ is still the field trace and the same diagonal scalings normalize the two groups.

## 3. Two shear groups for an arbitrary additive map

Let $E$ be a finite field of characteristic $p$. Take any nonzero additive map $T:E\to E$ and put

$$
k=\{\lambda\in E:T(\lambda y)=\lambda T(y)\text{ for all }y\in E\},
\qquad W=\ker T,\qquad V=E\oplus E.
$$

Thus $k$ is a subfield, since the nonzero scalars commuting with $T$ are closed under inversion and all commuting scalars form a subring. View $W$ in the second summand of $V$. Let $H$ be generated by

$$
u_a(x,y)=(x+aT(y),y),\qquad l_b(x,y)=(x,y+b x),\qquad a,b\in E.
$$

**Theorem 4.** Except when $E=\mathbb F_4$ and $T(y)=c y^2$ with $c\ne0$, one has

$$
H=\{g\in\mathrm{SL}_k(V):g|_W=\operatorname{id}_W\}.
$$

In the exception $H$ has order $2520$ and does not contain $(x,y)\mapsto(x+y,y)$.

**Proof.** The inclusion from left to right follows from the block matrices. If $T$ is multiplication by a scalar, $k=E$ and elementary elimination proves equality. Henceforth assume $T$ is nonscalar. Set $n=[E:\mathbb F_p]\ge2$, $d=\operatorname{rank}_{\mathbb F_p}T$ and $Y=E/W$. Write $\pi:E\to Y$ for the quotient map and $J:Y\to E$ for the injection with $J\pi=T$.

### The induced group

Let $\bar H$ act on $\bar V=V/W=E\oplus Y$. We first prove $\bar H=\mathrm{SL}_k(\bar V)$ outside the stated exception.

If $d=1$, then $k=\mathbb F_p$. The upper entries $aJ$ run over all linear maps $Y\to E$. The lower entries $x\mapsto\pi(bx)$ run over all linear maps $E\to Y$, by injectivity in $b$ and equality of dimensions. The elementary matrix argument of Section 2 applies.

If $n=d=2$ and $p=2$, the six invertible additive maps of $\mathbb F_4$ are the three nonzero scalar multiplications and the three nonzero scalar multiples of squaring. This follows by counting and the fact that the six maps are distinct. All three nonscalar cases give exactly the same sets of generators. The finite enumeration in [check.py](check.py) gives the exceptional assertion. For clarity, one can reproduce it by taking $\omega^2=\omega+1$, starting with the identity permutation on the sixteen ordered pairs and repeatedly adjoining right products with $u_1,u_\omega,l_1,l_\omega$ until no new permutations occur. The generators are involutions and their parameters span the two additive groups. This checks the entire group.

In the remaining cases let $D$ consist of $(x,\bar y)\mapsto(sx,\bar y)$ for $s\in E^\times$ and put $G=\langle D,\bar H\rangle$. These scalings multiply the two parameters by $s$ and $s^{-1}$ respectively. Thus $\bar H$ is normal in $G$ and

$$
G'=\bar H,
$$

since $D$ is abelian and taking commutators with any fixed $s\ne1$ produces both full parameter groups. The group is transitive on $\bar V\setminus\{0\}$. With a nonzero second coordinate one can set the first to any value, and with a nonzero first coordinate one can set the second to any value.

The commuting ring on the prime-field space is

$$
\operatorname{End}_{\bar H}(\bar V)=k.
$$

Indeed the two common fixed spaces of the respective shear groups are the two summands. A commuting endomorphism therefore has blocks $P,R$ on $E,Y$ with $R\pi(bx)=\pi(bP(x))$. Taking $x=1$ gives $R\pi(b)=\pi(b\lambda)$ for $\lambda=P(1)$. Now $\pi(b(P(x)-\lambda x))=0$ for every $b$, so $P(x)=\lambda x$. The upper shears give $T(\lambda y)=\lambda T(y)$, proving the claim in both directions.

We next show that $\bar H$ preserves no nondegenerate alternating form over $\mathbb F_p$. For such a form, both summands would be totally isotropic. Indeed the fixed summand of each family is orthogonal to the images of all its differences from the identity, which together span that summand. Nondegeneracy forces $d=n$. In this case $W=0$ and the pairing between the summands is a perfect bilinear map $\beta:E\times E\to\mathbb F_p$. The lower shears give $\beta(x,bx')=\beta(x',bx)$. Putting $x'=1$ yields $\beta(x,y)=\lambda_0(xy)$ for a nonzero linear functional $\lambda_0$. The upper shears then give

$$
\lambda_0\bigl(a(T(y)y'-T(y')y)\bigr)=0
\qquad\text{for all }a,y,y'\in E.
$$

This forces $T(y)=T(1)y$, a contradiction.

### Use of the classification

We use [Hering's classification](https://doi.org/10.1016/0021-8693(85)90179-6) in the form of [Liebeck, Appendix 1, pp. 512–514](https://doi.org/10.1112/plms/s3-54.3.477), also stated in [Liebeck–Praeger–Saxl, Lemma 3.1](https://www.ma.imperial.ac.uk/~mwl/REGFINAL.PDF#page=16) for transitivity on lines. Transitivity on nonzero vectors implies that hypothesis. For the precise orders of the sporadic groups we use [Sambale, *Blocks of Finite Groups and Their Invariants*, Theorem 15.1 and Table 15.1, pp. 197–198](https://brauersuzuki.github.io/pdfs/lnm.pdf).

Here the prime-field dimension is $n+d\ge4$. The sporadic case in dimension four over $\mathbb F_2$ was treated above. The sporadic orders for dimensions four and six over $\mathbb F_3$ divide $3840$ and $2184$, respectively. Neither is divisible by nine, whereas in characteristic three the upper parameter group in $\bar H$ has order $3^n$ with $n\ge2$. No other sporadic cases apply. The semilinear group of dimension one has abelian derived subgroup, whereas opposite shears in $\bar H$ do not commute. Thus $G$ has a nonabelian normal subgroup $N$ of one of the following types, in the natural representation over a finite extension of $\mathbb F_p$.

* The special linear group.
* The symplectic group.
* The derived group of $G_2$ on the six-dimensional module in characteristic two.

In the last two cases $N$ preserves a nondegenerate alternating form over the extension field, using $G_2(s)'\le\mathrm{Sp}_6(s)$ for even $s$ as in Liebeck's Appendix 1, p. 513. Composing with the field trace gives one over $\mathbb F_p$ as well, since pairing with any nonzero vector takes all values in the extension field.

We explain why this would force such a form for $\bar H$. First $N$ acts irreducibly over $\mathbb F_p$. Indeed, by normality and transitivity, all spans $\langle Nv\rangle_{\mathbb F_p}$ for $v\ne0$ have the same dimension, so each is simple. If two distinct such submodules $A,B$ exist then $A\cap B=0$. For every nonzero $v\in A,w\in B$, the span of $N(v+w)$ projects isomorphically to both $A$ and $B$. Thus there exists an $N$-isomorphism $A\to B$ sending $v$ to $w$. Composing with a fixed inverse shows that $\operatorname{End}_N(A)^\times$ is transitive on $A\setminus\{0\}$. By Schur's lemma and the finite division ring theorem, $A$ is one-dimensional over this endomorphism field. Hence $N$ acts through an abelian group on $A$. The same holds for each such submodule, which together span $\bar V$, contradicting noncommutativity of $N$.

Consequently $\Delta=\operatorname{End}_N(\bar V)$ is a finite field. Since $G$ normalizes it and its automorphism group is abelian, $G'=\bar H$ centralizes it. The space of $N$-invariant bilinear forms, if nonzero, is one-dimensional over $\Delta$ by identifying $\bar V$ with its dual via any one nonzero invariant form. The action of $\bar H$ on this space by change of variables is $\Delta$-linear, with scalars acting on the first input. It is trivial since $\bar H$ is generated by elements of order $p$ and $|\Delta^\times|$ is prime to $p$. This contradicts the preceding exclusion of invariant alternating forms in the symplectic and $G_2$ cases.

It follows that $N=\mathrm{SL}_{k_0}(\bar V)$ for some field of scalars $k_0$. This group is perfect. For dimension at least three use elementary commutators, and in dimension two use conjugation by $\operatorname{diag}(c,c^{-1})$ with $c^2\ne1$, available since then $|k_0|\ge4$. Thus $N\subseteq G'=\bar H$. Its centralizer ring is precisely $k_0$, as is seen by commuting with all elementary matrices, first with entry $1$ and then with arbitrary entries. We conclude that

$$
k=\operatorname{End}_{\bar H}(\bar V)
\subseteq\Delta=k_0\subseteq\operatorname{End}_{\bar H}(\bar V)=k.
$$

So $\bar H=\mathrm{SL}_k(\bar V)$.

### Lifting through the fixed subspace

Suppose now that $W\ne0$. The kernel of the action of the full pointwise stabilizer on $\bar V$ identifies with the additive group of $\operatorname{Hom}_k(\bar V,W)$ via $f\mapsto(v\mapsto v+f(\bar v))$. Let $M$ be the subgroup obtained from $H$ in this kernel. It is stable under precomposition by every element of $\mathrm{SL}_k(\bar V)$.

The induced transformations $\bar u_1,\bar l_1$ are conjugate in $\mathrm{SL}_k(\bar V)$. Their differences from the identity have square zero and equal rank $\dim_k Y$, so their Jordan types agree. There is a block of size one since $\dim_k E>\dim_k Y$. Rescaling one such block in the centralizer adjusts the conjugator to determinant one. Lift this conjugator to $h\in H$ with $\bar h\bar u_1\bar h^{-1}=\bar l_1$.

The transformation $u_1$ fixes every lift of every vector fixed by $\bar u_1$, by injectivity of $J$. Therefore $h u_1h^{-1}$ fixes every lift of every vector fixed by $\bar l_1$. In particular it fixes $(w,0)$ for all $w\in W$. Thus $l_1(h u_1h^{-1})^{-1}$ belongs to the kernel and sends $(w,0)$ to $(w,w)$. The corresponding $f\in M$ maps onto $W$.

In any basis of $\bar V$, subtracting $f$ from $f\circ(I+cE_{ij})$ for $i\ne j$ produces a map with just the $j$-th column equal to $c$ times the $i$-th column of $f$. Signed permutations of determinant one move this column to any position up to sign. Since the columns of $f$ span $W$, addition gives $M=\operatorname{Hom}_k(\bar V,W)$. This proves the theorem. $\square$

### A plane example over the two-element field

For $K=\mathbb F_2$ replace $y^q$ in Section 2 by $y^4$. On any finite extension $E$ the additive map $T(y)=y^4$ is invertible. Even for $E=\mathbb F_4$ it is outside the exception, since there it is the identity. Theorem 4 puts every ordinary upper shear $(x,y)\mapsto(x+c y,y)$ in the generated permutation group. The degree and differential argument now gives $\ell\ge\lceil r/2\rceil$ for $c\ne0$. Thus over every finite base field the question has a negative answer on the plane with three copies of $\mathbb G_a$.

## 4. A finite test for all extensions

Fix $K=\mathbb F_{p^s}$ and two nonzero additive polynomials

$$
T(Y)=\sum_{i\in I}a_i Y^{p^i},\qquad
S(Y)=\sum_{j\in J}b_j Y^{p^j}
$$

over $K$, with all displayed coefficients nonzero and exponents indexed by nonnegative integers. Take the plane actions $u_a,l_b$ of Section 3 and the third action $(x,y)\mapsto(x+cS(y),y)$. We consider their permutation images, which may be trivial on some small fields. The algebraic actions are faithful.

**Corollary 5.** Suppose $h=\max I>0$ and let $g=\gcd\{i\in I:i>0\}$. The first two groups generate the third on points over every finite extension of $K$ if and only if all three conditions hold.

1. The squarefree product of the distinct monic irreducible factors of $T$ divides $S$ in $K[Y]$.
2. Every $j\in J$ is divisible by $g$.
3. Test the fields $E=\mathbb F_{p^n}$ for all positive multiples $n$ of $s$ with $n\le h$. Include $\mathbb F_4$ whenever it contains $K$. Write $T_E,S_E$ for the induced functions.
   * If $T_E=0$, require $S_E=0$.
   * In the exceptional squaring case of Theorem 4, require $S_E$ to be an $E$-scalar multiple of $T_E$.
   * In all other cases require $S_E$ to be linear over the field $k$ of Theorem 4 for $T_E$.

For any $T$, including $h=0$, a uniform bound as in §32.7 exists exactly when $S=c_0 T$ as polynomials with $c_0\in K$. In that case one pair suffices. For $h=0$ the generation condition on every finite extension is already equivalent to this polynomial identity.

**Proof.** On a fixed $E$ with $T_E\ne0$, outside the exceptional case, Theorem 4 says precisely that $S_E$ must vanish on $\ker T_E$ and be $k$-linear. These conditions also suffice for all multiples $cS_E$. In the exceptional case the upper entries of shears in $H$ form an $E$-vector space, by addition and conjugation by $(x,y)\mapsto(s'x,y)$ for $s'\in E^\times$. It contains the line $E T_E$ and cannot have dimension two or more, since $16$ does not divide $2520$. This proves the claimed small-field tests. If $T_E=0$, only the lower shear group remains.

The kernel condition over all finite extensions means exactly that every root of $T$ in the algebraic closure is a root of $S$. This gives condition 1, including inseparable polynomials. For $n>h$ we have

$$
k(E,T_E)=\mathbb F_{p^{\gcd(n,g)}}.
$$

Indeed $T$ has degree less than $|E|$, so commutation with multiplication by $\lambda$ forces $\lambda^{p^i}=\lambda$ for every $i\in I$ by coefficient comparison. Taking $n$ arbitrarily large divisible by both $s$ and $g$ and larger than $\max J$, the same argument for $S$ forces condition 2. Conversely condition 2 ensures $k(E,T_E)$-linearity for every $n>h$. This proves the equivalence. If $h=0$, the group on $E^2$ is the ordinary $\mathrm{SL}_2(E)$, so interpolation over large fields forces $S$ to be linear as well.

For the uniform bound assume $h>0$. Over any extension field, a polynomial upper shear in the group generated by $u_a,l_b$ must itself be one of the $u_a$. To see this, merge successive factors of the same kind and remove identities. Apply the remaining alternating word from the right. If the first lower shear encountered acts on the original coordinates, it changes $y$ to $y+b x$. If it follows an upper shear, it changes $y$ to a polynomial of degree $\deg T>1$ and both coordinates now have that degree. In either case every subsequent upper shear raises the first degree strictly above the second, and every subsequent lower shear raises the second to match it. Thus the presence of any lower shear prevents the final second coordinate from being $y$.

On $E=\mathbb F_{p^n}$ with $n>\max J$, a product of $\ell$ pairs with $h\ell<n$ has degree at most $p^{h\ell}<|E|$. If it realizes the shear with entry $S_E$, interpolation gives polynomial equality. The preceding argument then gives $S=c_0T$, with the scalar in $K$ by comparison of any nonzero coefficient. Conversely such a multiple is realized by one first-group factor. In particular, when generation holds but the polynomials are not proportional, the length for $S_E$ is at least $\lceil n/h\rceil$ once $n>\max J$. $\square$

**Why the small fields matter.** Over $K=\mathbb F_3$ take $T=Y+Y^3-Y^{27}$ and $S=T^3$. Conditions 1 and 2 hold. On $\mathbb F_9$ we have $T_E(y)=y$ and $S_E(y)=y^3$. The generated group is $\mathrm{SL}_2(\mathbb F_9)$, which misses the third shear with parameter one.

## Scope and reproducibility

These are statements about permutations on rational points, as in the [original question](https://arxiv.org/abs/2609.00391v2). In the counterexamples, nonidentity elements of the third group lie outside the subgroup generated as polynomial automorphisms, even over an algebraic closure. Section 1 computes the minimum length. For the plane examples we obtain lower bounds. The finite test concerns the three specified shear groups.

Run [check.py](check.py) with Python 3.10 or later and no additional packages. The script enumerates all fifteen nonzero additive maps on $\mathbb F_4$, checks the minimum of six pairs in Section 1 over $\mathbb F_4/\mathbb F_2$ by splitting words in half, and verifies the extraction in Lemma 3 for $q=3,4,5$ and $1\le r\le16$. It also checks Theorem 4 on all $73$ classes of nonzero additive maps on $\mathbb F_8$ up to scalar multiplication. For this check the script successively takes orbits of basis vectors, retaining a subset of Schreier generators at each step. The product of orbit sizes is a lower bound for the group order by orbit–stabilizer. It reaches the order of the pointwise stabilizer in each case. Only the exceptional case of Theorem 4 uses enumeration in the proof. Neither the classification nor any computation is needed for Sections 1 and 2.

Run [check_length.py](check_length.py) with Python 3 for an independent calculation over $\mathbb F_4/\mathbb F_2$. It compares linear parts of half-words on all four fibers and solves for the translation parameters by elimination. It excludes five pairs and verifies six for $e=1$.
