# Negative tangent weights and ordinary products of apolar relations

Use the perfect differential pairing $S_d\times P_d\to k$ between polynomials in $x_1,\ldots,x_n$ and in $y_1,\ldots,y_n$ over an algebraically closed field of characteristic zero. Let $F\in P_j$ be homogeneous, $I=\operatorname{Ann}(F)$ and $A=S/I$. For a general odd-degree form, Problem XVIII asks whether the negative tangent space has dimension $n$ when $n\ge6$, or $n=5$ and $j\ge5$, or $n=4$ and $j\ge15$, with $(7,3)$ excluded. The survey records the cubic case and computations at particular pairs. [Jelisiejew, §2.4](https://arxiv.org/html/2307.08777v2#S2.SS4).

## The grading shift and translations

The tangent space of the embedded Hilbert scheme is $\operatorname{Hom}_S(I,A)$. Since $I$ acts by zero on $A$, this is $\operatorname{Hom}_A(I/I^2,A)$. Let $\lambda:A\to k$ evaluate degree $j$ on $F$ and kill the other degrees. The pairing $\lambda(ab)$ is perfect: a nonzero homogeneous operator on $F$ leaves a nonzero polynomial, detectable by further differentiation. For any finite graded $A$-module $N$ this yields

$$\operatorname{Hom}_A(N,A)_t\simeq (N_{j-t})^*.$$

Indeed, for a functional $\ell$ on $N_{j-t}$ extended by zero, set $\lambda(a\phi(v))=\ell(av)$ for every $a$. Perfectness determines $\phi(v)$ uniquely, and associativity and degrees give $A$-linearity and the indicated shift. Since $I_{j+r}=S_{j+r}$ when $r>0$, this gives $\dim T_{-r}=\dim S_{j+r}/(I^2)_{j+r}$ for *every* negative weight. [Szafarczyk, Proposition 2.12](https://arxiv.org/abs/2206.03732).

Translation in the $i$th direction is the degree-$-1$ map $p\mapsto \partial p/\partial x_i\bmod I$ on $I$. It is $S$-linear modulo $I$ by the product rule. In the perfect pairing it corresponds to $y_iF$. The polynomials $y_iF$ are independent, so the degree-$-1$ orthogonal always contains the $n$-plane $P_1F$.

## The exact first prolongation of $P_1F$

Write $R=\operatorname{rad}(F)$ for the product of the distinct irreducible factors and $r=\deg R$. Then

$$\{G\in P_{j+2}:\partial_iG\in P_1F\text{ for all }i\}=F R P_{2-r},$$

with $P_m=0$ for negative $m$. Euler's formula first gives $G=QF$ for a quadratic $Q$. Its partials have the required form exactly when $F\mid Q\partial_iF$ for all $i$. For a factor $f^v\parallel F$ choose an $i$ with $\partial_i f\ne0$. Since $\partial_if$ has smaller degree and characteristic is zero, the order of $\partial_iF$ along $f$ is exactly $v-1$. Thus every such $f$ divides $Q$. Conversely $R\mid Q$ gives all the divisibilities by the product rule. This proves equality.

A concise form has no nonzero linear differential annihilator. A concise odd-degree form in at least three variables has $r>2$: one or two linear factors span at most a two-dimensional space of variables, while a power of an irreducible quadratic has even degree.

## A single rank criterion

Suppose $j=2k+1\ge3$ and $F$ is compressed, meaning $\dim A_i=\min(\dim S_i,\dim S_{j-i})$ for $0\le i\le j$. Then $I_i=0$ for $i\le k$ and $F$ is concise. In degree $j+1$ the ordinary square of $I$ is the space spanned by products of pairs in $I_{k+1}$. In degree $j+2$ it is $I_{k+1}I_{k+2}$. For $n\ge3$ one has

$$\dim T_{<0}=n\quad\Longleftrightarrow\quad (I_{k+1}^2)^\perp=P_1F.$$

For necessity apply the tangent-weight formula and translation inclusion. For sufficiency, any element orthogonal to $(I^2)_{j+2}$ has all its partials orthogonal to $(I^2)_{j+1}$. The exact prolongation just computed is zero. Thus $(I^2)_{j+2}=S_{j+2}$, and then the ideal $I^2$ fills every higher degree. The only negative tangent vectors are translations. This criterion does not require generation of $I$ by its degree-$k+1$ part.

## Two explicit quintics

Run [check_quintics.py](check_quintics.py) with SageMath's Python. It works over $\mathbb F_{1009}$ in five variables and forms $F=QC$ with $Q=\sum y_i^2$. Both cubics $C=\sum y_i^3$ and $C=\sum y_i y_{i+1}^2$ (cyclic indices) yield a middle catalecticant of rank $15$. The ranks of the span of products of two cubic annihilators differ: $169$ and $205$ respectively, in dimension $210$. Thus matching the Hilbert function is insufficient for this computation. These are ranks over the stated finite field. The positive finite cases and the reduction above leave uniform attainment of the first rank for all the indicated $n,j$ unresolved.
