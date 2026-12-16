# Stage 15 — Exact transverse placement and a discontinuous global normal–shear transition

Continuation of Stage 14. The finite, fully overlapping rectangular Kirchhoff–Love model, fixed common axial stress, unilateral frictionless contact, strictly interior normal point spring and rectangular shear footprint are unchanged. Retain the primary membrane supports (axial displacement zero at the hinge, free relative transverse translation); transverse shear is included and eliminated by the rigid translation, axial shear remains. Reference: L=1000, b=150, t1=1, t2=2 mm, E=200000 MPa, nu=.3, 5 mm clearances and 4x4 mm footprint.

**New main result:** for the reference unequal-thickness geometry, for every sufficiently small positive normal stiffness, the first global departure from mid-length as axial shear increases is a *discontinuous change of the optimal location*: at the exact transition there is a distinct off-midpoint maximizing site, and immediately above it the maximizing sites are bounded away from mid-length. The transverse coordinates are exactly +/-70 mm throughout this weak-stiffness transition. This statement is not a claim that the new longitudinal optimizer is the clearance corner, or that the same transition type holds at arbitrary stiffness. The normal/shear coupled model, not a normal-only comparison, is used.

## 1. A sharper membrane lower bound from equilibrium resultants

Let A(X) be the longitudinal tail of the normalized rectangular footprint indicator, as in G9. For the unit axial average load on a unit-thickness plate, the Riesz stress tau is symmetric, has divergence (-chi_x g,0) and the natural tractions of Stage 4. It exists by coercivity on the membrane quotient. The complementary energy of this actual stress equals the unit-thickness compliance. In the following equilibrium identities all section integrals can be interpreted distributionally in X; testing the weak equilibrium with affine functions of Y and scalar test functions of X proves them also for L2 stresses, without pointwise traction regularity.

The free transverse edges and free roller end give
$$
\int_{-b/2}^{b/2}\tau_{xy}(X,Y)\,dY=0,\qquad
\int_{-b/2}^{b/2}\tau_{xx}(X,Y)\,dY=A(X).
$$
Indeed the first equation is the integrated y equilibrium with zero resultant at the roller; the second follows from x equilibrium. Multiplying x equilibrium by Y gives the axial moment resultant
$$\int_{-b/2}^{b/2}Y\tau_{xx}(X,Y)\,dY=y_0 A(X),$$
since the transverse resultant of tau_xy is zero. The minimum squared L2 norm of a section function having these two moments is attained by $A(X)g_0(Y)$, with $g_0=1/b+12y_0Y/b^3$. Its squared norm is $A(X)^2 Z(y_0)$, where $Z=1/b+12y_0^2/b^3$. This is ordinary orthogonal projection onto span(1,Y), not a stress shape assumption for the actual solution.

In plane stress complementary work,
$$\tau_{xx}^2+\tau_{yy}^2-2\nu\tau_{xx}\tau_{yy}
+2(1+\nu)\tau_{xy}^2\ge(1-\nu^2)\tau_{xx}^2.$$
**The factor (1-nu^2) is essential:** discarding the transverse stress without it is not justified. Consequently the resultant-only argument gives
$$
M_x(x,y)\ge\frac{t_1^{-1}+t_2^{-1}}{E}(1-\nu^2)(x-h_x/3)Z(y).
$$
A stronger bound without this factor is available by retaining the second transverse stress resultant. Integrating y equilibrium against Y gives
$$\int\tau_{yy}\,dY=\partial_X\int Y\tau_{xy}\,dY,$$
which need not vanish pointwise, so the stronger bound cannot simply be inferred. We use the safe bound with the Poisson factor throughout the rigorous comparisons below:
$$
\boxed{M_x(x,y)\ge M_L(x,y)=\frac{t_1^{-1}+t_2^{-1}}E(1-\nu^2)(x-h_x/3)\left(1/b+12y^2/b^3\right).}\tag{H1}
$$
It is independent of the true stress shape. Take its maximum with the primal bound D14 if desired. The integral of A squared is exactly x-hx/3. The two independent plate factors add by S3.

Together with G10, H1 gives a closed test for reflection selection: if $M_{\rm spread}(x,y)<M_L(L-x,y)$, the hinge-side site has larger effective axial shear stiffness, hence no smaller first coupled stress, at every physical stiffness including hard limits. This comparison follows by reflection of the bending forms, contact cone and normal observation; only the membrane compliance changes. Strictness holds when the higher-effective-shear site's minimizing field has nonzero axial bending shear observation. In the simple weak shear-controlled regime that observation is nonzero by convergence to the first free carrier. No universal strict reflection preference is assumed.

## 2. Exact transverse reduction in the entire bounded-ratio weak regime

Fix unequal thickness, a nondegenerate permitted rectangle with positive clearances and a strictly interior footprint; assume $0<\nu<1/2$ and the reference primary membrane restraint. Write $n=k_n>0$, $k_{sx}=nr$, with r in any fixed compact interval $[0,r_{\max}]$. For sufficiently small n, D6 gives the exact contact-free branch at every site. The full score D3 yields uniformly
$$
\sigma(n,nr;x,y)=\sigma_0+n[a(y)^2\sin^2(qx)+r d(y)^2\cos^2(qx)]+O(n^2).
$$
Its first site derivatives equal the derivatives of this expression with uniform O(n^2) remainder. For clarity: the point diagonal and its first derivatives are continuous by the estimates D7–D9, mixed and shear observation derivatives by the interior footprint translation estimates of Stage 12 §5 (or the absolutely convergent derivative series), and the membrane observation is C1 in its center as a functional on H1, with derivative the average weak displacement derivative. The Riesz inverse on the fixed membrane quotient is bounded. The regular complement inverse and its stress derivatives are uniformly bounded away from the next free pole; the implicit score denominator is $1-\partial_\sigma c=1+O(n^2)$. These facts justify the uniform C1 expansion on the compact permitted site set.

The leading coefficient is strictly increasing with |y| at every fixed x, for all r>=0: $\Phi,\bar\Phi$ are strictly convex even positive profiles, and the normal sin^2 factor is uniformly positive by the longitudinal clearance. For any fixed small transverse boundary neighborhood, the leading gap between the boundary and the rest is uniformly positive, independently of x and r. Thus compactness and the uniform value expansion force all maximizers into those neighborhoods. On each, the outward derivative of the leading coefficient has a uniform positive lower bound; the C1 expansion proves the exact outward derivative remains strictly positive for small positive n. Hence
$$
\boxed{\operatorname{argmax}_{(x,y)\in P}\sigma(n,nr;x,y)
\subset [\epsilon_x,L-\epsilon_x]\times\{-y_b,y_b\}}
\tag{H2}
$$
for *every* r in the specified bounded interval and all sufficiently small positive n. This strengthens the earlier separate strict leading phases: it includes their degenerate transition and all longitudinal coordinates. The threshold n for this general result is existential, not a new numerical finite wedge. In the reference the transverse coordinates are exactly +/-70. By transverse reflection both alternatives have identical stress.

In particular the exact global transition price G7 reduces to the single edge y_b for sufficiently small n whenever the relevant ratio is bounded. This follows also for prices close to the infimum: at any shear value of that order where strict improvement occurs, the global maximizer lies on the edge. It is unnecessary to assume that each pointwise price is minimized transversely throughout the interior. This is a statement about the global optimization.

## 3. Closed second-order transition law, including the formerly degenerate ratio

Set $A=a_b^2$, $B=d_b^2$, $r_0=A/B$, $u(x)=\sin^2(qx)$, $v(x)=\cos^2(qx)$, $x_m=L/2$. Write $R_{ij}(x)=R^+_{ij}(\sigma_0,x,y_b)$, $R_m=R_{nn}(x_m)$, and $M(x)=M_x(x,y_b)$. All are *regular positive-complement* kernels, not the free inverse at its pole. Define a continuous function on the closed permitted longitudinal interval by
$$
\boxed{
\mathcal B(x)=
\frac{uR_{nn}(x)-R_m}{v}
+2\sqrt{r_0}\,\sin(qx)\frac{R_{ns}(x)}{\cos(qx)}
+r_0[R_{ss}(x)+M(x)]
}\tag{H3}
$$
for x different from the midpoint. Its exact value at the midpoint is the continuous extension
$$
\boxed{\mathcal B(x_m)=\frac{R_{nn,xx}(x_m)}{2q^2}-R_m
-\frac{2\sqrt{r_0}}q R_{ns,x}(x_m)
+r_0[R_{ss}(x_m)+M(x_m)].}\tag{H4}
$$
The existence of the extension follows from bending reflection parity and the uniformly convergent diagonal second derivative series on interior intervals (D9/G3). No longitudinal reflection symmetry of the membrane compliance is needed. The bending contribution to H3 is reflection invariant.

The exact edge price G6, extended continuously to the removed midpoint, satisfies
$$
\boxed{
P_n(x,y_b)=nr_0[1+n\mathcal B(x)+o(n)]\quad\text{uniformly on the closed interval}.
}\tag{H5}
$$
Proof: evaluate G6 at the *single* target sigma_m(n) of the true normal midpoint optimum. At y_b,
$$D_s=nA\left[\frac1{1+nR_{nn}(\sigma_m,x_m)}
-\frac{u}{1+nR_{nn}(\sigma_m,x)}\right].$$
Divide by v. The ratio $(R_{nn}(\sigma_m,x)-R_{nn}(\sigma_m,x_m))/v$ is bounded and converges uniformly to its sigma0 counterpart, by the C2 longitudinal diagonal convergence (the Abel bounds are uniform in stress). Thus
$$D_s/(nv)=A[1+n(uR_{nn}-R_m)/v+o(n)]$$
uniformly, including the extended midpoint. Likewise
$$e_s/\cos(qx)=d_b-n a_b\sin(qx)\,R_{ns}(x)/\cos(qx)+o(n)$$
uniformly by the C1 mixed kernel convergence, with the reflection-zero value at x_m. Also $T_s=R_{ss}+M+o(1)$ uniformly. Substitute these expansions in D_s/(e_s^2-D_sT_s), after cancelling v. Its denominator after division by v tends uniformly to B>0, so the price is finite and continuous after extension for small n. Expanding the quotient gives H5.

For small n, ratios strictly below r0 and strictly above r0 respectively give the exact midpoint and the strict weak departure (Stage 12). In particular the first departure lies at a bounded ratio tending to r0. Use H2 to restrict its global price infimum to y_b, and H5 plus compactness to obtain
$$
\boxed{
k_{\rm dep}(n)=nr_0+n^2r_0\min_{x\in[\epsilon_x,L-\epsilon_x]}\mathcal B(x)+o(n^2).
}\tag{H6}
$$
Every cluster point of the off-midpoint price minimizers belongs to argmin B (provided the price minimizers exist away from the removed midpoint; otherwise use minimizing sequences). This is the previously missing second-order phase law. The coefficient is expressed in exact Green functions and membrane compliance, not an elementary evaluation of its minimum for every geometry.

There is also a closed second-order *location objective* in the transition layer. Put $k_{sx}=nr_0+n^2r_0\delta$ with fixed real delta. From D3, the uniform stress expansion at y_b relative to sigma_m(n) is
$$
\boxed{\sigma(n,k_{sx};x,y_b)-\sigma_m(n)
=n^2 A v(x)[\delta-\mathcal B(x)]+o(n^2).}\tag{H7}
$$
This follows by expanding the positive-complement score at sigma_m; conversion of target-score difference to stress multiplies by $1+O(n^2)$, uniformly. It also follows directly by expanding $b^T Z b$ to second order. For $\delta<\min \mathcal B$, H5 proves exact midline optimality for small n; for $\delta>\min \mathcal B$, every accumulation point of optimal x maximizes the explicit function $v(\delta-\mathcal B)$. The latter maximum is strictly positive because if the minimum is only at x_m then nearby off-midpoint points also satisfy the strict inequality. At equality higher-order terms may select between ties. This is a one-dimensional analytical characterization; the finite-n roots still use D3 and the exact membrane compliance.

## 4. Rigorous discontinuity of the weak global placement transition for the reference

The key distinction is between the *limit of the price at the midpoint* (local curvature transition) and the infimum over all sites. If
$$
\boxed{\mathcal B(x_e)<\mathcal B(x_m)\quad\text{for even one permitted }x_e\ne x_m,}\tag{H8}
$$
the global transition is discontinuous for all sufficiently small positive n. Proof: by continuity of B, a fixed open neighborhood of the midpoint has B values separated strictly above B(x_e). Uniform H5 preserves the strict price separation throughout that neighborhood for every sufficiently small n. Therefore the global price infimum is attained on the compact edge interval outside that neighborhood, and strictly below the limiting midpoint price. At the transition value the two mid-edge sites remain optimizers by G7; at least one distinct off-midpoint site is also an optimizer (price equality, D3 and contact-free branch). For shear slightly greater than the threshold, no site within the fixed midpoint neighborhood can beat the midpoint value, but an off-midpoint site strictly beats it. H2 excludes any transverse alternative there. For shear below the threshold only the mid-edge sites maximize. This proves a jump of the maximizing location set, not merely a local sign change. The statement concerns the first global departure; no uniqueness of the new branch, no exact distance of the jump and no later transitions are inferred. The sufficient small positive range follows from uniform expansions and is not numerically certified.

For the reference choose x_e=5 mm, y_b=70 mm. Using 1024 harmonics, exact footprint integrals, interval arithmetic and analytic tails, the bending contributions to B satisfy
$$
.05994<\mathcal B_{\rm bend}(500)<1.02249,\qquad
19.47537<\mathcal B_{\rm bend}(5)<19.47913.
$$
These are broad but sufficient interval enclosures. The values used for the membrane are deliberately one-sided: D14 gives $M(5)\le.000008125$ mm/N. H1 gives
$$
r_0 M(500)\ge(1-.3^2)\,36.56224422\ldots>33.27.
$$
Thus
$$
\boxed{\mathcal B(500)>33.33,\qquad \mathcal B(5)<22.773.}\tag{H9}
$$
The separation is more than ten in the consistent units of H3, even after retaining the Poisson factor in H1. The lower and upper estimates must not be called an enclosure of the actual full B at the respective points: the first is a lower bound, the second an upper bound. $r_0\simeq405288.475693$. H8 therefore holds rigorously within the continuum model.

The script computes the regular first thin harmonic at an auxiliary stress strictly above sigma0, subtracting its simple pole. On the positive complement, the inverse at sigma0 lies below the inverse at that auxiliary stress; their difference is bounded in Loewner order by $(\sigma-\sigma_0)/(\ell_1-\sigma_0)$ times the latter. Diagonal and mixed entry enclosures follow by positive-matrix Cauchy–Schwarz. All other harmonics are evaluated directly at the interval free stress. At the midpoint use $m^2(-1)^m$ in the normal curvature series, and $-m(-1)^m$ in the mixed ratio; the normal value itself contains only odd harmonics. The curvature tail is bounded by $2\sum V_i/(Lq^2)$ using G3's Abel variation at Q=(N+1)q and partial alternating sums of magnitude at most 1. The point and shear tails are G14's Stage 14 §4 estimates; the mixed derivative ratio tail is bounded by
$$
\sum_i\frac{2(t_i/(2h_x))}{L D_i\beta_i c_0\sqrt{h_y}q^{7/2}}
\frac{2}{3 N^{3/2}},
$$
from the point and averaged L2 inverse bounds and the factor m. At the corner the whole tail in the quadratic numerator of H3 is PSD before subtracting the center diagonal, so its lower bound is minus the center point tail divided by v. Its upper bound is the sum of the two squared observation diagonal tails and twice their mixed Cauchy–Schwarz bound, divided by v. These are rigorous tails, not numerical differentiation of a singular field. The numerical proof uses only the safe membrane lower bound H1.

## 5. Stronger attainable stress in the simultaneous large-normal and large-shear regime

Use the exact G10 complementary upper compliance at (410,0),
$$M^+=5298329213/77414400000000\ {\rm mm/N},$$
and the exact D3–D4 score at target .49070 MPa, normal stiffness 100000 and physical axial shear 500000 N/mm. With 1024 harmonics plus Stage 14's positive-tail intervals, the regular entries are bounded by
$$
4.35588748799<R_{nn}<4.35589164027,\quad
-.005632179307<R_{ns}<-.005631808030,\quad
.00002840066392<R_{ss}<.00002840962734.
$$
The strictly positive interval lower margin of the coupled score minus target increment exceeds .00008025 MPa. This is a bilateral *lower* stability comparison, valid for the true unilateral cone without assuming inactive contact. The target lies below the common ceiling and the second free level. Monotonicity extends it to both hard endpoints. Consequently
$$
\boxed{\max_P\sigma_{\rm ns}>.49070\ {\rm MPa}\qquad(k_n\ge100000,\ k_{sx}\ge500000),}\tag{H10}
$$
including infinity in either stiffness. The comparison site is (410,0), not a proved global optimum. It exceeds the previously certified best-midline upper bound .490104 by at least .000596 MPa. The Stage 14 excluded site intervals remain valid; no narrower exact hard optimizing coordinates follow from H10 alone.

## 6. Scope and reproduction

The exact new results are the equilibrium-resultant bound H1, exact transverse edge location H2 throughout the bounded-ratio weak regime, the uniform second-order price and location law H3–H7, the general discontinuity criterion H8 and its interval-checked reference application H9, and the stronger large-stiffness stress witness H10. The old exact finite wedge G5 remains valid. The jump theorem is a direct classification of the global location change; it does not rely on the Stage 9–11 hard-contact singularity classification.

The verification script [weak_transition_jump.py](../verification/weak_transition_jump.py) uses the exact integrated Green routines of Stage 14, the stated analytic tails, and interval checks of the first free shape root. The new comparisons were run locally with 1024 modes at 60-digit interval precision (equivalent standalone functions; the deposited script reuses the earlier routines at 85 digits). The Poisson factor correction in H1 is retained in the final lower-bound assertion; the stronger factor-free comparison explored initially is not asserted. No general evaluation of the argmin in H6, exact finite post-transition x, double-hard optimal coordinates, global contact solve, or experimental verification has been completed. The user has not supplied calibrated screw stiffnesses or a different support convention. No second connector has been added.


**Stage 16 update:** [Hinge-side jump and eventual corner](16_JUMP_LOCATION_AND_CORNER.md) strengthens the result with a closed residual membrane bound, global interval exclusion 5<=x<215 mm at the first sufficiently weak transition, coefficient bracket 19.4<B_min<22.773, monotone leading transition-layer placement and exact finite-small hinge corner for fixed delta>=100000. The exact first-jump x and arbitrary finite/hard coordinates remain unresolved.
