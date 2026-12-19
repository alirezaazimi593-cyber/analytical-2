# 269 — When singular pin release moves the optimal array

[Uniform transport](241_UNIFORM_TRANSPORT.md) · [Earlier linear placement problem](247_MOVING_OPTIMUM.md) · [Array law](267_ARRAY_SLIT_LAW.md) · [Prices](268_SINGULAR_BUDGET.md)

## 1. Position increments on the scale of the loss

Use a compact placement class X in Stage 266. Write H for the highest rigid stress and $H(P)$ for each rigid value. Near the rigid maximizers require common positive disk separations from the centers, footprint boundaries and overlap boundary, and the membrane independence of Stage 241. Let $P^a$ be a rigid maximizer with hard modes $E_a$. Choose rates
$$
 \sqrt{\eta_i}=h b_i+o(h),\qquad \sigma_j=h d_j+o(h),
 \qquad h\downarrow0,\quad b_i,d_j\ge0,
$$
and put $J_a(U)=\sum_i b_i B_i(U)+\sum_j d_j f_j(U)^2$. When all stiffnesses are proportional to t take $h=1/\sqrt t$ and $d_j=0$. Let $c_a(U)$ be the physical layout derivative of Stage 241, moving both the normal center and the shear footprint. It need not equal the separate normal flux. Then uniformly on bounded feasible v,
$$
 \boxed{h^{-1}[H-\lambda(P^a+hv,\eta,\sigma)]
 =\max_{U\in E_a}\{J_a(U)-c_a(U)v\}+o(1).} \tag{269.1}
$$
This first-order formula needs no finite normal supports. For the lower bound on the deficit, transport each recovery from Stage 267 with its actual shear correction by the exact row-preserving map in Stage 241. As the fields tend to U the stress increment divided by h tends to $c_a(U)v$ along convergent velocities. For the upper bound pull back normalized winners and renormalize them on the old G section. The rigid competitor, Stage 241 and compactness give convergence along subsequences to a member U of $E_a$, with fixed-position gain bounded below by $-O(h)$. Eliminate the shear on the old fields to bound their gain above. Their limit does not change: the eliminated fields have bounded elastic energy, their released readings tend to zero and the original winners converge strongly. More explicitly subtract the membrane lift of their shear readings and then minimize over the readings at that hard-shear part. The upper comparison of Stage 267 with h in place of $\epsilon$ applies since all $r_i=O(h)$ and all shear compliances are $O(h)$. Reapply the transport expansion on the original pulled-back fields. This proves (269.1), including zero coefficients. It is an absolute estimate when all $J_a$ vanish.

## 2. Sharp rigid optima and balanced modes

Assume finitely many maximizing arrays and $H-H(P)\ge c|P-P^a|$ locally for each, $c>0$. Let $T_a$ be the feasible tangent cone with the all-step recovery property of Stage 247, for example box and pitch rules. Testing one fixed rigid optimum gives an $O(h)$ optimal loss. Thus every optimizing array is within $O(h)$ of some $P^a$. Taking limits of the bounded scaled displacements in (269.1) and using feasible recovery gives
$$
 \lim_{h\downarrow0}\frac{H-\max_X\lambda}{h}
 =\min_a\min_{v\in T_a}\max_{U\in E_a}(J_a(U)-c_a(U)v).
$$
If the pair is unique modulo labels, $P_{\mathrm{opt}}=P^a+h v_*+o(h)$. For a closed convex cone the inner value is $\max_\pi\langle J_a\rangle_\pi$ over probabilities with $\langle c_a\rangle_\pi\in T_a^\circ$. Here the polar consists of linear forms nonpositive on the cone. This follows by the normal cone and active slope argument in Stage 247 Section 4. For a finite union of such cones use the best piece. These conditions concern the feasible layout set, not the shape of the plate outlines.

For independent purchases with total budget t and prices $p_j>0$, write $z_i(U)=\sqrt{p_i}B_i(U)$ on the purchased normal rows. Denote the balanced mixtures of a cone piece by $\mathcal B_a$. Then
$$
 \boxed{\lim_{t\to\infty}\sqrt t\,(H-V_{\mathrm{opt}}(t))
 =\min_a\max_{\pi\in\mathcal B_a}
       \left(\sum_i\langle z_i\rangle_\pi^{2/3}\right)^{3/2}.}
$$
Indeed at strictly positive fixed expense shares x the preceding maximum is that of $\sum_i\langle z_i\rangle_\pi/\sqrt{x_i}$, with shear affecting the modes and their balance. The fixed-share infimum is the adaptive coefficient by the enlarged-budget proof in Stage 268 applied at the same chosen positions. Interchange the two infima over a and x. The projection of the compact convex hull of $(c_a,z)$ intersected with the polar constraint is a compact convex moment set, so Stage 268 Section 1 applies to that set. A diagonal schedule with small reserves handles zero shares. The marginal price argument for $t^{3/4}$ in Stage 268 was for **fixed positions**. Concavity of the optimized stress in budget is not assumed after relocation.

## 3. A comparison without a placement exponent

Let O be the entire compact rigid maximizing set. For the fixed rates in Section 1 and $V(h)=\max_X\lambda$,
$$
 \min_{P\in O,U\in E(P)}J_P(U)
 \ \le\ \liminf\frac{H-V(h)}h
 \ \le\ \limsup\frac{H-V(h)}h
 \ \le\ \inf_{P\in O}\max_{U\in E(P)}J_P(U)
$$
with the last infimum taken over actual rigid-optimal positions. The upper bound uses a fixed rigid-optimal array. For the lower bound extract optimizing centers $P_h\to P\in O$ and normalized rigid modes $U_h\to U$ strongly as in Stage 241. Use the simultaneous compact recoveries of Stage 267 centered at the moving points. In translated disks the local equations converge in the sense required by Stage 54 because the fields converge strongly, translation on compact interior sets is continuous, and $H(P_h)\to H$. The relative lifts still see no patch boundary. The shear forces converge by the locally continuous membrane right inverses. Hence the loss relative to $H(P_h)$ divided by h is at least $J_P(U)+o(1)$ along the extraction. The rigid placement loss is nonnegative. This proves the bound, including nonisolated or arbitrarily flat optima. Coincidence of the two ends yields an exact coefficient without linear growth.
