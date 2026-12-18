# 192 — Which layout changes does a switch equation detect?

[Construction of coefficients](190_WORK_CELLS.md) · [Boundary equations](191_SWITCH_FORMULAS.md) · [Physical inputs](187_DIMENSIONLESS_ATLAS.md)

## 1. Recover all sites and ties from strict certificates alone

Let X denote the full feasible layout universe at a given parameter. Use a fixed count k or the disjoint union through n. Empty X is a separate infeasibility label. Write $W(C>D)$ for the union (191.1), using the empty-class conventions there. For compact layout tests $C\subset X$ define
$$
H(C)=\{\theta:C\ne\varnothing\}\setminus W(X>C).
$$
This is precisely the region where some global optimizer belongs to C. Overlap of X and C causes no problem since a strict comparison is made only in one direction. In particular a tie between C and D is globally relevant only in $H(C)\cap H(D)$.

To extract positions take all rational open boxes U of the appropriate coordinate dimension, using count labels when necessary. Delete U exactly when the corresponding closed test misses every global winner. Equivalently,
$$
O(\theta)=X_\theta\setminus\bigcup_{\theta\notin H(X\cap\overline U)} U.
$$
Every nonwinner has a neighborhood whose closure misses the compact optimal set. Conversely no deleted box contains an optimizer. Use unions over permutations of identical bolts to test entire unlabeled patterns. Reflections should be factored out only for actual symmetries of the supports, patch data and edge rules.

For an open window U the strict certificate $W(X>X\setminus U)$ means all winners lie inside U, with the same convention for an empty complement. Use the distance functions of Stage 191 for two such certificates with separated window closures. Equation (191.2) detects exchanges of disconnected groups without preselecting competing coordinates. If only the count matters, U can be the entire k-th component. If the same group remains optimal on both sides, use the participation test H instead. A smooth change of coordinates is already represented by $O(\theta)$ and need not have a jump boundary.

## 2. Explicit active-constraint tests in a fixed stiffness chart

Let $g_j\ge0$ be the four signed setback margins per site and all squared pitch margins $|s_i-s_j|^2-p^2$. For an index list I and integer m define the compact class
$$
C_m=\{P\in X:g_j=0\ (j\in I),\quad g_j\ge 1/m\ (j\notin I)\}.
$$
Here X refers to the chosen count for the margins. Compare to all counts instead if required. Put $H_m=H(C_m)$. Then
$$
R_I=\bigcup_{m\ge1}H_m
$$
is exactly the set of parameters admitting a winner with **precisely** those active constraints. For permutations use a finite union of the classes. The same construction can specify other closed relations together with finitely many strictly positive margins.

At fixed geometry and hard mask each nonempty-class $H_m$ is the complement of a countable union of relatively open polyhedra. The following formulas evaluate the two distances needed for its occurrence boundary without substituting zero for a small positive slack. Let $K_j=[0,j]^s$ for s finite stiffness coordinates. For empty $C_m$ use empty approximants. Otherwise let $F_{m,d,j}$ be $K_j$ with all the strict cells of $W(X>C_m)$ through degree d removed. Each is a finite union of closed polyhedra by taking one failed weakly reversed inequality for each cell. Use the projection formula of Stage 191 on each piece. With all distances capped at one and empty distance one,
$$
d_+(w)=\inf_{m,j}\lim_{d\to\infty}\operatorname{dist}_1(w,F_{m,d,j})
=\operatorname{dist}_1(w,R_I).
$$
The inner limit is increasing by nested compactness, including eventual emptiness when the intersection is empty. It must precede the infimum over m.

For the other side put $U_m=H_m^c$, the open winning union or the whole chart for an empty test class. Consider all infinite chains of closed rational boxes $Q_i$ relative to the orthant satisfying
$$
Q_i\ne\varnothing,\quad Q_{i+1}\subset Q_i,\quad
\operatorname{diam} Q_i\le2^{-i},\qquad Q_i\subset\bigcap_{m\le i}U_m .
$$
Each inclusion can be witnessed by a finite subcover of strict cells for each m, by compactness. It is checked by linear inequalities. Define
$$
d_-(w)=\inf_{\rm chains}\lim_i\operatorname{dist}_1(w,Q_i)
=\operatorname{dist}_1(w,R_I^c).
$$
Indeed every chain has a unique limit point in all $U_m$. Every such point admits nested boxes by relative openness, choosing it in their relative interiors in the orthant. A zero-dimensional chart is a singleton. **The exact active-pattern boundary is $d_+^2+d_-^2=0$.** An infinite chain is required here. Arbitrarily long unrelated finite chains are insufficient. This extra set operation is needed for the stated construction of exact active patterns with strict slacks, not for direct winner exchanges in (191.2).

## 3. Joint parameter changes and a simpler special case

When geometry also changes, the finite pieces of Stage 191 Section 4 give $H_m$ by the same set subtraction. For a fully explicit nested test for either side one can use the following general rule. Write each $H_m$ as a countable intersection of semialgebraic sets (include class feasibility and exclude every strict certificate piece). Its complement is a countable union of semialgebraic sets. Every semialgebraic set is a countable union of compact semialgebraic sets by bounding the coordinates and replacing each strict positive polynomial sign by a lower bound $1/j$ in a finite sign decomposition. Include the admissible domain in all tests.

To calculate the distance to an intersection of countable unions $\bigcap_i\bigcup_l K_{il}$ of such compact sets, use
$$
\inf_{(l_1,l_2,\ldots)}\ \lim_{a\to\infty}
\operatorname{dist}_1\left(w,\bigcap_{i=1}^a K_{i l_i}\right).
$$
Every selected sequence gives decreasing compact intersections. The union over all selections equals the desired set by choosing a witness for each i. Finite distances use the one-variable root rule in Stage 191. Apply this to each $H_m$ and take the infimum over m for the positive side, and to $\bigcap_m H_m^c$ for the negative side. No assumption of a finite equality algorithm is made.

Frequently the design question is simply whether an optimum **touches** a specified setback or pitch constraint, with other equalities unrestricted. Then C itself is closed with no $1/m$ margin. At fixed geometry the occurrence set is a single H. Its boundary uses the increasing compact-complement distances and the decreasing winning-union distances of Stage 191. No infinite chain selection is needed in that case.
