# Stage 76 — Exact moving-projection force comparison at zero leading flux

[Moving hard projection](55_MOVING_HARD_COMPARISON.md) · [Pressure tightness](72_PRESSURE_TIGHTNESS.md) · [Sparse force test](65_FORCE_SLOPE.md)

## 1. A new sufficient test without quadratic growth or disk-decay estimates

At fixed coincident physical site, arbitrary dimensions/thicknesses and physical shear (zero to hard), write A_0 for bending plus condensed shear, G geometric work, H the hard-normal stress, Q=A_0-HG, and K_H=K intersect ker a. Here K is the nonnegative gap cone and a(W)=g_W(s). Let E be the G-unit hard critical set. Suppose every W in E has finite supporting normal reaction (equivalently the maximal normal flux is zero by Stage 54). Stage 72 proves that these reactions are continuous on E and their finite maximum F_* is attained.

For each G-unit finite critical field W_n define the unique convex hard projection
$$V_n=\arg\min_{V\in K_H}\{A_0[V]-2H G(W_n,V)\},\qquad
T_n=A_0(V_n,\cdot)-H G(W_n,\cdot).$$
Let f_n be the least nonnegative scalar such that T_n+f_n a is nonnegative on K, infinity if none exists. The projection is not assumed to be a hard eigenmode. The local equation is the Stage 55 equation with source W_n. In particular Stage 54 applies to it: f_n is finite exactly when its separate corrected local translation flux (54.1), in physical force units, is zero.

For every n>0 with f_n finite, put N_n=n a(W_n), delta_n=H-lambda_n and h_n=W_n-V_n. There is the exact estimate
$$\boxed{n\delta_n+(N_n-f_n)^2+
n\{Q[V_n]+A_0[h_n]+H G[h_n]\}\le f_n^2.} \tag{76.1}$$
Proof: (55.4) gives Q[W_n]=Q[V_n]+2T_n(h_n)+A_0[h_n]+HG[h_n]. Since T_n(V_n)=0 and W_n belongs to K, T_n(h_n)>=-f_n a(W_n). Substitute Q[W_n]=-delta_n-n a(W_n)² and complete the square. Every brace term is nonnegative, at any index.

## 2. Continuity for finite-force auxiliary projections

The hard-force continuity proof of Stage 72 applies to the present auxiliary projections as well. Here are the hypotheses needed in that proof. Along W_n->W in E strongly (extract subsequences as in Stage 55), V_n->W strongly and T_n->Q(W,.) in the bending dual. In a disk inside the patch the relative residual is D_r Delta² g_{V_n} plus bounded L² forcing, converging strongly in L², since the forcing is a linear combination of W_n's second longitudinal derivatives. Outside the pin the pressure is positive, supported on the zeros; the gaps are nonnegative and pinned. Whenever f_n is finite there is the local signed distribution mu_n-f_n delta_s, with mu_n positive and no atom at s. Common variations are reversible, so the scalar coefficient is the least global supporting reaction, by the cutoff argument in Stages 25 and 54.

These are precisely the inputs used in the hard part of the proof of (72.3): cutoff testing, the representation with the finite measure and uniformly bounded smooth remainder, and the two-point differentiated-kernel inequality (72.2). In particular no eigenvalue equation with the gap itself as source is needed. For clarity, cutoff testing yields liminf f_n>=F_N(W). If f_n>=F_N(W)+eta on a subsequence, normalize mu_n by f_n; the weak limit has a positive excess atom at the pin. At all punctured contact points the double-zero estimate (72.4) holds with a=0, since the hard gap has zero slope at the pin and the local L² remainder is uniformly bounded. Integrating over the shrinking excess-mass disk, its self-interaction is bounded below by b times the square of the mass divided by two using (72.2); exterior sources have nonnegative contribution. Shrinking the fixed cutoff makes the right side nonpositive. This is exactly the hard-case contradiction of Stage 72 and excludes excess. Therefore
$$f_n\longrightarrow F_N(W)\quad\text{along each such finite-reaction converging subsequence}. \tag{76.2}$$
No uniform control of projections whose flux is nonzero has been inferred.

## 3. Sparse-sequence inverse theorem

Assume one can select G-unit actual finite winners at a sequence n_j->infinity with n_{j+1}/n_j->1, for which their auxiliary hard projections have finite reaction. It is not necessary that all projections or all finite winners satisfy this. Then
$$\boxed{\lim_{n\to\infty} n(H-\lambda_n)=F_*^2,\qquad
\lim_{n\to\infty}n a(W_n)=F_*} \tag{76.3}$$
for *every* selection of actual finite winners in the second limit.

Indeed (76.2) and compactness give limsup_j f_{n_j}<=F_*. Equation (76.1) and the unconditional lower bound (50.2) squeeze n_j delta_{n_j} to F_*². They also show f_{n_j}->F_*, N_{n_j}-f_{n_j}->0 and n_j Q[V_{n_j}]+n_j A_0[h_{n_j}]->0. In particular the selected auxiliary comparison fields satisfy ||h_{n_j}||_H2=o(n_j^-1/2), and every selected cluster mode maximizes the hard supporting force. Monotonicity of delta and the consecutive ratio tending to one extend the deficit limit to all real n. For any G-unit finite winner, the slopes a(W_n)² lie between the one-sided slopes of the concave function lambda_n. Comparing to lambda_(1+tau)n and lambda_(1-tau)n bounds n² a(W_n)² above and below by the corresponding secants. First send n to infinity with fixed 0<tau<1 using the deficit limit, then tau to zero. Both bounds tend to F_*²; if F_*=0 use the nonnegative lower bound. This proves the assertion for all finite forces. The maximizing-hard-mode cluster claim applies to the selected projection-finite sequences, or to all sequences if all relevant projections are eventually finite; it is not claimed for arbitrary other cluster modes under the sparse hypothesis alone.

Thus a zero-flux test on convex auxiliary fields replaces the disk-decay or quadratic-growth test. For instance, if their source and energy/constraints have a reflection group fixing the pin with no nonzero invariant vector, uniqueness of the convex projection forces its local flux to be invariant under that group and hence zero. This is a sufficient symmetry certificate, not an assumption of symmetry for arbitrary critical fields. The hard projection test still needs evaluation. It does not show that the zero-flux condition of the limiting critical fields automatically propagates to all moving projections, nor does (76.3) with F_*=0 alone prove finite exact saturation. The unconditional inverse coefficient at every degenerate zero-flux site remains open.
