# Stage 47 — Exact joint normal/shear resource law with a two-critical-mode dual

[Stage 4](04_ONE_CONNECTOR_SHEAR.md) · [Stage 26 inverse target](26_GENERAL_ONE_BOLT.md) · [Stage 45](45_DIRECT_INTEGRAL_RECONSTRUCTION.md) · [Checks](../verification/one_bolt_45_47_checks.py)

## 1. Purpose

This optional inverse-design theorem completes the simultaneous *finite physical stiffness allocation* problem at a fixed bolt site in an exact dual sense. It is not a replacement for prescribed-stiffness placement. The new result is that two true critical modes suffice to certify an optimal allocation even when the active contact set and spectral multiplicity are arbitrary, and the dual evaluation for any two modes is elementary. It retains the physical nonlinear shear condensation rather than imposing a budget on the effective stiffness.

The mathematical setting is concave lower envelopes and convex semi-infinite optimization, for context see [A brief tutorial on semi-infinite optimization: the model, applications and basic mathematical constructions (2026)](https://doi.org/10.1007/s11750-026-00713-w) and [Convex semi-infinite programming algorithms with inexact separation oracles (2025)](https://doi.org/10.1007/s11590-024-02148-3). We prove the exact two-mode certificate directly by active slopes and do not assume a finite constraint representation of contact.

Use the original general model, fixed site s, nonnegative gap cone K, condensed work A_0[W]=sum D_i B[w_i], G[W]=1. For a feasible bending field W put a_W=g_W(s)^2>=0, b_W=ell(W)^2>=0, e_W=A_0[W]. The axial shear compliance M=M_x(s)>0 includes both membranes. Both physical shear rows were included before elimination; free transverse relative translation cancels the sole transverse average. If both shear rows survive under altered supports the scalar budget theorem below must be replaced by a matrix version.

Let c_n,c_s>0 be prices per unit **physical** normal and axial shear stiffness and B>0 a finite budget. This is an abstract design input, not a claim about actual screw manufacturing prices or independence of the two calibrated physical stiffnesses. Allocate n,k_sX>=0 with c_n n+c_s k_sX<=B. Monotonicity means an optimal allocation exists on the full-budget line; allocations with unused budget can also be optimal in plateau cases. Parameterize it by x=k_sX in [0,X], X=B/c_s, n=(B-c_s x)/c_n. Then
$$f_W(x)=e_W+\frac{B-c_s x}{c_n}a_W+\frac{x}{1+Mx}b_W,\qquad
f(x)=\inf_{W\in K,G=1} f_W(x).$$
All trial functions are concave and continuous in x; their infimum is concave. The stress is attained and continuous by coercivity, bounded observations, and compactness of minimizing fields, uniformly on this finite budget segment.

## 2. Exact allocation and two-mode dual

At any x let M_x^{crit} denote the G-unit minimizing fields (not the membrane compliance). For an active critical field the material slope is
$$d_W(x)=-\frac{c_s}{c_n}a_W+\frac{b_W}{(1+Mx)^2}.$$
The right derivative of f is the minimum of d_W over the critical set and the left derivative the maximum. This follows by comparing the old and new minimizers and using their strong H2 subsequential convergence, as in Stage 42. It needs no smooth dependence of the contact boundary. Consequently an interior allocation is globally optimal iff
$$\boxed{\min_{\mathcal M_x^{crit}}d_W(x)\le0\le
\max_{\mathcal M_x^{crit}}d_W(x).}\tag{47.1}$$
At x=0 retain just the first inequality, at x=X just the second. These conditions are sufficient, not merely stationary, by concavity. Every full-budget optimizer is included. In a simple interior mode the exact condition is
$$\frac{b_W}{(1+Mx)^2}=\frac{c_s}{c_n}a_W.$$
Both zero observations give no slope information and permit a plateau; do not divide by zero.

For two feasible G-unit fields W_1,W_2 (allowed equal) and omega in [0,1] put
$$\bar a=\omega a_{W_1}+(1-\omega)a_{W_2},\quad
\bar b=\omega b_{W_1}+(1-\omega)b_{W_2},\quad
\bar e=\omega e_{W_1}+(1-\omega)e_{W_2}.$$
Define a purely elementary allocation function V by
$$x_d=\operatorname{clip}_{[0,X]}
\frac{\sqrt{\bar b c_n/(\bar a c_s)}-1}{M}$$
when both coefficients are positive. If bar a=0, bar b>0 choose X; if bar b=0, bar a>0 choose 0; if both zero choose 0 (all x give the same value). Then
$$V(\bar e,\bar a,\bar b)=
\bar e+\frac{B-c_s x_d}{c_n}\bar a+\frac{x_d}{1+Mx_d}\bar b.$$
This maximizes the weighted concave trial value by direct differentiation. The exact dual is
$$\boxed{\max_{0\le x\le X}\lambda(s,n(x),x)
=\min_{\substack{W_1,W_2\in K,\ G[W_i]=1\\0\le\omega\le1}}
V(\bar e,\bar a,\bar b).}\tag{47.2}$$
The minimum is attained. For every pair the weighted trial upper-bounds the true stress for every x, proving weak duality. Conversely choose any optimal x_*. At an interior x_* select one or two active fields with slopes bracketing zero and weights whose weighted slope is zero. At a boundary select a single active field whose one-sided slope has the required sign. The weighted trial is concave, maximized at x_*, and equals the true critical stress there, giving equality. This proves an exact two-mode certificate even if infinitely many modes are critical. The weighted trial is a dual certificate, not a physical superposition of modes; nonnegative gap and contact are enforced separately on each actual mode.

## 3. Site and target consequences

For any target tau the set of feasible stiffness pairs at s is convex in finite physical (n,k_sX): it is the intersection over G-unit cone fields of
$$n a_W+\frac{k_{sX}}{1+Mk_{sX}}b_W\ge\tau-e_W,$$
superlevel sets of concave functions. No claim is made that their union over sites is convex. With prescribed shear and finite normal, each inequality is affine in n, recovering the exact inverse tests of Stage 26. The zero-coefficient cases represent an uncontrollable field, not a division singularity.

For a prescribed budget B, (47.2) gives the best stress at each site and thus an exact target predicate at s: every pair/weight has V>=tau. The global budget optimum can be recovered by the layer-cake construction of Stage 45 applied to the continuous budget-optimal site profile (continuity follows by compactness of the budget line and continuity of site/stiffness stress), with the corresponding argmax distance. At a fixed site or jointly with the site, the least budget to meet a target is the lower threshold of this nondecreasing value; if a finite budget is available, a finite-interval layer-cake integral recovers the first budget at which the target is met. A target only approachable in the hard limit need not be attainable at finite cost.

The theorem does not evaluate the two unknown physical critical fields in finite operations. It gives exact sufficiency and a finite number of active witnesses, not a finite list of candidate modes, a universal coordinate formula or a calibration of the independent stiffness prices. The companion rational checks use a two-mode synthetic example with a strict interior optimum and a slope tie. No reference physical value or optimal coordinate is changed.
