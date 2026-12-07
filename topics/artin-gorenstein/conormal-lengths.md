# Conormal lengths of a principal ideal and its annihilator

For every $r\ge3$ there is a standard graded Artin Gorenstein algebra $A$ over $\mathbb C$ with a principal ideal $I$ and $J=\operatorname{Ann}_A I$ such that

$$
\ell(I/I^2)=1+\binom{r+1}{2},\qquad \ell(J/J^2)=2r .
$$

The first member has length $22$ and conormal lengths $7$ and $6$. The ratio of the two lengths is unbounded. [Original question on annihilators and conormal lengths](https://mathoverflow.net/questions/36396/length-of-i-i2-versus-anni-anni2-in-artinian-rings).

Write $t=\binom{r+1}{2}$ and use divided powers $U^{[a]}=U^a/a!$. With one variable $X$, $r$ variables $Y_i$ and $t$ variables $Z_{ij}$ indexed by $i\le j$, put

$$
F=X^{[3]}+X\sum_{i\le j}Z_{ij}^{[2]}
+\sum_i Z_{ii}Y_i^{[2]}+\sum_{i<j}Z_{ij}Y_iY_j .
$$

Take the quotient of the polynomial ring in the corresponding lower-case partial differential operators by $\operatorname{Ann}(F)$. Evaluation on the cubic gives a perfect pairing between complementary degrees of $A$. Its first derivatives are independent, as witnessed by $X^{[2]}$, the $XZ_{ij}$ and the $Z_{ii}Y_i$ in their respective derivatives. Its Hilbert function is therefore $(1,1+r+t,1+r+t,1)$.

Take $I=(x)$. A basis in degree two consists of $a=x^2$, $b_{ij}=xz_{ij}$ and $c_i=y_i z_{ii}$. Acting on $F$ these give $X$, $Z_{ij}$ and $Y_i$. In degree three put $\sigma=x^3$. Multiplication by $x$ has the nonzero values $1\mapsto x$, $x\mapsto a$, $z_{ij}\mapsto b_{ij}$ and $a\mapsto\sigma$. Thus

$$
I=\langle x,a,b_{ij},\sigma\rangle,\qquad I^2=\langle a,\sigma\rangle,\qquad
J=\langle y_i,b_{ij},c_i,\sigma\rangle .
$$

All brackets denote vector space spans. In $J^2$ the products $y_i y_j=b_{ij}$ span the degree-two part and $y_i c_i=\sigma$ spans degree three. This gives $J^2=\langle b_{ij},\sigma\rangle$ and the asserted lengths. For $r=3$ there are six pairs $i\le j$.

The cubic terms involving only $Y$ and $Z$ form a full Perazzo cubic. A different length-24 example obtained by Artinian reduction of Example 3.3 in Christensen–Gerko–Iyengar already gives the strict inequality $6>5$. The family above gives an unbounded quotient of lengths. [Full Perazzo algebras](https://arxiv.org/abs/2506.23904), [Christensen–Gerko–Iyengar, Example 3.3](https://arxiv.org/html/2608.21666v1).
