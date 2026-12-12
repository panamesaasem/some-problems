# Algebraic monoids of corank three and monoids on affine four-space

Work over an algebraically closed field $k$ of characteristic zero. Write $H_3$ for the group of upper unitriangular $3\times3$ matrices. The corank of a monoid on $\mathbb A^n$ is $n-r$, where $r$ is the rank of the unit group.

**Theorem.** Sections 1–2 and 5–6 give a classification up to isomorphism of all algebraic monoids of corank three on affine space, for every $r\ge 0$. In the solvable case the unipotent radical is a vector group or the Heisenberg group. Its logarithm can be made triangular with just two corrections

$$
 (x,y,z)\longmapsto (x,\ y-F(x),\ z-Q(x,y)).
$$

Here $F$ is zero or one monomial with coefficient one. At fixed radical type, weights and $F$, the possible $Q$ form an explicitly specified affine linear system, possibly empty. Apart from discrete cases, the only identifications required are linear substitutions in two variables, a scalar and a possible multiple of $F$, as in (8) below. Section 6 reduces even these orbits to finite comparisons of divisors, ranks, determinants, supports and monomial ratios. Individual polynomials need not be unique representatives. The classification concerns isomorphisms of algebraic monoids over $k$. It does not address positive characteristic, forms over other fields or singular ambient varieties.

Together with the [corank-two list](classification.md) this gives a classification on $\mathbb A^4$. On that space even the subfamily with unit group $\mathbb G_m\times H_3$ contains moduli of unordered point configurations on $\mathbb P^1$ of unbounded dimension. For a nontrivial torus action on $H_3$ we prove a sharp bound of two scalar parameters at fixed weights.

We start with the [Levi splitting, Sections 1 and 6](README.md) and Sections 1–3 of the [parameter theorem](classification.md) in this collection. The appendix includes the needed arguments from these notes. The main additional issue is to make the central quotient of $H_3$ visible by changes of coordinates that extend to the boundary. An arbitrary choice of exponential coordinates need not have this property.

For comparison, [Arzhantsev, Avdeev and Zaitseva, Theorem 1](https://arxiv.org/pdf/2412.09559v3#page=2) classify monoids on $\mathbb A^3$. Their [first preprint, p. 3](https://arxiv.org/pdf/2412.09559v1#page=3) mentions $\mathbb A^4$ as a next step. See also [Arzhantsev, Bragin and Zaitseva, Theorem 1 and Sections 4–5](https://arxiv.org/pdf/1809.05291) for commutative monoids, bilinear families and additive actions, and [Zaitseva](https://arxiv.org/abs/2312.08316) for the noncommutative solvable case of corank one on normal affine varieties.

[Nistiuk and Zaitseva, Theorem 5.5](https://arxiv.org/pdf/2510.16638#page=8) treat affine monoids with active unit group. Their Lemma 5.4 implies that the corresponding unipotent radical is commutative. The cases considered here include the noncommutative radical and dependent characters.

## 1. Reduction and conventions

Write the Levi closure as $\prod_i\operatorname{Mat}_{d_i}$ and the dimension of the unipotent radical $U$ as $m$. The corank is $m+\sum_i d_i(d_i-1)$. Thus there are two possibilities.

**Matrix case.** If a matrix factor has size two, then $r\ge2$, $m=1$ and the law on $N\times\mathbb A^1$ with $N=\operatorname{Mat}_2\times\mathbb A^{r-2}$ is

$$
 (g,x)(h,y)=(gh,\ B(h)x+A(g)y).
$$

Each of $A,B$ is an arbitrary monomial with nonnegative exponents in the determinant and the scalar factors. Identify only simultaneous permutations of the scalar factors. Indeed the two actions on the line are polynomial characters, determined on the units. The normalized exponential on a line is the identity. Both actions are intrinsic by the parameter theorem.

**Solvable case.** Otherwise $m=3$ and the Levi closure is $\mathbb A^r$ with componentwise multiplication. We give the list for this case below.

Write $w_i=(\alpha_i,\beta_i)\in\mathbb N^r\times\mathbb N^r$ for the three pairs of left and right weights, $c_i=\alpha_i-\beta_i$ and $s_i=|\alpha_i|+|\beta_i|$, where $|\cdot|$ sums entries. All inequalities are componentwise and $0\in\mathbb N$. Put $A(g)=\operatorname{diag}(g^{\alpha_i})$, $B(g)=\operatorname{diag}(g^{\beta_i})$ and $C(g)=A(g)B(g)^{-1}$ on the torus. Empty weights are allowed. For exponents $p$ use $\alpha(p)=\sum p_i\alpha_i$ and likewise for the other weights.

Here is the specific content of the parameter theorem that we need. The law $P$ of $U$ in affine coordinates has identity zero, with $C$ acting by group automorphisms. For each monomial $X^p Y^q$ in $P_i(X,Y)$ one must have

$$
 \alpha(p)\le\alpha_i,\qquad \beta(q)\le\beta_i. \tag{1}
$$

Conversely every such law gives a monoid by

$$
 (g,X)(h,Y)=
 \big(gh,\ A(g)B(h)P(A(g)^{-1}X,B(h)^{-1}Y)\big). \tag{2}
$$

The second component is evaluated after polynomial expansion. In component $i$ multiply each term $X^pY^q$ by $g^{\alpha_i-\alpha(p)}h^{\beta_i-\beta(q)}$. For the general extension from an affine group embedding see [Rittatore, Proposition 1](https://arxiv.org/pdf/math/9802073#page=4). The two bounds in (1) mean that right translations of $U$ preserve the $\alpha$ bounds on polynomials and left translations preserve the $\beta$ bounds. We use the convention $R_a(X)=P(X,a)$ and $L_a(Y)=P(a,Y)$.

For isomorphisms one first allows a common permutation of the $r$ scalar coordinates. The multiset of pairs $w_i$ must then agree. An isomorphism exists exactly when some $C$-equivariant group isomorphism $f$ of the two radicals is **filtered** in both directions. By this we mean that in target component $i$ each input monomial has weight pair $\le w'_i$. In fact $C$-equivariance gives $c(p)=c'_i$, so the bound for $\beta$ alone implies both bounds. Equivalently we can transport a group law by any such polynomial change fixing zero. These statements follow from Section 3 of the parameter theorem, or directly after matching the Levi tori by testing $B'(g)f(B(g)^{-1}X)$ and its inverse. Composition preserves the bounds by substitution.

## 2. The solvable list

Choose $\epsilon=0$ for abelian $U$ and $\epsilon=1$ for $H_3$. In the latter case require $c_3=c_1+c_2$. In the abelian case order the pairs so that $s_1\le s_2\le s_3$. No size ordering is imposed for $H_3$.

**Step 1.** Choose $F=0$, or choose $F=x^d$ with $d\ge2$ and

$$
 c_2=d c_1,\qquad (d-1)w_1\le w_2,\qquad d w_1\not\le w_2. \tag{3}
$$

There is at most one such $d$ for the ordered pair.

**Step 2.** Choose $Q\in k[x,y]$ supported on monomials $x^p y^q$ with

$$
 2\le p+q\le s_2+s_3+2,\qquad
 p c_1+q c_2=c_3,\qquad p w_1+q w_2\not\le w_3. \tag{4}
$$

Define $V=y-F(x)$ and $D_x=\partial_x+F'(x)\partial_y$. In each entry of the following table every surviving monomial must obey the indicated bound, after collecting coefficients.

| Polynomials | Weight bound |
| --- | --- |
| $D_xQ-\epsilon V/2$, $\ \partial_y Q+\epsilon x/2$ | $\alpha\le\alpha_3$ |
| $D_xQ+\epsilon V/2$, $\ \partial_y Q-\epsilon x/2$ | $\beta\le\beta_3$ |

**Step 3.** Set $T(X)=(x,V,z-Q(x,y))$ for $X=(x,y,z)$. In logarithmic coordinates use

$$
 (u,v,t)*(\bar u,\bar v,\bar t)=
 (u+\bar u,v+\bar v,t+\bar t+\epsilon(u\bar v-v\bar u)/2).
$$

Take $P(X,Y)=T^{-1}(T(X)*T(Y))$ in (2). The inverse is $(u,v,t)\mapsto(u,v+F(u),t+Q(u,v+F(u)))$.

**Why these are exactly the boundary equations for triangular laws.** Right multiplication by the one-parameter subgroups in directions $u,v,t$ gives infinitesimal operators

$$
 D_x+(D_xQ-\epsilon V/2)\partial_z,\qquad
 \partial_y+(\partial_yQ+\epsilon x/2)\partial_z,\qquad
 \partial_z. \tag{5}
$$

Left multiplication reverses the two signs involving $\epsilon$. This follows by differentiation of the displayed product. Each derivation preserves all bounds on monomials precisely when its value on each variable has weight at most that of the variable, by the Leibniz rule. The condition on $F'$ is exactly the weak bound in (3). The table gives the remaining conditions. Exponentiating these locally nilpotent derivations preserves the bounds even when weight-zero variables occur, because the exponential on each polynomial is a finite sum. These subgroups generate $U$, which proves (1). Conversely differentiation of (1) gives the same tests. The character equalities give $C$-equivariance.

**Reduction of a triangular logarithm.** Suppose for now that $T$ has the displayed shape with arbitrary $F,Q$ without constant or linear terms and the law satisfies (1). The changes $y\mapsto y-F_0(x)$ and then $z\mapsto z-Q_0(x,y)$ are filtered with filtered inverses if the subtracted terms meet the respective bounds and character equalities. Remove first all bounded terms in $F$, rewriting $Q$ in the new variables. Each remaining degree $d$ satisfies (3) by (5), so $d-1$ is the largest integer $j$ with $jw_1\le w_2$. A scaling of $y$ normalizes the coefficient, scaling $z$ by the same factor if $\epsilon=1$. Now remove all bounded terms of the resulting $Q$.

To check the degree cutoff in (4), first take $s_1,s_2>0$. For a term with $q>0$, the second operator in (5) and its left counterpart give

$$
 p s_1+(q-1)s_2\le s_3
$$

unless $(p,q)=(1,1)$, where the bracket can intervene. A pure $x^p$ has $(p-1)s_1\le s_3$ unless its derivative meets a term from $F'Q_y$ or $\epsilon F/2$. In those exceptions $F=x^d$, $d\le s_2+1$, and either $x^{p-d}y$ occurs in $Q$ or $p=d+1$. These bounds give (4). If either $s_1$ or $s_2$ vanishes then $F=0$ by (3). Differentiation in a zero-weight variable preserves the full pair of weights. Thus a remaining term involving that variable is impossible by the table except possibly $xy$. Pure powers of a positive-weight variable satisfy the preceding derivative bound. This proves the cutoff in all cases.

## 3. Exhaustion for an abelian radical

By symmetry (1) bounds **each** argument by the full pair $w_i$. The coordinates with $s_i=0$ form a quotient group, since their product coordinates depend only on these variables. Indeed the projected law has identity and inverses by surjectivity, and inversion is regular by restricting inversion to the coordinate section. This quotient is a vector group in logarithmic coordinates. Change those variables to its logarithm, which is filtered in both directions. Split the quotient homomorphism by exponentiating a linear splitting of Lie algebras in the trivial $C$-weight space. Such a splitting exists by the weight decomposition. If $a$ denotes the zero-weight coordinates and $\sigma$ the section, the map

$$
 X\longmapsto (a,\ \sigma(-a)X)
$$

identifies $U$ with the product of the quotient and the kernel, using only the other coordinates of the second factor. The section is a homomorphism by commutativity. Both this map and its inverse are filtered by the two-sided bounds and are $C$-equivariant. This separates all zero pairs.

For the remaining coordinates order the $s_i$ increasingly. Right translations in each block of identical pairs have the form

$$
 X_I\longmapsto M_I(a)X_I+\text{polynomials in variables of strictly smaller size}.
$$

Indeed a monomial using a variable of the same size must be that variable alone with the identical pair. The matrices form a unipotent group and can be made lower unitriangular within the block. Here one may triangularize commuting unipotent matrices, since all the radical translations commute. With this choice the difference $P_i(X,Y)-X_i-Y_i$ uses only earlier $X$ variables. Symmetry gives the same assertion for $Y$.

In these coordinates the exponential is triangular with diagonal one. For example, the curve $\exp(t v)$ through zero is obtained by differentiating $P(\exp(t v),\exp(hv))$ at $h=0$. The time derivative of its $i$-th component is $v_i$ plus a polynomial in earlier curve coordinates and earlier $v_j$. Successive integration proves the assertion. Its inverse, the logarithm, therefore has the shape in Section 2. Equivariance follows from functoriality of exponential. This proves exhaustion for $\epsilon=0$.

## 4. Exhaustion for a Heisenberg radical

A nonabelian nilpotent Lie algebra of dimension three has one-dimensional center and abelian two-dimensional quotient by the center. Indeed a two-dimensional nilpotent algebra is abelian, and a center of codimension one would force the whole algebra to be abelian. Thus the bracket on the quotient with values in the center is a nonzero alternating form. We first find an additive coordinate, then show that the center acts along the last axis.

### An additive coordinate

We claim that after filtered changes and relabeling we can take $x=X_1$ with $x(P(X,Y))=x(X)+x(Y)$.

If every $\alpha_i$ is nonzero, choose an $\alpha$ of minimum total size. By (1) the variables of this weight transform among themselves by affine maps under all right translations. Modulo constants there is a nonzero fixed linear form, since $U$ is unipotent. Explicitly, the central one-parameter subgroup acts by unipotent matrices, and on its fixed space the remaining matrices commute and are unipotent, so have a common fixed vector. Unipotence here follows also from polynomial dependence on the one-parameter subgroups. The space of fixed forms is stable under $C$, which normalizes translations. Take a $C$-eigenform in it. All variables used have the same $\alpha$ and $c$, hence the same pair. A change within that pair makes the form a coordinate. The translation constant is its value on the translating element, as one sees at zero.

If exactly one $\alpha_i$ is zero, that variable transforms alone under all right translations. Since the inverse translation has the same property, the induced maps are polynomial automorphisms of the line and hence affine. They have linear part one since $U$ has no nontrivial characters, so again the coordinate is additive. The same arguments apply with $\beta$ and left translations.

It remains to consider at least two zeros on each side.

* If all $\alpha_i$ vanish, the logarithm and its inverse are filtered by $C$-equivariance alone, since $\beta_i=-c_i$. We can use logarithmic coordinates and a $C$-eigenbasis adapted to the center. This already gives the required form. The case of all $\beta_i=0$ is identical with the roles reversed.
* If the two zero sets each have size two and agree, the two zero-pair variables define a quotient as in Section 3, here of dimension two. Its Lie algebra is abelian. Its logarithm gives additive coordinates and is an allowed change.
* Otherwise the three characters, in some order, are $a,-b,0$ for nonzero $a,b\in\mathbb N^r$. In an eigenbasis adapted to the center its character is the sum of the two others, by the bracket. Hence $a=b$ and the center has weight zero. In logarithmic coordinates a component of the exponential of weight $a$ must be divisible by the variable of weight $a$, by inspection of monomials. As a coordinate of a polynomial automorphism it is irreducible, so equals that variable by the identity differential. This gives an additive coordinate.

### The central tangent line

Write $e_i$ for the coordinate tangent vectors and $b_{ij}^k$ for the coefficient of $X_iY_j$ in $P_k$. Then

$$
 [e_i,e_j]_k=b_{ij}^k-b_{ji}^k. \tag{6}
$$

This follows by antisymmetrizing the quadratic terms in exponential coordinates, since the quadratic change of coordinates contributes symmetrically. Suppose a generator of the center has nonzero components in positions $i,k$ with $i\ne k$. They have the same $c$ since the center is $C$-stable. For the remaining index $j$, the images of $e_i,e_j$ in the central quotient are independent because the generator has nonzero $k$-component. Hence $[e_i,e_j]_k\ne0$. By (1) and (6) either $\alpha_i\le\alpha_k$ or $\beta_i\le\beta_k$. The equality of characters implies both inequalities. Interchanging $i,k$ proves $w_i=w_k$.

The additive coordinate kills the commutator subgroup, so the center has zero first component. We can now arrange the center to be $k e_3$ by mixing only equal pairs in the remaining two positions, and scale so that $[e_1,e_2]=e_3$. In particular $c_3=c_1+c_2$.

### Straightening the central action

Put $K=\ker x$. It is a normal abelian subgroup with coordinates $(y,z)=(X_2,X_3)$. Let $Z$ be the infinitesimal action of the central subgroup $\exp(t e_3)$. We show that, after allowed changes, $Zy=0$. This is stronger than the assertion about the central tangent line at zero.

As $Z$ is both a left and a right infinitesimal translation, $Zy$ is zero unless

$$
 \alpha_3\le\alpha_2,\qquad \beta_3\le\beta_2. \tag{7}
$$

Indeed one can differentiate either argument of $P_2$ at zero in direction $e_3$ and use (1). Assume (7). By (6), at least one of $b_{12}^3,b_{21}^3$ is nonzero. We treat $b_{12}^3\ne0$. If only the other coefficient is nonzero, apply this argument to the opposite group law with the two sets of weights interchanged and $C$ inverted, then revert. The changes allowed in both directions are the same, and the central translations are unchanged. Only nonvanishing of the bracket matters in this argument.

We have $\alpha_1\le\alpha_3$ and $\beta_2=\beta_3$ by (1) and (7). Consequently $c_1=\alpha_3-\alpha_2\le0$.

**Case 1.** If $\beta_2=\beta_3=0$, left translations projected to $(y,z)$ are independent of the input $x$ by (1) provided $\beta_1\ne0$. Thus for $k\in K$ the action of $L_k$ on these two coordinates is the regular translation of $K$, as is seen by restriction to $x=0$. Replace $(y,z)$ by the logarithm of $K$ applied to these variables alone. This is filtered in both directions because the two $\beta$ weights are zero and the map is $C$-equivariant. The central action is now translation in $z$. If $\beta_1=0$ as well, the full logarithm works as before.

**Case 2.** Suppose $\beta_2=\beta_3\ne0$ and $\beta_1\ne0$. Each left translation acts on the last two coordinates by a constant matrix $M(g)$ and a vector depending only on the input $x$. In fact a monomial involving $y$ or $z$ in the second argument cannot contain any additional variable by the $\beta$ bound. Since the first coordinate is additive, comparison in $L_{gh}=L_g L_h$ gives $M(gh)=M(g)M(h)$. Its image is unipotent. We claim it preserves $k e_3$.

If $c_1\ne0$, the infinitesimal matrix in direction $e_1$ has nonzero lower left entry $b_{12}^3$. Its diagonal entries vanish by equivariance, and so does its upper right entry, since $c_1+c_3=c_2$ would imply $2c_1=0$. Its kernel is exactly $k e_3$. A unipotent group of matrices in dimension two has a common fixed vector, necessarily on this line.

If $c_1=0$, then also $\alpha_1=\beta_1\ne0$ and $\alpha_2=\alpha_3\ne0$, the latter by $\alpha_1\le\alpha_3$. Right translations have constant matrices on the same pair of variables as well. Left and right matrices commute with each other, as follows by comparing their coefficients on the two variables in commuting translations. Together they form a unipotent group, since products of commuting unipotent matrices are unipotent. Equivalently, the fixed space for the left matrices is nonzero and is stable under the right ones. A common fixed vector is killed by the difference of the two infinitesimal matrices in direction $e_1$. By (6) that difference is $\operatorname{ad}(e_1)|_{\operatorname{Lie}K}$, with kernel $k e_3$. This proves the claim in both cases. Finally,

$$
 Zy(g)=\left.\frac{d}{dt}\right|_{0} y\big(L_g(\exp(t e_3))\big)=0
$$

because the input first coordinate is zero throughout the curve and $M(g)$ preserves the last axis.

**Case 3.** Suppose $\beta_2=\beta_3\ne0$ and $\beta_1=0$. Then $c_1\le0$ implies $\alpha_1=0$, and $w_2=w_3$. Write $\sigma(t)=\exp(t e_1)$. Use coordinates $g=\sigma(x)k$, $k\in K$, keeping the old coordinates on $K$. This is an allowed change. Indeed $x$ has pair zero, $\sigma$ is fixed by $C$, and multiplication on the left by $\sigma(\pm x)$ preserves the $\beta$ bounds by (1). Together with equivariance this gives both bounds for the maps in both directions. The differential is unchanged.

On $K$ left translations are affine with unipotent linear parts, by the equal nonzero $\beta$ weights. Conjugation by each $\sigma(t)$ is linear on $K$. To see this, both left and right translations by this fixed element respect the full bounds by (1) and $C$-equivariance, and conjugation fixes zero. On $K$ a polynomial respecting the bounds is affine since the two equal pairs are nonzero. Thus these conjugations have matrices $\exp(t\operatorname{ad}(e_1))|_{\operatorname{Lie}K}$ with unique common fixed line $k e_3$. They normalize the linear parts of the left translations on $K$. The latter have a nonzero common fixed space, which is invariant under the conjugations and must therefore contain $e_3$. It follows that for each $k$ the derivative of $k\exp(t e_3)$ at zero is $e_3$ in the coordinates on $K$. In the coordinates $\sigma(x)k$ this proves $Zy=0$ as required.

### Recovering the logarithm

We have $Zx=Zy=0$. Exponentiating $Z$ shows that the central action fixes $(x,y)$ and acts on the polynomial line over $k[x,y]$ by automorphisms. Hence it acts by $z\mapsto z+t h(x,y)$, since the linear coefficient is a unit and a character of $\mathbb G_a$. The action is free, so $h$ has no zero and is constant, equal to one by the differential at zero. Thus in exponential coordinates $(u,v,t)$ the exponential has first component $u$, second component independent of $t$, and third component $t$ plus a polynomial in $u,v$. It induces a polynomial automorphism on the invariant rings of the central action, so the second component is $v+F(u)$ by invertibility over $k[u]$ and the identity differential. The logarithm has precisely the form in Section 2, completing exhaustion.

## 5. All identifications

Use the scalar permutations and multiset test from Section 1. The matrix case and the two values of $\epsilon$ are distinguished by the unit group. We give first the comparison rule whenever the last line must be preserved. This always applies to $H_3$. We then specify precisely how to deal with the abelian cases.

### Comparison with the last line preserved

In the triangular coordinates the last subgroup is the $z$-axis and $T$ fixes it pointwise. By exponential functoriality, preserving this subgroup is equivalent to preserving the last tangent line. Write tildes for the second law. Require $w_3=\widetilde w_3$. Match the first two pairs as multisets. A matrix $S\in\operatorname{GL}_2(k)$ is allowed if

$$
 S_{ij}\ne0\quad\Longrightarrow\quad
 c_j=\widetilde c_i,\qquad w_j\le\widetilde w_i .
$$

The inverse has the reverse property. Indeed after a matching of the pairs all matrices with this pattern of zeros form a unital subalgebra, closed under inversion of its invertible elements by Cayley–Hamilton.

* If both $F$ and $\widetilde F$ vanish, take any allowed $S$.
* Otherwise both must equal $x^d$ with the same $d$, and $S$ must have rows $(a,0),(b,a^d)$ with $a\ne0$, subject to the same entry restrictions.

Take $\tau=\det S$ if $\epsilon=1$ and any $\tau\in k^\times$ if $\epsilon=0$. Allow $\ell\in k$ if $c_2=c_3$ and $w_2\le w_3$, and set $\ell=0$ otherwise. The laws are equivalent by a map preserving the last line exactly when such choices exist for which

$$
 \widetilde Q\big(S(x,y)^{\mathsf T}\big)-\tau Q(x,y)-\ell F(x)
 \quad\text{contains only monomials of pair }\le w_3.
 \tag{8}
$$

In the argument of $\widetilde Q$ we use the two components of the column vector.

To prove this rule, a group isomorphism preserving the last line has in logarithmic coordinates the linear matrix

$$
 D=\begin{pmatrix} S&0\\ (\ell_1,\ell)&\tau\end{pmatrix}.
$$

This follows by functoriality of exponential. Preservation of the bracket gives exactly the restriction on $\tau$. The forward and inverse differential tests give equality of the last pairs and the stated linear entry conditions. The first coordinate of $\widetilde T^{-1} D T$ is $S_{11}x+S_{12}(y-F(x))$. If $F=x^d$, then $w_1\le w_2$ and $dw_1\not\le w_2$, so neither of the first two target components permits $x^d$. Thus $S_{12}=0$. In the second component $\widetilde F(S_{11}x)$ must cancel $S_{22}x^d$. This proves the claimed form of $S$ and $\widetilde F$. Applying the argument to the inverse rules out $F=0\ne\widetilde F$.

In both branches the first two coordinates of the isomorphism are now just $S(x,y)^{\mathsf T}$. The last coordinate is $\tau z+\ell_1 x+\ell y$ plus the expression in (8). The linear term $\ell_1 x$ can always be omitted. This proves necessity, and conversely these formulas with $\ell_1=0$ give a filtered isomorphism. Its inverse is filtered by substitution using $S^{-1}$ and $w_3=\widetilde w_3$. Equivariance follows from the character conditions.

For $H_3$ the central line is characteristic, so this finishes that case.

### The abelian radical

Here $s_1\le s_2\le s_3$. Use the following cases in order.

**A zero pair.** Discard the zero pairs and their additive factors, as justified in Section 3. This preserves and reflects isomorphism of the remaining laws with their weights. Indeed a filtered isomorphism and its inverse send the locus where the zero-pair variables vanish onto its counterpart. Conversely an isomorphism there extends by the product decomposition. For zero or one remaining variable there is just addition. For two remaining variables use addition and the optional correction $x^d$ in the second logarithmic coordinate as in (3), with those variables relabeled. Equivalently, use Section 5 of the parameter theorem. The correction, when permitted, is distinguished from zero by the first-two-coordinate argument above.

**A unique largest size, $s_2<s_3$.** A filtered differential and its inverse must preserve the last line. Thus use (8).

**Two largest sizes equal, $0<s_1<s_2=s_3$.** On the last two variables every translation by $g$ is affine with constant linear part $M(g)$ and a vector depending on $x$, by the full pair bounds. These linear parts are lower unitriangular in our triangular laws. Any filtered isomorphism is itself affine on the last two variables with a constant invertible matrix and with first coordinate a nonzero multiple of $x$. It therefore conjugates the two systems of linear parts. In particular triviality of the system is invariant.

If the system is nontrivial, its unique fixed line is $k e_3$. The comparison is precisely (8). If the system is trivial, symmetry implies the two corrections to addition depend just on the two first-coordinate inputs. Equivalently $Q_y=0$ by (5), since the coefficient of an infinitesimal second-coordinate translation in the last component vanishes. Thus the logarithmic corrections are $F(x),Q(x)$, each zero or a scalar times the unique power allowed by (3) for its output pair. For each distinct upper pair record just whether its vector of coefficients is zero or nonzero. These flags give all identifications after matching pairs. In fact matrices on the upper variables are block diagonal by equal pairs after matching. Within a block any invertible matrix is allowed. In logarithmic coordinates the isomorphism consists of a nonzero scaling $a$ on the first coordinate, such a matrix $B$ on the upper ones, and a possible linear column from the first to the upper ones. In actual coordinates its nonlinear part in that block is the target correction vector evaluated at $ax$ minus $B$ times the source correction vector evaluated at $x$. The power in this difference violates the block bound, so this difference must vanish. Conversely any two nonzero vectors in a block are related by $B$, taking $a=1$ and omitting the linear column.

**All sizes equal and positive.** Formula (1) and symmetry imply that each block of identical pairs is independent, with law $X+Y+X\cdot Y$ for a commutative bilinear product. The product is zero unless the block has $c=0$ by equivariance. Filtered isomorphisms are linear within blocks after matching. In a block with $c=0$ use the following list of products up to linear isomorphism, omitting products not stated or forced by commutativity.

* In any size the product may be zero.
* In size two the only further possibility is $e_1^2=e_2$.
* In size three the further possibilities are $e_1^2=e_3$, or $e_1 e_2=e_3$, or $e_1^2=e_2,\ e_1 e_2=e_3$.

Indeed associativity of the law gives associativity of the product. All multiplication operators $L_X$ are nilpotent since $1+tL_X$ is invertible for every $t$. They commute, so are simultaneously strictly triangular, making the algebra $J$ nilpotent. If $J^2$ is a line then $J^3=0$, and the nonzero symmetric form on $J/J^2$ with values in $J^2$ is classified by rank. If $\dim J^2=2$ then $\dim J=3$ and a lift of a generator of $J/J^2$ generates $J$ by nilpotence, giving the last product. These algebras all give group laws by multiplication in $1+J$. This finishes the abelian comparison and the proof of the theorem.

## 6. Evaluating the orbits in (8)

The following invariants decide (8) by finite comparisons. Perform the finite scalar-coordinate matchings first. If $F=0$ we can order the two base pairs identically in both laws, with the smaller one first when comparable. Exchanging the base variables also changes $z$ to $-z$ for $\epsilon=1$, so replace $Q$ by $(-1)^\epsilon Q(y,x)$ in this exchange. With $F\ne0$ the order already agrees by the restriction on $S$.

### Equal base pairs and $F=0$

Write $w=w_1=w_2$. For $w=0$ only $Q=0$ survives (4). Otherwise a nonzero $Q$ must be a binary form of a single degree $j$, the unique degree with

$$
 (j-1)w\le w_3,\qquad jw\not\le w_3 .
$$

For $\epsilon=0$ this follows from both derivatives in the table. For $\epsilon=1$ the bracket forces $w\le w_3$ by (6) and (1), so the linear terms coming from the bracket do not change these derivative bounds. The character condition in (4) still applies.

Now (8) reads $\widetilde Q\circ S=\tau Q$. Zero is a separate class. For nonzero forms the invariant is the projective equivalence class of the root divisor on $\mathbb P^1$, with the one exception below. Indeed the divisor determines a form up to scalar, and when $\tau=\det S$ rescaling $S$ adjusts the ratio by a $(j-2)$-nd power. This works whenever $j\ne2$. Projective equivalence of divisors is a finite comparison, using multiplicities if there are at most two support points, and otherwise trying all matchings of three distinct support points and checking the remaining divisor.

For $\epsilon=1$ and $j=2$ write $Q$ with symmetric matrix $H$, so the mixed coefficient is $2H_{12}$. The complete invariants are $\operatorname{rank} H$ and $\det H$. Necessity follows by taking ranks and determinants in $S^{\mathsf T}\widetilde H S=(\det S)H$. Conversely two nonsingular matrices with the same determinant are congruent by a matrix of determinant $\pm1$, and a reflection in the orthogonal group adjusts the sign. For rank one a scaling on the radical adjusts the determinant of a congruence to one.

### All other cases of (8)

The matrices are diagonal, possibly with a lower off-diagonal entry. For $F\ne0$ write the diagonal as $(a,b)$ with $b=a^d$. For $F=0$ these two scalars are independent. In either case the shear $(x,y)\mapsto(x,y+t x)$ is allowed exactly when $c_1=c_2$ and $w_1\le w_2$.

Use the space of polynomials of character $c_3$ and degrees from $2$ to the cutoff (4). Quotient out the bounded monomials, and also the line of $F$ whenever $\ell$ is free in (8) and $F\ne0$. Concretely, just delete these coefficients. The subspace being removed is stable under every allowed substitution, since they are filtered and $F$ is a power of the first variable when nonzero. Thus (8) is exactly equality of orbits of the resulting vectors under substitution divided by $\tau$. The omitted $F$ coefficient is arbitrary because it is absorbed by $\ell$ whenever that line is removed.

If the shear is allowed, its action on the quotient is $\exp(tN)$ for $N=x\partial_y$. Order the surviving monomials by decreasing $y$ exponent, breaking ties by $x$ exponent. For a coefficient vector $v$ with $Nv\ne0$, let $i$ be the first nonzero position of $Nv$, and replace $v$ by

$$
 \exp\big(-v_i N/(Nv)_i\big)v .
$$

Leave $v$ alone when $Nv=0$ or the shear is unavailable. This gives one representative of each shear orbit. Indeed $N$ sends each monomial to a later one or zero, so along the orbit the first nonzero position of $Nv$ and its value stay fixed, and the $i$-th coordinate of $v$ changes by $t(Nv)_i$. The diagonal group normalizes the shear group and preserves this zero-coordinate convention. Thus only diagonal equivalence remains.

Finally compare the supports of the two resulting vectors. They must agree. On the common support take the ratios $r_{pq}$ of corresponding nonzero coefficients. For each monomial the diagonal character is

$$
 \chi_{pq}=a^p b^q/\tau,\qquad
 \tau=ab\ \text{if }\epsilon=1 ,
$$

with independent $\tau$ otherwise, and $b=a^d$ imposed when applicable. For a lattice basis of the integral relations $\prod\chi_{pq}^{m_{pq}}=1$, require

$$
 \prod r_{pq}^{m_{pq}}=1 .
$$

These equalities suffice by Smith normal form of the character matrix. In diagonal form the only remaining equations besides the relations are nonzero power equations in $k^\times$, all solvable over $k$. This concludes the comparison without choices of polynomial automorphisms or unresolved matrix orbits.

## 7. A sharp parameter bound for a nontrivial torus action on $H_3$

**Proposition.** Suppose $\epsilon=1$ and the conjugation action of the Levi torus on $H_3$ is nontrivial. At fixed weights the classes are covered by finitely many algebraic families of normal forms with at most two scalar parameters each. There is a fixed rank-one weight system for which a whole affine plane of parameters gives pairwise nonisomorphic monoids.

Indeed $(c_1,c_2)\ne(0,0)$ and every term $x^p y^q$ in $Q$ satisfies

$$
 (p-1)c_1+(q-1)c_2=0.
$$

For $F=x^d$ we have $c_2=d c_1\ne0$, so the only possibilities are $xy$ and $x^{d+1}$. Assume $F=0$.

* If the two characters are independent over $\mathbb Q$, only $xy$ is possible.
* If just one character is zero, say $c_1=0$, then $q=1$. At most one $p\ge1$ survives. For $p>1$ the derivative in $x$ requires $(p-1)w_1+w_2\le w_3$, excluding all smaller powers by (4). The other case is symmetric.
* For nonzero characters on opposite rays, solutions of degree at least two have $p,q\ge1$ and increase strictly in both coordinates together. For a larger solution the $x$ derivative again bounds the pair of every smaller solution by $w_3$. Thus at most one term survives.
* For nonzero characters on the same ray, the only mixed term is $xy$. There can be at most one pure power of each variable. Both pure powers are possible together only for $c_1=c_2$, when they are $x^2$ and $y^2$. If both coefficients are nonzero a diagonal substitution divided by its determinant sets the first coefficient equal to one, since their characters are $a/b$ and $b/a$. Thus even here two parameters suffice.

The choices of ordering, support in (4) and $F$ are finite. The table imposes affine linear equations on the remaining coefficients, including after the indicated normalization. This proves the upper bound.

For sharpness take

$$
 r=1,\qquad \alpha=(3,5,7),\qquad \beta=(2,3,4),\qquad
 F=x^2,\qquad Q=Axy+Bx^3 .
$$

Here $c=(1,2,3)$. Both monomials violate the final pair bound, while $w_2$ and $2w_1$ are at most $w_3$, so the table holds without conditions on $A,B$. In (8) only $S=\operatorname{diag}(a,a^2)$ is possible, with $\tau=a^3$ and $\ell=0$. Both monomials scale by $a^3$. Thus the parameters $(A,B)$ themselves are complete invariants for these weights and this $F$. The central weight is forced and $F\ne0$ forces the ordering of the first two distinct weights. Hence any equivalent normal form has the same ordered weights, $F$ and $Q$. Finitely many algebraic families of normal forms of dimension at most one cannot cover this plane.

## 8. Consequences in dimension four

For clarity, the following are all ranks on $\mathbb A^4$.

* Rank four gives componentwise multiplication.
* Rank three gives $N=\mathbb A^3$, with one additional coordinate as in the character formula of Section 1. Here the two characters are monomials on $N$.
* Rank two gives $\operatorname{Mat}_2$ or a scalar base $\mathbb A^2$ with two further coordinates. In the latter case use (2) with addition or the two-variable logarithm $(x,y-F(x))$ of (3), as in the corank-two list. To see exhaustion directly, apply the proof of Section 3 with just two variables, after which Step 1 of Section 2 and the first-two-coordinate comparison in Section 5 apply.
* Rank one gives Sections 2–6 with $r=1$.
* Rank zero gives the three unipotent groups with Lie brackets zero, $[e_1,e_2]=e_3$ alone, or $[e_1,e_2]=e_3,\ [e_1,e_3]=e_4$, written in exponential coordinates. In the last case the product of $X,Y$ is

$$
 X+Y+\tfrac12[X,Y]+\tfrac1{12}\big([X,[X,Y]]+[Y,[Y,X]]\big).
$$

For the last assertion the splitting makes the monoid its own unipotent group. A nonabelian nilpotent Lie algebra $\mathfrak g$ of dimension four has derived dimension one or two, since lifts of generators of the abelianization generate by nilpotence. In the first case the derived line is central and the alternating form on the three-dimensional quotient has rank two. In the second, take two generators. Their bracket spans the second lower central quotient modulo the third term, so the third term has dimension one and is central. Bracketing with a lift of the second quotient gives a nonzero functional on the generator space with values in this line. Choose one generator outside its kernel and one in its kernel. Their bracket and its bracket with the first generator complete the last basis in the list. Derived dimension distinguishes the three groups.

### Binary forms for two different unit groups

For an integer $n\ge4$ take $r=1$, $\alpha=\beta=(1,1,n-1)$, $F=0$, and either $\epsilon$. Every binary form $Q$ of degree $n$ passes the table, and every allowed $Q$ in this branch is such a form, including zero. The nonzero forms give the same monoid up to isomorphism exactly when their root divisors on $\mathbb P^1$ are projectively equivalent. Indeed (8) reduces to

$$
 \widetilde Q(S(x,y)^{\mathsf T})=\tau Q(x,y).
$$

For $\epsilon=0$ the scalar is free. For $\epsilon=1$ it must be $\det S$, but rescaling $S$ changes the ratio by an $(n-2)$-nd power, which suffices over $k$. With distinct roots the parameter count is $n-3$, by sending three ordered roots to $0,1,\infty$ and taking the remaining finite permutation quotient. For each fixed $\epsilon$ the unit group is unchanged as $n$ varies, since $C$ is trivial. On the commutative side compare the [weighted projective action calculation](../weighted-projective-actions/README.md) in this collection.

### An asymmetric boundary

Take $\epsilon=1$, $F=0$, $\alpha=(0,1,0)$ and $\beta=(1,0,0)$. The table forces the coefficient of $xy$ to be $1/2$, and $Q=xy/2$ works. Indeed the radical law has last component $z+\bar z+x\bar y$. Formula (2) gives

$$
 (g,x,y,z)(h,\bar x,\bar y,\bar z)
 =(gh,\ hx+\bar x,\ y+g\bar y,\ z+\bar z+x\bar y).
$$

This example has central pair zero. Omitting $Q$ would give a pole from the other orientation of the alternating product.

## Checking the equations

Run `python3 check_corank_three.py` with assertions enabled. [The script](check_corank_three.py) uses the Python standard library. For rank one every weight entry ranges from zero to two, and for rank two from zero to one. It tries both radicals, imposing the character identity for $H_3$, the size order for abelian $U$, and every allowed $F$. It compares the augmented row spaces over $\mathbb Q$ of the table in Section 2 and of the forbidden coefficients in the full expansion of $P_3$. The nonlinear part of that component is

$$
 Q(x+\bar x,\ y+\bar y+F(x+\bar x)-F(x)-F(\bar x))
 - Q(x,y)-Q(\bar x,\bar y)
 +\tfrac{\epsilon}{2}\big(x(\bar y-F(\bar x))-(y-F(x))\bar x\big).
$$

Two extra degrees beyond (4) are included. For every consistent system all coefficients in these degrees are forced to vanish.

| Rank | Systems | With $F\ne0$ | With $H_3$ | Inconsistent |
| --- | ---: | ---: | ---: | ---: |
| 1 | 380 | 17 | 150 | 45 |
| 2 | 1803 | 45 | 420 | 149 |

All row spaces agree. The script also checks the two free coefficients in Section 7, the binary-form dimensions in degrees four through eight for both radicals, the asymmetric example, and a cancellation with $F=x^2$ and $Q=x^2y-x^4/2$. These are checks on the equations only. Exhaustion and the orbit comparisons are proved above.

## Appendix. Why the reduction in Section 1 applies

For completeness we give the part of the splitting and parameter arguments used here, following the two notes linked in the introduction. This avoids assuming linearizability of arbitrary torus actions on affine space. We use standard characteristic-zero structure theory of linear algebraic groups, including the Levi decomposition and conjugacy, complete reducibility for reductive groups, and the exponential equivalence for unipotent groups.

### Projection to the Levi closure

Let $M$ be the given monoid. Its unit group $G$ is open by [Brion, Theorem 1, p. 9](https://arxiv.org/pdf/1208.0675#page=9), hence dense and connected. There is a closed monoid embedding into $\operatorname{End}(V)$ for some finite-dimensional $V$. Indeed take a space of functions spanned by right translates of finitely many algebra generators of $k[M]$. It is finite-dimensional by expanding the comultiplications of the generators. The operators $f(b)\mapsto f(ba)$ depend regularly on $a$, and evaluation at $b=1$ recovers the generators, giving a closed embedding.

Choose $G=U\rtimes L$ and an $L$-equivariant splitting of a $G$-composition series of $V$. On each successive quotient $U$ is trivial, as the subspace fixed by $U$ is nonzero and $G$-stable. Thus $M$ is block upper triangular, $L$ block diagonal and $U$ block unitriangular. Projection to the diagonal blocks restricts by density to a monoid retraction

$$
 \pi:M\longrightarrow N=\overline L.
$$

Moreover $\pi^{-1}(1)=U$. Every point there is upper unitriangular, and its inverse lies in $M$ by polynomial interpolation of its nonnegative powers along $\exp(t\log u)$. Intersecting with $G$ now gives the assertion.

The variety $N$ is smooth. At $a\in N$ the image of the idempotent derivative $d\pi_a$ on the affine ambient space is exactly $T_aN$. Its rank equals its trace, a regular function with finitely many values on the irreducible $N$, hence constant and equal to $\dim N$.

### A contraction and matrix coordinates

For each nontrivial simple diagonal block $V_i$ let $\rho_i$ be the representation of $L$, and let $\chi_i=\det\rho_i$. These determinants extend multiplicatively to $M$. None can be a trivial character. To see this, recall that a polynomial automorphism $f$ of $\mathbb A^n$ satisfying $f^p=1$ for prime $p$ has a fixed point. Otherwise the Nullstellensatz gives $1=\sum_j h_j(X)(f_j(X)-X_j)$. Reduce this identity and $f^p=1$ modulo a maximal ideal of the finitely generated $\mathbb Z[1/p]$-algebra generated by all coefficients involved. The residue field is finite of size $q$ prime to $p$, since a field finitely generated as a ring is finite. A permutation of $q^n$ points with all cycles of length $p$ is impossible. Now choose an element of prime order in a maximal torus of $L$ acting nontrivially on $V_i$, using a nonzero torus weight and a prime not dividing it in the character lattice. Left multiplication has a fixed point by this argument. If $\chi_i$ were trivial, the corresponding block at this point would be invertible by density, contradicting nontriviality of the action on the block.

No nonempty product of the $\chi_i$ with positive multiplicities can be trivial, since the extending factors would then be units in $k[M]$, hence constant. Restriction of characters to the connected center of $L$ is injective. Consequently zero is outside the convex hull of these restricted characters, since a convex relation could be chosen rational and cleared of denominators. Rational strict separation gives a central cocharacter $\lambda$ pairing positively with all $\chi_i$. Thus on each nontrivial block $\lambda(t)$ is scalar of positive degree. The limit at zero is the zero $e$ of $N$, acting as identity on trivial blocks and zero on the others. If $L$ is trivial, simply take $e=1$ and the constant cocharacter.

The coordinate ring of $N$ is positively graded with constants in degree zero by left multiplication by $\lambda$. The entry spaces of the nontrivial blocks together span the cotangent space at $e$ after passage to linear parts, since the entries generate the ring. As modules under left and right $L$ these entry spaces come from the simple modules $V_i^*\otimes V_i$ for $L\times L$, the two factors acting separately. We can select whole blocks whose images are a direct sum filling the cotangent space. Their entries generate $k[N]$ by induction on the grading, since the square of the maximal ideal at $e$ consists in each degree of sums of products of lower positive degrees. There are exactly $\dim N$ selected entries by smoothness, hence no relations. Projection to the selected blocks is a multiplicative isomorphism to a product of full matrix spaces. Its units are $L$, since $N\cap G=L$ by closedness of $L$ in $G$. In particular $r=\sum d_i$. For the reductive case compare [Arzhantsev, Avdeev and Zaitseva, Theorem 3](https://arxiv.org/pdf/2412.09559v3#page=18).

### Splitting off the fixed locus

Put $Y=eMe$, $q(a)=eae$, and $F_+=q^{-1}(e)$. The action $a\mapsto\lambda(t)a\lambda(t)$ extends to zero with value $q(a)$. The variety $Y$ is fixed pointwise by left and right $L$, and is a unipotent group with identity $e$. Indeed restriction to $eV$ realizes it as a closed submonoid of the upper unitriangular group, and the polynomial interpolation argument above gives inverses.

We need a regular map $\sigma:Y\to U$ with $\sigma(y)e=y$, $\sigma(e)=1$ and image centralizing $L$. First $Y\subset Ue$. The dense orbit $Ge=Ue$ is the unique open $G$-orbit in $Me$. Right multiplication by each $y\in Y$ is a $G$-equivariant automorphism of $Me$, so preserves this orbit and sends $e$ to $y$.

The stabilizer $U'$ of $e$ for the left $U$-action is $L$-stable under conjugation. In $\mathfrak u=\operatorname{Lie}U$ choose an $L$-stable complement $D$ of $\operatorname{Lie}U'$ compatible with the lower central filtration. This is obtained by splitting each successive filtration quotient and the image of the filtered subspace there, then lifting equivariantly. The map

$$
 D\times\operatorname{Lie}U'\longrightarrow U,\qquad
 (d,v)\longmapsto\exp(d)\exp(v)
$$

is a polynomial isomorphism. In logarithmic coordinates the degree-one components are recovered by linear splitting. In filtration degree $j$ every bracket involving an unknown component of degree at least $j$ vanishes modulo degree $j+1$, so one recovers the next components by the same linear splitting after subtracting known terms. This proves polynomial invertibility by induction. The first coordinate is constant on the fibers $uU'$ of the orbit map and identifies the homogeneous space $U/U'=Ue$ with $D$. Thus $ue\mapsto\exp(d)$ is an $L$-equivariant section for conjugation. Restrict it to the fixed locus $Y$ to get $\sigma$. Its values commute with $e$ by density of $L$ in $N$.

There are now mutually inverse equivariant isomorphisms

$$
 Y\times F_+\longrightarrow M,\quad (y,a)\longmapsto \sigma(y)a,
 \qquad
 b\longmapsto (q(b),\sigma(q(b))^{-1}b).
$$

Indeed $q(\sigma(y)a)=\sigma(y)q(a)$, and $\pi(\sigma(y)a)=\pi(a)$. In particular $F_+$ is smooth and irreducible, and contains $N$.

### Linear coordinates and isomorphisms

The grading on $k[F_+]$ from the contraction $a\mapsto\lambda(t)a\lambda(t)$ is positive with constants in degree zero, and commutes with the two $L$-actions. The entries of $N$ pulled back by $\pi$ inject as a graded subspace of the cotangent space at $e$ by restriction to $N$. The kernel of cotangent restriction to $N$ is an invariant complement. Lift this kernel equivariantly to homogeneous functions on $F_+$ by complete reducibility in each finite-dimensional degree, subtracting pullbacks of their restrictions to $N$ to make them vanish on $N$. The same induction on positive degrees and dimension count as above give $F_+\simeq N\times W_+$, with projection $\pi$ and with $N$ the zero section. Using logarithmic coordinates on $Y$ gives $M\simeq N\times W$, $W=\operatorname{Lie}Y\oplus W_+$. Left and right $L$ act linearly on $W$. Their actions extend linearly to $N$ by density and regularity, and the fiber over $1$ is $U$.

With scalar factors these actions diagonalize simultaneously, and have nonnegative weights by polynomiality. In the coordinates $(g,X)$ the element with $g$ invertible is the product of $(1,B(g)^{-1}X)$ and $(g,0)$. Conjugation on $U$ by $(g,0)$ is $C(g)$. Multiplying two such products gives (2) by equivariance. Its expansion forces (1), and conversely (1) gives a polynomial law associative and unital by density, with no further units by projection to $N$. In the matrix case here $W$ has dimension one. Each character on the units is a product of determinant powers by triviality on the special linear factors, and all powers are nonnegative by polynomiality. The same multiplication gives the line formula of Section 1.

Finally an isomorphism of monoids takes unit groups and unipotent radicals to each other. By Levi conjugacy we can arrange for the Levi closures to match. An isomorphism $\psi:N\to N'$ sends zero to zero. If $J=d_0\psi$, differentiation in $Y$ at zero gives $J(XY)=\psi(X)J(Y)$. Hence $J(X)=\psi(X)J(1)$ and surjectivity makes $J(1)$ invertible in the product of matrices. Thus $\psi$ is linear, so permutes equal-size factors up to inner automorphisms by the matrix algebra isomorphism theorem. Remove those inner automorphisms by conjugation. For a point base nothing needs to be done.

After this normalization the projection is preserved on units by their factorization, hence everywhere. The fiber differential at $(e,0)$ intertwines both linear actions, proving the claimed invariance of pairs or characters. On units the isomorphism is necessarily $(g,X)\mapsto(g,B'(g)f(B(g)^{-1}X))$ for the induced equivariant isomorphism $f$ on $U$. For scalar factors the absence of negative powers in this map and its inverse is precisely the two filtered tests. This proves the reduction used above.
