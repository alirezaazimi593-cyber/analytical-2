# Stage 176 — Two bolts can create a benefit that neither has alone

[Free modes](01_ZERO_CONNECTORS.md) · [Shear matrix](166_TWO_TO_MANY.md) · [Placement](168_MINIMUM_COUNT.md) · [Upgrade or add](175_UPGRADE_OR_ADD.md)

This supplies a concrete analytical research direction beyond increasing individual stiffness: identify when a second bolt activates transverse resistance, quantify its ceiling, and optimize its spacing. Sections 1–2 permit arbitrary positive unequal or equal thicknesses, arbitrary active normal and axial rows and ties. Sections 3–4 prove a strict interaction in an open parameter regime and give explicit weak-stiffness placement.

## 1. The first two transverse rows after arbitrary axial condensation

Use the original hinge and roller. Retain any fixed normal springs or pins and any axial shear rows. Initially there is no transverse restraint. Add two transverse springs $k_1,k_2$ at distinct admissible patches. They may be components of existing bolts. The free relative constant minimizes
$$
\min_z\{k_1(s_1+z)^2+k_2(s_2+z)^2\}
=\frac{(s_1-s_2)^2}{1/k_1+1/k_2}.
$$
Here $s_i$ are signed readings in one fixed translation gauge. Zero stiffness of either gives zero work, and two hard rows demand equality. Thus a single transverse row contributes exactly zero even with active axial and normal rows.

For the full membrane relaxation take the axial observations and the **difference** of the two transverse observations. Use the membrane compliance $C$ of (166.2) in these coordinates. Put
$$
A=C_{XX}+\operatorname{diag}(1/k_{jX}),\qquad c=C_{X\Delta},\qquad
M_\Delta=C_{\Delta\Delta}-c^TA^{-1}c>0,
$$
$$
l_\Delta=\ell_{1Y}-\ell_{2Y}-c^TA^{-1}\ell_X .
$$
Omit zero axial rows. With no axial row use empty-block conventions. The positivity follows from independence as in Stage 166. The additional work and forces are exactly
$$
\boxed{\Delta A=\frac{l_\Delta^2}{M_\Delta+1/k_1+1/k_2},\quad
F_{1Y}=-F_{2Y}=\frac{l_\Delta}{M_\Delta+1/k_1+1/k_2},
\quad F_X=A^{-1}(\ell_X-cF_{1Y}).} \tag{176.1}
$$
This is block elimination; the old axial term $\ell_X^TA^{-1}\ell_X$ stays in the base bending work. The stiffness ceiling at fixed bending is $1/M_\Delta$. The fraction reached is $M_\Delta/(M_\Delta+1/k_1+1/k_2)$. For identical springs, reaching $95\%$ of that ceiling requires each $k_j\ge38/M_\Delta$. If the second spring is fixed, the first sees instead the ceiling $1/(M_\Delta+1/k_2)$. This is a membrane-condensed coefficient, distinct from the static stiffness with bending allowed and from a buckling gain.

## 2. Exact least pair budget for a target stress

Let $A_0$ denote the base condensed bending work including normal penalties and axial shear; retain the sign and all hard normal conditions. Set
$$
q_\tau=\sup_{G[W]=1,\ l_\Delta\ne0}
\frac{[\tau-A_0[W]]_+}{l_\Delta(W)^2}.
$$
Use zero for an empty supremum and infinity if a field with $l_\Delta=0$ violates the target. This uses bending fields only. The polynomial evaluation follows (175.1). For $0<q_\tau<1/M_\Delta$, put $D_\tau=1/q_\tau-M_\Delta$. Physical feasibility is exactly $1/k_1+1/k_2\le D_\tau$. For linear prices $c_1,c_2>0$ per unit stiffness,
$$
\boxed{\min(c_1 k_1+c_2 k_2)=
\frac{(\sqrt{c_1}+\sqrt{c_2})^2}{D_\tau},\qquad
k_j=\frac{\sqrt{c_1}+\sqrt{c_2}}{\sqrt{c_j}D_\tau}.} \tag{176.2}
$$
This follows by Cauchy–Schwarz with equality at the displayed allocation. The ratio is independent of the target and of the active contact mode. A zero requirement costs zero. Equality at $1/M_\Delta$ requires both hard, and larger requirements are impossible. For given physical stiffnesses the target test simply compares the coefficient in (176.1) with $q_\tau$. Thus the ideal budget split, the usefulness of upgrading one component and the geometry-dependent threshold can be evaluated separately.

## 3. A physical failure of diminishing returns

For a fixed pair of candidate sites let $\lambda_I$ be the critical stress with complete bolts at the subset $I\subseteq\{1,2\}$, using identical site data whenever a site is present. Diminishing returns for the second site would require
$$
\lambda_{\{1,2\}}-\lambda_{\{1\}}\le
\lambda_{\{2\}}-\lambda_\varnothing.
$$
In the actual plate model the reverse **strict** inequality occurs, including with positive finite stiffnesses in all three directions.

Take arbitrary unequal thicknesses and $0<\nu<1/2$. The unconnected normalized mode is unique with the thinner plate alone deflecting in the sign giving nonnegative gap. In centered transverse coordinates its magnitude is $A\sin(\pi X/L)\Phi(Y)$, $A>0$, with the even strictly convex $\Phi$ of Stage 1. Thus for identical rectangular patches with half-sizes $h_x,h_y$, the transverse readings apart from a common translation and an overall sign are
$$
u(x,y)=C\sin(\pi x/L)D(y),\qquad
C=\frac{t_{\rm thin}A}{2}\frac{\sin(\pi h_x/L)}{\pi h_x/L},\qquad
D(y)=\frac{\Phi(y+h_y)-\Phi(y-h_y)}{2h_y}.
$$
Here $D$ is odd and strictly increasing. Choose any two feasible sites with different $u$, for example opposite nonzero transverse coordinates with equal interior axial coordinate whenever spacing permits. First take positive finite transverse stiffness and zero other stiffnesses. Each singleton has the free stress. The pair has strictly greater stress: equality would require the unique free mode and rigid membrane translations, but no translation cancels both readings. Existence of a minimum rules out equality of infima without a minimizing field. This proves strict reversal. By continuity at fixed sites the strict inequality persists for all sufficiently small **positive** normal and axial stiffnesses while the transverse stiffness remains fixed. Thus greedy ranking of isolated bolts can miss pair benefits. No claim is made that every array has increasing returns.

## 4. Closed optimal first pair for weak transverse stiffness

Keep the unequal free plates. Let $k_j=\epsilon b_j$ in the transverse rows with fixed $b_j>0$, and take normal and axial stiffnesses $o(\epsilon)$, allowed positive. Then uniformly on the compact feasible pair set,
$$
\lambda_{\{1,2\}}=\lambda_\varnothing+
\epsilon\frac{b_1b_2}{b_1+b_2}(u(x_1,y_1)-u(x_2,y_2))^2+o(\epsilon). \tag{176.3}
$$
Indeed first minimize the transverse constant exactly. The free trial gives the upper estimate. For any converging layout sequence, winning fields in the fixed representative gauges converge strongly to the unique free field by coercivity, free minimality and equality of energy norms; patch means pass by continuity. Discarding the nonnegative free excess and normal and axial penalties gives the matching lower estimate. Sequential compactness gives uniformity. Any sequence of optimal layouts has cluster points maximizing the displayed coefficient.

Suppose the transverse center interval is symmetric $[-Y,Y]$, $Y>0$, and the axial center interval is $[a,b]\subset(0,L)$, possibly asymmetric. These clearances already include footprint containment. Use Euclidean pitch $p>0$ without additional exclusion zones. Define
$$
s=\sqrt{\max(0,p^2-4Y^2)},\qquad
m=\operatorname{proj}_{[a+s/2,b-s/2]}(L/2).
$$
If $s>b-a$ no pair fits. Otherwise a globally optimal pair for the **leading coefficient** is
$$
\boxed{(x_1,y_1)=(m-s/2,-Y),\qquad
(x_2,y_2)=(m+s/2,Y).} \tag{176.4}
$$
Indeed at fixed axial coordinates the transverse extremes with opposite signs maximize the absolute difference and do not decrease site separation. The remaining ordered axial distance $d$ is at least $s$. The sine sum is $2\sin(\pi m'/L)\cos(\pi d/(2L))$ for midpoint $m'$. Decreasing $d$ to $s$ at the same midpoint preserves the axial bounds and increases the cosine. Projecting $L/2$ gives the maximizing midpoint. In particular when $p\le2Y$ the sites can share the same longitudinal station. The force balance still requires both transverse rows. At fixed $b_1+b_2$ their optimum is equal by the harmonic factor.

For simultaneous leading normal and axial stiffnesses $n_j=\epsilon a_j$, $k_{jX}=\epsilon c_j$, add $\sum_j(a_j g_0(s_j)^2+c_j\ell_{jX}(W_0)^2)$ to the coefficient in (176.3), where $W_0$ is the normalized free mode. The same compactness proof retains these terms. The location (176.4) need not maximize the new sum. The general optimum is the maximum of the explicit continuous coefficient on the admissible pair set, or use Stage 168 directly for finite stiffnesses. This distinction prevents treating a weak-transverse result as a universal layout rule.
