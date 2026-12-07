# The Russell cubic cylinder

Work over $\mathbb C$ with $Y=\{x+x^2y+z^2+t^3=0\}\times\mathbb A^1_u$. The fibre $D=V(x)$ is a cusp times an affine plane. Its normalization uses $t=-h^2$, $z=h^3$ and has coordinates $(h,y,u)$. The other $x$-fibres are affine three-spaces. The question is whether $Y$ admits a nontrivial regular $\mathrm{SL}_2$-action. The following two obstructions address different constructions of an action. [Freudenburg, Question 9.4](https://arxiv.org/abs/2108.12021).

## A regular action after inverting $t$

Put $W=z+xu$, $H=y+u^2$, $V=1+xy-2zu-xu^2$. Then $xV+W^2=-t^3$ and $xH-2Wu=V-1$. On $t\ne0$ add the coordinate

$$s=-\frac{2Vu+WH}{2t^3}.$$

The equations for $(H,u)$ are linear with determinant $2(xV+W^2)=-2t^3$ (using rows $(x,-2W)$ and $(W,2V)$). They give

$$H=-V(V-1)/t^3+2Ws,\qquad u=W(V-1)/(2t^3)+xs.$$

Together with $z=W-xu$ and $y=H-u^2$ this identifies the open set with the trace-zero matrices $\left(\begin{smallmatrix}W&x\\V&-W\end{smallmatrix}\right)$ of determinant $t^3$, times a free $s$-coordinate, over $t\ne0$. Conjugation gives a regular $\mathrm{SL}_2$-action fixing $(t,s)$. Its Weyl element sends $(x,W,V)$ to $(-V,-W,-x)$. In particular it moves the point $(x,y,z,t,u)=(0,0,1,-1,0)$ off $D$.

**Pole test.** On the polynomial arc $(1,-2-t^3,1,t,0)$, substitution in the inverse formulas gives the transformed coordinate $u'=(4+3t^3+t^6)/(2t^3)$. This pole proves that the displayed action cannot extend regularly over $t=0$. Run [check_chart.py](check_chart.py) with Python 3 and SymPy to verify the quadric equation, the inverse in the function field and the pole on this arc.

## A global Borel action

The transformations

$$T_a=(a^{-6}x,a^6y,a^{-3}z,a^{-2}t,a^{-1}u),\qquad U_b=(x,y,z,t,u+bz)$$

preserve the equation, and $T_a U_b T_a^{-1}=U_{a^2b}$. They define a faithful action of the upper triangular Borel of $\mathrm{SL}_2$. The origin is a fixed point. In any extension its $\mathrm{SL}_2$-orbit would be an image of $\mathbb P^1$ in the affine $Y$, hence a point. Since $dx=0$ in the cotangent space at the origin, the tangent weights are $6,-3,-2,-1$. Weights in an $\mathrm{SL}_2$-module occur in opposite pairs by the Weyl symmetry. These weights rule out extending this Borel action.

## Two families of coordinates through the cusp

Write $q=z^2+t^3$, $w=1+xy$, so $xw=-q$. On $w\ne0$ the chart $(z,t,v,u)$ with $v=y/w$ has inverse $w=1-qv$, $x=-q/w$, $y=vw$. It contains the whole of $D$.

Consider any birational chart to $\mathbb A^4$ that preserves $(z,t)$ and is étale along $D$. For fixed $(z,t)$ on the cusp, the fibre splits as a plane $x=0$ and a disjoint cylinder $xy=-1$. The étale locus of a birational morphism to a smooth target embeds openly by Zariski's main theorem. The plane component maps by an open immersion to the target plane. Its complement contains no curve, since a defining polynomial for such a curve would pull back to a nonconstant unit. A complement of codimension at least two has the same global functions, so affineness of the open image gives surjectivity. The inverse is therefore regular near every point of that target plane. Regularity of the forward map at a point of the other component would, by separatedness, put that point back into the plane $x=0$. Hence no such chart extends across any point with $w=0$.

Dropping birationality gives the global map $(z,t,y,u)$. The equation is quadratic in $x$, with discriminant $1-4yq$ having a simple zero over $\mathbb C(z,t,u)$. This proves generic degree two. The derivative $1+2xy$ equals one on $D$, proving étaleness there.

For changes of the cylinder coordinate on a generic surface fibre, a regular differential form and the residue fields of its degenerate line fibres impose a different obstruction. [Degrees along a cylinder](cylinder-degrees.md).

## Further research claims

A proposed reduction would force any nontrivial $\mathrm{SL}_2$-action on $Y$ to identify $Y$ with a four-dimensional representation, linking existence to the isomorphism $Y\simeq\mathbb A^4$. Another proposed obstruction says that for such an action the restriction of its invariant rational function field to the normalized $D$ would have intersection exactly $\mathbb C$ with $\mathbb C(h)$. These claims require independent verification of the equivariant classification, the restriction map, and the argument for the generic fibres. The coordinate computations above give neither reduction. Existence of a global action is unresolved by these computations.
