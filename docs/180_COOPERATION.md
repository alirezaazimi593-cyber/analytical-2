# Stage 180 — Cooperation can reverse sign under proportional stiffening

[Similarity](178_SIMILARITY.md) · [Two-site precursor](176_PAIR_COMPLEMENTARITY.md) · [Finite interaction measure](181_INTERACTION_MEASURE.md)

## 1. An exact separation at every stiffness

Use (178.2) with any fixed base work $A$ and the normalized feasible set $G_*=1$. Two packages $P,Q$ add nonnegative twice works $b_P,b_Q$ at finite intensity $x,y$, with any fixed hard rows in the base. Include the physical relative translation before minimizing. Write $F(x,y)=\min(A+x b_P+y b_Q)$, $F_0=F(0,0)$. Define the cooperative gain
$$
\mathcal C(x,y)=F(x,y)-F(x,0)-F(0,y)+F_0.
$$
Positive means greater gain together than the sum of the two gains in isolation. For each feasible field define $D_P=A+x b_P-F(x,0)$, $D_Q=A+y b_Q-F(0,y)$ and $D_0=A-F_0$. Then
$$
\boxed{\mathcal C(x,y)=\min_W\{D_P(W)+D_Q(W)-D_0(W)\}.} \tag{180.1}
$$
This follows by expansion. There is a second useful decomposition. If the base leaves the relative transverse translation free, minimize that constant separately for each package, and let $F_{\mathrm{sep}}$ be the minimum with the sum of these two individually condensed contributions and all other work. From (178.3),
$$
\mathcal C=(F-F_{\mathrm{sep}})+
[F_{\mathrm{sep}}-F(x,0)-F(0,y)+F_0].
$$
The first term is nonnegative. It is zero exactly when a minimizing representative of the separated problem has matching weighted transverse means (or one group has zero total weight). The second term includes modal relaxation and may have either sign. Both statements use attainment; the eliminated forms are continuous quadratic functions on the fixed membrane gauges.

## 2. The weak-array law, including mode ties

Set $\alpha_j=t a_j,\ \beta_{jX}=t c_j,\ \beta_{jY}=t b_j$ for nonnegative finite patterns. Use $t\downarrow0$ and no prior springs. In this section $a_j$ denotes a stiffness weight, not a gap. For a normalized free field $V$ in the zero-mean gauge let $g_j(V)$ be the point gap and $l_j(V),u_j(V)$ the two averaged bending slip components. Membrane strains of free winners vanish. Define
$$
L_P(V)=\sum_{j\in P}\{a_jg_j(V)^2+c_j l_j(V)^2\}
+\min_z\sum_{j\in P} b_j(u_j(V)+z)^2 .
$$
Then uniformly for fixed finite count, compact feasible sites with positive fixed patch dimensions and bounded stiffness weights,
$$
\boxed{\Lambda_P(t)=\Lambda_0+t\min_{V\in E_0}L_P(V)+o(t).} \tag{180.2}
$$
Indeed eliminate the common shift by (178.3). The minimized variance is continuous even when the total weight vanishes, since it is bounded by the unshifted sum. Use a free winner for the upper bound. Along any converging sequence of data, normalized winners have free excess $O(t)$, hence converge along a subsequence strongly in the free energy norm to a free winner in the fixed gauges. All readings converge. Discarding the free excess gives the matching lower estimate. Compactness of the parameter family proves uniformity. Fixed additional springs admit the same argument with the base winning set and its membrane displacements retained, minimizing a free shift only if it is still available.

For disjoint groups in the free case the linear coefficient of $\mathcal C(t,t)$ is nonnegative, because the minimum of a sum is at least the sum of the minima and a shared translation can only raise the minimum. Equality requires a common free mode minimizing both contributions and a common optimal translation. These conditions also suffice. This result survives mode ties and is first order only.

For unequal thicknesses, [Stage 1](01_ZERO_CONNECTORS.md) gives a unique oriented free winner $V_0$; the thinner sheet alone deflects. For weights with positive group sums $B_P,B_Q$ this gives
$$
\boxed{\lim_{t\downarrow0}\frac{\mathcal C(t,t)}{t}
=\frac{B_P B_Q}{B_P+B_Q}
(\bar u_P(V_0)-\bar u_Q(V_0))^2.} \tag{180.3}
$$
It is zero when either group sum is zero. The normal and axial terms are additive at this order and need not be small relative to transverse shear.

For equal thicknesses normalize the scalar free shape $\Phi$ by $\int \Phi_{,\xi}^2=1$. The free fields are $W_1=(m+d)\Phi,W_2=(m-d)\Phi$, $m^2+d^2=1,\ d\ge0$. Define $p_j=\frac{1}{|A_j|}\int_{A_j}\Phi_{,\xi}/2$, $q_j=\frac{1}{|A_j|}\int_{A_j}\Phi_{,\eta}/2$. The coefficient of (180.2) is exactly
$$
\min\left\{4\sum a_j\Phi(s_j)^2,\quad
\sum c_j p_j^2+\min_z\sum b_j(q_j+z)^2\right\}.
$$
The gap term is proportional to $d^2$ and the two slip terms to $m^2$. Thus a switch between the two free sectors can itself generate positive cooperation. There is no need to choose a preferred mode at equality.

## 3. Sign reversal for the very same pair

**Theorem.** For each unequal thickness ratio, positive rectangular aspect ratio and $0<\nu<1/2$ there exist interior distinct sites, positive pitch and edge clearances, positive patch sizes and positive normal, axial and transverse stiffness weights such that along a single proportional ray
$$
\mathcal C(t,t)>0\quad(0<t<t_1),\qquad
\mathcal C(t_2,t_2)<0
$$
for some $0<t_1<t_2<\infty$. Consequently there is a finite sign transition. The sites and hardware ratios do not change along the ray. Existence here allows the spacing and footprint inputs to be chosen; it does not assert reversal for every prescribed spacing.

**Proof.** Fix an interior site $s$ first and consider the scalar normal-only curve $f(n)$ at that site. Let $V_0$ be the free normalized winner and $g_0=g_{V_0}(s)>0$. Then
$$
f'(0+)=g_0^2,\qquad f(n)<f(0)+n g_0^2\quad(n>0).
$$
The derivative follows from (180.2). For strictness give the initially stationary thick sheet a small positive multiple $\delta$ of the thin sheet's signed shape. This preserves nonpenetration for $0<\delta<1$, changes bare bending and $G_*$ by $O(\delta^2)$, and reduces the spring work by $2n\delta g_0^2+O(\delta^2)$. Renormalization preserves the strict decrease. Concavity now gives $f(2n)-2f(n)+f(0)<0$ for each finite $n>0$: equality at the midpoint would force affinity on $[0,2n]$, contradicting the strict tangent bound.

In the coincident normal-only limit the two penalties simply add. The preceding strict difference persists for two sufficiently close **distinct** sites by continuity of point readings on bounded bending sets and compactness. Take the same longitudinal coordinate and distinct nearby transverse coordinates. Choose positive admissible pitch smaller than their distance and identical interior rectangular footprints small enough even for disjoint interiors. The free transverse readings differ because the scalar transverse shape of Stage 1 is strictly convex; the moving average of its derivative is strictly increasing. With these footprints fixed, the strict negative difference at $t_2=1$ persists for sufficiently small positive axial and transverse weights by continuity in the finite penalties (the normal weights are the chosen $n$). Now freeze those positive weights. Equation (180.3) makes the leading coefficient strictly positive at zero, however small the transverse weight. This proves the theorem by continuity. The strict signs at two fixed positive values persist in a neighborhood of the chosen parameters.

In particular the same physical family rules out both universal diminishing returns and universal increasing returns. The transition need not be unique. A zero of $\mathcal C$ is also distinct from equality of the best spending options: the latter compares two competing designs rather than a four-value interaction.
