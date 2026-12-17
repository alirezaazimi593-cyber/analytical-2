# Stage 91 — Joint inverse-stiffness coefficient at zero normal flux

[Joint leading law](90_JOINT_COMPLIANCE.md) · [Pressure tightness](72_PRESSURE_TIGHTNESS.md) · [Shear-shifted index](79_SHEAR_SHIFTED_INDEX.md) · [Equal plates](83_EQUAL_PLATE_INVERSE.md) · [Neutral zero set](87_NEUTRAL_ZERO_SET.md)

## 1. Statement

Use the fixed-site notation of Stage 90, Q=A_infty-H_s G, a(W)=g_W(s), n=k_n, eta=1/n, rho=1/k_sX, and E=E_s. Assume every double-hard critical field has zero normal flux, so every supporting normal force F_N is finite and continuous on E by Stages 54 and 72. At least one of the following regimes suffices:

(A) Q has no strictly negative direction, or has one strictly negative direction and either no feasible bilateral neutral critical field or coverage of each negative-work carrier sign by a nonzero-carrier hard critical field as in Stage 79.

(B) The signed-disk release deficit d_r of Stage 70, for the double-hard shear form at s, satisfies d_r=o(r²) as r tends to zero (all lengths in fixed units). No negative-index restriction. This includes the isolated common zero criterion of Stage 87. The rate is a hypothesis, not a universal conclusion for unequal plates.

(C) The thicknesses are equal. No extra regularity, coverage or index assumption is required in this subfamily.

Then the exact joint inverse law is
$$\boxed{H_s-\lambda_{n,\rho}(s)=
\max_{V\in E}\{\eta F_N(V)^2+\rho F_\infty(V)^2\}
+o(\eta+\rho).}\tag{91.1}$$
It applies along arbitrary simultaneous paths n->infinity, rho->0, including hard physical shear. If eta=0 the same formula is the ordinary hard-normal shear-compliance derivative, directly from compactness and (90.1). Both force coefficients use the G-unit normalization. Again one cannot add independently maximized normal and shear terms. In particular at a common/relative tie of equal plates, the leading loss is the greater of the two weighted sector losses, not their sum.

## 2. Recovery for any finite-force hard field

For fixed V in E and any U in K with a(U)>0, write f=[-Q(V,U)/a(U)]_+. With h=f U/(n a(U)) the trial V+h is feasible and
$$-Q[V+h]-n a(V+h)^2=f^2/n+O(n^{-2}).$$
If f=0 take h=0. The normalized G quotient differs from this leading coefficient by O(n^-2). Equation (90.1) adds rho F_infty(V)^2+o(eta+rho), since the trial tends strongly to V. Taking the supremum over fixed U in the supporting-force formula of Stage 50 gives the lower limit in (91.1) for any limiting ratio of eta and rho. For a sequence with eta comparable to eta+rho, it also proves for each fixed V
$$\liminf n\{\delta-S(W_n)\}\ge F_N(V)^2
\quad\text{if }W_n\to V,\quad n\rho=O(1),\tag{91.2}$$
where delta=H_s-lambda_n,rho and S(W)=rho F_infty(W)^2/(1+rho/M). This uses continuity of F_infty; the subtracted S is evaluated at the actual winner, not at an independently chosen mode. All actual winners have strongly convergent subsequences to E, by the same uniform coercivity and penalty compactness as Stage 73.

## 3. Upper bound with one negative direction

On any actual G-unit winner W the exact identity is
$$Q[W]+n a(W)^2=-\delta+S(W).$$
Suppose W_i->V in E, and n_i rho_i bounded. If there are no negative directions then Q>=0, so F_N(V)=0 and delta<=S(W). If there is one strictly negative direction with carrier c and c(V)!=0, use the Stage 79 comparison with t_i=c(W_i)/c(V)>0. It yields
$$\boxed{n_i(\delta_i-S(W_i))+
(N_i-t_i F_N(V))^2+n_i Q[W_i-t_i V]\le t_i^2 F_N(V)^2,}\tag{91.3}$$
where N_i=n_i a(W_i). The last term is nonnegative, and t_i->1. If c(V)=0, V is bilateral neutral and F_N(V)=0. When Q[W_i]>=0 the same upper coefficient zero follows immediately. Otherwise the carrier sign is covered by hypothesis, and comparison with that covered V_0 gives t_i=c(W_i)/c(V_0)->0 and the same zero upper bound. This proves the matching mode-specific upper bound and N_i->F_N(V) via (91.2). The normalized sum coefficient is therefore maximal on the limiting E along the chosen compliance ratio. No differentiation of a changing contact set is used.

## 4. All-index upper bound under the signed-disk rate

This is a moving-shear version of Stage 72, not an assumption that its fixed-shear estimate is automatically uniform. Take W_i->V, F=F_N(V), n_i rho_i bounded. For the actual normal forces N_i and local pressures mu_i, the interior distribution strictly inside the patch is still
$$D_r\Delta^2 g_i=\mu_i-N_i\delta_s+f_i,\qquad f_i\to f_V\text{ in }L^2_{\rm loc}.$$
The shear term vanishes on compact relative lifts inside the patch, and the prestress forcing convergence follows from strong H² convergence and lambda_i->H_s. All hypotheses of the pressure-tightness proof in Stage 72 Section 3 are therefore unchanged: its proof uses this local distribution, finite force of V, the relation a_i=N_i/n_i, and nonnegative gap/pressure. It gives liminf N_i>=F and, on any excess subsequence N_i>=F+epsilon_0, tightness of the collapsing pressure normalized by N_i at the spring scale.

Use the Stage 70 lift U_r with a(U_r)=1, ell(U_r)=0, G[U_r] uniformly bounded and ||U_r||_H2<=C/r. Put q_r(W)=-Q(W,U_r). The actual finite equilibrium identity on this lift, for the double-hard target Q, is
$$q_r(W_i)=N_i-\int\chi_r\,d\mu_i+\delta_i G(W_i,U_r).$$
The difference in shear forms pairs to zero because ell(U_r)=0; the final term is uniformly o(1). Thus q_r(W_i)<=N_i+o(1). On an excess subsequence the pressure-tightness conclusion of Stage 72 gives, with r=L/sqrt(n_i),
$$\lim_{L\to\infty}\limsup_i |q_r(W_i)/N_i-F/N_i|=0.$$
Here F/N_i is interpreted along the sequence, including its limit zero when N_i diverges.

Since Y_i=W_i-a_i U_r belongs to the signed-disk cone, Q[Y_i]+d_r G[Y_i]>=0. Substitute the exact identity for Q[W_i], expand and multiply by n_i:
$$\boxed{n_i(\delta_i-S(W_i))+N_i^2
\le 2N_i q_r(W_i)+C N_i^2/L^2+C n_i d_r.}\tag{91.4}$$
The constant is uniform for fixed geometry, all sufficiently large i and fixed L, using the bounded G of Y_i. For each fixed L the last term tends to zero by the assumed rate. If N_i were unbounded, divide by N_i², use (91.2) and the pressure-tightness relation, then send L to infinity. The left has lower limit at least one while the right tends to zero. This is impossible. Thus after extraction N_i->N>=F. If N>F, tightness in (91.4) gives
$$\limsup n_i(\delta_i-S(W_i))+N^2\le2NF.$$
If N=F use q_r<=N_i+o(1) to obtain the same inequality, also when both vanish. By (91.2) the inequality implies N=F and lim n_i(delta_i-S(W_i))=F². This proves the mode-specific coefficient and selection at arbitrary index in regime (B). In particular no uniform continuity of the inverse coefficient under changing shear has been assumed.

## 5. Dominant shear compliance and equal thickness

In regimes (A) and (B), taking rho=0 in the above proof gives delta_{n,0}=O(eta). If n_i rho_i->infinity then the elementary Rayleigh comparison
$$\delta_i-S(W_i)\le\delta_{n_i,0}$$
implies limsup delta_i/rho_i<=max_E F_infty². The reverse bound follows by a hard trial. In this case only the shear coefficient is selected to leading order, and no separate convergence of N_i is inferred. These ratio cases establish (91.1) along all paths.

For equal plates the exact sector split gives lambda_{n,rho}=min(c_rho,r_n), H_s=min(c_0,r_H), where c_0 here denotes hard axial shear common-sector stress (not zero shear). The common sector has the standard first-order perturbation c_0-c_rho=rho max F_infty²+o(rho) on its normalized common hard eigenspace by (90.1) and compactness. The relative sector is independent of shear. If it is active at H_s its zero-flux inverse law follows from the proof of Stage 83 (relative positive carrier and r_H<=c_0<=second free scalar stress). If either sector has a strict hard gap in stress, it is inactive for all sufficiently small compliances. At a tie, take the maximum of the two independent deficits; on the mixed G-unit hard fields the two squared forces are weighted by the two sector geometric fractions, whose sum is one. Their maximum weighted loss is attained in a pure sector. This proves (91.1) in regime (C) and explains why summing separate maxima fails at actual mechanical mode ties.

## 6. Scope

This provides the simultaneous next coefficient, not a finite expression for E or the individual forces. It does not prove that condition (A) or (B) covers every unequal plate at zero flux. The general nonisolated/degenerate zero-flux case and unrestricted disk constant remain open. No new optimum location or reference stress is claimed.
