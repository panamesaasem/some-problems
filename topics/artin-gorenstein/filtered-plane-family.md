# An unbounded filtration gap in two variables

For each integer $t\ge1$ put $a=t+3$, $b=t+5$, $p=2t+7=a+b-1$ and $c=p-2$. Let

$$
f=x^p+y^p+x^3y^c+x^ay^b,\qquad A=\mathbb Q[[x,y]]/(f_x,f_y).
$$

Use the filtration in the [differential calculation](filtered-differentials.md). Then

$$
\dim\ker\operatorname{gr}(d_A)-\dim\ker d_A\ \ge t.
$$

The initial regular sequence $x^{p-1},y^{p-1}$ gives the filtered basis $x^iy^j$, $0\le i,j\le c$. Thus these are plane Artin complete intersections of length $4(t+3)^2$.

**Initial relations.** In $A\,dx\oplus A\,dy$ let $H_1=d(f_x)$, $H_2=d(f_y)$ and $r_1=xH_1$, $r_2=yH_2$. After normalizing $x^{p-1}$ and $y^{p-1}$ by the Jacobian relations, the two rows $r_i$ are exactly the sum of two pairs of positions. On $(x^2y^c dx,x^3y^{c-1}dy)$ and $(x^{a-1}y^b dx,x^ay^{b-1}dy)$ their coefficient matrices are, respectively,

$$
C_g=\begin{pmatrix}3(3-p)&3c\\3c&-2c\end{pmatrix},\qquad
C_h=\begin{pmatrix}a(a-p)&ab\\ ab&b(b-p)\end{pmatrix}.
$$

Their determinants are $-3cp$ and $-abp$.

For $0\le s<t$ take $u_s=x^{a+s}y^{b+1}$. In its degree $p+2+s$ use the three positions

$$
\alpha=x^{a-1+s}y^{b+1}dx,\quad
\beta=x^{3+s}y^c dy,\quad
\gamma=x^{a+s}y^b dy .
$$

The initial rows of $x^sy r_1,x^sy r_2,x^{3+s}H_2$ have block $C_h$ on $\alpha,\gamma$ and a separate pivot $p(p-1)$ on $\beta$ in the last row. Hence $du_s=(a+s)\alpha+(b+1)\gamma$ vanishes in this graded piece.

**Two free coordinates in the next degree.** Put

$$
U=x^{a+2+s}y^{b-1}dx,\qquad V=x^{a+3+s}y^{b-2}dy .
$$

All Hessian relations are spanned by $H_1y^j,H_2x^i$ and monomial multiples of $r_1,r_2$. In degree $p+1+d$ the possible leading rows are $H_1y^{d+2},H_2x^{d+2}$ and $r_\nu x^{d-j}y^j$ for $0\le j\le d$. In the preceding degrees only the pure rows occur and have distinct pivots. To rule out further initial relations caused by cancellations, consider $0\le d\le t$. Both $C_h$ positions survive for every $j$ and are distinct between different $j$. For $C_g$ both survive at $j=0$, just the $dy$ position survives at $j=1$ (also the pure $H_2$ position), and neither survives at $j\ge2$. The only overlap of full pairs is the $C_h$ pair at $j=t$ with the $C_g$ pair at $j=0$. For $d<t$ pivot on each $C_h$ pair and the two pure rows. At $d=t$ use the $C_h$ pair at $j=0$ first, then the $C_h$ pair at $j=t$. When $t=1$ clear the additional pure $dy$ position first. The pure $dx$ pivot has $x$ exponent $c$ throughout. This proves independence through degree $p+t+1$. Any cancellations starting in degree $p+t+2$ contribute only in higher degrees.

Through degree $p+t+2$ the listed leading rows therefore describe the entire initial relation space. None contains $U$ or $V$. Their $y$ exponents are below the corresponding mixed positions, and they miss both pure pivots. Hence in degree $p+3+s$ the functional

$$
\chi=(b-1)\operatorname{coeff}_U-(a+3+s)\operatorname{coeff}_V
$$

descends to $\operatorname{gr}\Omega_A$. It vanishes on the image of the graded differential. The only possible contributing source monomial is $x^{a+3+s}y^{b-1}$ and its two coefficients cancel.

**The first obstruction.** Use the three relations above to express $\alpha,\beta,\gamma$ in the next degree. The only overflow is reduced by $y^{p-1}=-(c/p)x^3y^{c-1}-(b/p)x^ay^{b-1}$. For clarity, if $z$ is the column of the evaluations of $\chi$ on the resulting next-degree representatives of $\alpha,\beta,\gamma$, the resulting system is

$$
\begin{pmatrix}
a(a-p)&3c&ab\\
ab&-2c&b(b-p)\\
0&p(p-1)&0
\end{pmatrix}z
=
\begin{pmatrix}
3(3-p)b(b-1)/p\\
3cb(b-1)/p\\
b(b-1)(3+s)
\end{pmatrix}.
$$

Indeed, the overflow contributes multiples of $U$ to the first two rows. In the last row the two relevant higher terms on the left are $abU+b(b-1)V$. The other two higher positions are $x^{5+s}y^{c-1}dx$ and $x^{6+s}y^{c-2}dy$, both killed by $\chi$. Solving the displayed system gives

$$
\begin{aligned}
(a+s)z_1+(b+1)z_3
={}&-\frac{t(t+4)}{(t+3)p^2(p-1)}
\big[6(t+4)(t+3)\\
&+(4t^3+46t^2+171t+201)s+(t+5)(2t+5)s^2\big]\ne0 .
\end{aligned}
$$

This is the value of $\chi$ on the first higher term of $du_s$. Adding a higher-degree correction to $u_s$ can change that term only by the image of the graded differential, which $\chi$ kills. Thus in each of the $t$ distinct degrees $p+2+s$ the inclusion $\operatorname{gr}(\ker d_A)\subseteq\ker\operatorname{gr}(d_A)$ is strict. Summing proves the bound. The [rational rank calculation](check_differentials.py) accepts $t$ as an argument and gives gaps $1,2,3$ for the first three members.
