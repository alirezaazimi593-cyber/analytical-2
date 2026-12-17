# Stage 131 — Unbounded normal forces: hard-source obstruction and sub-spring energy law

[Nearest-contact bound](78_EXCESS_LENGTH_CURVATURE.md) · [Pressure tightness](72_PRESSURE_TIGHTNESS.md) · [Local profile](126_CONTACT_SCALE.md) · [Sharp tilt energy](127_LOG_TILT_ENERGY.md) · [Hard-source flux](129_HARD_FLUX_THRESHOLD.md)

At zero maximal normal flux keep the same physical normal and shear model, source map and notation as Stages 119 and 129. Let actual G-unit finite winners W_i->U in E strongly, n_i->infinity, N_i=n_i a_i->infinity, a_i=a(W_i)>0. Thus U has finite force F>=0. Let l_i e_i locate a nearest zero, x_i=BW_i, V_i=V_{x_i}, P_i=P(x_i), p_i=p(x_i), h_i=V_i-W_i. The compactness and pressure facts of Stages 55, 72 and 78 apply. In particular delta_i=o(n_i^-1/2), n_i a_i²->0, and l_i² n_i<=C for all large i. We do not initially suppose l_i is below the spring length.

## 1. New necessary bound on the hard-source flux for any unbounded-force sequence

On a fixed inner disk with cutoff chi, the kernel representation of Stage 126 holds with cutoff mass m_i=O(N_i) and remainder norm O(N_i) in C^{2,alpha}; the local L² volume sources are bounded. These bounds follow from the normalized weak measure convergence mu_i/N_i->delta_s of Stage 72 and the potential representation with the finite cut-off mass. Thus (126.2) holds with error O_R(N_i r²), also for first scaled derivatives, and c_i(r) varies by at most C N_i|log(r/t)|. Apply value and gradient zero at l_i e_i to get
$$|\nabla g_i(s)|\le C(a_i/l_i+N_i l_i)\le C' a_i/l_i.$$
The last bound uses n_i l_i²<=C. The radial estimate of Stage 78 gives a lower bound with a definite direction. In its notation B_i=8pi D_r grad g_i(s) dot e_i and A_i=8pi D_r a_i, the exact identity B_i l_i=-2A_i+l_i³ C_i'(l_i) holds, and l_i C_i'(l_i)<=-(c_*-o(1))N_i. Therefore
$$-\nabla g_i(s)\cdot e_i\ge2 a_i/l_i.$$
All derivatives exist at the pin by the finite measure representation.

Transport the nearest zero back to the pin with the fixed smooth inner translation. The derivative of the unpinned auxiliary target Q+|BW-x_i|² at W_i is 2N_i grad g_i(s) minus delta_i times the bounded geometric material derivative, as in Stage 127. The uniform second-order transport remainder is O(l_i²). Define f_i=(n_i-M)a_i, J_i=J_{x_i,f_i}, so J_i(W_i)=-delta_i+(n_i-M)a_i². The hard comparison gives
$$p_i-J_i(W_i)\le C N_i a_i.$$
Here l_i²=O(1/n_i)=o(N_i a_i), delta_i l_i=o(1/n_i), and subtracting the finite point work from J_i costs at most O(N_i a_i). In the stationary expansion (127.4), the residual on K is positive and the error involving delta_i is absorbed by coercivity and Young's inequality, since delta_i²=o(N_i a_i). It follows that ||h_i||_A=O(sqrt(N_i a_i)) and p_i=O(N_i a_i).

By the Lipschitz bound of Stage 129,
$$P_i=2N_i\nabla g_i(s)+O(\sqrt{N_i a_i}+\delta_i).$$
The error is o(N_i a_i/l_i), since l_i²/(N_i a_i)<=C/N_i². Consequently
$$\boxed{-P_i\cdot e_i\ge(4-o(1))N_i a_i/l_i,\quad
|P_i|=O(N_i a_i/l_i),\quad p_i=O(N_i a_i).}\tag{131.1}$$
Since x_i->BU and V_i->U, P_i->0. Thus N_i a_i/l_i->0, and, for all such sequences,
$$\boxed{\frac{N_i^4}{n_i}=o(n_i l_i^2),\qquad
\frac{|P_i|^2}{p_i}\to\infty.}\tag{131.2}$$
For the second assertion, P_i is nonzero eventually by (131.1), hence the source is singular and p_i>0. Its ratio is bounded below by a positive constant times N_i a_i/l_i²>=N_i²/C. These conclusions hold at arbitrary neutral multiplicity and limiting force, including F=0. In particular, if |P(x)|²=O(p(x)) near S, all actual normal forces are eventually bounded and C_+ is finite, by Stage 130. Such a bound is not established at all physical sites; the statement is a necessary obstruction and conditional boundedness theorem, not an unconditional bound.

## 2. Exact extension to the sub-spring regime

Suppose in addition n_i l_i²->0. Then l_i²=o(a_i/N_i). The scaled Taylor errors above are now o(a_i), so the argument of Stage 126 gives g_i(l_i z)/a_i-|z-e_i|²->0 in C^1_loc. For each fixed C, at all contact radii between l_i and C/sqrt(n_i), the variation of c_i from its value at l_i is at most O(N_i[1+log(C/(sqrt(n_i) l_i))])=o(a_i/l_i²). Hence those radii are l_i(1+o(1)) uniformly and their directions tend to e_i. Stage 72 tightness in the spring scale and normalized weak convergence to delta_s imply that the rescaled pressure divided by N_i tends to delta_e along e_i->e at scale l_i; precisely, locally restricted pushforward measures converge on compact tests, and asymptotically all the normalized mass in a shrinking disk from Stage 72 lies there.

The sharper transport bound is now p_i-J_i(W_i)<=2N_i a_i+o(N_i a_i), because l_i grad g_i(s)/a_i=-2e_i+o(1). The exact expansion (127.4) and the O(sqrt(N_i a_i)) norm bound imply that the error delta_i G(W_i,h_i) is o(N_i a_i). On the l_i scale the squared Hessian norm of g_{h_i}(l_i z)/a_i is O(N_i l_i²/a_i)=o(1). The affine approximation proof of Stage 127 therefore gives g_{V_i}(l_i z)/a_i=|z|²+o(1) locally uniformly. Positivity of the residual on K permits discarding all work outside the concentrating pressure cluster, just as in (127.6). Its normalized lower limit is at least one, since g_{V_i}/a_i->1 there and the mass divided by N_i tends to one. The two sides of the comparison now match:
$$\boxed{
\frac{p_i-J_i(W_i)}{N_i a_i}\to2,\quad
\frac{\mathcal L_i(V_i)}{N_i a_i}\to1,\quad
\frac{A[h_i]}{N_i a_i}\to0,\quad
p_i+\delta_i=(3+o(1))N_i a_i .
}\tag{131.3}$$
In this regime the entire leading comparison cost is pressure work; bending is lower order. Also P_i=-4N_i(a_i/l_i)e_i+o(N_i a_i/l_i). In contrast to Stage 127 no finite positive limiting force is needed.

## 3. Remaining issue

Equation (131.2) gives an additional necessary singularity in hard-source coordinates for unbounded actual forces, regardless of spring-scale localization. Equation (131.3) is a sharp extension only when the closest contact is strictly below that scale. By (78.1), any remaining unbounded-force sequence admits a subsequence with n_i l_i² bounded away from zero or satisfying the subscale assumption. Neither has been excluded in every geometry. Along bounded excess sequences at zero hard force the comparable-scale case also remains open. Even if boundedness were established, the no-gaps problem of Stage 125 must still be solved to deduce universal equality of endpoints. No new reference stress or optimum is computed. All assertions retain the continuous cone and both physical connector rows under the original in-plane convention.
