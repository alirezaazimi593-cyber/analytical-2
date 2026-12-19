# 241 — Uniform control of moving fasteners up to rigid constraints

[General supported domains](210_GENERAL_DOMAIN.md) · [Earlier finite derivative](186_SITE_BALANCE.md) · [Coordinate recovery](242_COORDINATE_FORMULA.md)

## 1. Setting and assertion

Use the two possibly different extension domains, supported fields and open overlap O of Stage 210. At a fixed count n let $P=(s_i)$ belong to a compact layout family. Require center clearance $e>0$, clearance of each translated positive-area footprint from the complement of O, and center distances at least $p>0$. Closed exclusions, holes and disconnected allowed regions are permitted. Let $R_P$ consist of all point gaps and the two componentwise means of full slip over the translated footprints. Use actual fields, including the free relative transverse translation when present. Assume that the shear means at each P are independent on supported membrane-only variations, as for translations of a common footprint by the Fourier argument of Stage 210. Supports must admit smooth interior tests and compact changes in the overlap. Use no other moving loads or restraints. A fixed bonded trial with $G=1$ and cost B bounds all the stresses. Write A for the elastic work, $k\in[0,\infty]^{3n}$ for the hardware and $\lambda(P,k)$ for the first unilateral stress. Infinity enforces equality and contributes no work on admissible fields. All constants below can depend on the fixed geometry, material, support, footprints, clearances and count.

With $\Delta=\max_i|s_i'-s_i|$ there is a **single** constant L such that
$$
 |\lambda(P',k)-\lambda(P,k)|\le L\Delta\qquad\text{for all }k.
 \tag{241.1}
$$
In particular the constant does not diverge as any stiffness tends to infinity. For every fixed P the stress is continuous on the compactified stiffness cube, and the continuity is joint. This strengthens mere pointwise convergence to the rigid layout problem.

## 2. An exact change preserving all readings

At P choose smooth compactly supported membrane tests whose array of shear means is invertible. The same tests work locally by translation continuity. Denote the corresponding right inverse at Q by $J_Q$ (apply the inverse matrix then combine the tests). Choose tests in gauges that preserve the physical relative translation freedom. Common transverse translation can be removed without changing any reading. A finite cover gives uniform bounds, and each local inverse is smooth in Q since the tests are smooth. No derivative of the footprint indicator is needed.

Take cutoffs equal to one near each center on disjoint interior balls of radius less than $\min(p/4,e/2)$. Let $\xi=\sum_i(s_i'-s_i)\chi_i$, $T=I+\xi$. At sufficiently small $\Delta$ this is a diffeomorphism of each domain and of O, identity outside the balls, with $\|\xi\|_{C^2}\le C\Delta$. It transports centers exactly. Let $D_T W$ transport both deflections by composition with $T^{-1}$, leaving membranes fixed. Write L with a subscript for the shear-only rows. Set
$$
 \mathcal U W=D_T W+J_{P'}(L_P W-L_{P'}D_T W).
$$
This linear change takes the entire obstacle cone onto itself and $R_{P'}\mathcal U=R_P$. To verify invertibility, $D_T$ has a bounded inverse, and the correction has operator norm $O(\Delta)$ on the full field norm. Indeed on common interior integration paths
$$
 \|u(\cdot+d)-u\|_2\le |d|\|\nabla u\|_2,\qquad
 \|v\circ T^{-1}-v\|_2\le C\Delta\|\nabla v\|_2
$$
with larger integration sets, by integration along segments and bounded Jacobians. Apply these to the membranes and deflection gradients, also using $DT^{-T}=I+O(\Delta)$ and the positive footprint areas. Constants of translation cancel in the difference. The inverse follows from the Neumann series, and it preserves gap sign by the bending component alone.

## 3. Energy control and continuity

Let $\|W\|_0$ be the product norm with free rigid translations subtracted. Stage 210 gives $\|W\|_0^2\le C A[W]$. By change of variables, the chain rule through order two and polarization of the membrane work,
$$
 |A[\mathcal U W]-A[W]|+|G[\mathcal U W]-G[W]|
 \le C\Delta\|W\|_0^2 .
$$
In particular no factor k multiplies this error. Apply it to an optimizer at P with $G=1$, $A\le B$ and **unchanged** spring work. For a constant D in this last bound the quotient at the new array is at most $(\lambda(P,k)+D\Delta)/(1-D\Delta)$. Reverse the arrays and use $\lambda\le B$ when the distance exceeds the local threshold. This proves (241.1). It also gives a way to specify L using coercivity, cutoff and local right-inverse bounds.

At fixed P every sequence of winners has a strongly converging subsequence along $k_i\to k$. Choose the free relative transverse shift as the minimizing weighted mean correction, or by a hard transverse row, or zero if all transverse rows vanish. Its size is bounded by the largest absolute unshifted transverse reading. Thus fields are bounded. Weak limits preserve the cone, G and all limiting rigid readings. Lower semicontinuity gives the lower value bound. A fixed winner at k is a recovery trial since its limiting hard readings vanish and eventually hard coordinates can only occur among those. Equality gives convergence of elastic work and hence strong convergence after extracting the shifts. This proves the asserted joint continuity and compactness. At zero total transverse stiffness some shifts in a limit can differ from the zero convention. They have no effect on stress.

For identical hardware, matching labels first replaces $\Delta$ by the minimum maximum transport distance over permutations. For two nonempty compact admissible classes the difference of their best stresses is at most L times their Hausdorff distance in that metric. This follows by moving each winner to a nearest available layout in the other class and interchanging classes. No continuity through the disappearance of a feasible class follows from this statement.

## 4. Shape derivative including rigid shear

For a velocity v replace the differences in $\xi$ by $v_i$, and use $T_t=I+t\xi$. Let $A_b',G'$ be the material derivatives of Stage 186 integrated on the respective domains with their own constants. Let $s'(W)$ be the vector whose i-th pair is
$$
 \fint_{s_i+F}\left[D(u_1-u_2)v_i+
 \tfrac12\sum_{\ell=1}^2 t_\ell
 \{\nabla^2w_\ell(v_i-\xi)-(D\xi)^T\nabla w_\ell\}\right].
$$
Here $t_\ell$ is sheet thickness. For any normalized winner W define the signed shear vector $f=-A(W,J_P\,\cdot)$ in dual coordinates. Reversible variations at fixed bending give zero work on membrane variations in $\ker L_P$, so f is independent of the local right inverse. Testing individual finite rows gives $f_i=k_i(L_PW)_i$ there, including zero. The right derivative at fixed k is
$$
 D_v^+\lambda=\min_W c_P(W)v,\qquad
 c_P(W)v=A_b'-\lambda G'+2f\cdot s'(W). \tag{241.2}
$$
Indeed the membrane correction has derivative $-J_P s'(W)$ and the row work is unchanged. Difference quotients of the translated means converge along strongly converging fields by the uniform bounds of Section 2 and smooth approximation. For the upper bound transport each active field. For the reverse pull back winners by $\mathcal U^{-1}$, normalize and compare with the old minimum. Strong subsequence convergence follows from Section 3 and strong continuity of composition, also for the inverse. Expansion of the quotient along these pulled-back fields gives the lower bound. The calculation holds for converging velocities and moving starting layouts within the clearance margins. In particular the **trial** expansion at any sequence of active fields has remainder $o(\Delta)$ uniformly in k by sequential compactness. The formula does not differentiate the gap at a pin. At a nonconvex feasible boundary use only actually attainable directions for necessary conditions.

The dependence on k in this section is through active fields and reactions. If finite stiffnesses vary simultaneously at finite rates add $\sum \dot k_j(R_P W)_j^2$ inside the minimum, assuming the free transverse shift is controlled (a hard or strictly positive transverse row, or fully supported translations). At activation from no transverse restraint first minimize the new transverse work over the free shift. Indeed dividing its weighted variance by the step gives the variance of the first-order weights by homogeneity and continuity, including zero total rate. No derivative with respect to an infinite normal stiffness is presumed.
