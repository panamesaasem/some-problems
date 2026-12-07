# The alternating term in a trivial extension

Let $B$ be a finite local commutative complex algebra of length $b$. The trivial extension $T=B\ltimes B^*$ has multiplication
$(x,\phi)(y,\psi)=(xy,x\psi+y\phi)$. It is a local Frobenius algebra of length $2b$ by the pairing given by the functional $(x,\phi)\mapsto\phi(1)$. Write $a_B$ for the dimension of the space of alternating bilinear forms on $B^*$ which are $B$-balanced, meaning $\beta(x\phi,\psi)=\beta(\phi,x\psi)$. The known trivial-extension decomposition in the commutative case gives

$$
\dim\operatorname{Der}T
=\dim\operatorname{Der}B+\dim\Omega_B+b+a_B.
$$

This decomposition is an instance of Cibils, Marcos, Redondo and Solotar, Theorem 5.5. The proof and family below track the precise alternating term. [Cohomology of split algebras and of trivial extensions](https://arxiv.org/abs/math/0102194).

**Proof.** Write $D(x,\phi)=(\delta(x)+\xi(\phi),\eta(x)+S(\phi))$. Restricting Leibniz to $B$ yields $\delta\in\operatorname{Der}B$ and $\eta\in\operatorname{Der}(B,B^*)$, of dimension $\dim\Omega_B$ by duality. On a mixed product it gives $B$-linearity of $\xi$ and $S(x\phi)=xS(\phi)+\delta(x)\phi$. With $\delta^*$ the ordinary transpose, the latter condition says that $S+\delta^*$ is $B$-linear. Endomorphisms of $B^*$ as a $B$-module are dual to multiplications on $B$, leaving $b$ parameters. Finally $D(\phi\psi)=0$ yields $\xi(\phi)\psi+\xi(\psi)\phi=0$. Evaluating at 1 gives alternation of $\beta(\phi,\psi)=\psi(\xi(\phi))$, while $B$-linearity gives balance. Conversely a balanced alternating form defines a $B$-linear $\xi$ by duality and the condition at every $x\in B$ follows by balance. All block conditions suffice by bilinearity.

## How large can the extra term be?

Let $B_0=\mathbb C[x,y]/(x,y)^2$, $R_m=\mathbb C[z]/z^m$ and $B_m=B_0\otimes R_m$, for $m\ge2$. The socle type of $B_m$ is two. Pulling alternating forms back from $B_m^*/\mathfrak m B_m^*$ accounts for one parameter. In fact $a_{B_m}=m$.

For $B_0$, the square-zero radical gives $\dim\operatorname{Der}B_0=4$ and $\dim\Omega_{B_0}=3$, the latter from its two generators of degree one and one alternating class of degree two. The algebra $T(B_0)$ has Hilbert function $(1,4,1)$, with nonsingular symmetric multiplication on the first layer. Its derivations have a conformal orthogonal linear part of dimension 7 and four independent maps to the socle, totaling 11. Since $R_m$ is Frobenius, $T(B_m)\simeq T(B_0)\otimes R_m$. The Kähler differential tensor formula and $\dim\operatorname{Der}R_m=\dim\Omega_{R_m}=m-1$ now give

$$
\ell B_m=3m,\qquad
\dim\operatorname{Der} B_m=7m-3,\qquad
\dim\Omega_{B_m}=6m-3,\qquad
\dim\operatorname{Der}T(B_m)=17m-6 .
$$

Substitution proves the assertion. Already $m=2$ gives $(b,\dim\operatorname{Der}B,\dim\Omega_B,a_B,\dim\operatorname{Der}T)=(6,11,9,2,28)$. Thus replacing $a_B$ by $\binom{\dim\operatorname{Soc}B}2$ can underestimate the contribution by arbitrarily much at fixed embedding dimension and type.

For the numerical conjecture, $\Delta_C(B)=\dim\operatorname{Der}B-b+1$ and $\Delta_\Omega(B)=\dim\Omega_B-b+1$ satisfy

$$
\Delta_C(T)=\Delta_C(B)+\Delta_\Omega(B)+(b-1)+a_B .
$$

Hence a proof of nonnegativity on the Gorenstein extension alone leaves a sum of other terms when one tries to descend to the original algebra.
