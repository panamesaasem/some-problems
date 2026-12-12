# Invariants of torus-normalized root subgroups

For a connected reductive group $G$ over an algebraically closed field of characteristic zero, consider the finite generation of $k[X]^H$ for affine $G$-varieties $X$ and closed $H$ normalized by a maximal torus. See [type A flag constructions and exact certificates](type-a/README.md) for all subgroups through $\mathrm{SL}_8$, including the [separate geometric argument for the four-pair crown](type-a/crown.md).

This collection also contains a proposed proof for semisimple type $D_4$ and two finite enumerations. The geometric steps of the manuscript require independent review. [Working proof in Russian](type-d4.tex) · [Published context](https://arxiv.org/abs/1304.7719).

| Type | Addition-closed sets of positive roots | Equivalence | Cases left by the filters |
| --- | ---: | --- | ---: |
| $D_4$ | 888 | 45 classes under full root-system automorphisms, including triality | 2 |
| $B_4$ | 5,310 | 430 Weyl classes | 103 |
| $C_4$ | 5,318 | 402 Weyl classes | 103 |

For $D_4$ the manuscript uses three reductions for 43 classes and constructs flag compactifications for the remaining two. The script certifies the enumeration. The open-orbit, divisor and log Fano arguments can be inspected separately in the manuscript. For $B_4$ the proposed mathematical reduction of a proper subsystem of type $D_4$ depends on that manuscript. The finite counts themselves are combinatorial.

Run the following from this directory using Python 3.10 or later. Each census writes a JSON file alongside its script. The comparison reads both files and writes the duality correspondence.

~~~sh
python3 verify_d4.py
python3 b4/verify_b4.py
python3 c4/verify_c4.py
python3 c4/compare_duality.py
~~~

Of the 103 residual classes on each side, exactly 35 correspond to each other under root–coroot exchange. On the $B_4$ side 68 images fail closure. On the $C_4$ side 63 fail closure and five enter a proper subsystem. The remaining finite-generation problems do not follow from these counts.

The [isotropic flag and tangent line construction](classical.md) proves finite generation in 60 of the 103 residual classes in type $B_4$ and 72 of 103 in $C_4$. Run [classical.py](classical.py) with [bc.txt](bc.txt) alongside it to recover the exact lists.
