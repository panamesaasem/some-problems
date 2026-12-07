# Embedded dimensions for cubic and quartic strata in three variables

Work in $S=k[x,y,z]$ over an algebraically closed field of characteristic zero, with the origin fixed. The curvilinear component in length $d$ has dimension $2(d-1)$. Counts below include changes of ambient coordinates and the nonhomogeneous tails of relations.

## All embedding-dimension-three quotients with fourth power zero

Let $\mathfrak m^4\subset I$, $H_{S/I}=(1,3,6-q,s)$ and $d=10-q+s$. Write $Q\subset S_2$ for the quadratic initial forms of the relations and $K=I\cap S_3$. Thus $\dim Q=q$, $\dim K=10-s$ and $S_1Q\subset K$. Given these two spaces, the remaining data are a linear map $Q\to S_3/K$: a lift specifies the cubic tail of every quadratic relation. Conversely the graph of any such map, together with $K$ and $\mathfrak m^4$, defines an ideal. Multiplication by a linear form checks this directly. These data are recovered from the ideal, and bases for complements of $Q,K$ give a local free basis for the quotient, hence a flat parameter family.

If $t=\dim S_1Q$ and $b$ is the dimension of the corresponding locus of $Q$, the embedded dimension of this stratum is therefore

$$b+s(10-t-s)+qs.$$

The second term chooses $K/S_1Q$ and the third chooses the tails. There are no cases with $q\ge3$ at $d\ge12$: three independent quadratic leading monomials have at least six cubic multiples. Indeed the three sets of three multiples have pairwise intersection of size at most one, so their union has size at least six. Echelon forms with those initial monomials show $t\ge6$. Thus $6-q\le3$, $s\le4$ and $d\le11$.

For $q=0$ use $(b,t)=(0,0)$. For $q=1$ use $(5,3)$. For a pencil $q=2$ with no common factor, its independent quadratic generators $f,g$ have no linear syzygy, giving $(b,t)=(8,6)$. A pencil with common factor has form $\ell W$, uniquely determined by the common linear factor and a plane $W\subset S_1$. This gives $b=2+2=4$, and its unique linear syzygy gives $t=5$. Substitution gives the following exact dimensions. An empty entry denotes an impossible Hilbert function.

| Length | $q=0$ | $q=1$ | $q=2$ | Curvilinear dimension |
|---:|---:|---:|---:|---:|
| 12 | 16 | 20 | 16 | 22 |
| 13 | 21 | 21 | 14 | 24 |
| 14 | 24 | 20 | — | 26 |
| 15 | 25 | 17 | — | 28 |
| 16 | 24 | 12 | — | 30 |
| 17 | 21 | — | — | 32 |

This rules out a dimension witness among all these cubic strata. On the very-compressed $q=0$ stratum ordinary smoothability is known throughout these lengths. [Douvropoulos, Jelisiejew, Nødland and Teitler, Proposition 1](https://arxiv.org/html/1701.03089v1).

## A full quadratic layer and a quartic top

Write $P_i=k[X,Y,Z]_i$ for the inverse-system spaces, with $S$ acting by differentiation. For $H=(1,3,6,t,r)$ the inverse system contains all forms through degree two. Its homogeneous leading spaces in degrees three and four are $U\subset P_3$, $W\subset P_4$ of dimensions $t,r$. If $D=S_1W$ and $a=\dim D$, differentiation forces $D\subset U$. For each such flag, all maps $W\to P_3/U$ give allowable cubic tails for the quartic generators. All remaining lower terms lie in the included $P_{\le2}$. Projection from the inverse system recovers the leading spaces and the map. Conversely the construction gives a stable subspace of the required dimension and hence an embedded ideal. Thus over a locus of $W$ of dimension $b_a$ the embedded family has dimension

$$b_a+(t-a+r)(10-t).$$

For $r=1$, quartics depending on exactly $a=1,2,3$ essential variables have projective dimensions $2,6,14$ respectively. Choose their essential-variable space in $\mathrm{Gr}(a,3)$ and then the open locus of concise quartics in that space. Substitution yields dimension $29$ for $(1,3,6,5,1)$ and $30$ for $(1,3,6,6,1)$. For example, at $t=6$ the three candidate dimensions are $26,26,30$. A one-step incidence from length $16$ may have dimension $33$ while its length-$17$ projection has dimension $30$. One must account for choices of the intermediate ideal inside each fixed endpoint.

For the pencil stratum $(1,3,6,5,2)$ the formula becomes $b_a+5(7-a)$. A finer research calculation reports $b_5=21$ (rank-two relation) or $19$ (rank-one relation), $b_4=15$, $b_3\le11$ and $b_2=4$. These bounds give a maximum of $31$, one below $32$. They rely on the classification of ternary quartic pencils by their gradient relations, beyond the flag formula proved above. Triples of quartics or a nonzero fifth-degree layer require separate counts.

## What remains

Dimension below $2(d-1)$ leaves open whether every point of the stratum is a limit of curvilinear points *with support fixed*. In particular the dimension-$29$ quartic stratum in length $16$ has a proposed alignment proof using the dominance of an arc parametrization and lifting to filtered tails. A modular Jacobian certificate for that approach gives rank $24$ and a nonzero leading term in a minor of order $40$; the argument for the whole stratum still requires proof review. No new reducibility witness in lengths $12$ through $17$ is supplied here. The general relationship between dimensions in the smoothable punctual locus and curvilinear limits is discussed by [Jelisiejew and Keneshlou](https://arxiv.org/abs/2112.14106).
