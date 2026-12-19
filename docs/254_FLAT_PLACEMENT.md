# 254 — Arbitrarily flat rigid optima and nonisolated maximizing arrays

[Transport](241_UNIFORM_TRANSPORT.md) · [Least normal forces](236_ARRAY_REACTIONS.md) · [Fixed-site comparison](240_ALL_RATIO_TEST.md)

## 1. A lower bound which travels with the optimizer

Use the compact layout family X of Stage 241, any supported overlap and the full independent normal and shear list R. Let $H(P)$ be rigid stress, $H=\max_X H(P)$, $O=\{P:H(P)=H\}$, and $E(P)$ the normalized rigid modes. Allow arbitrary contact. Put $\eta_j=\beta_j/t$ with fixed nonnegative $\beta_j$, zero meaning a permanently hard row. For the moment assume the least support data at the limiting modes exist as in Stage 236, allowing infinite positive normal supports and omitting rows with zero $\beta_j$. Define
$$
 J(P,U)=\sum_j\beta_j r_j(P,U)^2,\quad
 L=\min_{P\in O,\ U\in E(P)}J(P,U).
$$
For released normals one can equivalently use the positive part of the supremum of negative local bump work in (236.1) even if an unpurchased normal has no finite force. For fixed hard shear release, f is always defined by the membrane lifts. Compactness of the hard graph follows from Stage 241. The least positive normal support is lower semicontinuous there, as is proved below.

For an arbitrary converging sequence of arrays $P_i\to P$, $t_i\to\infty$ and a converging sequence of **rigid** winners $U_i\to U$ at these arrays,
$$
 \boxed{\liminf_i t_i[H(P_i)-\lambda(P_i,k(t_i))]\ \ge\ J(P,U).} \tag{254.1}
$$
This uses no growth of H in the layout variables, or of the field energy around U. Select any fixed nonnegative compact unit pin bumps with disjoint supports at P as in Stage 236, having zero shear, and select membrane lifts of the unit signed readings. Transport these trial directions to $P_i$ by Stage 241. The gap components remain nonnegative for the bump directions and zero for the reversible lifts. All readings are preserved. The fields converge strongly to the original directions. Hence the negative polarized works against $U_i$ with $A-H(P_i)G$ converge to their values at U. Each positive bump work in the convention of (236.1) is bounded above by the least support at that site, by shrinking the transported bump inside its unit plateau. Taking suprema proves lower semicontinuity. The shear works converge with either sign.

For each released coordinate choose the positive part of its limiting negative work for the normal coefficient and the signed value for shear, denoted $q_j$. Perturb $U_i$ by the sum of the transported lifts with amplitudes $\beta_j q_j/t_i$. There is no penetration, including for negative shear readings, since the corresponding lifts have zero gap. The quotient denominator tends to one. The linear work plus penalty equals $-\sum_j\beta_j q_j^2/t_i+o(1/t_i)$ relative to the old stress, and the quadratic work of the perturbation is $O(t_i^{-2})$. Shrink the fixed bumps only after taking the lower limit. This proves (254.1) even for an infinite right side. The argument does not require uniform pressure decay near moving pins.

## 2. A one-layout test for the exact coefficient

Let $V(t)=\max_X \lambda(P,k(t))$. Then
$$
 L\le\liminf t[H-V(t)]\le\limsup t[H-V(t)]
 \le\inf_{P\in O}\limsup t[H-\lambda(P,k(t))]. \tag{254.2}
$$
Indeed $V(t)\to H$ by a fixed rigid-optimal trial layout and Stage 241. Every maximizing sequence accumulates in O. Split its deficit as the sum of the rigid placement loss and (254.1), and use a fixed layout for the opposite comparison.

If at **one** $P_0\in O$ the upper endpoint is at most L, the optimized coefficient is L. No verification at suboptimal arrays is needed. A concrete sufficient case is a minimizing pair $(P_0,U_0)$ where every mode at $P_0$ has the same J and the fixed-array upper law holds there by Stage 238, Stage 240 or Stage 251. For pure shear release it suffices to check equality of J at that minimizing layout by Stage 226. For $L=\infty$ the scaled loss diverges. If equality holds at finite L then along every optimizing sequence
$$
 t[H-H(P_t)]\to0,
$$
and every limiting **rigid** mode at those arrays has $J=L$. Consequently if a known nondecreasing function $\omega$ bounds the rigid loss below as $\omega(\operatorname{dist}(P,O))$, then $\omega(\operatorname{dist}(P_t,O))=o(1/t)$. This allows powers higher than two and even losses flat to every algebraic order. The statement concerns distance to O, not convergence to an arbitrarily chosen representative.

## 3. Adaptive expenditure without any placement exponent

Let m independent rows have positive prices $p_j$ and expense fractions x, and put
$$
 L_{\mathrm{cost}}=\min_{P\in O,\ U\in E(P)}
 \left(\sum_j\sqrt{p_j}|r_j(P,U)|\right)^2 .
$$
The optimized lower endpoint at total budget t is at least $L_{\mathrm{cost}}$. Take a subsequence realizing it, converging fractions $x_i\to x^*$ and converging positions and rigid modes. At budget $(1+\epsilon)t_i$ use the fixed positive shares $(x^*+\epsilon\mathbf1/m)/(1+\epsilon)$ at the **same** positions. These dominate the actual purchases eventually. The scaled deficit of the original designs is at least that of these stiffer designs divided by $1+\epsilon$. By (254.1) the lower bound is
$$
 \sum_j p_j r_j(P,U)^2/(x_j^*+\epsilon/m).
$$
Positive limiting forces on zero shares therefore force divergence. Send $\epsilon$ to zero and use Cauchy–Schwarz. This proves the claim without assuming any estimates along a moving sequence of fractions.

If at one minimizing layout all critical modes have identical componentwise squared reactions and the fixed-layout upper law holds for each positive share vector there, the optimized cost coefficient equals $L_{\mathrm{cost}}$ by testing positive approximations to the square-root shares. A single hard mode is sufficient for the equality of squared reactions. More generally the same conclusion holds when the fixed-layout optimized upper endpoint equals the displayed lower bound. If equality holds with finite positive coefficient, all limiting rigid modes and fractions of optimal designs minimize the displayed expression and
$$
 x_j^*=\frac{\sqrt{p_j}|r_j(P,U)|}{\sum_k\sqrt{p_k}|r_k(P,U)|}.
$$
Indeed both the lower estimate and Cauchy–Schwarz must be equalities. The argument permits finite unions of feasible counts with bounded fixed fees by passing to a constant-count subsequence and retaining counts at the highest rigid ceiling. Use the actual variable budget after fees.

For competing modes with different work vectors these lower bounds may leave a gap. Stages 252–253 resolve one such regime. [Stage 255](255_GENERAL_ENDPOINTS.md) gives an alternative that requires neither finite reactions nor a placement growth hypothesis.
