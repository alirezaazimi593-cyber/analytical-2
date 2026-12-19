# 270 — Pressure on rough sets without a lower area fraction

[Earlier area and junction proof](259_JUNCTION_COST.md) · [Second coefficient](256_SECOND_COEFFICIENT.md) · [Moving families](262_MODE_FAMILIES.md)

## 1. A replacement for the area hypothesis

Keep the finite-support setting of Stage 259. Replace its set D by an arbitrary compact interior set carrying a finite positive measure of full support D, with zero gap there. The measure need not have an area density. Retain the hypotheses on the remaining pressed arcs, exceptional points, exterior margin, distinct pins, local lifts, and the absence of residual atoms. As before D and arc closures can meet at the finitely many exceptional vertices. Replace the lower area fraction by either of the following tests.

* At every point of D except a set of zero $H^1$ capacity, there are two linearly independent limiting directions of D at that point.
* More generally, each admissible $H^2$ gap variation vanishing continuously on D has gradient zero there outside a set of zero $H^1$ capacity. For affine recovery impose this also on the corresponding variation class.

Here capacity is the planar Bessel capacity $C_{1,2}$, equivalently defined on compact sets by the infimum of squared $H^1(\mathbb R^2)$ norms of smooth functions at least one on a neighborhood and extended by outer capacity. Use the precise Sobolev representatives of gradients. A finite or countable exceptional set has zero capacity by logarithmic cutoffs and countable subadditivity. The tests concern the ability to approximate variations, not the size of the pressure in balls.

Then (249.1) and (249.2), with the junction and attached-pin conventions of Stage 259, hold with **no additional term on D**. Consequently the linear solve in Stage 251, the affine expansion in Stage 256 and the nullspace tests in Stages 262–264 retain their conclusions under their other hypotheses. The zero-cost statement concerns directions already zero on D, not arbitrary fields.

## 2. Why directions suffice

Work locally with a compactly supported scalar $u\in H^2(\mathbb R^2)$, $u=0$ on D. At a point x use the mean gradient $b_r=\fint_{B_r(x)}\nabla u$. Poincaré and the scaled point embedding after subtracting an affine function, as in Stage 259, give
$$
 \sup_{|z|\le r}|u(x+z)-u(x)-b_r\cdot z|
 \le C r\|D^2u\|_{L^2(B_r(x))}=o(r).
$$
The means of the $H^1$ gradient converge to its precise representative outside a set of $C_{1,2}$ capacity zero. For completeness, approximate a compactly supported $H^1$ component by smooth $v_j$ with successive errors at most $2^{-3j}$ in $H^1$. The centered maximal average of $|v_{j+1}-v_j|$ has $H^1$ norm bounded by a constant times that error: its $L^2$ bound is the maximal inequality, and its difference quotients are bounded by applying the same inequality to the difference quotients of $v_{j+1}-v_j$. For these smooth differences the maximal functions are continuous. Their superlevel sets above $2^{-j}$ have capacity at most $C 2^{-4j}$ by truncation, using compact exhaustion. Outside the union of tails of arbitrarily small capacity, the series of ball averages converges uniformly in the radii, and the point values converge to the quasi-continuous representative. Passing to the $H^1$ limit gives the claim.

Thus u has the pointwise affine expansion with the precise gradient at these x. Along each limiting direction of D the gradient must have zero scalar product with that direction. Two independent directions imply zero gradient. This proves the second test from the first. Opposite directions alone would not suffice, precisely the reason why a pressed smooth curve can instead contribute a positive line cost.

## 3. Strong approximation and pressure work

Apply [Hedberg, Theorem 1.1, Spectral synthesis in Sobolev spaces](https://doi.org/10.1007/BF02392874) with dimension two, order two and exponent two. Its exponent condition $2>2-1/2$ holds. The value trace on D is identically zero by continuity and the gradient traces vanish $C_{1,2}$-quasi-everywhere by Section 2. Hence u is approximable in $H^2$ by smooth functions vanishing on neighborhoods of D. This is the synthesis step. It applies to arbitrary closed D satisfying the trace condition on u.

In the plate construction first hold the vertex cutoffs of Stage 259 fixed. Localize the remaining variation by a smooth cutoff equal to one near D and supported away from the undeleted parts of the pressed arcs. Such localization is possible after reducing the vertex neighborhoods once, since the nonzero part of the cut-off variation on the arc tubes stays compactly separated from D. More explicitly, leave the central portion of each deleted vertex disk zero by multiplying every approximant by a second cutoff vanishing on a smaller disk and equal to one wherever the original variation might be nonzero. Use a fixed outer cutoff to confine the approximation to the overlap. These multiplications preserve strong convergence for fixed vertex scale. Glue back the unchanged exterior part. No weighted normal trace on an undeleted arc is changed. Let the approximation error tend to zero before reducing the vertex scale. The arc smoothing, positive corrections, membrane lifts and pin bumps of Stage 259 now give recovery. The lower proof used only full pressure support and continuity on D, not area thickness. It therefore applies unchanged. Stage 261 likewise uses no area fraction in passing to a limit of moving pressures.

## 4. Strict enlargement and limits

A product of two compact perfect null subsets of intervals, such as two scaled middle-third Cantor sets, has zero area. At each point one may approach within each factor separately while keeping the other coordinate fixed. This gives horizontal and vertical limiting directions, possibly with one-sided signs. The geometric test therefore covers zero-area sets missed by the former area rule. This example verifies the **approximation property** only. It is not a construction of a plate whose equilibrium pressure has that support.

Where the pressure has only a single tangent line on a set of positive capacity, Section 2 does not force both gradient components to vanish. Such a set must not be erased by the same cutoff argument. [Stage 271](271_PRESSURE_DUAL.md) provides a different calculation using finite positive point tests instead of a geometric synthesis assumption.
