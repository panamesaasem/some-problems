# Lifting a specified torus through a cubic tail

**Working proof.** Write $R=\mathbb C[[x_1,\dots,x_n]]$ and $P=\mathbb C[y_1,\dots,y_n]$, with $x_i$ acting as ordinary differentiation in $y_i$. Suppose $F=F_4+F_3$ with each $F_j$ homogeneous of degree $j$, and assume $\operatorname{Ann}(F_4)_1=0$. Let $A=R/\operatorname{Ann}(F)$ and $B=\operatorname{gr}_{\mathfrak m_A} A$. Consider a specified algebraic one-parameter subgroup $\lambda:\mathbb G_m\hookrightarrow\operatorname{Aut}_{\rm gr}(B)$. We ask for an algebraic homomorphism to $\operatorname{Aut}(A)$ inducing exactly $\lambda$ on $B$.

## Associated graded ring and the test

Write $R_j$ for homogeneous operators of order $j$ and set $C_2=R_2F_4$. Essentiality of $F_4$ and transposition of its catalecticant maps give $R_3 F_4=P_1$, $R_4 F_4=P_0$. Consequently the space of derivatives of $F$ of order at least two has dimension $\dim C_2+n+1$. Its quadratic leading parts span $C_2$, and the derivatives of higher order already span the full linear and constant space. Order-one derivatives add $n$ independent cubic leading terms and $F$ adds one quartic. It follows that $A$ and the graded apolar algebra of $F_4$ both have Hilbert function $(1,n,\dim C_2,n,1)$. The lowest-degree term of any annihilator of $F$ kills $F_4$. Equality of lengths now gives $B=\mathbb C[x_1,\dots,x_n]/\operatorname{Ann}(F_4)$.

Choose eigenvectors $x_i$ on $B_1$ with integer weights $w_i$. Use the transposed diagonal substitution, so $y_i$ also has weight $w_i$. The line $\mathbb C F_4$ is stable by apolar duality and has some weight $\mu$. Put

$$
W=P_1C_2\subset P_3,\qquad E_w=\sum_i w_i y_i\partial_{y_i}.
$$

Then **$\lambda$ lifts if and only if $(E_w-\mu)F_3\in W$**. Equivalently, the image of $F_3$ in $P_3/W$ lies in weight $\mu$, allowing zero. For a finite test form the matrix whose columns are $y_i\partial^\alpha F_4$ for $|\alpha|=2$. Adjoining the column $(E_w-\mu)F_3$ must preserve rank.

## Necessity

Differentiate an algebraic lift and choose an ambient vector field $D$ inducing it. Modulo $(x)^5$ it has $D(x_i)=w_i x_i+q_{i,2}+q_{i,3}+q_{i,4}$ with $q_{i,j}\in R_j$. For the apolar pairing the transpose is $D^\vee F=\sum_i y_i(D(x_i)F)$. Since $D$ preserves $\operatorname{Ann}F$, the transpose belongs to its orthogonal complement $RF$. Thus $D^\vee F=hF$ for a differential operator $h$ with constant part $\mu$. Comparing cubic terms gives

$$
(E_w-\mu)F_3+\sum_i y_i(q_{i,2}F_4)=h_1F_4.
$$

The right side lies in $W$ by Euler's identity applied to the cubic $h_1F_4$. This also accounts for changing the cyclic generator by an invertible differential operator. After normalizing its leading part the resulting cubic change is a first derivative of $F_4$, which has zero class in $P_3/W$.

## Sufficiency

The space $W$ is stable under $\lambda$. Its complement by weights shows that all weight components of $F_3$ with weight different from $\mu$ lie in $W$ when the test holds. Denote the weight-$\mu$ component by $C$. Choose quadratics $q_{i,2}$ such that $\sum_i y_i(q_{i,2}F_4)=C-F_3$. The full transpose of the substitution $x_i\mapsto x_i+q_{i,2}$ sends $F$ to
$F_4+C+H_2+H_1+H_0$. This follows by Taylor expansion of the substitution on differential operators: a single quadratic correction lowers dual degree by one and every term with at least two corrections lowers it by at least two.

Since $R_3 F_4=P_1$, the map $(R_3)^n\to P_2$, $(q_i)\mapsto\sum_i y_i(q_iF_4)$ is surjective. A cubic coordinate correction therefore removes $H_2$, affecting only smaller degrees in the rest. In the same way $R_4F_4=P_0$ removes the linear term using quartic corrections. Any constant can be removed by acting on the cyclic generator by a unit $1+h_4$ with $h_4\in R_4$. This gives exactly $F_4+C$, on which the original linear torus acts by the single character $\mu$. The coordinate corrections induce the identity on the associated graded ring. Conjugating the linear action back gives the required lift. All transformations factor through the finite jet algebra $R/(x)^5$, so the resulting group homomorphism is algebraic.

## A nonlinear lift in length sixteen

Take
$$
F=y_1y_2y_3y_4+y_1^3+y_2^3+y_3^3+y_1y_4^2.
$$
Here $W$ is spanned by the 16 cubic monomials involving at least two variables. The four pure cubes form a basis modulo $W$. Thus the allowed diagonal weights are exactly those with $3w_1=3w_2=3w_3=\sum_iw_i$, or $(w_1,w_2,w_3,w_4)=(w,w,w,0)$. The scalar torus is obstructed.

Let $\phi$ fix $x_1,x_2,x_3$ and send $x_4$ to $x_4-x_2x_3$. On $F$ the first transpose correction is $-y_4\partial_2\partial_3 F=-y_1y_4^2$ and every higher correction vanishes. Conjugating the linear torus on the resulting semi-invariant generator gives the following action on $A$:

$$
x_i\longmapsto t x_i\quad(i=1,2,3),\qquad
x_4\longmapsto x_4+(t^2-1)x_2x_3 .
$$

Indeed $p=x_4^2-2x_2x_3x_4$ annihilates $F$, whereas the substitution without its nonlinear correction sends $p$ to an operator taking $F$ to $2(1-t^2)y_1$. The group law follows from $(t^2-1)+t^2(s^2-1)=t^2s^2-1$.

The associated graded algebra is $\mathbb C[x_i]/(x_1^2,x_2^2,x_3^2,x_4^2)$. Its square-zero linear forms are exactly the coordinate axes and hence its connected graded automorphisms are diagonal. The kernel of the map to graded automorphisms acts as the identity on every associated graded piece and is unipotent. It follows that the displayed torus is maximal, of rank one. The unavoidable zero tangent weight also rules out a positive grading.

For the exact example run the following command from this directory. [Verification source](quartic_torus_example.py).

~~~sh
python3 quartic_torus_example.py
~~~

The argument specializes the coordinate and unit actions on inverse systems described by Jelisiejew. In the compressed quartic case $C_2=P_2$ and $W=P_3$, so the test is automatic, consistent with the canonical grading theorem of Elias–Rossi. The proof here uses essentiality of the quartic and does not establish a criterion in socle degree five. [Jelisiejew, *Classifying local Artinian Gorenstein algebras*](https://arxiv.org/abs/1511.08007), [Elias–Rossi, *Analytic isomorphisms of compressed local algebras*](https://arxiv.org/abs/1207.6919).
