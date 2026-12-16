# Stage 16 — Hinge-side jump localization, second-order phase envelope and exact eventual corner

Continuation of Stage 15, with the same fully overlapping finite rectangular Kirchhoff–Love plates, prescribed common axial stress, unilateral frictionless contact, single strictly interior normal spring, rectangular averaged shear footprint and primary membrane supports. Both physical shear components are included in the original energy; free relative transverse translation eliminates the transverse one for a single screw, while axial shear remains. No second connector is introduced. Reference L=1000, b=150, t1=1, t2=2 mm, E=200000 MPa, nu=.3, clearances 5 mm and footprint 4x4 mm.

Main results for this reference, for sufficiently small positive normal stiffness: the first global jump is to the **hinge side**, with every new maximizing site at the transition satisfying 5<=x<215 mm and y=+/-70 mm. The longitudinal jump exceeds 285 mm. The second-order threshold coefficient satisfies 19.4<B_min<22.773 in the notation H6. In the entire fixed-delta second-order transition layer above B_min, limiting optima move monotonically toward the hinge as delta increases, in the set-order sense proved below. For every fixed delta>=100000 in consistent units, the actual finite-small-stiffness optimal sites are exactly (5,+/-70) mm. The sufficiently small normal-stiffness bound remains existential. This is not a finite elementary solution of the exact transition coordinate, arbitrary moderate stiffness or double-hard placement.

## 1. Improved closed membrane lower bound retaining the local footprint

Use X,Y for physical membrane coordinates and x,y for the connector center. Let g(Y) be the normalized transverse footprint indicator, chi_x(X) the normalized longitudinal one, and A(X)=int_X^L chi_x(T)dT. Put
$$g_0(Y)=1/b+12yY/b^3,\quad f=g-g_0,\quad Z=\int g_0^2=1/b+12y^2/b^3.$$
For the unit-thickness Riesz stress tau of H1 define the symmetric reference stress
$$\tau^0=A(X)g_0(Y)\operatorname{diag}(1,\nu).$$
This is not in general equilibrated; no such assumption is made. Write C for the unit-thickness plane-stress elasticity tensor, with E as in Stage 4, and \|tau\|_{C^{-1}}^2=int tau:C^{-1}:tau. The two exact section resultants of H1 make tau-tau0 orthogonal to tau0 in this complementary inner product: their product is (1-nu^2)/E times int A g0 (tau_xx-A g0), which vanishes. Therefore
$$\|\tau\|_{C^{-1}}^2
=\frac{1-\nu^2}{E}(x-h_x/3)Z+\|\tau-\tau^0\|_{C^{-1}}^2.$$
Testing weak equilibrium against an arbitrary axial-only membrane displacement (u,0) with u(0,Y)=0 gives the residual work
$$\int(\tau-\tau^0):\epsilon(u,0)=\int\chi_x(X) f(Y)u(X,Y)dX\,dY.$$
This identity uses integration by parts in X and A'=-chi_x, and does not require the residual stress to be equilibrated separately. Cauchy--Schwarz in the complementary/strain-energy pairing bounds the residual squared norm below by the supremum of the square of this work divided by the axial-only strain energy.

Use the orthonormal cosine basis on (-b/2,b/2), h_0=1/sqrt(b), h_j=sqrt(2/b) cos(k_j(Y+b/2)), k_j=j*pi/b. The residual coefficient f_0 vanishes. For j>=1,
$$
f_j=\sqrt{2/b}\left[\cos(k_j(y+b/2))\operatorname{sinc}(k_jh_y)
-\frac{12y}{b^3}\frac{(-1)^j-1}{k_j^2}\right].
$$
For u=sum U_j(X)h_j(Y), the exact axial-only strain energy is E/(1-nu^2) times sum int[U_j'^2+lambda_j^2 U_j^2], lambda_j=k_j sqrt((1-nu)/2). The scalar boundary conditions for its inverse are U_j(0)=0, U_j'(L)=0; these follow from the variational space, rather than adding a displacement constraint to the full membrane problem. Define the averaged positive scalar Green compliance
$$
G_\lambda(x)=\iint\chi_x(X)\chi_x(T)
\frac{\sinh(\lambda\min(X,T))\cosh(\lambda(L-\max(X,T)))}{\lambda\cosh(\lambda L)}
dX\,dT .
$$
It is elementary. With w=lambda h_x, S=(sinh(w)/w)^2 and F_\pm=2(e^{\pm2w}-1\mp2w)/(2w)^2,
$$
\boxed{G_\lambda(x)=
\frac{F_--S e^{-2\lambda x}+S e^{-2\lambda(L-x)}-F_+ e^{-2\lambda L}}{2\lambda(1+e^{-2\lambda L})}.}\tag{I1}
$$
This follows by expanding the hyperbolic product into its four exponentials and integrating the difference and sum of two independent uniform variables. In particular G_lambda is strictly increasing in x, by differentiation of the two x-dependent terms, for a patch entirely inside the member. The scalar limit lambda=0 is x-hx/3.

Taking the exact finite-subspace supremum over axial-only U_j, and adding the orthogonal section-resultant energy, yields the new bound
$$
\boxed{
M_x(x,y)\ge M_{L,J}(x,y)=
\frac{t_1^{-1}+t_2^{-1}}{E}(1-\nu^2)
\left[(x-h_x/3)Z+\sum_{j=1}^{J}f_j^2G_{\lambda_j}(x)\right].
}\tag{I2}
$$
All the terms are nonnegative, the first is H1, and the finite bound increases with J. It is a rigorous lower bound, not the exact membrane compliance: the residual strain test is restricted to axial-only motions. Orthogonality of the stress decomposition is what permits **adding** this correction to H1 rather than merely taking the maximum of unrelated lower bounds. For fixed y, M_{L,J} increases in x. Both plates' factors add since the separate membrane Riesz problems have the same material and plan but different thickness. A two-component stress/strain solution is still used in the full model. The axial-only restriction is used only for the rigorous lower estimate.

## 2. A nonsingular, explicitly bounded Fourier representation of B

Use H3--H4 with y=y_b, q=pi/L, theta=qx, z=theta-pi/2, u=sin^2(theta), v=cos^2(theta), r0=A/B. To avoid ambiguity, denote the three regular per-longitudinal-harmonic Gram coefficients by (a_m,b_m,d_m), including the 2/L factor, plate signs and footprint factors, but excluding the longitudinal sin/cos factors. They are obtained by the elementary averaged transverse Green integration of Stage 14 §4. Thus
$$R_{nn}=\sum a_m\sin^2(m\theta),\quad
R_{ns}=\sum b_m\sin(m\theta)\cos(m\theta),\quad
R_{ss}=\sum d_m\cos^2(m\theta).$$
Each two-observation Gram coefficient matrix is PSD because it is computed on the stable complement; the m=1 thin contribution is the regular complement after subtracting the simple negative free pole. All coefficients in this section are at sigma0.

The bending part of H3 truncated to m<=N, with its midpoint diagonal truncated consistently, is a finite cosine polynomial
$$\mathcal B_N^{bend}(x)=\sum_{j=0}^N c_j\cos(2jz).$$
Writing s_m=(-1)^m and h=sqrt(r0), the coefficient contributions of harmonic m are exactly
$$
\boxed{\begin{aligned}
\Delta c_0&=s_m m a_m-a_m/2+r_0 d_m/2-s_m h b_m,\\
\Delta c_j&=2s_m[(m-j)a_m-h b_m],\quad 1\le j<m,\\
\Delta c_m&=s_m[(a_m+r_0 d_m)/2-h b_m].
\end{aligned}}\tag{I3}
$$
Proof: (R_nn-R_m)/v has contribution s_m a_m[sin(mz)/sin z]^2; the mixed term is -2h s_m b_m cos z cos(mz)sin(mz)/sin z. Expand using the finite geometric-sum identities
$$[\sin(mz)/\sin z]^2=m+2\sum_{j=1}^{m-1}(m-j)\cos(2jz),$$
$$2\cos z\cos(mz)\sin(mz)/\sin z
=\sum_{j=1}^m[\cos(2jz)+\cos(2(j-1)z)].$$
The remaining contributions are -R_nn and r0 R_ss. These identities continue at z=0 and give I3 with no division by a vanishing coordinate. The lower coefficients may be accumulated by reverse cumulative sums (linear work after the kernel coefficients are known). The exact derivative bound is
$$|\partial_x\mathcal B_N^{bend}|\le L_N=2q\sum_{j=1}^Nj|c_j|.$$

### Certified omitted-tail comparison, including the midpoint

Let T_n,T_s be the point and averaged-slope diagonal tail bounds of Stage 14 §4, and T_b=sum_i sqrt(T_{n,i}T_{s,i}). They bound the respective full high-harmonic diagonals and the absolute mixed entry. At any x away from the midpoint, the quadratic numerator of H3 before subtracting R_m is nonnegative on the omitted PSD tail. Therefore
$$\mathcal B^{bend}(x)\ge\mathcal B_N^{bend}(x)-T_n/v(x).$$
For the central half, where division by v is unsuitable near the midpoint, put Q=(N+1)q and define V_i by the high-mode Abel variation bound G3, with Q in place of Nq and beta_i=1-sigma_C t_i/(D_i c0 Q^2)>0. It gives
$$|R_{nn,tail,xx}|\le4\sum_i V_i/[L\sin(\pi/4)]$$
throughout [L/4,3L/4]. The diagonal derivative vanishes at the midpoint by parity. Taylor's inequality and the sine bound used in D11 show that (R_nn,tail-R_m,tail)/v is bounded in absolute value by pi^2/(16q^2) times this second derivative bound. Also the -R_nn,tail term is at least -T_n. The mixed quotient is controlled by the geometric inequality |sin(mz)|<=m|sin z|, using the PSD kernel trace bounds of Stage 14:
$$
T_d=\sum_i\frac{2(t_i/(2h_x))}{L D_i\beta_i c_0\sqrt{h_y}q^{7/2}}\frac{2}{3N^{3/2}}
\ge\sum_{m>N}m|b_m|.
$$
Thus on the central half the mixed term is bounded below by -2sqrt(r0) T_d and the remaining shear diagonal is nonnegative. Combining,
$$
\boxed{\mathcal B^{bend}(x)\ge
\mathcal B_N^{bend}(x)-T_C,\quad
T_C=\frac{\pi^2}{16q^2}\frac{4\sum_i V_i}{L\sin(\pi/4)}
+T_n+2\sqrt{r_0}T_d.}\tag{I4}
$$
This holds also at the midpoint by continuity. It is a one-sided bound sufficient for rigorous global minimization.

## 3. Reference interval proof of the jump side, minimum coefficient and distance

For every cell [l,h] contained in an away-midpoint interval, use the supremum of T_n/v on that interval as its tail allowance T; for a central cell use I4. With m_c=(l+h)/2, the following is a lower bound on the *entire cell*, not just the midpoint evaluation:
$$
\boxed{\inf_{[l,h]}\mathcal B\ge
\mathcal B_N^{bend}(m_c)-L_N(h-l)/2-T+r_0M_{L,J}(l,y_b).}\tag{I5}
$$
Monotonicity of the explicit lower compliance I2 justifies the left endpoint. This is the specific finite algebraic/analytic global certificate used here. There is no search for the true minimum using a floating-point sampled objective.

Use N=256,J=64, iv arithmetic with 55 digits, the independently signed first free root bracket [.9551212297233040,.9551212297233045], and the regular first thin harmonic via the auxiliary stress .16491130757744 and the positive-complement Loewner bound of Stage 15. The numerical enclosures give L_N<1.13746656, T_C<3.74736856, and R_m<1.87913939<2. The cell-wise lower comparisons give the following conservative strict lower bounds (not actual minima):
| x interval (mm) | cell width (mm) | lower bound on B |
|---|---:|---:|
| [5,215] | .25 | 19.43505 |
| [215,230] | .25 | 22.83221 |
| [230,350] | 1 | 22.82011 |
| [350,650] | 1 | 23.42779 |
| [650,750] | 1 | 47.18717 |
| [750,995] | entire interval | 45.92967 |

For the last interval use directly the nonnegative full Gram numerator of H3, v>=1/2, R_m<2, and H1 at x=750. For the first two intervals use the away-midpoint bound with v evaluated at each interval's right endpoint; for [230,350] and [650,750] use their endpoints closest to the midpoint. On [350,650] use I4. The script explicitly checks all cells, with interval signs rather than printed decimal values used for the decisions.

Use the previous independently interval-checked witness H9, B(5)<22.773. Therefore
$$
\boxed{19.4<\mathcal B_{\min}<22.773,\qquad
\operatorname{argmin}\mathcal B\subset[5,215).}\tag{I6}
$$
This proves that all second-order departure minimizers are on the hinge side. In particular it is not possible for the roller-side alternative to tie at the first transition in the sufficiently weak regime.

By the uniform price expansion H5 and compactness, the strict separation between the witness at 5 and the entire interval [215,995] persists for all sufficiently small positive n. By H2 every maximizing site at the finite transition is on y=+/-70; the price minimum is attained away from the removed midpoint. Hence the exact finite-small first transition has the mid-edge maximizers and additional maximizers only at
$$\boxed{5\le x<215,\quad y=\pm70\ \text{mm},\qquad |x-500|>285\ \text{mm}.}\tag{I7}$$
The off-midpoint maximizers just above the transition also satisfy I7 for a nonzero interval of shear stiffness (at each sufficiently small fixed n): by strict price separation on [215,995] from the off-midpoint minimum, no off-midpoint site there can beat the midpoint for shear sufficiently close above departure. H2 then excludes other transverse competitors. The midpoint itself is no longer maximizing. There is no numerical lower endpoint of n in this asymptotic theorem and no claimed unique x inside [5,215). The sufficient upper endpoint of n is not numerically established.

The actual transition law H6 thus has a now-bracketed dimensionless-in-consistent-units coefficient:
$$k_{dep}(n)=r_0 n+r_0 \mathcal B_{\min}n^2+o(n^2),\quad
r_0\simeq405288.475693,\quad 19.4<\mathcal B_{\min}<22.773.$$
This bracket is not an error interval for finite n without a quantified remainder; it is a bracket on the exact asymptotic coefficient.

## 4. Reflection selection and monotonic phase envelope after the jump

At the fixed reference y=70, reflection x->L-x leaves the bending portion of B unchanged, by its parity or I3; hence
$$\mathcal B(L-x)-\mathcal B(x)=r_0[M(L-x)-M(x)].$$
A strict comparison is available throughout the newly localized left interval. For x in [5,59], D14 gives the upper bound M(x)<=.000109375 and H1 gives M(L-x)>=M_L(941,70)>.00015459. For x in [59,215], the elementary G10 spreading stress with ell=57 is admissible. Its transverse integrals are exactly Z=271/11250 (equivalently 1/b+12*70^2/b^3), F_f=1/4-Z, U=478859/33750, V=43956955367/2025000, W=-U. They follow by integrating the piecewise linear/quadratic primitives in G9 at Y=68,72; W=-U also follows by integration by parts, since G,H vanish at both ends. (Use Z=1/b+12*70^2/b^3 in computation.) At fixed ell the bound increases linearly in x. Thus
$$
M(x)\le M_{\rm spread}(215,70)<.000091884
<.000128949<M_L(785,70)\le M(L-x).
$$
The inequalities are checked as exact rationals. Consequently B(x)<B(L-x) throughout [5,215], with a uniform positive gap.

Recall the exact leading transition-layer objective of H7,
$$F_\delta(x)=v(x)[\delta-\mathcal B(x)],\quad
\delta=(k_{sx}/(n r_0)-1)/n.$$
For each fixed delta let \mathcal X_\delta=argmax F_delta. If delta>B_min its maximum is strictly positive. The maximum is a convex, nondecreasing function of delta (supremum of affine functions with nonnegative slopes). If delta_2>delta_1, x_j is any maximizing site at delta_j, then the two maximizing inequalities, added, give
$$(\delta_2-\delta_1)[v(x_2)-v(x_1)]\ge0.$$
At delta_1=B_min, any minimizer of B from I6 is also a maximizer of F, since the maximum is zero. Thus for every delta>B_min, each optimizing x satisfies v(x)>=v(x_jump) for every B-minimizer x_jump in [5,215). Since v is strictly decreasing on the left half and increasing on the right half, the only possibilities are x<=x_jump or x>=L-x_jump. The latter cannot maximize because the reflected left site has the same v and strictly smaller B by the reflection inequality. This proves
$$
\boxed{\delta>\mathcal B_{\min}\ \Longrightarrow\ 
\mathcal X_\delta\subset[5,215),\quad
\delta_2>\delta_1>\mathcal B_{\min}
\Longrightarrow x_2\le x_1
\ \text{for all }x_j\in\mathcal X_{\delta_j}.}\tag{I8}
$$
It is a set-order result, allowing ties and further jumps. It is a theorem for the leading second-order objective, not a claim that the exact arbitrary finite-stiffness optimizer is monotone. For any fixed delta>B_min, uniform H7, H2 and compactness show that every actual finite-small optimizer has x<215 for sufficiently small n: otherwise its cluster limit would be outside the strict I8 region. The actual transverse coordinate is exactly +/-70. The positive fixed delta may be large; the small-n bound depends on delta.

## 5. Closed corner-price criterion and explicit sufficient exact finite corner regime

On [5,215] define v0=v(5) and B0=B(5). The following threshold is finite:
$$\delta_c=\max\left\{B_0,\ \sup_{5<x\le215}
\frac{v_0B_0-v(x)\mathcal B(x)}{v_0-v(x)}\right\}.$$
Finiteness follows from C1 regularity of B away from the midpoint and the nonzero derivative v'(5). Subtracting the two affine objectives proves
$$\boxed{\delta>\delta_c\ \Longrightarrow\ \mathcal X_\delta=\{5\}.}\tag{I9}$$
I8 ensures no other regions need be compared. At equality there may be ties. This is an exact threshold for strict eventual corner selection up to equality; its supremum is not evaluated as a finite elementary value.

We can nonetheless prove an explicit numerical sufficient threshold without evaluating M. By Cauchy's mean value theorem the quotient above is at most
$$\sup|\mathcal B|+\sup|\mathcal B'|/\min|v'|,\qquad \min_{[5,215]}|v'|=q\sin(10q).$$
D14 and the reflection comparison yield M<=.00011 on the interval. The derivative of the averaged axial displacement observation is the average of its axial weak derivative; by m_i>=Et_i int u_x^2 its dual norm squared is at most (t1^{-1}+t2^{-1})/(E 4h_xh_y) for the two plates combined. Differentiating the squared Riesz norm gives
$$|M'|\le2\sqrt{M}\sqrt{(t_1^{-1}+t_2^{-1})/(4E h_xh_y)}.$$
This uses only H1 differentiability of the averaged observation as a functional, not pointwise membrane regularity.

For completeness, on the left interval let v_-=v(215)>0. The point tail derivative is bounded by T_{nx}=sum_i 4/(L D_i beta_i c0 q^2 N), the mixed derivative by q T_d, and the slope tail derivative by T_{sx}=sum_i (2/L)(t_i/(2h_x))^2/(2h_y D_i beta_i c0 q^3 2N^2). These follow by differentiating the longitudinal factors, using the same point/averaged kernel estimates and the elementary integral tails for sum m^-2, sum m^-3 and sum m^-5/2. Absolute convergence justifies differentiation. For the derivative of the omitted part of B, use (R_nn,tail-R_m,tail)/v-R_nn,tail, plus the mixed tan(theta) factor and r0 R_ss,tail. Since both nonnegative point diagonals are bounded by T_n, their difference has modulus at most T_n. Hence an explicit derivative allowance is
$$D_{tail}=(1/v_-+1)T_{nx}+qT_n/v_-^2
+2\sqrt{r_0}(qT_b/v_-+qT_d/\sqrt{v_-})+r_0T_{sx}.$$
Similarly the absolute value of the omitted part of B is at most T_n/v_-+2sqrt(r0)T_b/sqrt(v_-)+r0 T_s, using the direct numerator u R_nn,tail-R_m,tail. Combining these with I3 and the membrane bounds, the script verifies
$$\sup|\mathcal B|<66.35046,\qquad
\sup|\mathcal B'|<7.251517,\qquad \delta_c<73552<100000.$$
The bound is deliberately conservative, not an estimate of the true corner threshold.

Finally for every fixed delta>=100000 in the consistent physical units of H7, the true finite-small optimization has **exact** corner coordinates:
$$
\boxed{k_{sx}=n r_0(1+n\delta),\quad n>0\ \text{sufficiently small (depending on delta)}
\quad\Longrightarrow\quad (x^\star,y^\star)=(5,\pm70)\ {\rm mm}.}\tag{I10}
$$
To justify exact finite coordinates, rather than just their convergence: the expansion H7 holds also in C1 on a fixed left-end neighborhood within the site rectangle. This follows by expanding D3 and its first site derivatives using the regular inverse, the C1 observations/Gram entries of Stage 12/15 and the implicit stress derivative factor 1+O(n^2). There is no midpoint quotient in this neighborhood. Since delta exceeds the strict derivative quotient bound, F_delta has strictly negative inward derivative at 5 (indeed on [5,215], using the derivative bound). I9 and uniform H7 first localize every true optimizer into that neighborhood; the C1 expansion then gives a strictly negative inward derivative of the actual stress there for sufficiently small n. H2 gives the exact transverse edges. No statement uniform over unbounded delta, or numerical cutoff on n, follows. The previously proved strict fixed-ratio regimes remain separate. The result is a new exact corner region at the second-order transition scale.

## 6. Scope and reproduction

The standalone [jump_location_certificates.py](../verification/jump_location_certificates.py) reproduces the new comparisons. Equivalent local code was actually run with mpmath.iv at 55 digits, 256 bending harmonics and 64 membrane residual modes. All interval cell, reflection and corner sufficient-bound assertions passed. The first free root is enclosed by signed endpoints; the harmonic m=1 regular coefficient uses the Stage 15 resolvent comparison. The previous H9 upper witness at 5 is a premise (rerun weak_transition_jump.py for it). The complementary integrals of G10 used in the reflection proof were also checked by exact symbolic piecewise integration. The numerical certificate establishes the displayed strict comparisons under the continuum derivations, not independent peer review or physical calibration.

Results I2--I5 provide explicit analytical bounds and a stable Fourier representation of the formerly singular transition objective. I6--I10 establish a direction and quantitative jump distance, bracket the threshold coefficient and prove a monotone second-order phase envelope and an exact finite-small corner region. The exact first-jump x inside [5,215), the exact value of B_min, the exact corner-transition threshold, numerical sufficiently-small n cutoffs, and the general active-contact moderate and double-hard optimizer remain open. No new hard-stiffness result or FEM/experimental solution was obtained. The problem does not specify a calibrated physical screw stiffness or different in-plane restraints; the reference assumptions are unchanged. The all-stiffness convergent global method of Stage 5 remains distinct from a finite elementary closed-form solution.


**Stage 17 update:** [Interior first jump and ceiling crossing](17_INTERIOR_JUMP_AND_CEILING.md) improves the exact weak first-jump interval to 8<x<110 mm, y=+/-70, and the coefficient upper bound to 20.30. The first jump is not directly to the clearance corner. New rational Airy stress certificates also prove attainable stress >.500 MPa above the normal compatibility ceiling for n>=100000, ksx>=500000, and exclusion of 467<=x<=533. Exact jump and hard coordinates remain open.
