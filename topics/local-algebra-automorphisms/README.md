# Cubic algebras with isomorphic full automorphism groups

Over $\mathbb C$, how much of a local Gorenstein algebra with Hilbert function $(1,n,n,1)$ is determined by its algebraic automorphism group? For $n\ge3$ there is a family of dimension $\binom n3$ in the moduli of algebra isomorphism classes on which the full group is constant up to isomorphism. Already at length eight the family has a parameter. A separate [quadratic-pencil criterion](quadratic-pencils.md) treats algebras with two-dimensional socle.

## The unipotent kernel

Let $V$ have dimension $n$ and let $F$ be a symmetric trilinear form for which the contractions $F(x,-,-)$ span an $n$-dimensional space. Put

$$
A_F=\mathbb C\oplus V\oplus V^*\oplus\mathbb Cz,\qquad
xy=F(x,y,-),\quad x\alpha=\alpha(x)z.
$$

Here $x,y\in V$ and $\alpha\in V^*$. The other products in positive degree vanish. Symmetry gives associativity and the pairings into $\mathbb Cz$ are perfect. These algebras represent all local Gorenstein algebras with this Hilbert function. Two represent the same isomorphism class precisely when the cubics are projectively equivalent. [Elias and Rossi, Theorem 3.3 and Corollary 3.5](https://arxiv.org/abs/0911.3565).

Write $H_F=\{g\in GL(V):g^*F=\chi(g)F\}$. An element of $H_F$ acts in degrees one, two and three by $g$, $\chi(g)(g^{-1})^*$ and $\chi(g)$ respectively. Passing to the associated graded algebra and using this lift gives $\operatorname{Aut}(A_F)=U_F\rtimes H_F$. The kernel $U_F$ acts trivially on every graded piece and is unipotent.

A derivation in its Lie algebra has parameters $v\in V$, $K\in\Lambda^2 V^*$, $c\in V^*$ and acts by

$$
x\longmapsto \tfrac12F(v,x,-)+K(x,-)+c(x)z,\qquad
\alpha\longmapsto\alpha(v)z,\qquad z\longmapsto0.
$$

Indeed if $B$ is its component $V\to V^*$, the Leibniz rule on $xy$ prescribes $B(x)(y)+B(y)(x)=F(v,x,y)$. This is the only restriction. The bracket of $(v,K,c)$ and $(w,L,d)$ has only the last component $L(-,v)-K(-,w)$. It is independent of the cubic. Exponentiation therefore identifies all kernels with one two-step group $U_n$. Conjugation by $g\in H_F$ has the form

$$
(v,K,c)\longmapsto\big(gv,\chi(g)(g^{-1})^*K,\chi(g)(g^{-1})^*c\big),
$$

where pullback on $K$ acts in both slots. This records the action of the finite components as well.

## The moduli parameter

For $n\ge4$ a general smooth cubic has trivial projective stabilizer. Its full group is $U_n\rtimes\mathbb G_m$, with weights $1,1,2$ in the three parameter spaces above. Dividing the projective space of cubics by $PGL_n$ leaves dimension $\binom{n+2}{3}-1-(n^2-1)=\binom n3$. [Poonen, Theorem 1.5](https://math.mit.edu/~poonen/papers/projaut.pdf).

For $n=3$ take Hesse cubics $X^3+Y^3+Z^3-3sXYZ$. All are preserved by the same group of permutations and diagonal matrices whose entries are cube roots of unity with product one. This group has order $54$ and its image in $PGL_3$ has order $18$. For smooth curves with $j\ne0,1728$ that is the whole projective stabilizer. Thus $H_F$ consists of scalar multiples of that same group, and $\chi$ is the cube on scalars and one on the finite subgroup. The displayed action proves that the full automorphism group is constant throughout this locus. It has dimension $10$ and $18$ components. [Bonifant and Milnor, Corollary 3.10](https://ems.press/content/serial-article-files/44343?nt=1).

For explicit pairwise nonisomorphic members take $q=j/(j-1728)$ and $F_j=Y^2Z-X^3+3qXZ^2+2qZ^3$. The Weierstrass formula gives $j(F_j)=1728q/(q-1)=j$. Distinct values therefore give distinct algebras with the same full group, even when the isomorphism type includes its disconnected part.
