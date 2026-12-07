# Derivations that lift to a finite module

Let $B$ be a finite local commutative $\mathbb C$-algebra of embedding dimension two and $M$ a nonzero finite $B$-module. Put $a=\dim(M/\mathfrak m_BM)$ and $s=\dim\operatorname{Soc}_B M$. Call a derivation $\delta$ liftable if a complex linear $T:M\to M$ satisfies $T(bm)=\delta(b)m+bT(m)$. If $o$ is the codimension of the space of liftable derivations in $\operatorname{Der}B$, then

$$
\dim\operatorname{End}_B M-o\ \ge\
\max\left\{2s-1+\binom a2,\ 2a-1+\binom s2\right\}.
$$

Equivalently, $o$ is the rank of the obstruction map into $\operatorname{Ext}^1_B(M,M)$. For the representation $\rho:B\to\operatorname{End}_{\mathbb C}M$, the map sends $\delta$ to the class of $b\mapsto\rho(\delta b)$. This cocycle is a coboundary exactly when the displayed Leibniz rule holds.

**Proof.** Write $B=P/I$ for $P=\mathbb C[[u,v]]$ and take a minimal quotient $q:P^a\to M$ with kernel $K$. Write $n=\dim M$ and $h=\dim\operatorname{End}_B M$. Work in jets of order high enough that the truncation ideal is contained in $I$ and kills $M$. The frame changes of $P^a$ have orbit of dimension $an-h$ at $K$. Indeed, composition with $q$ maps all endomorphisms of the free module onto $\operatorname{Hom}_P(P^a,M)$, and the maps that preserve $K$ descend exactly to $\operatorname{End}_B M$.

Include also the coordinate jets preserving $I$. Derivations of $B$ preserve its maximal ideal in characteristic zero and lift to vector fields preserving $I$ by lifting their values on $u,v$. A coordinate direction adds zero modulo the frame orbit precisely when its coefficientwise lift, plus a matrix on $P^a$, preserves $K$. Such an operator descends to a semilinear $T$. Conversely, lifting the values of $T$ on the $a$ generators gives a correcting matrix preserving $K$ in this combination. The extra orbit dimension is therefore $o$. These algebraic groups and their stabilizers are smooth in characteristic zero.

The combined orbit lies in the punctual Quot stratum of length $n$, minimal number of generators $a$ and socle dimension $s$. Its dimension is at most $an-1-2(s-1)-\binom a2$. Comparing with $an-h+o$ gives the first bound. Apply it also to the complex dual of $M$, which exchanges $a$ and $s$. Transposing $T$ with a minus sign gives a lift of the same $\delta$ on the dual, so $h$ and $o$ are unchanged. [Ellingsrud and Lehn, Lemma 7](https://arxiv.org/abs/alg-geom/9704016).
