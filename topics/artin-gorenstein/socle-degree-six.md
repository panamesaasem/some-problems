# A dimension bound in socle degree six

**Working proof.** Let $A$ be a local Artin Gorenstein $\mathbb C$-algebra of length $n$, with maximal ideal $\mathfrak m$ and embedding dimension $e$. Set $h_j=\dim\mathfrak m^j/\mathfrak m^{j+1}$. If $\mathfrak m^7=0\ne\mathfrak m^6$, then

$$
\dim\operatorname{Der} A-(n+e-2)\ \ge\
\max\left\{\frac{e(e-5)}2-h_2,\ e\left(h_2-\frac{e^2+17}6\right)\right\}.
$$

In particular the stronger derivation bound holds for every $e\ge9$ in socle degree six. There is no assumption of a grading on $A$.

## Low values of the quadratic layer

Use a minimal presentation $P/K$, with $P$ the power series ring and $\mathfrak p$ its maximal ideal. Every $a\in\ker(d:A\to\Omega_A)$ has a lift $f$ for which each partial derivative belongs to $K$. Indeed, given a lift with differential $\sum b_j\,dg_j$ modulo $K\Omega_P$, subtract $\sum b_j g_j$ for $g_j\in K$. After removing a constant, such a lift starts in degree three since $K\subset\mathfrak p^2$. By Euler's identity its cubic term lies in the degree-three initial ideal of $K$. Thus $\ker d\subset\mathbb C+\mathfrak m^4$.

Perfection of the Frobenius pairing gives $\dim\operatorname{Ann}(\mathfrak m^3)=\dim A/\mathfrak m^3=1+e+h_2$. Since $\mathfrak m^4\mathfrak m^3=0$, this bounds $\dim\mathfrak m^4$. Thus $\kappa:=\dim\ker d\le 2+e+h_2$. Also $\Omega_A/dA$ surjects onto the corresponding quotient for $A/\mathfrak m^2$, which is $\bigwedge^2(\mathfrak m/\mathfrak m^2)$ by Leibniz. The identity
$\dim\operatorname{Der} A=n-\kappa+\dim(\Omega_A/dA)$ now gives the first term.

## High values of the quadratic layer

Put $S=\operatorname{Sym}(\mathfrak m/\mathfrak m^2)$, $I=\operatorname{in}K$ for the lowest-degree initial ideal, and define $H_4$ as the cokernel of the gradient $S_4\to(S_3/I_3)^e$. We first show the following estimate, valid in arbitrary socle degree:

$$
\dim\operatorname{Der} A\ \ge\
n-1+\binom e2+eh_2-\binom{e+2}3+\dim H_4-\dim\mathfrak m^5 .
$$

Write $B=A/\mathfrak m^4$. Take the ordinary gradient $D:P/\mathfrak p^5\to B^e$. Its cokernel is $\Omega_B/dB$. The image contains the $B$-multiples of gradients of relations of $B$ by $b\,dg=d(bg)$ modulo the ideal of $B$. The other gradients give precisely the exact forms. Let $U$ be the space of cubic parts of elements of $\ker D$ after their constants are removed. A nonconstant element of the kernel has no linear or quadratic terms. Among the pure quartics, the kernel has dimension $c_4=\dim\ker(S_4\to (S_3/I_3)^e)$. Thus $\dim\ker D=1+\dim U+c_4$.

For a primitive lift $f=f_3+f_4+\cdots$ of a nonconstant differential constant, contraction with Euler gives $3f_3+4f_4=0$ in $A/\mathfrak m^5$. Hence $f\equiv f_3/4$ in that quotient, and $f_3\in U$ by reducing its lift modulo $\mathfrak p^5$. This yields $\kappa\le1+\dim U+\dim\mathfrak m^5$. In the lower bound for $n-\kappa+\dim\operatorname{coker}D$ the term $\dim U$ cancels. Using $\dim B=1+e+h_2+h_3$ and $c_4=\dim S_4-eh_3+\dim H_4$ gives the displayed estimate.

In socle degree six $\dim\mathfrak m^5=h_5+1$ and $h_5\le e$. Indeed multiplication gives an injection $\mathfrak m^5/\mathfrak m^6\to(\mathfrak m/\mathfrak m^2)^*$ after trivializing the socle $\mathfrak m^6$. Dropping the nonnegative term $\dim H_4$ now gives the second term of the theorem. For $e\ge9$, $e(e-5)/2\ge(e^2+17)/6$ since $2e^2-15e-17>0$. The two ranges cover every $h_2$.

## Remaining cases

The two estimates alone leave intermediate values in smaller embedding dimension. More specialized calculations in socle degree six leave the following ranges for which a uniform proof is still missing in this collection.

| $e$ | Values of $h_2$ requiring further cases |
| --- | --- |
| 4 | 4 |
| 5 | 5, 6 |
| 6 | 6, 7, 8 |
| 7 | 8, 9, 10 |
| 8 | 13 |

This table reports the boundary of further working case analyses. The proof above establishes the two inequalities and their consequence for $e\ge9$. The table does not classify realizable Hilbert functions.

In socle degree five there is a separate working argument for $\dim\operatorname{Der} A\ge n+e-2$ in all embedding dimensions. Its last four-variable cases reduce to comparing the rank of the pairing $(c,\ell)\mapsto\langle c\ell,F_4\rangle$ on cubics $c$ with gradient in $I_2$ and linear forms $\ell$, against the dimension of linear syzygies among the inverse quadratic forms plus two. Here $F_4$ is the quartic part of the actual inverse system with quintic top. Replacing the whole algebra by its graded top drops this pairing. The full degree-five case analysis is outside the proof above. The open problem for degree six persists even if all degree-five cases are supplied.
