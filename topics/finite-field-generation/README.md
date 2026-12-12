# Finite-field generation without a uniform word bound

Alexander Borisov, Ofer Gabber and Adrian Vasiu ask in [§32.7, p. 190 of *Infinite transitivity of tame groups of automorphisms of affine spaces*](https://arxiv.org/pdf/2609.00391v2#page=190) whether the following implication holds. Suppose that three linear algebraic groups act faithfully on a reduced finite-type scheme $X$ over a finite field $K$. Write $G_i(E)$ for their images in the permutation group of $X(E)$. If

$$
G_3(E)\subseteq \langle G_1(E),G_2(E)\rangle
$$

for every finite extension $E/K$, must there be one $\ell$ such that $G_3(E)\subseteq (G_1(E)G_2(E))^\ell$ for all these extensions?

**The answer is negative.** Write $K=\mathbb F_q$, $E=\mathbb F_{q^r}$ and $Q=q^r$. Count pairs of factors, allowing identities, and compose from right to left.

* On $\mathbb A^3$ over every finite field, two copies of $\mathbb G_a^2$ generate each nonidentity element of a third group $\mathbb G_a$ in exactly $4q^{r-1}-2$ pairs on $E$-points.
* On $\mathbb A^2$ for $q>2$, three copies of $\mathbb G_a$ suffice. The first two generate $\mathrm{SL}_{2r}(K)$ on the underlying $K$-space of $E^2$. Each nonidentity element of the third needs at least $r$ pairs.

All actions below are elementary polynomial shears. They are faithful even as group functors, since their parameters can be recovered from polynomial coefficients. They also act faithfully on the points of each indicated finite field, as one sees by testing coordinates equal to zero and one.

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

and let $e_1,e_2$ be the standard columns. Denote translation by $v$ by $\tau_v$.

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
2. For any product $P$ of the linear generators, the top row has degree at most one more than the bottom row. To see this, merge consecutive factors of the same kind and delete identities. Build the resulting alternating product from the right, starting with the identity. Left multiplication by a nontrivial $U(at)$ gives top degree one greater than bottom degree when the preceding two degrees are equal. A nontrivial $L(c)$ then brings the bottom degree up to the top degree. An initial $L(c)$ on the identity leaves both degrees zero. This also proves that the coefficient of degree $j$ in the top left entry of a product $U(a_1t)L(c_1)\cdots U(a_jt)L(c_j)$ with all parameters nonzero is $\prod_i a_i c_i$, while the bottom right degree is at most $j-1$.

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

## Scope

These are statements about permutations on rational points, as in the [original question](https://arxiv.org/abs/2609.00391v2). In both constructions, the nonidentity elements of the third group lie outside the subgroup generated as polynomial automorphisms, even over an algebraic closure. The first construction computes the minimum length. For the plane example the degree argument only supplies a lower bound.

Run [check_length.py](check_length.py) with Python 3 for an independent calculation over $\mathbb F_4/\mathbb F_2$. It compares linear parts of half-words on all four fibers and solves for the translation parameters by elimination. It excludes five pairs and verifies six for $e=1$.
