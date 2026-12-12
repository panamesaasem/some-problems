# Isomorphic cylinders with infinitely many maximal tori of rank one

Work over $\mathbb C$. Set $C=\mathbb A^1\setminus\{1,2\}$ with coordinate $u$. For each $n\ge1$ put

$$X_n=\{(u,y,z)\in C\times\mathbb A^2:u^n y=z^2-1\},\qquad Y_n=X_n\times\mathbb A^1.$$

The smooth rational affine surfaces $X_n$ are pairwise nonisomorphic. Their cylinders are isomorphic and the maximal algebraic tori of their common cylinder have infinitely many conjugacy classes, all of rank one. This gives a concrete test case for [Question 11.8 on cancellation and maximal tori](https://arxiv.org/abs/2607.13593).

## One cylinder, distinct surfaces

At $u=0$ the two components are $z=1,-1$. Delete the opposite component to obtain the charts with $t_\pm=(z\mp1)/u^n$, each isomorphic to $C\times\mathbb A^1$. The inverse is $z=\pm1+u^nt_\pm$, $y=\pm2t_\pm+u^nt_\pm^2$. Over $u\ne0$ the transition is $t_-=t_++2/u^n$. Thus $X_n$ is an additive torsor over the curve obtained by doubling $0$ in $C$. The fiber product of any two such torsors over this curve is itself an additive torsor over each affine surface, hence trivial over either one by vanishing of $H^1(\mathcal O)$. This gives the cylinder isomorphisms. For background on this fiber-product construction see [Moser-Jauslin and Poloni](https://arxiv.org/abs/2002.12202).

All morphisms $\mathbb A^1\to C$ are constant. Consequently an isomorphism $X_n\to X_m$ induces an automorphism $h$ of $C$: on general affine-line fibers the map to $C$ is constant, and the section $(y,z)=(0,1)$ makes the induced map regular everywhere. Applying the same argument to the inverse proves invertibility. The unique reducible fiber forces $h(0)=0$. Over the generic point an isomorphism of lines sends the target coordinate $z_m$ to $a(u)z_n+b(u)$. Evaluation at the two sections $z_n=\pm1$ shows $a,b$ regular at zero and $a(0)\ne0$, since the components must be taken to different components. In the corresponding charts the linear coefficient in $t_\pm$ is $a(u)u^n/h(u)^m$. It is a unit at zero because the special component maps isomorphically to its image. Taking orders gives $n=m$.

## An obstruction to higher-rank tori

Every map $(\mathbb C^\times)^j\to C$ is constant: the two pullbacks $u-1,u-2$ are units of a Laurent polynomial ring whose difference is $1$. Such monomials must both be constant. Every torus action on $Y_n$ therefore preserves the map to $C$. A faithful torus acts faithfully on the geometric generic fiber, an affine plane. Indeed a finite set of nonzero weight functions with weights generating its character group remains nonzero after localization in the invariant base. Their common nonvanishing gives an orbit of full torus dimension. The rank is at most two.

In rank two the generic orbit is dense in that plane. Invariants on $Y_n$ would all come from $C$: restricting to the section identifies an invariant regular function with one pulled back from the base on the generic fiber, hence everywhere. Write $R=\mathbb C[Y_n]$. Weight decomposition then gives $(R/uR)^T=R^T/uR^T=\mathbb C$. But the fiber at $u=0$ is the disjoint union of two planes. The connected torus fixes both components, so their two indicator idempotents are invariant. This contradiction proves rank at most one. Scaling the cylinder coordinate realizes rank one and fixes exactly $X_n$ inside its cylinder.

Transport these scaling tori to $Y_1$. Two conjugate tori have isomorphic fixed loci, whereas all their fixed loci $X_n$ differ. They are maximal by the rank bound. This proves the claimed conjugacy and dimension statements.

More generally, infinitely many nonisomorphic bases of one affine cylinder force infinitely many conjugacy classes of maximal tori in any dimension. Each scaling subgroup is contained in some maximal torus since ranks are bounded by dimension. A fixed maximal torus $T$ has only finitely many distinct fixed loci of subtori: embed the affine variety equivariantly into a finite-dimensional representation using weight-function generators. The fixed subspace of a subtorus is a sum of some of the finitely many weight spaces. Intersect with the variety. Finitely many conjugacy classes of maximal tori would then allow only finitely many isomorphism classes of the scaling fixed loci.

See [the nodal construction](nodal-base.md) for a cancellative base whose cylinder has infinitely many classes in each of two ranks.
