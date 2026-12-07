# Derivations of deep curve sections

**Working proof.** Let $R$ be the completed local ring of a reduced singular complex curve, $g$ a non-zero-divisor in its maximal ideal, and $A_N=R/(g^N)$. Write $\tau(R)=\dim_\mathbb C T^1_R$ and let $\Theta_R$ be the module of continuous complex derivations of $R$. Define

$$
q_R(g)=\dim_\mathbb C\{\theta(g)\bmod gR:\theta\in\Theta_R\}.
$$

For every sufficiently large $N$ one has

$$
\dim\operatorname{Der} A_N-\ell A_N=\tau(R)-q_R(g).
$$

For $N\ge2$ the embedding dimension of the slice is that of $R$. Thus a parameter with $q_R(g)=\tau+1$ would violate the equality characterization in Christophersen's conjecture at arbitrarily large lengths. A parameter with $q_R(g)\ge\tau+2$ would also violate the numerical inequality.

## The length calculation

Write $R=P/I$, where $P$ is a power series ring in $e$ variables, and choose $p$ generators of $I$. Let $J:R^e\to R^p$ be their Jacobian. Put $V=\mathbb C[[g]]$. The algebra $R$ is finite and torsion-free over the DVR $V$, hence free of rank $\ell(R/g)$. The image of $\operatorname{Hom}_R(I/I^2,R)$ in $R^p$ is the kernel of the equations coming from syzygies. Its quotient in $R^p$ is therefore torsion-free over $V$. Modulo $\operatorname{im}J$ this kernel is $T^1_R$, by the cotangent presentation. In particular $T^1_R$ is exactly the torsion of $\operatorname{coker}_V J$.

The $V$-rank of $\ker J$ equals that of $R$ by generic smoothness on the branches. Put $J$ in Smith normal form over $V$. If $N$ is larger than every exponent of a nonzero invariant factor, reducing modulo $g^N$ gives a kernel of dimension $\ell A_N+\tau$. Its elements are sums of reductions of fields in $\Theta_R$ and vectors divisible by $g$. Indeed the extra kernel of multiplication by $g^a$ has generator $g^{N-a}$. Smith changes of basis preserve divisibility by $g$.

The reduced kernel is $\operatorname{Der}(R,A_N)$. Evaluating on $g^N$ kills the extra vectors divisible by $g$. On lifted fields the image is $Ng^{N-1}\theta(g)$, whose span has dimension $q_R(g)$ by regularity of $g$. Its kernel consists exactly of derivations of $A_N$. This proves the formula.

## Optimizing the parameter on an irreducible branch

Let $R\subset O=\mathbb C[[t]]$ be a singular branch with conductor $t^cO$. Write $G$ for its set of value-semigroup gaps below $c$ and set

$$
H=\{b\in O:bt\,\partial_t(R)\subset R\},\qquad B=v(H\setminus\{0\})\cap[0,c).
$$

Here $\Theta_R$ consists of the fields $bt\,\partial_t$ with $b\in H$. One uses the extension of a derivation to the normalization in characteristic zero. A unit coefficient of $\partial_t$ would send an element of minimum positive order $m$ to order $m-1$. Define $\nu$ by joining $a\in B$ to $j\in G$ when $a\le j$ and taking the maximum size of a matching. Then $\max_g q_R(g)=\nu$. For a monomial branch the condition for $a\in B$ is $a+n_i\in v(R)$ for every minimal semigroup generator $n_i$. On a general branch the space of actual fields is needed.

Indeed $q_R(g)$ is the rank of $H\to O/R$ given by multiplication by $w=tg'/g$. Take bases in increasing order of valuation and reduce successively in $O/R$. The entry in position $(j,a)$ vanishes for $j<a$ and otherwise equals $w_{j-a}$ plus a linear combination of $w_i$ with $i<j-a$. Every nonzero minor yields a matching. Conversely, order the selected rows and columns of a maximum matching increasingly, so $a_i\le j_i$. Give $w_d$ weight $d$ and fix $w_0=v\ge c$. The highest weight part of the corresponding determinant is the minor of the array $(w_{j-a})$, with negative indices zero. It is nonzero. After substituting $w_d=vX^{d^2}$ its diagonal monomial uniquely minimizes the exponent, by strict rearrangement of the two ordered sets. Terms of lower original weight cannot cancel this nonzero highest weight part as a polynomial in the $w_d$. Any chosen coefficients are realized through order $c-1$ by
$g=t^v\exp(\sum_{i=1}^{c-1} w_i t^i/i)$, which belongs to $R$ by the conductor condition.

For $R=\mathbb C[[t^2,t^{2k+1}]]$ the ranks for $t^{2k}$ and $t^{2k}\exp(t)$ are respectively $1$ and $k$. Multiplication by $2k+t$ sends the $k$ available even orders $0,\ldots,2k-2$ to linearly independent odd gap classes. Restriction to monomial parameters can therefore miss an arbitrarily large part of the rank.

## Reproducing the computation

[monomial_branches.py](monomial_branches.py) calculates the weighted tangent dimensions of monomial branches using Buchweitz's weight formula and counts the matching above. It independently computes $\dim\operatorname{Der}(R/(f))$ on sample monomial and binomial sections by the Jacobian equations of their presentations. The direct computation uses representatives indexed by the Apéry set and rational row reduction. For an account of the curve and the weight formula see [Stevens, *Non-smoothable curve singularities*](https://research.chalmers.se/publication/552651/file/552651_Fulltext.pdf).

For the semigroup $\langle13,14,15,16,17,18,20,22,23\rangle$, the program gives $\tau=36$ and $\nu=5$. The direct computation for the two length-26 sections with $f=t^{26}$ and $f=t^{26}+t^{27}$ gives respectively 58 and 57 derivations. The second exact calculation uses the displayed binomial parameter.

Run with Python 3.9 or later from this directory.

~~~sh
python3 monomial_branches.py
python3 monomial_branches.py --max-genus 16
~~~

The second command examines all 11,530 numerical semigroups of genus at most 16 and embedding dimension at least four. The smallest value of $\tau-\nu$ in this finite computation is 8. Its scope is monomial branches with those bounds. The sign of $\tau-\nu$ on arbitrary singular branches remains a question here.
