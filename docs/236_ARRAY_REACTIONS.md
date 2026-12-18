# 236 — Separate normal reactions and signed shear forces on arbitrary overlaps

[Plate space and clearance](210_GENERAL_DOMAIN.md) · [Shear lifts](226_SHEAR_INVERSE.md) · [Second variation](237_MOVING_GROWTH.md)

## 1. Work on the original fields

Use the supported extension domains, possibly unequal materials, open partial overlap, gauges and compactness of Stage 210. Fix any admissible finite array of distinct interior sites. Keep the prescribed positive edge clearance for centers and footprints and the minimum pair distance. All results below are for each such fixed array, without a uniform claim as sites merge or approach an edge. Include any fixed background work in A and fixed homogeneous hard rows in the field space X. Write K for the closed convex cone with nonnegative gap. Include both membrane components in X. The list of rows to stiffen is
$$
 R W=(a_1,\ldots,a_p,L_1,\ldots,L_q),\qquad
 a_i=g_W(s_i),\quad L_j=\fint_{A_j} S_{\alpha_j}(W).
$$
The shear list includes the two signed patch averages for each purchased pair. Assume $A+|R|^2$ is coercive, G compact, a fully hard positive-G trial exists, and the selected shear rows admit a bounded membrane-only right inverse P on X. For each selected normal site assume X permits smooth compact gap bumps in disjoint small balls around it, with any required fixed shear correction by membranes. This holds for interior sites separate from other hard pins and independent translated patch rows as in Stage 226. The norm is the product bending and membrane norm after gauging. Take $G=1$ on the normalized section.

Let $H=\min_{K\cap\ker R,G=1} A$, E its compact winner set, $Q=A-HG$. Use the same letter for a quadratic form and its polarization. For $U\in E$ put
$$
 f_j=-Q(U,P e_j),\qquad \ell_U(W)=Q(U,W)+f\cdot LW .
$$
The signed vector f is independent of P because any difference is a reversible zero-gap hard variation. The kernel of L among membrane variations contributes zero. In particular $\ell_U$ vanishes on every membrane variation. On an array with one free relative transverse shift the sum of its transverse reactions is zero when no background restraint sees that shift. It is only for a sole such row that this forces that individual reaction to vanish.

## 2. The least normal support is componentwise

Take smooth nonnegative gap bumps $\phi_{i,r}$ supported within radius r of $s_i$, equal to one near the center, bounded by one and nested as r decreases. Write $B_i(r)$ for their field lifts, corrected to $L=0$ by P. Then in extended values
$$
 F_i(U)=\left[-\lim_{r\downarrow0}\ell_U(B_i(r))\right]_+\in[0,\infty]. \tag{236.1}
$$
Indeed $\ell_U(W)\ge0$ whenever $W\in K$ and $a(W)=0$. Subtract $PLW$ and differentiate hard nonnegativity at U along that field. Hence the bump works decrease as r decreases, and interlacing supports shows independence of the cutoffs. The local functional on scalar gap tests is a positive distribution off the center, hence a positive Radon measure there. If the limit is finite this measure has finite mass on a smaller punctured ball by testing differences of nested bumps and monotone convergence. Subtract its extension by zero at the center. The remainder is supported at one point and continuous on compactly supported $H^2$ tests. Only a delta is possible, since the Fourier integral of a nonconstant polynomial squared against $(1+|\xi|^2)^{-2}$ diverges in dimension two. Its coefficient is precisely the limit of the bump works.

The positive part in (236.1) avoids any assumption about the sign of a point atom. A positive atom requires no compressive support.

For finite F, the functional
$$
 \Lambda_U(W)=Q(U,W)+f\cdot LW+F\cdot a(W)
$$
is nonnegative on K and vanishes at U. To verify positivity, subtract from W compact lifts of $\phi_{i,r}g_W$ on the disjoint balls, leaving a member of K with zero selected openings. The subtracted works tend to the signed atom times $a_i(W)$ by the preceding local representation, density and continuous point evaluation. The representation on compact $H^2$ tests follows by smooth approximation and uniform convergence. Conversely any nonnegative normal support must dominate each $F_i$ by the individual bump tests. Reversible membrane tests force f. Thus there is no trade between the least normal forces at different pins. The argument works with area contact and irregular contact sets, and assigns no pressure regularity along the overlap boundary.

## 3. An all-path lower estimate

Write $r_j(U)$ for the entries of the combined vector $(F,f)$, and let $d_j\ge0$ be individual compliances with zero imposing a hard row. Denote the corresponding critical stress by $\lambda(d)$. For fixed U with finite reactions and any $\epsilon>0$,
$$
 H-\lambda(d)\ \ge\
 (1-\epsilon)\sum_j d_j r_j(U)^2
 \qquad(\|d\|_\infty\text{ sufficiently small}). \tag{236.2}
$$
Choose a fixed bump for each positive normal force whose negative work is at least $(1-\epsilon/8)F_i$, ignoring zero components. Add to U these lifts times $d_i F_i$ and the membrane lift of the signed readings $d_j f_j$. This preserves nonpenetration and produces exactly the intended readings. Writing $S=\sum d_j r_j^2$, the sum of linear Q-work and penalty is at most $-(1-\epsilon/4)S$. The perturbation norm squared is at most $C_\epsilon\|d\|_\infty S$, so its quadratic Q-work is of this order and the normalization denominator tends to one. This proves (236.2) also on paths with vanishing coordinates. If some normal force is infinite, the same construction with any fixed positive truncation in that coordinate gives arbitrarily large coefficients along its individual compliance. In particular the joint coefficient for fixed positive compliance ratios is then infinite. No contact evolution at finite stiffness enters these lower estimates.
