# Stage 146 — Pressure tail, bolt placement slope and the neutral inverse branch

[One-bolt model](26_GENERAL_ONE_BOLT.md) · [Placement](37_QUADRATIC_PLACEMENT.md) · [Separate derivatives](49_SPLIT_SITE_FORCE.md) · [Cell extraction](132_BALANCED_SPRING_CELL.md) · [Neutral peak](143_NEUTRAL_TAIL_TEST.md) · [Tail theorem](145_SINGULAR_TAIL.md)

## 1. Observable quantities on the whole plate

Keep the original fully overlapping rectangles of arbitrary dimensions and thicknesses, simply supported transverse ends, free longitudinal sides and strictly interior footprint. Keep the prescribed common axial stress, continuous unilateral contact and the physical membrane supports. At the site $s$ with a $G$-unit mode $W$ and finite normal stiffness $n$ write

$$
N=n g_W(s),\quad \ell_s=\tfrac12\overline{t_1 w_{1,X}+t_2 w_{2,X}},\quad
F_X=k\ell_s,\quad k=(M_x(s)+1/k_{sX})^{-1},\quad F_Y=0 .
$$

Zero axial stiffness gives $k=0$ and rigid axial shear gives $k=1/M_x$. The free relative transverse translation cancels its shear row. The normal point force acts on the gap, while shear acts on the patch average and includes membrane relaxation. Define the two mode slopes

$$
P_N=2N\nabla g_W(s),\qquad S=2 F_X\nabla_s\ell_s-F_X^2\nabla_s M_x .
\tag{146.1}
$$

The derivative of the physical bolt trial with respect to its center is $P_N+S$. Indeed test the translated site with the same bending fields and re-minimize the membranes. The local $C^1$ gap follows from the finite measure potential. The derivative of $k$ is $-k^2\nabla M_x$. Equivalently the normal material derivative from a transport supported inside the footprint agrees with $P_N$: stationarity under both signs of a compact transport at fixed site cancels the change $-2N\nabla g_W(s)$ of the point work. The remaining patch derivative is Stage 49's shear derivative. This identifies the active slopes used in Stage 37 at finite stiffness, including multiple modes.

## 2. Exact matching to the flat part of the placement slope

Consider a Stage 132 sequence of actual winners at fixed site with $N_i\to f>F$ (possibly infinite), zero maximal hard flux and nearest-zero distance comparable to $\rho_i=\sqrt{D_r/n_i}$, $D_r=D_1D_2/(D_1+D_2)$. Extract a cell in the topology (132.4), with singular far matrix $A$ and $\Pi$ the projection on its kernel. Define

$$
L=\lim_i\frac{\sqrt{D_r n_i}}{N_i^2}\Pi P_{N,i}.
$$

This limit exists on the cell subsequence. In fact $u_i(z)=g_i(s+\rho_i z)/(N_i/n_i)$ gives $L=2\Pi\nabla u(0)$ by direct differentiation. The following formula holds for both zero and nonzero $L$:

$$
\boxed{\lim_{R\to\infty}\sqrt R\,\nu\{|z|>R\}
=2\sqrt{|L|/\pi}.}
\tag{146.2}
$$

For $L\ne0$ the tail direction is $-L/|L|$ and the slit amplitude is $2\sqrt{|L|/(9\pi)}$ by Stage 145. This also specifies an observable in the original physical coordinates. For fixed $q>1$,

$$
\lim_{R\to\infty}\sqrt R\lim_{i\to\infty}
\frac{\mu_i\{R\rho_i<|\xi-s|<qR\rho_i\}}{N_i}
=2\sqrt{|L|/\pi}\,(1-q^{-1/2}).
\tag{146.3}
$$

Take $R,qR$ at continuity radii of the extracted measure. The inner limit uses local weak convergence and then (146.2) gives the difference of tails. Alternatively use lower and upper limits in $i$ for all $R$ and squeeze with radii changed by arbitrarily small relative factors. This is an iterated limit. In general the full cutoff measures can retain distant physical pressure, so exchanging the two limits is unjustified.

For the unbounded branch with $N_i/\log n_i\to\infty$, Stage 133 gives $A=0$ whether the hard reaction is positive or zero. In that case $|L|\ge 2\sqrt{(2-\mathrm e/2)/\pi}$ by Stage 136. Stage 131 also gives the same $L$ with the hard-source flux $P(x_i)$ substituted for $P_{N,i}$, since the scaled error is $O(1/N_i)+o(1/N_i^2)$. Thus the large-radius directional pressure law is fixed by hard-source data in that regime.

## 3. Consequence for placement, with the shear footprint moving

At an interior maximizing site with one active slope, (146.1) vanishes in sum. Along any such sequence admitting the above extraction,

$$
\lim_i\frac{\sqrt{D_r n_i}}{N_i^2}\Pi S_i=-L .
$$

Thus a heavy tail requires a nonzero projected shear slope at this scale, in precisely the direction of the limiting pressure ray. For a vanishing projected shear slope at that scale the cell must be one of the symmetric rank-one solutions. At **zero shear** the full $P_{N,i}$ would vanish, contradicting the nonzero slope of every balanced cell in Stage 136, even for positive definite $A$. These statements require stationarity of the active slope, not just stationarity of a combination at a tie.

At a tie or an admissible boundary retain the exact Stage 37 test. Some convex combination of at most three active $P_N+S$ lies in the outward normal cone. For example at an interior tie with all three selected sequences in the comparable regime, let $N_{i,j}/N_{i,1}\to r_j<\infty$, let the weights converge to $\omega_j$ and take a common flat direction $d$ for the limiting matrices. Then

$$
\lim_i\frac{\sqrt{D_r n_i}}{N_{i,1}^2}
\sum_j\omega_{i,j}\,d\cdot S_{i,j}
=-\sum_j\omega_j r_j^2\, d\cdot L_j.
$$

This follows before passage to the limit by the exact slope balance. Opposite rays can cancel, so individual stationarity cannot be inferred. For moving centers the same algebra applies whenever the centered convergence (132.4) to balanced cells is available. No uniform second-order expansion in the site is presumed. Global maximizing sets are still determined by the convergent whole-field formulas of [Stage 116](116_FIELD_AND_CONTACT.md) and [Stage 64](64_SINGLE_INDEX.md), not by stationarity alone.

## 4. Sharper exclusion of neutral peaks

At a finite anomalous upper endpoint with a bilateral-null limiting field and comparable scales, Stage 143 leaves compact pressure with $\gamma>0$ or singular curvature with $\gamma=0$. In the latter case **necessarily $L\ne0$**. Indeed the $L=0$ branch of Stage 145 is precisely the rank-one family excluded by the neutral work inequality. In particular each surviving singular alternative has the exact tail (146.2), a single limiting ray and infinite half moment.

Consequently the peak is impossible if the local neutral mass imbalance $(m_i-N_i)\log\rho_i$ tends to zero and **any one** of the following holds for the scaled cutoff pressures of Stage 139:

* $\sup_i\int |z|^{1/2}d\nu_i<\infty$,
* $\lim_{R\to\infty}\sup_i\sqrt R\,\nu_i\{|z|>R\}=0$.

Either gives uniform log integrability by layer cake and hence $\gamma=0$ by (139.6). The first passes a finite half moment to the limit by compact truncation, the second passes a vanishing scaled tail by testing open annuli. Both contradict (146.2). A uniform $O(R^{-1/2})$ bound alone would allow the slit. These conditions are strictly weaker as measure estimates than imposing a uniform $O(1/R)$ tail as in Stage 143.

## 5. Boundaries of the conclusions

The local singular tail dichotomy does not identify the entire heavy-tail field from its asymptote, or establish that a given cell is realized by a physical minimizing sequence. The general inverse law $n(H-\lambda_n)\to F_*^2$ at zero maximal flux remains unproved. In particular there is no automatic mass-imbalance estimate here, no exclusion of all unbounded or smaller-than-spring-scale forces and no proof that unequal inverse endpoints are impossible. The results concern linear buckling in the original rectangular family. They do not impose a particular aspect ratio, thickness ratio or active contact geometry.
