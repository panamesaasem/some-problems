# A nonadditive central bijection in bracket width one

[Sosnov, *Uniqueness of addition in Schrödinger algebras*, Question 4.12](https://arxiv.org/pdf/2611.16812#page=9) asks whether every central map from a perfect Lie algebra of bracket width one is additive. We give a negative answer when infinite dimension is allowed. All vector spaces and tensor products are algebraic.

**Theorem.** Over each field $k$ of characteristic zero there are a perfect Lie algebra $G$ of bracket width one and a nonadditive bracket-preserving bijection $G\to S$ to another Lie algebra over $k$. The bijection is central in the sense of [Definition 4.7](https://arxiv.org/pdf/2611.16812#page=8). Over countable fields the examples can be taken countably dimensional.

The two Lie rings can even be chosen nonisomorphic. We also obtain a nonadditive central involution of a single Lie algebra that fixes its one-dimensional center pointwise. For the [positive finite-dimensional theorem over algebraically closed fields of characteristic zero and a general obstruction criterion](central-maps.md), see the companion note. The main construction preserves a lower bound of three on the bracket length of one central element while forcing width one in the quotient by its line.

## 1. The extension lemma

Let $L$ be a Lie algebra with a nonzero central element $c$ which is not a sum of two brackets. We include zero brackets in this convention. Put $g=L/kc$. Choose $z\in L$ whose image in $g$ is not a single bracket, so $z,c$ are linearly independent. In particular

$$
 c\notin kz+[z,L].
 \tag{1}
$$

Indeed $c=\lambda z+[z,w]$ would give either a single bracket for $c$ or a single bracket for the image of $z$.

Adjoin two generators $a,b$ freely to $L$ subject to
$$
 [a,b]=z,\qquad [a,c]=[b,c]=0,
$$
and denote the result by $E$. Write $F$ for the free Lie algebra on $a,b$. Equivalently
$$
 E=L*_{kz+kc}(F\oplus kc),
$$
where $z$ in $F$ stands for $[a,b]$. Both factors embed by the usual PBW normal form for an amalgam. We give details of the normal forms below.

**Extension lemma.** The element $c$ is still not a sum of two brackets in $E$.

The proof uses the following three facts. The first is a criterion for freeness of certain graded subalgebras. The other two treat brackets whose first entries lie in one factor of the amalgam.

### 1.1. A free product of abelian Lie algebras

Give the abelian Lie algebras $P,Q$ degree one, and form $D=P*Q$. A graded subalgebra $H\subset D$ with
$$
 \dim(H\cap P)\le1,\qquad \dim(H\cap Q)\le1
$$
is free on any homogeneous lifts of a basis of $H/[H,H]$.

Here are details. We write $U$ for the universal enveloping algebra functor and $H_i$ for ordinary Lie homology. Put $M=U(D)\otimes_{U(H)}k$. PBW and Shapiro give $H_2(H,k)=H_2(D,M)$. The free product sequence gives
$$
 H_2(D,M)\simeq H_2(P,M)\oplus H_2(Q,M).
$$
Indeed the augmentation ideal of $U(D)$ as a right module is the direct sum of the right modules induced from the augmentation ideals of $U(P),U(Q)$, by the first nonempty block of an alternating word. Dimension shifting gives the formula.

For $J=P\cap H$ filter $M$ by the number of factors from a vector-space complement of $P+H$ in $D$, putting the $P$-letters first and the $H$-letters last in a PBW basis. Its successive quotients as $P$-modules are
$$
 U(P)\otimes_{U(J)}\operatorname{Sym}^n(D/(P+H)).
$$
The action of $J$ on the symmetric power comes from the adjoint action. To see the formula, move a letter of $J$ past the complement factors. The commutator terms in $P+H$ lower their number, and the remaining terms give exactly the indicated action. Indeed, after a commutator replaces one complement letter, the affected product, without its initial $P$-block, has ordinary length $n$. Any further commutator while reordering it has length at most $n-1$, hence at most $n-1$ complement letters, even though $P+H$ need not be a subalgebra. PBW gives the underlying vector-space isomorphism. Each quotient has zero second $P$-homology by Shapiro since $\dim J\le1$. The filtration is increasing and exhaustive, so the same holds for $M$. The proof for $Q$ is identical.

Thus $H_2(H,k)=0$. The asserted lifts generate by positivity of the grading. Present $H$ on these free generators with relation ideal $R$ in a free algebra $T$. Then $R\subset[T,T]$ and the homology five-term sequence gives $R/[T,R]=0$. A lowest homogeneous degree rules out $R\ne0$. For related applications of homology to graded Lie subalgebras see [Blumer, §§1–2](https://arxiv.org/pdf/2201.03034#page=11).

In particular, two independent commuting homogeneous elements of $D$ must both be in $P$ or both in $Q$. Otherwise the abelian algebra they span would satisfy the criterion and be free.

### 1.2. Projection to the old factor

There exists an $L$-equivariant linear retraction $E\to L$ for the adjoint action.

To see this, quotient first by $kc$. The enveloping algebra of $E/kc$ has the relations for $g$ together with $ba=ab-\bar z$, where $\bar z$ is the image of $z$ in $g$. Take a PBW basis of $g$. The usual PBW reductions within $g$ and this extra rule yield normal words with each $g$-block ordered and each consecutive $a,b$-block ordered. The extra leading word $ba$ has no overlap with itself or any old leading word. The reductions terminate by length and then inversions inside the blocks. In particular the old algebra embeds. The same normal form with $c$ moved past $a,b$ to a fixed end works before taking the quotient, or one may use the amalgam normal form of Section 1.3.

Filter $E$ by the total number of $a,b$ letters. In positive degrees the associated graded is the positive part of
$$
 D'=g*(ka\oplus kb),
$$
with $g$ in degree zero and $a,b$ commuting in degree one. This follows from the normal words, or by applying filtered PBW to them. Each positive component of $U(D')$ is free over $U(g)$ under the adjoint action. Indeed the free product normal form gives direct sums of spaces
$$
 U(g)\otimes W\otimes U(g),
$$
where the exterior blocks carry left and negative right multiplication and $W$ consists of the intervening blocks. The diagonal tensor product of a free Lie module with any module is free. This follows, for example, by applying the diagonal action to the vectors $1\otimes v$ for a basis of the second module and using the first PBW degree. Symmetrization splits $D'$ off $U(D')$ equivariantly, so its positive components are projective $U(g)$-modules. The action of $L$ on $E$ factors through $g$ since $c$ is central. We may therefore split each step of the filtration over $U(g)$, giving the retraction.

Consequently $c=[x,t]+[y,s]$ with $x,y\in L$ and $t,s\in E$ would give a sum of two brackets for $c$ in $L$.

### 1.3. Coinvariants for the new factor

We claim that
$$
 c\notin [F,E].
 \tag{2}
$$
This takes more work, since the generators $a,b$ have a prescribed bracket in $L$.

Filter $E$ by the number of letters from $L$ outside $kz+kc$. Thus $F\oplus kc$ has degree zero. Write $V=L/(kz+kc)$ as a $kz$-module under $\operatorname{ad} z$. In positive degrees the associated graded is the positive part of
$$
 D''= F*_{kz}(kz\ltimes V),
$$
with $V$ abelian in degree one. The degree zero of $\operatorname{gr}E$ also contains the extra central line $kc$.

We recall the normal form used here. For a Lie amalgam $A_1*_{J} A_2$, choose ordered bases of complements of $J$ in the two factors, with a basis of $J$ ordered last in each. The enveloping algebra has a basis of alternating nonempty ordered complement blocks followed by an ordered $J$-block, allowing an empty final block or no complement blocks. To check this, apply the PBW ordering rules in each factor and leave pairs of letters in different complements unordered. All overlapping reductions occur within a single factor, since a shared letter from $J$ is ordered after both complements. Termination follows by length and inversions in a common total order. This also proves the embeddings. For our filtration the same words with a fixed number of old complement letters form a basis in the associated graded, giving the stated Lie algebra by PBW.

We first prove
$$
 H_1(F,D''_n)=0\qquad(n\ge2).
 \tag{3}
$$
Use $A=U(F)$, $C=k[z]$, $B=U(kz\ltimes V)$ and $B_i=\operatorname{Sym}^i(V)\, C$. For fixed $n>0$ the space $U(D'')_n$ has an increasing filtration by the number $r$ of positive $B$-blocks, preserved by the adjoint action of $F$. The successive quotients are direct sums, over $i_1+\cdots+i_r=n$ with all $i_j>0$, of
$$
 A\otimes_C B_{i_1}\otimes_C(A/C)\otimes_C B_{i_2}
 \otimes_C\cdots\otimes_C(A/C)\otimes_C B_{i_r}\otimes_C A .
 \tag{4}
$$
For $r=1$ the expression is $A\otimes_C B_n\otimes_C A$. These descriptions follow by multiplication from the normal form. An interior $A$-block in $C$ merges its adjacent $B$-blocks, lowering $r$.

Write (4) as $A\otimes_C M$. Under the adjoint action on the outer factors this is isomorphic to the module induced from the action $m\mapsto zm-mz$ on $M$. Indeed, from that induced module send $1\otimes m$ to $1\otimes m$ and extend by the adjoint action. This respects $z$, and is triangular with diagonal one in the PBW degree of the first factor taken in a right $C$-basis of $A$. Equivalently the formula is $u\otimes m\mapsto\sum u_{(1)}\otimes m S(u_{(2)})$ in coproduct notation with antipode $S$.

Choose a homogeneous complement $W$ of $kz$ in $F$ for the ordinary free Lie grading. It is stable under $\operatorname{ad} z$ and free as a $C$-module for that action. In fact $\operatorname{ad} z$ is injective there. In the free associative algebra on $a,b$, the centralizer of $ab-ba$ is $k[z]$. For a homogeneous element commuting with $z$, its leading word in degree-lex order with $a>b$ must commute with $ab$, so is a power of $ab$. Subtracting the corresponding multiple of a power of $z$ proves the assertion. PBW gives $F\cap k[z]=kz$. Injectivity and the positive grading now give freeness by choosing graded complements to the image of $\operatorname{ad} z$.

By PBW, $A=\operatorname{Sym}(W)\, C$ using symmetrization, with the displayed decomposition compatible with $\operatorname{ad} z$. Thus the $kz$-module $M$ for the action $zm-mz$ is the ordinary tensor product of the spaces $\operatorname{Sym}^{i_j}(V)$, a factor $\operatorname{Sym}^{>0}(W)$ for each interior $A/C$, and a final $A$ with its adjoint action. This follows by successively using the right $C$-free decompositions and moving $z$ across each tensor sign. Positive symmetric powers of $W$ are projective over $C$, since they split off tensor powers in characteristic zero and a diagonal tensor product with a free factor is free. Consequently for $r\ge2$ the first $F$-homology of (4) vanishes by Shapiro.

For $r=1$ Shapiro gives
$$
 H_1(F,A\otimes_C B_n\otimes_C A)
 \simeq \ker\bigl(z:\operatorname{Sym}^n(V)\otimes A\to
 \operatorname{Sym}^n(V)\otimes A\bigr).
$$
The kernel lies in $\operatorname{Sym}^n(V)\otimes k[z]$ by the same decomposition of $A$, since the remaining summand is projective and thus torsion-free over $C$. Under the induction isomorphism these cycles are represented by $z\otimes m$ with $m\in B_n$ inside the single-block space. To justify this representative, restrict the right Chevalley–Eilenberg resolution of $k$ over $A$ to $C$. It remains a free resolution by PBW. The inclusion of the Chevalley–Eilenberg resolution for $kz$ lifts the identity on $k$ and thus computes the Shapiro isomorphism after tensoring. In degree one this sends $z\otimes m$ to $z\otimes(1\otimes m)$, which has the claimed form under the induction isomorphism.

The long exact sequences of the block filtration now show that $H_1(F,U(D'')_n)$ is generated by images of those single-block cycles. The PBW symmetrization projection $U(D'')\to D''$ is $F$-equivariant and preserves degree. It takes $B$ into $kz\ltimes V$ by naturality and so kills $B_n$ for $n\ge2$. It splits the inclusion of $D''$, which proves (3).

Write $E_{\le n}$ for the filtration under consideration. By (3) the maps on coinvariants
$$
 H_0(F,E_{\le n-1})\longrightarrow H_0(F,E_{\le n})
$$
are injective for $n\ge2$. It remains to compute the image of $c$ in $H_0(F,E_{\le1})$.

As an $F$-module, $E_{\le1}$ is the sum of $F\oplus kc$ and $A\otimes_C L$ with the two copies of $kz+kc$ identified, imposing all $F$-translates of these identifications. Here $L$ carries the adjoint $z$-action. The map to $E_{\le1}$ is given by the adjoint action. To verify the presentation, quotient by the degree-zero part. What remains on the presenting side is $A\otimes_C V$, and indeed $D''_1=A\otimes_C V$. This last assertion follows directly by sending $D''$ to $F\ltimes(A\otimes_C V)$, with $v\mapsto 1\otimes v$, which gives the inverse on degree one. The degree-zero factor already embeds in $E$.

Passing to coinvariants gives the sum of $F/[F,F]\oplus kc$ and $L/[z,L]$, identifying the two copies of $c$ and killing the class of $z$ since $z=[a,b]$. Thus $c$ survives by (1). This proves (2).

## 2. Reducing a sum of two brackets

Suppose $c$ is a sum of at most two brackets in $E$. Use a third filtration, this time on $E/kc$, putting every basis vector of $g$ and both $a,b$ in degree one. By the normal words of Section 1.2 its associated graded is
$$
 D=P*Q,\qquad P=g\text{ with zero bracket},\quad Q=ka\oplus kb\text{ abelian}.
$$
The degree of a noncentral-line entry of $E$ will mean the degree of its image in this filtration. Terms in $kc$ can always be discarded from bracket arguments.

Represent the proposed equality by a bivector $\omega$ in $\bigwedge^2(E/kc)$ of rank $2$ or $4$. Bracketing lifts is well defined since $c$ is central. Among all presentations as a sum of one or two brackets choose one with minimum sum of entry degrees, discarding zero brackets. We may assume the leading symbols of all entries are linearly independent. Here is the elementary filtered linear algebra involved. On the support of $\omega$ take a filtration-adapted basis ordered by increasing degree. Its degree sum is no larger than that for any spanning list of arguments, as seen by counting dimensions above each filtration step. To put the bivector into paired form, pair the last basis vector with the largest index having nonzero coefficient against it. Replace that partner by the corresponding combination of it and earlier vectors. Then change the last vector by earlier vectors to eliminate the other terms involving the partner. Repeating on the remaining indices preserves an adapted basis. Scalars can be absorbed in one member of each pair. The resulting list has independent leading symbols and realizes the minimum.

At the highest sum of degrees of a pair we have a zero bracket sum in $D$. If only one pair contributes, its symbols commute, so by Section 1.1 both have degree one. There is then no strictly lower pair.

When all entries have degree one, $\omega$ lies in $\bigwedge^2 P\oplus\bigwedge^2 Q$, since the mixed brackets in degree two of $D$ are independent by the free product normal form. Ranks of the two parts add. An old part of rank four would already write $c$ as two brackets in $L$. If the $Q$-part is nonzero, we get $c=\lambda z+[x,y]$ in $L$ with $\lambda\ne0$, contrary to the choice of $z$. The case of rank two in the old part alone is excluded as well.

Otherwise both pairs contribute at the top and, after interchanging pairs and adjusting signs, the equality is
$$
 c=[X,T]+[Y,Z],\qquad
 \deg X\le\deg Y\le\deg Z\le\deg T,
 \qquad \deg X+\deg T=\deg Y+\deg Z.
$$
Write $x,y,s,t$ for the four respective leading symbols of $X,Y,Z,T$ and $H$ for the graded algebra they generate in $D$. We have
$$
 [x,t]+[y,s]=0.
$$

Suppose first $H$ satisfies the freeness criterion of Section 1.1. In its abelianization the images of $x,y$ are independent. There is no nonzero bracket of degree at most $\deg y$ formed from the generators, since the only possible generator of strictly smaller degree is $x$. Passing to the quotient by triple brackets in the free Lie algebra $H$ gives
$$
 \bar x\wedge\bar t+\bar y\wedge\bar s=0
 \quad\text{in }\bigwedge^2 H_{\mathrm{ab}} .
$$
Projecting onto the mixed terms for a complement to $\langle\bar x,\bar y\rangle$ shows that $\bar s,\bar t$ lie in this span. Consequently $H$ is free on $x,y$. There are homogeneous Lie polynomials $S(x,y)=s$ and $T_0(x,y)=t$, with the corresponding weighted degrees. Freeness makes
$$
 [x,T_0(x,y)]+[y,S(x,y)]=0
$$
an identity in two free variables. Subtract $T_0(X,Y)$ from $T$ and $S(X,Y)$ from $Z$. The equality for $c$ is unchanged and the degrees drop, contrary to minimality.

It remains that $H$ meets one of $P,Q$ in dimension at least two. Such an intersection has degree one. Since the four degrees are ordered with equal pair sums and they are not all one, exactly the first two are one. Thus $x,y$ both lie in the same factor. Their lifts lie in $L$ or in $ka+kb$ up to central-line terms. The former possibility contradicts the retraction of Section 1.2, and the latter contradicts (2). This proves the extension lemma.

## 3. Forcing width one in the quotient

Start with $L_0=V_0\oplus\bigwedge^2 V_0$, the free two-step nilpotent Lie algebra on a six-dimensional space with basis $e_1,\ldots,e_6$, and let
$$
 c=e_1\wedge e_2+e_3\wedge e_4+e_5\wedge e_6 .
$$
It is central and has bracket length three by its rank. At each round well-order the elements of the current algebra. For each in turn, if its image modulo $kc$ is still not a single bracket, apply the extension lemma with this element as $z$. At limit stages take unions. After a round every element present at its start becomes a single bracket modulo $kc$. Take the union $L_\infty$ of countably many rounds. Every proposed expression of $c$ as two brackets would occur at a single stage and is therefore impossible. Its expression as three brackets survives. Over a countable field every round is countable, so $L_\infty$ is countably dimensional.

Put $g_\infty=L_\infty/kc$. Every $x\in g_\infty$ has a unique lift $s(x)$ that is a single bracket. Indeed two different such lifts would express a nonzero multiple of $c$ as a difference of two brackets. It follows that
$$
 [s(x),s(y)]=s([x,y]).
$$
The section $s$ cannot be additive. Applying additivity to the three original brackets summing to $c$ would give $0=c$ since $s(0)=0$ and all three are already the unique bracket lifts.

## 4. Making the defects images of central elements

We need an auxiliary perfect Lie algebra $h$ of width one with a central line $kd$. Here is a construction over every field of characteristic zero. Let $U=k^2$ with determinant form $\delta$, and put $W=U\oplus U$ with the invariant alternating form
$$
 \Omega((u_1,u_2),(v_1,v_2))=\delta(u_1,v_2)+\delta(u_2,v_1).
$$
Take $h=\mathfrak{sl}_2(k)\ltimes(W\oplus kd)$ with $[u,v]=\Omega(u,v)d$ and $d$ central.

For $(X,w,\tau d)$ with $X\ne0$, choose an invertible traceless $A$ orthogonal to $X$ for the trace form. The plane $X^\perp$ cannot be totally isotropic for this nondegenerate three-dimensional form, and $\operatorname{tr}(A^2)=-2\det A$. Since the centralizer of $A$ in $\mathfrak{sl}_2$ is its line, choose $B$ with $[A,B]=X$. Set $v=A^{-1}(w+B u)$ to obtain the desired $W$-coordinate of the bracket of $(A,u,0)$ and $(B,v,0)$. Its central coordinate is
$$
 \Omega(u,A^{-1}w)+\Omega(u,A^{-1}B u).
$$
The second term is a nonzero bilinear form in $u_1,u_2$. Indeed its vanishing identically would imply, by putting $u_1=u_2=p$, that $\delta(p,A^{-1}B p)=0$ for every $p$, so $A^{-1}B$ is scalar, impossible. Choose $u_1$ so the full expression is a nonconstant affine linear function of $u_2$, then obtain the prescribed $\tau$. For $X=0$, $w\ne0$ take $A$ invertible traceless and $B=0$ and use nondegeneracy of $\Omega$. For $X=w=0$ take both matrices zero. This proves width one.

Finally set
$$
 G=g_\infty\oplus h,\qquad
 S=(L_\infty\oplus h)/k(c,-d),\qquad
 \varphi(x,t)=(s(x),t)\bmod k(c,-d).
$$
The domain has width one and hence is perfect. The map is bijective because $s$ is a section and the central line identifies the discrepancy of any lift with a unique shift in $kd$. It preserves brackets. Every additive defect lies in the image of $0\oplus kd$, which is central in the domain. The copy of $L_\infty$ in $S$ is embedded, so the failure of additivity of $s$ persists. This proves the theorem.

## 5. The two Lie rings are not isomorphic

In fact $G$ is decomposable and $S$ is indecomposable, even as Lie rings. A direct summand of a perfect Lie algebra regarded as a Lie ring is automatically $k$-linear. Indeed the summand is perfect and $\lambda[x,y]=[\lambda x,y]$ lies in the same ideal for $x,y$ in it.

The algebra $g_\infty$ has no two nonzero commuting ideals. Given any nonzero $x,y$ together at a stage of the construction modulo $kc$, take a subsequent adjunction of $a,b$. Such adjunctions are cofinal. The initial quotient is not perfect. Each round which adds a pair has nonperfect quotient at its end, since one can map any one of its new generators $a$ to $1$ in the abelian Lie algebra $k$ and everything else among the new generators and the starting algebra to zero. All the right sides $z$ in that round belong to the starting algebra, so this respects every relation. Thus each subsequent round adds a pair as well. Now $[x,[y,a]]\ne0$ by the normal words of Section 1.2. In its expansion the part with the letter $a$ at the right end has coefficient $xy\ne0$ in the old enveloping algebra, a domain by PBW. This proves the assertion. In particular $g_\infty$ is centerless and indecomposable.

Also $h/kd=\mathfrak{sl}_2(k)\ltimes W$ is centerless and indecomposable. In a direct decomposition only one summand could project nontrivially onto the simple quotient. The other would be abelian and perfect. Thus
$$
 S/Z(S)=g_\infty\oplus(h/kd),
$$
since the kernel of this projection is the common central line and the target has zero center.

Suppose $S$ were the direct sum of two nonzero ideals. On projecting to either centerless factor the images are commuting ideals which sum to that factor. Their intersection is central, so one image must vanish by indecomposability. The two factors must be assigned to different ideals, since a central direct summand of a perfect algebra vanishes. The full preimages of the factors in $S$ are the embedded $L_\infty$ and $h$. Both are perfect, the former because it consists of sums of single brackets and multiples of $c$, itself a sum of three brackets. Each preimage lies in its assigned ideal plus the center and hence, by perfectness, in the assigned ideal. This contradicts their nonzero common central line.

## 6. A nonadditive involution fixing the center

Write $d_G=(0,d)$ and $d_S=\varphi(d_G)$, the generators of the two centers. Directly from the formula in Section 4,
$$
 \varphi(u+\lambda d_G)=\varphi(u)+\lambda d_S .
$$
On the central quotient
$$
 K=(G\oplus S)/k(d_G,-d_S)
$$
define $\Psi$ on classes by
$$
 \Psi\big(\overline{(u,v)}\big)=
 \overline{\big(\varphi^{-1}(v),\varphi(u)\big)} .
$$
The translation identity makes this well defined. It is an involution and preserves brackets, since both $\varphi$ and its inverse preserve brackets. The algebra $S$ inherits width one from $G$ by surjectivity of $\varphi$. Direct sums and quotients preserve width at most one, so $K$ has width one.

The common line generated by the image of $(d_G,0)$ is the entire center of $K$, since the quotient by it is the product of the two centerless quotients in Section 5. The involution fixes this line pointwise. Both $\varphi$ and its inverse induce additive maps modulo the respective centers, so every defect of $\Psi$ lies in this fixed line. Thus $\Psi$ is a central map. Between the embedded copies of $G$ and $S$ its restriction is precisely $\varphi$, so it is nonadditive.

## 7. An indecomposable version

One can also make the domain of the involution indecomposable. Take two copies $L_1,L_2$ of $L_\infty$ with central elements $c_1,c_2$ and set
$$
 K'=(L_1\oplus L_2\oplus h)/
 \operatorname{span}\{(c_1,0,-d),(0,c_2,d)\}.
$$
The embedded central elements now satisfy $c_1=d$ and $c_2=-d$. Each factor still embeds, and the quotient by the common central line is $g_\infty\oplus g_\infty\oplus(h/kd)$, hence centerless. Thus the center is exactly that line.

The map from $g_\infty\oplus g_\infty\oplus h$ sending $(x,y,t)$ to the class of $(s(x),s(y),t)$ is a bracket-preserving bijection, by the section property and the two independent central identifications. It gives width one. Interchanging $x,y$ in these coordinates defines a bracket-preserving involution of $K'$ fixing its center pointwise. It acts additively modulo the center, so is a central map. It sends the three original brackets of Section 3 in $L_1$ to the corresponding three in $L_2$. Their sums are $d$ and $-d$ respectively. Since $d\ne-d$, the involution is nonadditive.

Finally a direct decomposition into two ideals would partition the three centerless factors between the two ideals just as in Section 5. Neither part can be empty, since $K'$ is perfect. The preimage of each individual factor is perfect and lies in the ideal to which that factor was assigned. All three preimages contain the same nonzero line, a contradiction.
