# How often can the unipotent radical reappear under toric blow-ups?

Start with a smooth complete toric $n$-fold over an algebraically closed field of characteristic zero. Blow up closures of torus orbits in succession. Count the maximal consecutive runs of varieties for which $R_u(\operatorname{Aut}^0 X)$ is nontrivial. There are at most $n$ runs. The bound is attained in dimension three.

For a complete smooth fan write $R$ for the Demazure roots. Its unipotent radical has dimension equal to the number of roots $m$ for which $-m$ is absent. Subdivision adds a ray $w$ that is a positive sum of old rays. A root with distinguished ray $w$ would be nonnegative on all old rays and negative on their sum. Thus the update consists exactly of discarding old roots with $\langle m,w\rangle<0$. [Automorphisms of complete toric varieties](https://arxiv.org/abs/math/0407491).

At a transition from a trivial to a nontrivial radical choose a surviving $m_i$ whose opposite has just disappeared, and let $w_i$ be the ray added. Then $\langle m_i,w_i\rangle>0$. At an earlier such transition $w_j$, both signs of $m_i$ still survived, so $\langle m_i,w_j\rangle=0$ for $j<i$. The resulting triangular pairing matrix proves that the $m_i$ are independent. All were symmetric roots of the original fan.

If the starting radical is trivial this already gives the bound. Otherwise there is also an initial run. To count it, embed the character lattice in the lattice of pairings with all primitive rays. Symmetric roots are differences of coordinate units. Partition coordinates by the equivalence relation these differences generate. Every vector in their linear span has sum zero in each block. A root with one entry $-1$ and all others nonnegative can satisfy this only if it has exactly one entry $+1$ in the same block, in which case its negative is also a root. An initially unpaired root is therefore outside the span. That span has dimension at most $n-1$, leaving room for the initial run.

For a sharp example start from $\mathbb P^3$ with rays $v_0=(-1,-1,-1)$ and $v_1,v_2,v_3$ the standard basis. Put $a=v_0+v_1$, $b=v_2+v_3$. In each step insert the sum of the two indicated rays.

| Centre | Initial | $v_0,v_1$ | $v_2,v_3$ | $v_0,a$ | $v_1,a$ | $v_2,b$ | $v_3,b$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Dimension of the unipotent radical | 0 | 4 | 0 | 1 | 0 | 1 | 0 |

Initially the twelve roots have values $-1,+1$ on an ordered pair of distinct rays and zero elsewhere. Applying the discard rule gives the table. After the first two subdivisions the maximal cones have generators $c,v_i,v_j$ with $c\in\{a,b\}$, $i\in\{0,1\}$ and $j\in\{2,3\}$. Each remaining pair is a face until its step. The [exact fan check](check_blowups.py) verifies the centres, unimodularity and counts using only integer arithmetic.
