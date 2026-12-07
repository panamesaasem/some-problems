# What the Demazure roots remember about a projective bundle

Let $X=\mathbb P_{\mathbb P^s}(\bigoplus_{\nu=0}^r\mathcal O(a_\nu))$, where $s,r\ge1$ and $0=a_0\le\cdots\le a_r$. Consider the full set of Demazure roots as points in the character lattice, forgetting the distinguished ray of each root. Write $0=t_0<\cdots<t_k$ for the distinct twists and $m_i$ for their multiplicities. Two root sets are equivalent if an integral lattice isomorphism takes one onto the other.

| Twists | Complete invariant of the root configuration |
| --- | --- |
| All zero | The unordered pair $\{s,r\}$ |
| Two levels, with gap $d>1$ | $s$, $d$, and the unordered pair $\{m_0,m_1\}$ |
| Two levels, with gap one | The unordered triple $\{s+1,m_0,m_1\}$ |
| Three or more levels | $s$ and the list $(t_i,m_i)$, up to reversing the list and replacing each twist by $t_k-t_i$ |

In particular the roots can agree for nonisomorphic varieties. For different $A,B\ge2$ and $C\ge1$, take a base of dimension $A-1$ with bundle $\mathcal O^{B}\oplus\mathcal O(1)^C$, or a base of dimension $B-1$ with bundle $\mathcal O^{A}\oplus\mathcal O(1)^C$. Their root configurations have the same unordered triple. Their topological Euler characteristics differ by $C(A-B)$ over $\mathbb C$.

## Recovering the data

Use Cox coordinates in two groups of sizes $s+1$ and $r+1$, of degrees $(1,0)$ and $(-a_\nu,1)$ respectively. The character lattice consists of integer exponents $(p,q)$ with $\sum q=0$ and $\sum p=\sum a_\nu q_\nu$. A root is an exponent vector with one entry $-1$ and all others nonnegative. The symmetric roots, whose negatives are also roots, are the within-block coordinate differences. They form $A_s\oplus\bigoplus_i A_{m_i-1}$, interpreting $A_0$ as empty. These descriptions also follow from the homogeneous-coordinate description of toric automorphisms. [Cox, §4 and erratum](https://arxiv.org/abs/alg-geom/9210008).

Let $Q$ be the lattice spanned by the symmetric roots. Recording the sum of the $q$ coordinates in each level identifies $M/Q$ with $\{z\in\mathbb Z^{k+1}:\sum z_i=0\}$. Every block-sum list lifts by choosing one coordinate per block and adjusting one $p$ coordinate. The kernel consists of differences within blocks. Thus the rank of the quotient recovers $k$. The images of the nonsymmetric roots are precisely $e_j-e_i$ with $i<j$. Those that do not split as sums of two such images are the consecutive differences. Their adjacency is detected by addition, which recovers the ordered levels up to reversal.

Above $e_j-e_i$ the roots have a negative unit entry in block $i$, a positive unit in block $j$, and a nonnegative composition of $t_j-t_i$ in the $p$ coordinates. Hence the convex hull of this fibre is a product of simplices

$$
(t_j-t_i)\Delta_s\times(-\Delta_{m_i-1})\times\Delta_{m_j-1}.
$$

Its direction space is $D_{ij}=V\oplus W_i\oplus W_j$, where $V$ and $W_i$ are the spaces of within-block differences. If $k\ge2$, intersecting these direction spaces recovers $V$. One then obtains $s=\dim V$ and $m_i+m_j=\dim D_{ij}-s+2$. Three pairwise sums determine each $m_i$. The cardinality $m_i m_j\binom{s+t_j-t_i}{s}$ of the fibre recovers the gaps.

If $k=1$ and $d=t_1>1$, precisely the edges of the base simplex have lattice length $d$, and they span dimension $s$. All other edges have lattice length one. Removing the $A_s$ component recovers the two multiplicities up to exchange, counting a missing component as multiplicity one. If $d=1$, the ranks of the symmetric components recover the unordered triple by adding one to each rank and filling missing entries with ones. When $k=0$ the two symmetric components alone give the claimed unordered pair.

For sufficiency, reversing the twists uses $(p,q)\mapsto(p,-\operatorname{rev}q)$ in the character lattice. For gap one, negate the zero-twist block to identify the lattice with the triples of integer vectors of lengths $s+1,m_0,m_1$ whose sums are equal. The nonsymmetric roots have one positive unit in each block. All block permutations now give integral symmetries. When all twists are zero the base and fibre factors can be exchanged directly.
