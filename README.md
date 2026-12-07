# some-problems

Research manuscripts, worked examples and exact computations on algebraic group actions and local algebras. The catalogue groups the material by mathematical question. Each entry points to hypotheses, arguments, or code that can be used to check a particular step.

**Scores (1–10).** *Problem* rates the mathematical significance of resolving the whole question in a row. *Result* rates what the linked work contributes toward it. These are editorial judgments. On this scale, 1–3 covers a preliminary check, 4–6 a useful obstruction or a result for a restricted family, 7–8 a substantial classification or reusable theorem, and 9–10 a result with consequences across the field. The last column gives the scope and proof status.

**Evidence.** A working proof is an argument available for independent review. A finite computation certifies the stated inputs and range. Conditional reductions identify the missing implication or classification. References identify the published results used by a note. Inclusion here carries no claim of peer review or priority.

**Reading and reproducing.** The index is in English. Some full proofs are in Russian and are marked in their topic entries. Mathematical scripts run with Python 3.10 or later. Three symbolic checks use SymPy. The finite-field quintic rank computation uses SageMath and can be run with `sage -python check_quintics.py` in its topic directory. Run a script from its topic directory as documented there. The standalone TeX files compile with XeLaTeX, except for the English threefold manuscript, which uses pdfLaTeX. Two passes resolve cross-references.

## Local algebras and Hilbert schemes

| Question | Problem /10 | Result /10 | What the note contributes |
| --- | ---: | ---: | --- |
| [Christophersen’s conjecture on derivations of local Artin algebras](topics/artin-gorenstein/README.md) | 9 | 7 | Working proofs give the stronger bound $\dim\operatorname{Der} A\ge n+e-2$ for length $n$ and embedding dimension $e$ in two cases, $\mathfrak m^4=0$ or $\dim(\mathfrak m^2/\mathfrak m^3)=2$. The general bound remains beyond these cases. |
| [Derivation bounds for monomial and binomial quotients](topics/monomial-algebras/README.md) | 6 | 5 | Counting staircase edges gives the monomial bound and characterizes equality. The binomial argument covers relations with disjoint target sets. |
| [First reducible punctual Hilbert scheme of points in three-space](topics/punctual-hilbert-schemes/README.md) | 9 | 6 | For lengths 12–17 the note computes the largest stratum dimension at embedding dimension three with $\mathfrak m^4=0$. All six fall below the curvilinear dimension. The first reducible length is still undetermined by this test. |
| [Negative tangents of compressed odd-degree apolar algebras](topics/punctual-hilbert-schemes/negative-tangents.md) | 8 | 6 | The tangent question reduces to one product rank. Two quintics have the same catalecticant rank but product ranks 169 and 205 over $\mathbb F_{1009}$. The generic product rank remains to be determined. |
| [Realizing finite groups as components of apolar automorphisms](topics/apolar-component-groups/README.md) | 7 | 7 | A cubic graph construction realizes every finite group as $\pi_0\operatorname{Aut}(A)$ for a graded Gorenstein algebra. Socle degree three is the least degree that works for every group. |

## Additive actions and compactifications

| Question | Problem /10 | Result /10 | What the note contributes |
| --- | ---: | ---: | --- |
| [Moduli of socle complements in local Gorenstein algebras](topics/additive-hypersurfaces/README.md) | 8 | 8 | A formula in terms of $\ker(d:A\to\Omega_{A/k})$ gives the dimension of the rational quotient. An explicit family has unbounded moduli dimension even when all its additive hypersurfaces are normal. |
| [Can the Hilbert function detect log canonicity of an additive hypersurface?](topics/additive-hypersurfaces/equal-hilbert-functions.md) | 7 | 7 | Pairs of additive hypersurfaces give a negative answer in every socle degree $d\ge5$. At degree five the thresholds are $1$ and $19/20$ for the same Hilbert function. |
| [Hypersurface envelopes of additive orbit closures](topics/additive-orbit-closures/README.md) | 6 | 6 | A regular-sequence test identifies when the envelope equals the orbit closure. In that case the note gives a modality bound and examples attaining it. |
| [Detecting additive actions from a Cox presentation](topics/cox-rings-and-additive-actions/README.md) | 8 | 5 | Descent and a generic-rank test give polynomial conditions from a finite graded presentation under the stated Picard hypotheses. |
| [Classifying additive actions on weighted projective spaces](topics/weighted-projective-actions/README.md) | 8 | 8 | Weighted filtrations give a model for well-formed spaces. On $\mathbb P(1,1,1,m)$ the classification gives seven classes at $m=2$ and infinitely many for $m\ge3$. |
| [Are there finitely many additive actions up to equivalence on every smooth projective toric threefold?](topics/toric-additive-actions/README.md) | 8 | 8 | Two blow-ups of $\mathbb P^3$ give a counterexample. The manuscript lists a family indexed by $k^\times$ and seven exceptional classes. The script checks the fan. |
| [Boundary and tangent cohomology of bundles on the Plücker quadric](topics/grassmannian-bundles/README.md) | 4 | 4 | For $\mathbb P(\mathcal O\oplus\mathcal O(n))$ over $\mathrm{Gr}(2,4)$ the note computes the boundary multiplicities and all tangent cohomology groups. |

## Transformation groups and Lie algebras

| Question | Problem /10 | Result /10 | What the note contributes |
| --- | ---: | ---: | --- |
| [When does double transitivity force infinite transitivity?](topics/transitivity/README.md) | 9 | 9 | For a nonalgebraic, algebraically generated group, a proposed proof derives infinite transitivity from double transitivity on an open orbit of dimension at least two in an irreducible complex affine variety. |
| [Lifting algebraic subgroups through an ind-group quotient](topics/ind-groups/README.md) | 7 | 6 | Quadratic jets give a surjection onto $\mathbb G_a^2$ for which every algebraic subgroup maps into a coordinate axis. The construction uses a known subgroup classification. |
| [Bracket width of regular vector fields](topics/ind-groups/README.md#bracket-width-of-regular-vector-fields) | 6 | 6 | On a smooth affine variety of pure dimension $n$, at most $2n+1$ fixed first entries suffice to express every vector field as a sum of Lie brackets. |
| [Do smooth families span the tangent space of an affine ind-group?](topics/ind-groups/smooth-tangent-directions.md) | 8 | 7 | A proposed proof for reduced affine stages uses finite-order distributions to recover tangent directions at singular points. |
| [Triangular embeddings for commuting additive flows](topics/ind-groups/triangular-extensions.md) | 7 | 6 | For a commuting family closed under multiplication by its common invariants, the criterion is finite generation of that invariant algebra. One embedding works for the whole family. |
| [When do homogeneous Laurent vector fields generate a finite-dimensional Lie algebra?](topics/lie-algebras-of-vector-fields/README.md) | 7 | 5 | An iterated-bracket formula detects infinite chains. The graph criterion for several generators still requires verification. |
| [Must a Lie algebra with left Noetherian enveloping algebra be finite-dimensional?](topics/lie-algebras-of-vector-fields/README.md#enveloping-algebras) | 9 | 3 | The note gives the descent argument for subalgebras and records known obstructions. Producing such an obstruction throughout any of the three proposed classes is the missing step. |
| [Reconstructing a flexible affine variety from its Lie algebra of additive flows](topics/locally-nilpotent-reconstruction/README.md) | 9 | 7 | For smooth flexible varieties of dimension at least two, the argument recognizes locally nilpotent derivations and recovers the special automorphism group. Recovering point stabilizers remains a separate step. |
| [Controlling the Lie algebra of an ind-closure](topics/locally-nilpotent-reconstruction/lie-closure-weights.md) | 6 | 4 | Under the ideal and torus hypotheses, all nonzero weight spaces already lie in the generated Lie algebra. Only the invariant vector fields can enlarge it. |
| [A Tits alternative for groups generated by additive one-parameter subgroups](topics/tits-alternative/README.md) | 9 | 6 | At rational orbit dimension $r\le2$, the working proof gives a nonabelian free subgroup or derived length at most $r$. Higher orbit dimensions lie outside the argument. |
| [How many additive and multiplicative subgroups generate a connected linear algebraic group?](topics/one-parameter-generators/README.md) | 8 | 7 | Multiplicities in the abelianized unipotent radical, together with the reductive quotient, determine which pairs of generator counts occur in characteristic zero. |
| [Shortest products of semisimple elements](topics/semisimple-width/README.md) | 8 | 7 | The block group of sizes $(p,1,q)$ has width $\min(p,q)+2$. For the stated two-step quotients the length of an element is a minimum-rank problem in an affine matrix space. |
| [Effective conjugacy in the strict triangular group of affine three-space](topics/triangular-conjugacy/README.md) | 7 | 6 | A degree bound reduces conjugacy to finitely many equations for transitive unipotent subgroups in the stated normal form with nonzero vertical kernel. One pair forces degree five. |
| [Smallest point stabilizers for transitive unipotent actions on affine three-space](topics/unipotent-stabilizers/README.md) | 6 | 6 | For an effective action and stabilizer of nilpotency class $c\ge2$ the dimension is at least $c(c+1)/2$. Examples attain the bound for every $c$. |

## Invariant theory and characters

| Question | Problem /10 | Result /10 | What the note contributes |
| --- | ---: | ---: | --- |
| [Finite generation of torus-normalized subgroup invariants in type $D_4$](topics/root-subgroup-invariants/README.md) | 9 | 8 | The census gives 45 classes. The proposed proof reduces 43 and constructs flag compactifications for the last two. The geometric steps still need independent review. |
| [Finite generation of torus-normalized subgroup invariants in types $B_4$ and $C_4$](topics/root-subgroup-invariants/README.md) | 9 | 5 | Exact enumeration leaves 103 classes in each type after filtering. Only 35 residual classes match under root–coroot exchange. Finite generation for the remaining classes requires geometric arguments. |
| [Generating the column invariants of a unipotent subgroup of $\mathrm{SL}_6$](topics/unipotent-invariants/README.md) | 6 | 5 | The proposed generators separate orbits, but an explicit invariant has negative valuation and is not integral over their algebra. A generating set remains to be found. |
| [Isaacs’ positivity conjecture for unitriangular character counts](topics/unitriangular-characters/README.md) | 9 | 4 | An exact count gives $7t+902t^2$ modulo $t^3$ for $(n,e)=(20,12)$ and $t=q-1$. The extension through order eight is provisional. One partition contributes negatively at order nine. |

## Affine geometry, rigidity and cancellation

| Question | Problem /10 | Result /10 | What the note contributes |
| --- | ---: | ---: | --- |
| [Does the Russell cubic cylinder admit a nontrivial $\mathrm{SL}_2$-action?](topics/russell-cubic/README.md) | 8 | 5 | The note constructs an action on $t\ne0$ and exhibits a pole obstructing its extension. A second obstruction treats a specified Borel action. The global existence question remains. |
| [Recognizing a Koras–Russell cubic slice](topics/affine-cancellation/README.md) | 4 | 4 | Explicit polynomial changes of coordinates in both directions identify the section $p+x=0$ with the cubic. |
| [Stable rigidity for varieties defined by trinomial relations](topics/stable-rigidity/README.md) | 8 | 6 | Ramification bounds for translated monomials and coprime polynomial pencils give sufficient exponent inequalities. The complementary triples require a different argument. |
| [Conjugacy and ranks of maximal tori on affine cylinders](topics/cylinder-torus-ranks/README.md) | 7 | 7 | The note constructs one cylinder with infinitely many conjugacy classes of maximal tori, all of rank one. Their fixed surfaces distinguish the classes. |
| [The torus centralizer on a determinant hypersurface](topics/torus-actions/README.md) | 6 | 5 | Equivariant birational coordinates and boundary valuation tests decide when a given transformation and its inverse are regular. |
| [Can the ranks of maximal tori have gaps?](topics/torus-actions/README.md#a-separate-maximal-rank-question) | 8 | 4 | Under explicit module hypotheses the base-linear group has maximal tori of ranks three and five, with none of rank four. The argument leaves nonlinear automorphisms uncontrolled. |
| [The plane Jacobian conjecture via coordinate graphs](topics/polynomial-maps/README.md) | 10 | 4 | For the three-dimensional map studied here, restricting to a coordinate graph and projecting affinely to the plane gives constant nonzero Jacobian only on $x=0$. That restriction gives a plane automorphism. |
| [Relative coordinate companions for two polynomial families](topics/residual-coordinates/README.md) | 7 | 4 | Both companions would need degree at least three in the chosen generic coordinates. A cubic candidate fails on a special fibre. Existence remains undecided. |

## Surfaces, cones and fans

| Question | Problem /10 | Result /10 | What the note contributes |
| --- | ---: | ---: | --- |
| [Which smooth projective surfaces admit a flexible cone for some very ample polarization?](topics/flexible-surface-cones/README.md) | 8 | 7 | A proposed proof characterizes these surfaces over $\mathbb C$ by rationality. Its construction finds affine-plane charts polar for one common polarization. |
| [Flexibility for every very ample polarization on a degree-six weak del Pezzo surface](topics/flexible-surface-cones/degree-six.md) | 7 | 6 | On the nontoric surface of type $A_2$, a moving family of affine-plane charts covers the two exceptional nodes and yields flexibility. |
| [Polar cylinders on a smooth cubic surface](topics/flexible-surface-cones/cubic-surface-boundary.md) | 8 | 4 | For $-K+\varepsilon E$, every polar cylinder from the specified conic-and-line construction misses the line $E$, for every plane blow-down. Covering $E$ requires other cylinders. |
| [Does flexibility descend to finite quotients étale in codimension one?](topics/finite-quotients-of-cones/README.md) | 7 | 7 | A double quotient of a flexible threefold cone is rigid. The proof uses explicit equations and published results on del Pezzo surfaces. |
| [Which plane-curve complements admit a dominant map from a torus?](topics/plane-curve-complements/README.md) | 7 | 6 | For smooth irreducible curves the answer is exactly degrees one and two. The note also gives a criterion for the singular binomial family. |
| [Oda’s strong factorization problem for smooth three-dimensional fans](topics/toric-factorization/README.md) | 10 | 6 | For a family of fan pairs, the note constructs a common smooth subdivision and proves its exact minimum cost from the first fan. The worst cost in this family is $F_{n+3}-1$ after $n$ planar insertions. |
