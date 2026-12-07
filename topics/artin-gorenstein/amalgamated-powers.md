# Derivations of repeated fibre products

**Working proof.** Let $B$ be a finite local commutative complex algebra and $0\ne I\subseteq\mathfrak m_B$ an ideal. For $r\ge2$ let $A_r\subset B^r$ consist of tuples with common residue modulo $I$. This is an iterated amalgamation in the sense of D'Anna, Finocchiaro and Fontana. [Amalgamated algebras along an ideal](https://arxiv.org/abs/0901.1742).

Put $b=\ell B$, $i=\ell I$, $D=B/I$, and define

$$
W=\operatorname{Hom}_B(I/I^2,B),\qquad
p:W\to\operatorname{Hom}_D(I/I^2,D)
$$

by reduction. Write $h=\operatorname{rank}p$ and $v=\dim\ker p$. Let $k$ be the dimension of the space of derivations $B\to B$ with image in $I$. Write $l$ for the dimension of the space of $d\in\operatorname{Der}B$ such that $d|_I\bmod I\in\operatorname{im}p$. The restriction modulo $I$ is always a $D$-linear function on $I/I^2$ by Leibniz. Then

$$
\ell A_r=b+(r-1)i,\qquad
\dim\operatorname{Der} A_r=l+(r-1)(k+h)+r(r-1)v.
$$

To see this, project the output of a derivation onto coordinate $u$. Its restriction to the diagonal gives $d_u\in\operatorname{Der}B$. The kernel of the projection of the input is a sum of ideals supported at the other coordinates. Each restriction is a $B$-linear map $\phi_{uj}:I/I^2\to B$. Conversely arbitrary such choices define a derivation to the $u$th copy of $B$ by

$$
D_u(a)=d_u(a_u)+\sum_{j\ne u}\phi_{uj}(a_j-a_u).
$$

For the tuple of outputs to have common residue, the reductions of all $d_u$ must agree on diagonal inputs. Evaluating at an input $x\in I$ supported at $j$, the reductions of $\phi_{uj}(x)$ for $u\ne j$ must have one common value $w_j(x)$. The output at $j$ adds the requirement $d_j|_I\bmod I=\sum_{u=1}^r w_u$. These conditions suffice since the diagonal and the coordinate ideals span $A_r$. Choose one $d_u$ in the $l$-dimensional allowed space. The others have $k$ parameters each. Choose $r$ elements $w_u$ of $\operatorname{im}p$ with prescribed sum, giving $(r-1)h$ parameters. Each $\phi_{uj}$ then has $v$ free lifts. This proves the dimension count.

The embedding dimension is $\operatorname{edim}B+(r-1)\dim I/\mathfrak m_BI$, by squaring the maximal ideal in diagonal-plus-coordinate form. It is at least two. The strict part of Christophersen's conjecture on all these algebras is therefore the condition

$$
l-b+(r-1)(k+h-i+rv)\ge0\qquad(r\ge2).
$$

Here $v\ge1$ because every linear map $I/\mathfrak m_BI\to I\cap\operatorname{Soc}B$ lifts to $\ker p$, and both spaces are nonzero. For fixed $B,I$ it suffices to check the integers nearest the minimum of the quadratic on the ray $[2,\infty)$. General positivity remains open in this note.

## A drop in the number of derivations

Take $B=\mathbb C\oplus V\oplus\mathbb Cs$ with $xy=q(x,y)s$ for $x,y\in V$, $s\mathfrak m_B=0$, and $q$ nonsingular in dimension $e\ge3$. Let $I=U\oplus\mathbb Cs$ for a nondegenerate plane $U\subset V$. Since $B$ is Frobenius, every map $I\to B$ extends to a multiplication operator on $B$, hence has image in $I$. Thus $h=0$ and $v=\ell(I/I^2)=2$. In $\operatorname{Der}B$, the linear part is a scalar plus a $q$-skew operator and the component $V\to\mathbb Cs$ is free. Consequently $d_B=e+1+\binom e2$. Preserving $I$ imposes $2(e-2)$ conditions, those of preserving the nondegenerate plane. For a field with image in $I$ the scalar vanishes, and its skew part restricts to a skew operator on $U$ and vanishes on $U^\perp$. This gives $k=e+1$.

At $r=2$ the formula gives $\dim\operatorname{Der} A_2=d_B+9-e$ and $\ell A_2=\ell B+3$. For $e=10$ the length grows from 12 to 15 while the number of derivations decreases from 56 to 55. The loss of $\dim\operatorname{Der}-\ell$ is $e-6$, unbounded as $e$ grows. Both algebras satisfy the numerical conjecture.
