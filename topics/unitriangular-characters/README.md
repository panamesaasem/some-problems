# Low-order terms in a unitriangular character count

Let $N_{n,e}(q)$ count the complex irreducible characters of $\mathrm{UT}_n(\mathbb F_q)$ of degree $q^e$, and set $t=q-1$. Marberg decomposes this count over set partitions $\Lambda$ of $\{1,\dots,n\}$. An arc joins consecutive elements of a block; a partition with $r$ arcs contributes $t^r N_{\Lambda,e}(q)$. The factor counts constituents for a fixed choice of nonzero labels. The literature proves polynomiality with nonnegative coefficients for $e\le8$ and arbitrary $n$. [Marberg, equation (2.5) and Theorems 3.1 and 3.5](https://arxiv.org/html/1012.2341v2).

## A calculation beyond degree $q^8$

For $n=20$ and $e=12$ one obtains the arithmetic congruence

$$N_{20,12}(q)\equiv 7t+902t^2\pmod{t^3}.$$

Only zero, one and two arcs can matter. The empty partition contributes to $e=0$ only. For a single arc $(i,k)$ the degree exponent is $k-i-1$, giving seven choices. For two arcs write $d=\sum(k-i-1)$ and let $c=1$ if their endpoints alternate strictly, $c=0$ otherwise. Marberg's crossing algebra is zero or one-dimensional with zero multiplication in these cases. There is no nontrivial product in its central extension. Consequently the constituent count is $q^c$ at $e=d-c$ and zero otherwise. For two arcs satisfying this degree constraint, $t^2 q^c\equiv t^2$.

The counts are 580 noncrossing pairs and 322 crossing pairs. Pairs sharing exactly one endpoint are admissible when the end of one is the start of the other. Run [check_arcs.py](check_arcs.py) with Python 3 to reproduce the enumeration.

## Proposed extension through order eight

The proposed statement is that for each fixed $n,e$ there is $P_{n,e}\in\mathbb Z_{\ge0}[t]$ of degree at most eight with $N_{n,e}(q)\equiv P_{n,e}(q-1)\bmod (q-1)^9$ for all prime powers $q$. Such a polynomial, if it exists, is unique by evaluating the difference at unbounded $q$. The reduction discards partitions with at least nine arcs and removes isolated vertices, with the appropriate shift to the degree exponent. The difficult cases are seven disjoint arcs (a matching on fourteen vertices, requiring two terms) and eight arcs (requiring one term). A proposed argument uses fixed characters of diagonal scaling groups and a path decomposition of nonzero central products in the crossing algebra. This general argument is not verified by the small computation above.

There is a specific barrier one order further. In Marberg's exceptional example on thirteen vertices the constituent count at $e=20$ equals $3t^4+7t^3+3t^2-t$. Eight arc labels contribute an extra $t^8$, hence this piece has coefficient $-1$ at order nine. Positivity of the total at that order would require information about other partitions. [Marberg, Theorem 3.3](https://arxiv.org/html/1012.2341v2).
