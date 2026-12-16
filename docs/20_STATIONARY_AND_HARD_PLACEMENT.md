# Stage 20 — Analytic stationary-site reduction, full contact sensitivity, and sharper placement certificates

The reference remains the finite fully coincident two-plate Kirchhoff–Love model, L=1000, b=150, t1=1, t2=2 mm, E=200000 MPa, nu=.3, 5 mm clearance, 4x4 mm shear footprint, unilateral frictionless contact and common prescribed axial prestress. Retain the Stage 4 primary membrane restraints, both physical shear components in the original energy and the single interior normal point spring. Free relative transverse translation eliminates the transverse slip for this one connector; axial shear is retained. No second connector.

New interval-certified results: every off-midpoint site of the first sufficiently weak jump satisfies 21<x<39.75 mm, y=+/-70 mm; 20.1686<B_min<20.208. At n>=100000 and physical axial shear>=500000 N/mm, including either or both hard limits, the first stress at (325,0) strictly exceeds .523 MPa. All sites in 395<=x<=626 are excluded from the optimizer, with wider exclusions at large abs(y). New continuum results: real analyticity and a finite stationary-root reduction for the weak jump coefficient, exact compliance curvature identities, an exact signed two-branch contact capacity valid also above the normal ceiling, and a site derivative (or directional derivative at ties) including the hard normal/shear constraints. No unique root value or exact double-hard maximizing coordinates are claimed.

## 1. Analyticity of the translated compliance and weak transition objective

Let P be the compact permitted rectangle, lying strictly inside the domain with the entire rectangular averaging footprint also strictly inside. In a neighborhood of any site s choose smooth vector fields V_1,V_2 compactly supported in the interior, equal to the coordinate vectors in an open neighborhood of the entire footprint. For a sufficiently small vector h the diffeomorphism
$$T_h(z)=z+h_1 V_1(z)+h_2 V_2(z)$$
is the identity near the member boundary and exactly translates the footprint and pin by h. Pull the fields at s+h back to the fixed domain using T_h. The load F_s becomes independent of h (the Jacobian is one on the translated footprint). The membrane strain form on the fixed rigid-translation quotient has coefficients obtained from det DT_h and (DT_h)^-1. These are real analytic in h in the L-infinity coefficient norm, by the uniformly convergent inverse-matrix series for small h. The fixed form is coercive. Its Riesz inverse is analytic in operator norm by the Neumann series. Thus the exact compliance, including both membrane displacement components, is real analytic in s, despite the discontinuous footprint indicator. The proof uses the transport of the entire patch, not differentiating the discontinuous indicator repeatedly in H1 dual norm.

The identical argument applies to bending forms on H2: after transformation, first and second derivatives are linear combinations of fixed H2 derivatives with coefficient functions analytic in h in L-infinity. The point normal observation and the averaged bending shear observation are exactly constant under this transport. At sigma0, to invert the regular positive complement, lift the simple free first pole by adding a positive rank-one term involving its geometric-normalized carrier e. Under transport the projection functional is analytic because the free carrier is the explicitly analytic sin/cosh profile and transport is supported strictly in the interior. More explicitly change variables in the projection integral and use the analytic composition of e's derivatives with T_h; the transformed rank-one term is analytic in the bounded form norm. The lifted operator is coercive. Subtract the known lifted carrier contribution from the inverse to obtain the regular complement compliance. Hence all three entries of the bending Gram matrix in H3 are real analytic in site coordinates. The same reasoning applies at a fixed target in a pole-free complement interval, with the appropriate carrier lift.

In the weak transition along y=y_b, the two ratios in H3 have removable singularities at x_m=L/2: parity gives a double zero in R_nn-R_m and a simple zero in R_ns. The resulting quotients are analytic by their Taylor series. Therefore
$$\boxed{\mathcal B\text{ is real analytic on an open interval containing }[\epsilon_x,L-\epsilon_x].}\tag{M1}$$
It is nonconstant in the reference by H9 or L4 and the strict comparisons. Its derivative is not identically zero; zeros of a nonzero analytic function are isolated, and a compact subinterval of the analytic domain contains finitely many. Combining the strict location exclusion of §3 with interior stationarity:
$$\boxed{\mathcal X_{\rm jump}=\{z\in Z:\mathcal B(z)=\min_{\xi\in Z}\mathcal B(\xi)\},\quad
Z=\{x\in(21,39.75):\mathcal B'(x)=0\},\quad 0<|Z|<\infty.}\tag{M2}$$
The endpoint zeros, if any, are not minimizers due to strict exclusions. This is a finite **implicit analytic** root characterization of all limiting first-jump sites, not a proof of uniqueness, an elementary coordinate formula, or a numerical root isolation. By H5 all cluster points of the exact finite-small departure sites belong to this set; exact finite-small sites satisfy the strict interval but need not equal the limiting roots. For each fixed delta>B_min the phase-layer objective F_delta is also analytic and nonconstant (positive maximum versus zero at the midpoint); hence its optimizing sites are among finitely many stationary roots and the two boundary points. This supplements the I8 monotone phase envelope.

## 2. Exact compliance curvature and a posteriori sign control without differentiating a sharp patch

For a fixed direction and scalar h use T_h=Id+hV with V constant on the entire patch as above. Write a_h for the transported dimensionless strain form of K1, U_h its Riesz solution to the fixed footprint functional F_s, C=alpha(1-nu^2), M_h=C F_s(U_h). In this section primes mean h derivatives at zero, and a=a_0. Differentiating the bounded operator equation gives
$$a(U',v)=-a'(U,v),\qquad a(U'',v)=-a''(U,v)-2a'(U',v).$$
The exact first and second derivative formulas are
$$\boxed{M'=-C a'(U,U),\qquad M''=2C a(U',U')-C a''(U,U).}\tag{M3}$$
For explicit coefficients in two dimensions use
$$(DT_h)^{-1}=I-h DV+h^2(DV)^2+O(h^3),\quad
\det DT_h=1+h\operatorname{tr}DV+h^2\det DV.$$
Substitute these expressions in the quadratic plane stress form with the transformed displacement gradients. They give a' and a'' as finite explicit integrals; the second derivative includes the factor 2 multiplying the h^2 coefficient. Rigid transverse translations remain the same quotient. This formula requires neither pointwise membrane derivatives nor H1 differentiability of a translated characteristic function twice.

Let w,z approximate U,U' respectively. Assume certified bounds
$$e=\sqrt{(M_U-M_L)/C},\quad
\|a'\|_{a\to a^*}\le\beta,\quad\|a''\|_{a\to a^*}\le\gamma,\quad
\|a(z,\cdot)+a'(w,\cdot)\|_{a^*}\le r.$$
Here M_L=C[2F_s(w)-a(w,w)] and M_U is any statically admissible complementary upper certificate. Then the Riesz error identity gives ||U-w||_a<=e and ||U'-z||_a<=E_1=r+beta e. Consequently
$$\boxed{\begin{aligned}
|M'+Ca'(w,w)|&\le C\beta e(2\|w\|_a+e),\\
|M''-[2Ca(z,z)-Ca''(w,w)]|
&\le 2C E_1(2\|z\|_a+E_1)+C\gamma e(2\|w\|_a+e).
\end{aligned}}\tag{M4}$$
These follow directly from the difference-of-squares bilinear estimate. Beta and gamma can be bounded using the explicit coefficient derivatives and Korn coercivity; a residual bound r must also be supplied to evaluate the second line. Thus this is a rigorous conditional curvature certificate, not an already evaluated strict convexity result. If it and an analogous bending curvature enclosure prove B''>=m>0 throughout the surviving jump interval, uniqueness follows and an enclosure |B'(x_0)|<=epsilon implies |x_0-x_jump|<=epsilon/m by the mean value theorem. M1–M4 provide a route to rigorous root isolation; no such curvature sign has been computed in this stage.

## 3. Refined joint quadratic Bernstein certificate and new jump interval

For a site cell [l,h], d=h-l, m=(l+h)/2, retain the exact quadratic Bernstein primal membrane lower coefficients p_i of L1. Instead of the tangent line, use the second-order Taylor polynomial of the finite cosine bending sum B_N. Its quadratic Bernstein coefficients are exactly
$$b_i=B_N(m)+(i-1)d B_N'(m)/2+(-1)^i d^2 B_N''(m)/8,\qquad i=0,1,2.$$
Indeed the Bernstein coefficients of (x-m)^2 are d^2/4 times (1,-1,1). With T_3=8q^3 sum_{j=1}^N j^3|c_j|, the absolute cubic Taylor remainder is at most T_3 d^3/48. On the left half, therefore,
$$\boxed{\inf_{[l,h]}\mathcal B\ge
\min_i(b_i+r_0p_i)-T_3 d^3/48-T_n/\cos^2(qh).}\tag{M5}$$
No Taylor estimate is made for the unknown exact membrane field; its quadratic lower polynomial is exact for each selected rational displacement.

For the reference, use the refined two-component primal grid X=X2/2, Y=Y2/2 given in verification/stationary_and_hard_placement.py (165 by 65 knots, 21384 independent unknowns). Because both coordinate axes are scaled by the same factor, the 2D strain Kronecker products are unchanged from the integer scaled grid; only the load uses the physical half-mm nodes. Integer one-dimensional denominators are 1200 and 60, and the joint factor is 20*1200*60. Candidate coefficients are rounded to multiples of 10^-7. The integer sparse matrix-vector multiplication is certified free of int64 overflow by row absolute sum times maximum coefficient <2^63; the final dot uses arbitrary precision Python integers. The load and final energy use rational arithmetic. The bending Green coefficients are enclosed with the previous exact 512-mode, 55-digit method. A finer rational Airy witness at (30,70), on 86 longitudinal and 53 transverse knots (explicitly specified in the verification script), has exact dimensionless energy <1.478747 (decimal display 1.4787464575403813). Hence M(30,70)<.0000075*1.478747. The corresponding interval upper comparison of B(30) is contained in [20.20773908595769,20.20778742117177], giving B(30)<20.208.

The complete 98 quarter-mm cells of [18.75,43.25] were checked with M5. Their smallest lower comparison exceeds 20.1686 (decimal display 20.168641507329472), and every cell outside (21,39.75) exceeds 20.208. The unexcluded cells begin at 21,21.25,...,39.5 mm. Together with the previous L4 strict exclusions and the new witness, this proves
$$\boxed{20.1686<\mathcal B_{\min}<20.208,\quad
\arg\min\mathcal B\subset(21,39.75).}\tag{M6}$$
H2 and uniform H5 transfer these strict separations to all sufficiently small positive n: every new off-midpoint maximizing site at the exact first departure has 21<x<39.75, y=+/-70 mm, and 460.25<500-x<479 mm. The mid-edge sites still tie at departure. The new coefficient bracket concerns the n^2 law H6, not an error enclosure at finite n. The numerical upper endpoint of sufficiently small n remains existential. The 75 surviving cells are not individually proved to contain roots. No exact x=30 is asserted.

## 4. Stronger large-stiffness attainable stress and two-coordinate exclusions

At (325,0), use J1–J3 with longitudinal Hermite knots
0,40,100,160,220,260,280,300,310,315,320,323,327,330,335,345,365,400,450,520,650,800,
and transverse knots -75,-60,-40,-20,-10,-5,-2,2,5,10,20,40,60,75.
The exact rational Airy energy is strictly below 3 (decimal display 2.986830300423253), giving M(325,0)<.0000225 mm/N. At target .523 MPa, n=100000 and physical axial shear=500000 N/mm, the full two-field regular complement D3–D4 with 512 harmonics and this upper compliance gives strict score margin within [.00531998570910,.00576475323224] MPa. The target lies below the second free level (verified bounds 4 D(1-nu^2)q^2 and 4 sigma0). The interval tails use the actual target .523. This is a bilateral lower stability comparison, hence also valid with unilateral contact. Monotonicity extends it to both hard limits:
$$\boxed{\max_P\sigma_{\rm ns}\ge\sigma_{\rm ns}(325,0)>.523\ {\rm MPa}\quad
(n\ge100000,\ k_{sx}\ge500000).}\tag{M7}$$
The witness is not a global optimizer. An ordinary floating-point exploration was used to select this trial site; only the exact rational/interval witness is used in the proof.

Improve the all-y denominator of L6 by using the residual lower bound I2. The residual sum at x=100 with J=64 modes is enclosed from below on every quarter-mm interval covering 0<=y<=70. Even reflection covers negative y. The minimum interval lower comparison exceeds .53584355, so monotonicity of each scalar Green compliance in x gives the uniform inequality
$$\boxed{M_x(x,y)\ge\alpha(1-\nu^2)
[(x-h_x/3)(1/b+12y^2/b^3)+.53]\quad(x\ge100,\ |y|\le70).}\tag{M8}$$
The additional .53 is in the consistent dimensionless section-integral units of I2; it is a safe rounded-down lower bound, not an exact residual value. The coefficient uses the full Poisson factor.

At .523 use L6–L7 with the two gap families f3,f5, 19 common harmonics, and the increased denominator from M8 divided by the safe barPhi^2<=1. For a transverse stratum |y|>=y_a use y_a in the lower compliance. A complete repeat of the following unit-mm-cell interval sign checks passed, with positive denominator and either negative first diagonal or negative determinant:
| y_a (mm) | excluded closed x interval (mm) |
|---:|---|
| 0 | [395,626] |
| 30 | [380,659] |
| 50 | [355,900] |
| 60 | [339,900] |

These are sufficient upper comparisons valid for **every** normal/shear stiffness, and become global optimizer exclusions in the M7 range. Earlier end exclusions from G13 still apply; combining them, all optimizing x lie in
$$\boxed{L\arccos(15/16)/\pi<x<395
\quad\text{or}\quad626<x<L\arccos(-7/8)/\pi.}\tag{M9}$$
At |y|>=50 all roller-side remaining sites are excluded, and x<355; at |y|>=60, x<339. No claim is made that the global optimum is on y=0, or that the hinge-side branch wins for all y. A preliminary scan including y_a=70 timed out after finishing the first four strata; that incomplete stratum is not claimed. A subsequent complete recheck of all four listed intervals succeeded. Attempts with extra gap polynomials did not establish further exclusion of either whole remaining longitudinal interval. The global hard optimum value has not been bracketed from above at a new target.

## 5. Exact full-field signed capacity above the compatibility ceiling, including active contact

The gap-only reduction F1 required a positive common block; that is unnecessary here. In the full two-field bending space let G be the positive geometric inner product, e=(phi/sqrt(J),0) the G-normalized first thin carrier (for general t1 include its geometric weight), and assume sigma0<sigma<sigma_next where the first free eigenvalue is simple. Write W=epsilon e+h with epsilon=+1 or -1 and G(e,h)=0. All W with nonzero carrier can be scaled by a positive scalar to exactly one of these two sections. The free target work is -d+a_sigma(h,h), d=sigma-sigma0>0, where a_sigma is coercive on the complement. The section with zero carrier is strictly stable, so need not be checked. Both signs are essential in general: g>=0 does not imply a positive thin carrier above the common ceiling.

Use the actual axial bending observation ell_s(W) and normal observation u_s(W)=g(s). After exact membrane condensation, kappa=(1/k_sx+M_x)^-1 (zero at k_sx=0, 1/M_x at hard shear). For each sign define
$$P_\epsilon=\min_{h:G(e,h)=0,\ g(\epsilon e+h)\ge0}
[a_\sigma(h,h)+k_n u_s(\epsilon e+h)^2+\kappa\ell_s(\epsilon e+h)^2],$$
with u_s=0 instead of its term at hard normal. Both sections are nonempty: the common carrier with the prescribed thin component gives gap zero. The coercive strictly convex objective gives a unique minimizing h on each closed convex section. Exact stability is equivalent to
$$\boxed{\min(P_+,P_-)\ge d.}\tag{M10}$$
This remains valid in the one-negative interval above sigma_C, even if the actual gap has active contact. No assertion is made for a target beyond sigma_next using only two sections.

An explicit finite dual for each capacity follows by completing squares in the positive complement. Let R=a_sigma^-1, C_f the vector of finite-stiffness observations, K their diagonal positive-semidefinite stiffness, b_f=C_f e,
$$Z=K^{1/2}(I+K^{1/2}C_f R C_f^*K^{1/2})^{-1}K^{1/2},$$
$$A^{-1}=R-R C_f^* Z C_f R,\quad h_0=-\epsilon R C_f^*Z b_f,\quad c=b_f^T Z b_f.$$
The finite-observation part equals c+||h-h_0||_A^2, including zero finite stiffness. For hard normal let u=u_s restricted to the complement, r=-epsilon u_s(e)-u h_0 and D=u A^-1 u^*>0. The denominator is positive because point gap evaluation is not a multiple of the first carrier functional (a thick-only smooth test gives nonzero evaluation). Replace
$$h_0\mapsto h_0+A^{-1}u^*r/D,\quad c\mapsto c+r^2/D,\quad
A^{-1}\mapsto R_H=A^{-1}-A^{-1}u^*u A^{-1}/D.$$
In the finite-normal case put R_H=A^-1 without adjustment. For a nested finite contact set T_j let L_j h=(g(h)(t))_{t\in T_j}, and g_0=(g(\epsilon e+h_0)(t))_{t\in T_j}. The finite contact minimum is exactly
$$\boxed{P_{\epsilon,j}=c+\sup_{p\ge0}[-2p^T g_0-p^T L_j R_H L_j^*p].}\tag{M11}$$
Derivation: minimize the quadratic objective in the complementary affine space with Lagrangian -2p^T(g_0+L_j(h-h_0)); the minimizer is the Riesz response R_H L_j^*p. For finitely many linear inequalities, the Hilbert-space problem reduces to their finite-dimensional Riesz span, and the finite feasible convex quadratic program has the usual polyhedral normal-cone multiplier condition, even for dependent constraints. Thus the dual is exact; it can also be evaluated by finite active-face enumeration with singular Gram matrices handled on their range. Nested dense T_j gives P_{\epsilon,j} increasing to P_\epsilon by bounded minimizing sequences, weak H2 compactness and point continuity, and the energy lower semicontinuity. All entries use the regular positive complement and the bounded observation kernels, not a full indefinite inverse at its pole.

For a prescribed target with one negative mode, max over sites of min(P+,P-)-d therefore characterizes whether some site attains that target. It is an exact convergent analytical-algebraic criterion, not a finite elementary maximizing site. The earlier Stage 5 admissible upper family and lower relaxation remain necessary for general global recovery.

There is also a direct exact inverse-shear law without eliminating a negative common block. Define V_\epsilon(z) by minimizing a_sigma(h,h)+normal spring work (or hard normal restriction) on the same section and ell_s(W)=z, with infinity for infeasible z. For stability at the target, require V_\epsilon(0)>=d for each feasible zero observation. Then the least **effective** shear requirement is
$$\boxed{\kappa_{\rm req}=\max\{0,\ \sup_{\epsilon=\pm1,\ z\ne0:\,V_\epsilon(z)<\infty}
(d-V_\epsilon(z))/z^2\}.}\tag{M12}$$
If either zero-observation condition fails, no shear suffices. If kappa_req<1/M_x, the least physical stiffness is kappa_req/(1-M_x kappa_req); equality at 1/M_x is only attainable by hard shear; larger or infinite kappa_req is unattainable. Empty sup means -infinity. This follows simply by checking every feasible z. The two sign sections, full contact and both physical hard limits are retained. The value functions are exact convex projections, not evaluated here for the hard reference optimum.

## 6. Exact site directional derivative with both stiffnesses, active contact and hard pins

Let lambda(s) be the actual first stress, at any fixed finite/hard physical stiffnesses. Normalize each minimizing bending pair by G(W,W)=1. Let M_s be the set of such minimizers. They are compact in H2: coercivity bounds bending norms; weak H2 compactness, strong H1 and point convergence give admissibility and preservation of normalization, and equality of limiting energies yields strong H2 convergence. Site continuity follows by the same transport used in Stage 5 and compactness (hard normal included). For a direction d choose V compactly supported in the interior, equal to d on an open neighborhood of the entire footprint; transport both bending fields by T_h^-1. This preserves the full nonnegative gap, normal spring observation or hard pin, and **exactly** preserves the averaged axial bending observation because T_h is a pure translation on the patch. The transformed forms are differentiable in bounded H2 form norm, as in §1. The condensed shear stiffness derivative is -kappa^2 M' (including physical hard shear; zero for k_sx=0).

For a scalar field w define
$$J_V(w)=\int[(\Delta w)^2\operatorname{div}V-4\Delta w\sum_{ij}w_{,ij}V_{j,i}-2\Delta w\,\nabla w\cdot\Delta V].$$
The determinant part of the isotropic plate energy is a null Lagrangian for compactly supported transformations, since the field and derivatives agree near the boundary. The material derivative of the transformed Laplacian gives exactly J_V. The geometric derivative is
$$G_V(W)=\sum_i t_i\int[w_{i,x}^2\operatorname{div}V-2w_{i,x}\nabla w_i\cdot\partial_x V].$$
At a single normalized critical pair define the linear directional functional
$$\mathcal D_W(d)=\sum_i D_i J_V(w_i)-\lambda(s)G_V(W)
-\kappa^2 \ell_s(W)^2\,\nabla M_x(s)\cdot d.$$
Then
$$\boxed{\lambda'(s;d)=\min_{W\in\mathcal M_s}\mathcal D_W(d).}\tag{M13}$$
Proof: transport any fixed minimizing pair forward to upper-bound the new Rayleigh minimum; transport new minimizers back for the reverse bound. Strong H2 subsequential convergence of the pulled-back normalized minimizers and uniform bounded-form differentiation give the lower bound by the minimum over M_s. This proves the right directional derivative and independence of the cutoff V. No differentiation of a contact pressure, finite normal force or smooth free boundary is assumed. The argument works even beyond the one-negative interval, with a possibly larger compact minimizer set.

If lambda lies strictly between sigma0 and sigma_next, M10 gives at most two critical normalized pairs: strict convexity gives at most one for each carrier sign, and the zero carrier cannot be critical. If only one sign is critical, M13 is a linear gradient formula and the same compactness argument proves C1 locally where that sign stays unique. At a tie, the right directional derivative is the minimum of the two linear forms. At an interior site maximum a necessary condition is
$$\boxed{0\in\operatorname{conv}\{\nabla\mathcal D_W:W\in\mathcal M_s\},}\tag{M14}$$
where the vectors denote coefficients of the linear forms in d. Otherwise strict separation gives a direction increasing all branches. On a constrained boundary of the permitted rectangle the corresponding necessary condition is that this convex hull intersect the outward normal cone. This follows by separation of the compact convex gradient hull from the closed normal cone. These are necessary stationarity conditions, not sufficient global location tests. M13 extends S9 to combined physical shear and hard normal without assuming differentiability of the singular opening at the point. No numerical evaluation of the actual hard-contact critical pair or these stationarity conditions was completed.

## 7. Verification and limitations

The deposited verification/stationary_and_hard_placement.py assembles equivalent separately executed checks: refined rational Airy energy at (30,70), 512-mode interval B(30) upper and 98 quarter-mm lower comparisons with refined primal mesh, rational Airy energy at (325,0), .523 target full complement margin with 512 harmonics, and the complete four listed L6 exclusion intervals using M8. The earlier L4 and G13 strict exclusions are explicit premises. The assembled script has not been rerun as one file. Analyticity, exact curvature identities, signed contact capacity and transport derivative are mathematical derivations; their continuum proofs have not received independent review, and no numerical curvature residual/sign or root isolation has been performed. The large-stiffness comparison remains a lower witness, not the maximizing point. No exact unique jump coordinate, exact double-hard optimizer, numerical small-n cutoff, full active-contact solve, finite elementary universal phase diagram, FE buckling or experimental calibration is claimed. The material/support/footprint choices remain the reference model, not a calibrated commercial screw. 


**Stage 21 update:** [Strict reflection selection and adaptive gap placement](21_STRICT_REFLECTION_PLACEMENT.md) proves strict effective-shear improvement above the common ceiling in the one-negative interval, a quantitative membrane reflection inequality, and strict elimination of the entire remaining roller branch. In the M7 range all global sites satisfy 180<x<395 mm, |y|<69 mm; if |y|>=60 then 230<x<325 mm. Exact hard coordinates and the weak stationary root remain open.
