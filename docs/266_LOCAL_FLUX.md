# 266 — Separate contact singularities at several rigid pins

[General supported overlap](210_GENERAL_DOMAIN.md) · [Local classification](54_PIN_DICHOTOMY.md) · [Joint release](267_ARRAY_SLIT_LAW.md)

## 1. Scope and units

Use any fixed finite layout of distinct interior normal points in the supported isotropic plate spaces of Stage 241, with arbitrary positive dimensions and thicknesses, different constant sheet rigidities and Poisson ratios allowed. The overlap may be partial and the outlines need not match. Preserve the edge, footprint and pitch rules. Require a small interior disk about each normal center disjoint from all other centers and all shear footprint boundaries. Patches may overlap and a disk may be inside several. Keep the two signed shear averages per footprint and point gaps $a_i=g(s_i)$. Use independent membrane lifts for the shear rows to be released, including all permanently hard constraints as in Stage 226. On the shear-hard space assume the twice work A is coercive after gauges, and G is compact and nonnegative. Include fixed finite background rows there if their contributions are unchanged by compact bending variations in these disks. Require a feasible bonded positive-G trial.

Let $K$ be the nonnegative gap cone on this space. Write $K_0=K\cap\ker a$, H for its minimum A at $G=1$, E for all normalized rigid winners and $Q=A-HG$. Permanent normal pins can be retained as hard constraints. For simplicity include all the pins in a. The spectral compactness argument of Stage 241 gives compact E. This is a linear buckling calculation. Reactions are normalized modal quantities.

## 2. A local observable at each point

Put $D=D_1D_2/(D_1+D_2)$. At U in E define $P_i(U)$ by differentiating Q under a common bending transport translating just the point $s_i$ in its disk with a smooth cutoff, with the shear patches held fixed. This is a vector, acting by dot product on the point velocity. Differences of cutoff velocities give reversible hard variations and thus zero first variation. This construction does not use a point slope. Only compact changes occur, so every patch average of a changed gradient has zero change. There is no prescribed bound on the pressure near a point.

In that disk use a compact relative gap lift $(D_2,-D_1)\phi/(D_1+D_2)$. Its A pairing is $D\int\Delta g\,\Delta\phi$ by integration by parts of the determinant terms. The common bending variable $v=(D_1 w_1+D_2 w_2)/(D_1+D_2)$ satisfies a biharmonic equation with locally $L^2$ data there by common variations. The local gap equation off the pin is
$$
 \Delta^2 g=\nu+q,\qquad
 q=-\frac{H(t_1 D_2 w_{1,XX}-t_2 D_1 w_{2,XX})}{D(D_1+D_2)},\qquad
 \nu\ge0,\quad g\nu=0.
$$
Here $t_\ell$ are thicknesses. At the point itself no finite atom representation is assumed. The pressure off the point follows by one-sided gap tests and complementary testing on strictly open sets. In the compact transport calculation the integrated determinant terms do not change, even for different Poisson ratios. This follows by polarization against compactly supported increments. The common component is locally $H^4$, so its localized transport work tends to zero as the cutoff radius shrinks. The geometric work derivative tends to zero as well by absolute continuity of the squared slope integral and the material formula for the geometric term (its cutoff gradient costs $O(1/r)$, absorbed by local $L^p$ bounds of the slopes for $p>4$). Equivalently, common transport variations are reversible with gap unchanged. Thus the local flux p of (54.1) is $P_i(U)/D$. The fixed-cutoff derivative is continuous in U.

Stage 54 Sections 1–4 now apply **separately** on the disjoint disks. At each point either $P_i=0$ and the supporting normal force is finite locally, or $P_i\ne0$ and the punctured pressure has infinite mass. In both cases
$$
 r^{-3/2} g_U(s_i+r z)\to A_i G_{e_i}(z),\qquad
 A_i^2=\frac{4|P_i(U)|}{9\pi D},\quad
 G_e(z)=|z|^{3/2}|\sin((\arg z-\arg e)/2)|^3 ,
$$
strongly in $H^2$ on fixed balls. Use zero when $A_i=0$, otherwise $e_i=-P_i/|P_i|$. The latter gap is zero on just one ray and is called the slit profile here. Hence a single limiting contact direction alone does not establish infinite force. The vector test distinguishes the alternatives. Set
$$
 B_i(U)=\sqrt{2\pi D/3}\,|P_i(U)| .
$$
These are continuous and bounded even if some supporting forces are infinite. A pin with two distinct limiting contact directions has $B_i=0$ by Stage 260.

## 3. A moving comparison that keeps every hard pin

For normalized $W_m\in K$ converging strongly to $U\in E$ put
$$
 V_m=\arg\min_{K_0}\{A[V]-2H G(W_m,V)\},\qquad
 T_m=A(V_m,\cdot)-H G(W_m,\cdot).
$$
By coercivity and the two variational inequalities $V_m\to U$ strongly, $T_m\ge0$ on $K_0$, and $T_m(V_m)=0$. Write $b_m=W_m-V_m$. Exactly
$$
 Q[W_m]=Q[V_m]+2T_m(b_m)+A[b_m]+H G[b_m].
$$
For disjoint local cutoffs $0\le\chi_i\le1$ equal to one near each center, denote the relative lift by L. Then
$$
 T_m(b_m)\ge \sum_i T_m(L(\chi_i g_{b_m})).
$$
Indeed $W_m-\sum_i L(\chi_i g_{b_m})$ has gap equal to the convex interpolation between the two nonnegative gaps, is pinned and preserves every shear row. This avoids multiplying a hard shear constraint by a nonconstant cutoff. At permanently pinned sites one may omit the cutoff if $W_m$ already has zero opening there.

The gap equation for $V_m$ has the displayed q with the deflections of $W_m$ in the right side. These densities converge strongly in $L^2$ and the fixed-cutoff local flux converges. The **moving-field** result of Stage 54 Section 3 gives the same local limits at every scale tending to zero, including zero-amplitude points. This uniformity, not only the blow-up of a single hard mode, is needed for simultaneous release.
