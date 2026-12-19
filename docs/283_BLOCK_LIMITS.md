# 283 — Two-sided coefficient tests for conventional plates with arbitrary thickness ratio

[Finite plate bounds](168_MINIMUM_COUNT.md) · [Common sector](282_END_SUPPORTS.md) · [General geometry](284_GENERAL_RAYS.md)

Use the rectangular supports and hardware of 166–168. The path is simultaneous positive proportional hardening of all selected normal, axial and transverse rows. Let $V(n)$ denote either the stress at one fixed array, the best stress on a nonempty compact semialgebraic admissible layout class, or the best over a finite union of such counts. Retain the edge and footprint setbacks and pitch. Use fixed patch dimensions and independent translated rows as required in 168. The real inputs enter as exact parameters. Define $H=V(\infty)$. Maximization commutes with the increasing limit here since both are suprema. All quantities concern critical stress.

The following gives an ordered-limit solution by finite polynomial comparisons, including at ties and when coefficients fail to exist. It does not assert universal convergence of a power series. In particular it provides tests for the opening sector left in 282 by using the scalar version of the same bounds.

## Eliminate the continuum on expanding stiffness intervals

For any rational $p>0$ and prescribed finite earlier terms $P(n)=\sum_i c_i n^{-p_i}$ with rational $0<p_i<p$, consider

$$
R(n)=n^p(H-V(n)-P(n)).
$$

One can also take $P=0$. On $I_j=[2^j,2^{j+1}]$, $j\ge1$, set $\delta_j=2^{-(j+1)p}/j$. Compute brackets for H and for V at each node of a dyadic subdivision using the two finite tests in (168.3), decreasing the width below $\delta_j/4$. For a fixed array use its singleton layout set. For multiple counts take the maximum of the lower and upper values separately. On a cell $[a,b]$ take the lower value at a and the upper at b. Monotonicity encloses V on that whole cell. Bisect any cell whose enclosure exceeds $\delta_j$.

Every block terminates. The finite node tests converge by 168. On the block the normalized work at n is $A+nB$, $A,B\ge0$. For $b\ge a>0$ this gives $V(a)\le V(b)\le (b/a)V(a)$ even after maximizing over layouts. The uniform upper bound H therefore makes the node difference at most $H(b-a)/a$. This also gives an a priori mesh bound using any finite upper bound on H. No continuity of the maximizing position is required.

For each cell form the lower and upper residual functions

$$
n^p(H^- - V_b^+ -P(n)),\qquad
n^p(H^+ - V_a^- -P(n)).
$$

Their difference is at most $2/j$ throughout. Minimize the first over all cells to get $m_j$ and maximize the second to get $M_j$. Substituting a common positive integer root of n reduces each comparison to real polynomial arithmetic on a compact interval. At shared endpoints either enclosure is valid. Consequently the **exact** endpoints are

$$
\boxed{L=\sup_J\inf_{j\ge J}m_j,\qquad
U=\inf_J\sup_{j\ge J}M_j.}
$$

Indeed each block extremum has error at most $2/j$ and the blocks cover the entire tail. This includes infinite answers. The extended cluster set is the whole interval $[L,U]$ by continuity of V for positive n. Small values of $M_j-m_j$ on individual blocks alone would not prove convergence because slow drift can accumulate across blocks.

## Coefficients and stiffness thresholds

Use $p=1,P=0$. A finite coefficient exists exactly when $L=U$ is finite. If it equals J, take $p=2,P=J/n$. Repeat at any prescribed rational orders. Earlier coefficients specified by limits may be retained as exact real parameters. Alternatively, for a known convergent earlier coefficient take a separate inner limit in its approximants at each fixed block, before sending j to infinity. The finite block extrema are Lipschitz in the supplied coefficients with constants at most $2^{(j+1)(p-p_i)}$. There is no claim of finite equality testing for an unspecified limit.

For a positive stress tolerance e set $n_e=\inf\{n\ge0:V(n)\ge H-e\}$. Monotonicity gives the exact answer also as the infimum of positive rational n passing the non-strict comparison of limits. Strict inequalities are resolved by the finite brackets. If $J>0$ and the second deficit coefficient is K, then

$$
n_e=J/e+K/J+o(1)\qquad(e\downarrow0).
$$

Substitution of $J/e+K/J\pm\eta$ gives opposite strict signs for each fixed $\eta>0$. More generally, if $0<L\le U<\infty$ at first order, the endpoints of $e n_e$ are L and U. Eventual bounds on $n(H-V(n))$ give the outer containment. For any realizing sequence $n_i$ use $e_i=(1\pm1/i)(H-V(n_i))$. The plus choice gives $n_{e_i}\le n_i$ and the minus choice gives $n_{e_i}\ge n_i$, proving sharpness even on plateaus. This is a threshold relative to the selected rigid array or optimized rigid class. The continuous bond benchmark uses Stage 167 separately.

## Recover every maximizing layout

For fixed n, including infinity, enclose the layout class in a closed box. At depth j intersect it with each closed dyadic subbox and discard empty intersections by real polynomial tests. Obtain a bracket of width at most $1/j$ for the global best and for the best in each remaining closed subbox by 168. Retain a box if its local upper bound reaches the global lower bound. Intersect the successive retained unions with the layout class and with each other. Every optimizer survives. A point surviving all depths lies within a vanishing diameter of a local maximizer with value at least $V(n)-2/j$. Continuity in position (241) makes it optimal. This recovers ties, isolated packing layouts and permutations without choosing a grid of feasible centers. For several counts work in their disjoint union. Use the same tests separately at each count up to the packing bound to compare with the continuous target as in 168.
