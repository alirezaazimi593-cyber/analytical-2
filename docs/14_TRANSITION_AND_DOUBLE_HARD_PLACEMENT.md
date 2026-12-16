# Stage 14 — Exact finite placement, single-target transition and departure in the double-hard limit

Retain the entire rectangular two-plate Kirchhoff–Love model and the primary membrane support of Stages 4–13. Both normal and shear constitutive work are included; free relative transverse translation condenses the transverse component to zero for one connector, while axial shear is active. The reference remains L=1000, b=150, t1=1, t2=2 mm, E=200000 MPa, nu=.3, 5 mm clearances, 4x4 mm footprint. Fixed common axial prestress and unilateral frictionless contact are unchanged.

New results: (i) exact mid-edge placement throughout a much larger finite wedge, (ii) exact one-target characterization of global departure, with a substantially narrower finite interval, (iii) elementary equilibrated membrane stress fields with stronger compliance upper bounds, and (iv) rigorous exclusion of the whole center line, a central strip and end regions at simultaneous large normal and axial shear stiffness, including both hard limits. **This is not a proof of the exact optimizer coordinates at arbitrary stiffness or in the double-hard limit.** The comparison sites and remaining candidate intervals must not be called optimal coordinates.

## 1. Sharper closed estimates for the point/averaged-slope observations

Let q=pi/L, c0=1-nu^2, beta_i=1-bar_sigma/ell_i as in D6, and let q_m=mq. For the positive full free complement, its transverse inverse kernels are bounded by gamma_m/(D_i beta_i), with gamma_m=2 max(1,1/(q_m b))/(c0 q_m^3). The averaged longitudinal slope multiplier is q_m sinc(q_m h_x). Instead of discarding its low-mode behavior, retain
$$
S_*=\sum_{m\ge1}\frac{\max(1,1/(q_mb))}{q_m}
\min(1,1/(q_mh_x)),\quad
\boxed{X_*=\frac2{Lc_0}\sum_i\frac{t_i}{D_i\beta_i}S_* .}\tag{G1}
$$
For the shear force response, differentiate the field in its longitudinal coordinate, multiply the two longitudinal factors, and use the transverse kernel bound and the normalized transverse average. The absolute sum is bounded by X_*, hence the end-weighted shear gap bound of D6 improves to M_s=X_*. The same estimate bounds the moving-observation derivative |R_ns,x|, since the longitudinal product is sin(q_m x)cos(q_m x), with derivative q_m cos(2q_m x). In fact a stronger comparison follows directly without integration of this derivative:
$$|\sin(2m qx)|=|\sin(2m(qx-\pi/2))|\le2m|\sin(qx-\pi/2)|.$$
The absolute Fourier sum consequently proves
$$\boxed{|R_{ns}(\sigma,x,y)|\le(X_*/q)|\cos(qx)|.}\tag{G2}$$
There is no dependence on the membrane compliance in these estimates; the gap observation is made on the bending field. The series S_* is an elementary finite sum plus a zeta(2) tail, with split points at q_m b=1 and q_m h_x=1. For the reference use m=1,2, then m=3,...,159, and bound the remaining sum by 1/(h_x q^2 159).

The Abel estimate D9 for the normal moving diagonal is sharpened by treating the first N-1 harmonics separately. For m>=2 put beta_im=1-bar_sigma t_i/(D_i c0 q_m^2), positive for all stable harmonics used. The first harmonic uses beta_i and its projected kernel; the others can use the larger beta_im instead. For Q=Nq with Qb>=1 and beta_iN>0 define
$$
C_{iN}=\frac{4\nu/\sqrt{(1-\nu)c_0}+2+4/c_0+2(1-\beta_{iN})}{\beta_{iN}},\qquad
V_{iN}=\frac{2(2+C_{iN})}{D_i\beta_{iN}c_0Nq}.
$$
Exactly as in the differentiation of the positive inverse and Abel summation in D9,
$$
R_{XX}^{(N)}(x_a)=\frac4L\sum_i\left[
\frac{q^2\gamma_1}{D_i\beta_i}
+\sum_{m=2}^{N-1}\frac{2\max(1,1/(q_mb))}{D_i\beta_{im}c_0q_m}
+\frac{V_{iN}}{\sin(qx_a)}\right]
$$
bounds |R_nn,xx| on [x_a,L-x_a]. The series differentiation is justified by uniform convergence on this compact interval, and the first derivative is absolutely summable. For x_a=L/4 this yields
$$\boxed{C_R^{(N)}=\frac{\pi^2R_{XX}^{(N)}(L/4)}{16q^2},\qquad C_X=X_*/q.}\tag{G3}$$
Use N=10 in G3 for the reference. This is a finite analytical improvement of the derivative bound, not a numerical derivative at the singular point force.

### Reference evaluation and uniform inactive-contact rectangle

At bar_sigma=.17 MPa the 85-digit outward interval calculation gives the safe upper bounds R0<27.375817, X_*<.000503, C_X<.160 and C_R^(10)<68.643, compared with the earlier C_R about 162 and C_X about 10.08. Applying D6 with M_s=X_* shows its spectral and contact margins are greater than .00037378256 and .00120406341, respectively, at n=.001, k_sx=1000. Both are worst at the largest two stiffnesses. Thus **for every site in the full permitted rectangle**, every pair
$$0\le k_n\le.001,\qquad0\le k_{sx}\le1000\quad{\rm N/mm}\tag{G4}$$
has its actual first stress on the bilateral branch (including the free case). The proof uses the weighted positive gap estimate, not sampled contact or the assumption that contact is inactive. It gives the same admissibility for the normalized complement minimizers at targets in the stated interval.

## 2. Exact global optimum in the extended finite wedge

Use the previously certified normal-only location at 0<n<=.001 from D1, and its R_b<2 upper bound at the mid-edge site. At its target stress sigma_m(n), the best midline score equals sigma_m-sigma0, and all other transverse positions on that line are strictly worse. The exact normal-only normalized complement minimizer at any competing site is W_n=W0-R_sigma^+ C_n^* n b_n/(1+nR_nn). Its gap is admissible by the normal part of D6. Its free plus normal form is sigma0-sigma+c_n and its axial bending shear observation is e_s in D4. Adding the minimized membrane work gives the legitimate trial value sigma0-sigma+c_n+k_sx e_s^2/(1+k_sx M_x), at most sigma0-sigma+c_n+k_sx e_s^2. Thus this upper comparison remains valid even without proving contact inactivity of the *coupled* minimizer.

Let A_b=a(y_b)^2, A_min=a(0)^2, B_b=d(y_b)^2 (notation D3). The free-carrier trial eliminates every x outside the central half of the plate if
$$A_b/(1+nR_b)>(A_b+(k_{sx}/n)B_b)/2,\quad nA_b>k_{sx}B_b.$$
For the central half use G2–G3 and compare the trial at x with the exact normal score at L/2 at the *same y*. Subtraction of the two normal fractions as in D11 proves
$$c_n(L/2,y)-[c_n(x,y)+k_{sx} e_s(x,y)^2]\ge
\cos^2(qx)\{n A_{\min}[1/(1+nR_0)-nC_R^{(N)}]
-k_{sx}(\sqrt{B_b}+n C_X\sqrt{A_b})^2\}.$$
If the bracket is strictly positive, every off-midpoint site is strictly worse than the best normal midline. The same-y normal midline comparison is allowed throughout the entire y interval, so a separate transverse localization/derivative estimate is unnecessary here. At x=L/2 use D1 and all-shear neutrality S6 (or G4 and D4). These inequalities prove the following strictly global result:
$$\boxed{
0<k_n\le.001,\quad0\le k_{sx}\le295000 k_n
\quad\Longrightarrow\quad
\operatorname{argmax}_P\sigma_{\rm ns}=\{(500,70),(500,-70)\}\ {\rm mm}.
}\tag{G5}$$
Physical stiffnesses are N/mm. The two points are alternatives for one connector. At worst n and ratio, the two comparison margins divided by n exceed .18268796690 and .01163995694. Both margins are monotone nonincreasing in n and the ratio. These signs were evaluated with interval arithmetic. The existing D1 normal-only theorem and R_b<2 are explicit previous certified premises. In particular at n=.001, the exact finite region increases from k_sx<=4 to k_sx<=295. This does not assert that 295 is the true departure stiffness.

## 3. Exact one-target global phase boundary within G4

For fixed 0<n<=.001, let sigma_m be the unique first normal secular root at (500,y_b); S6 and D1 make it the best midline stress for all physical shear. Evaluate every Green entry at this **one** target. The normal-only optimum is strict off-midline by D1, so for x!=L/2 put
$$D_s=\sigma_m-\sigma_0-c_n(s)>0,\quad
e_s=b_s-\frac{nR_{sn}b_n}{1+nR_{nn}},\quad
T_s=M_x+R_{ss}-\frac{nR_{sn}^2}{1+nR_{nn}}.$$
The positivity of D_s follows also from the admissible normal complement minimizer at the target; if the normal score were at least the target the true first normal stress would not be smaller. Define the physical price
$$\boxed{
P_n(s)=\begin{cases}
D_s/(e_s^2-D_sT_s), &e_s^2>D_sT_s,\\
+\infty,&e_s^2\le D_sT_s .
\end{cases}}\tag{G6}$$
In the contact-free rectangle G4, the first stress strictly exceeds sigma_m at that site iff k_sx>P_n(s). This follows by exact scalar elimination D4 and strict positive complement. A site with infinite price cannot strictly beat the target at finite stiffness. There is no need to optimize over additional stresses as in F8, or to solve every site's buckling equation. If the infimum of prices is less than 1000, the **exact global departure threshold** is
$$\boxed{k_{\rm dep}(n)=\inf_{s\in P,\ x\ne L/2}P_n(s).}\tag{G7}$$
For k_sx<k_dep the only maximizers are the two mid-edge sites (strict offmid inequality), for k_sx>k_dep no midpoint is a global maximizer (by the definition of the infimum), and at k_dep the mid-edge sites still attain the maximum, possibly with ties. At equality a tie exists offmid only if the price infimum is attained there. If the infimum is approached at the removed midpoint, it need not be attained away from it. Monotonicity and S6 extend strict departure from any proved finite witness to all larger physical shear, whether or not G4 still applies. G7 is an exact scalar inverse design characterization in terms of known spectral functions and membrane compliance; it is not a finite elementary evaluation of the infimum. It neither presumes a continuous transition nor equates a local curvature threshold to a global transition. If the infimum is outside G4, the exact contact-active criterion F6–F8 remains necessary.

## 4. Exact footprint Green integrals and independently bounded tails

To evaluate the two-observation matrix without numerical quadrature, write Q=q_m, z=Q(y+a), B=Qb, w=Qh_y, and dimensionless fundamental roots u=sqrt(1-eta_m), v=sqrt(1+eta_m), eta_m=sqrt(sigma t_i/D_i)/Q. Work away from free poles, using complex roots when necessary. In dimensionless coordinates the particular kernel is
$$p(d)=\frac{e^{-u|d|}/(2u)-e^{-v|d|}/(2v)}{2\eta_m}.$$
The homogeneous corrections use e^{-u z}, e^{-v z}, e^{-u(B-z)}, e^{-v(B-z)} and the same free boundary 4x4 system as Stage 12, with final scale 1/(D_i Q^3). For the source average replace each boundary RHS exponential e^{-r d} by e^{-r d}sinh(rw)/(rw); this follows by exact integration over the footprint, entirely interior. At a centered observation, the particular point-to-average factor is
$$F_1(r)=\frac{1-e^{-rw}}{rw};\qquad
F_2(r)=\frac{2(2rw-1+e^{-2rw})}{(2rw)^2}$$
for the double average, obtained by integrating the triangular distribution of the difference of two uniform variables. Use F1 and F2 in p in place of e^{-r|d|}. For the homogeneous correction, the averaged source coefficients solve the same 4x4 matrix with averaged RHS; an averaged observation multiplies each anchored exponential by sinh(rw)/(rw). Therefore the transverse point-point, point-average and average-average Green entries are elementary functions per longitudinal harmonic. Multiply by the normal factor sin(Qx) (opposite signs on the two plates) and the shear factor (t_i/2)sin(Qh_x)cos(Qx)/h_x (same signs on both plates), with 2/L from the longitudinal expansion. Subtract the simple negative first-carrier pole, i.e. add bb^T/(sigma-sigma0), to obtain R^+.

There is a sharper shear tail enclosure than the point-kernel estimate. For m>N, Qb>=1, put beta_i*=1-sigma_C t_i/[D_i c0 ((N+1)q)^2]>0 (targets here lie below sigma_C). The transverse inverse is bounded as an L2 operator by 1/(D_i beta_i* c0 Q^4). The normalized transverse footprint indicator has squared L2 norm 1/(2h_y). Point trace and this average estimate, with the longitudinal multiplier at most 1/h_x, give per-plate tail bounds
$$
T_{nn,i}=\frac4{Lc_0D_i\beta_i^*q^3}\frac1{2N^2},\quad
T_{ss,i}=\frac{2(t_i/(2h_x))^2}{L(2h_y)D_i\beta_i^*c_0q^4}\frac1{3N^3}.
$$
The omitted tail is positive semidefinite per plate. Add [0,sum T_nn,i] and [0,sum T_ss,i] to the respective diagonals; the mixed tail is enclosed by plus/minus sum sqrt(T_nn,i T_ss,i), by the positive inverse Cauchy–Schwarz inequality. This controls the full matrix, not just its point diagonal, without empirical convergence assumptions.

At n=.001 and comparison site (5,70), use target .166261422 (strictly above the previously interval-certified mid-edge root). M_x<=.000008125 by D14. With 256 harmonics plus the analytic tails, interval evaluation of D4 at k_sx=416 gives score minus target increment >.00000374414 MPa. The use of the upper membrane compliance gives a lower stress comparison because the score decreases in M_x. Thus the true coupled stress at (5,70) is strictly greater than every midpoint stress, independently of contact. In particular G5 and this witness give
$$\boxed{295<k_{\rm dep}(.001)<416\ {\rm N/mm}.}\tag{G8}$$
Strict endpoints follow from the positive comparison margin at 295 and continuity, together with the strict witness at 416. More explicitly the G5 inequality still holds for a slightly larger ratio (at fixed n) and the score witness persists for a slightly smaller k_sx. This replaces the previous broad interval [4,500]. It is a certified bracket, not a claim that the actual post-departure site equals (5,70). G7 identifies the exact global threshold but its infimum and the type of transition are not evaluated.

## 5. Elementary stronger membrane compliance bound by complementary stress

This is independent of any membrane Ritz discretization. For one axial average observation at (x_0,y_0), use X,Y as physical coordinates. Let A(X) be the longitudinal tail of the normalized footprint indicator (1 before the patch, decreases linearly from 1 to 0 in the patch, then zero); let g(Y)=1/(2h_y) on |Y-y_0|<h_y, zero otherwise. The linear density
$$g_0(Y)=1/b+12y_0Y/b^3$$
has the same integral and first moment as g, without requiring g0>=0. Set f=g-g0, G(Y)=int_{-a}^Y f, H(Y)=int_{-a}^Y G. Then G=H=0 at both transverse boundaries, the latter from the first moment equality.

For any 0<ell<=x_0-h_x select a spreading interval [x_0-h_x-ell,x_0-h_x], and let B_0(X) be zero before it, the cubic 3s^2-2s^3 within (s normalized from 0 to 1), A(X) after it. Let p(X) be the cubic derivative inside the spreading interval and zero outside. Then B_0'=A'+p, and p vanishes at its endpoints. A statically admissible symmetric tensor for the unit axial average is
$$\boxed{\tau_{xx}=A g_0+B_0 f,\qquad \tau_{xy}=-pG,\qquad \tau_{yy}=p'H.}\tag{G9}$$
It satisfies div tau=(-chi_x g,0), where chi_x=-A' is the normalized longitudinal footprint indicator. This follows from the displayed derivatives and the cancellation of p'G. The transverse edges have zero traction; x=L has zero traction; at x=0 the transverse traction vanishes and the axial traction does no work since u(0,Y)=0. At internal vertical interfaces the normal traction is continuous (p=0 at spreading ends); jumps of tau_yy do not introduce a divergence distribution there. Thus this piecewise polynomial stress is valid for virtual work on the full membrane space.

For unit thickness, Cauchy–Schwarz in the constitutive energy gives the compliance upper bound (1/E)int[tau_xx^2+tau_yy^2-2nu tau_xx tau_yy+2(1+nu)tau_xy^2]. For both independent plates multiply by t1^{-1}+t2^{-1}. Define transverse integrals Z=int g0^2, C_f=int g0 f, F_f=int f^2, U=int G^2, V=int H^2, W=int fH, T=int g^2. All are finite elementary polynomial integrals on the three y intervals. The exact longitudinal cubic integrals are int B_0=ell/2 and int B_0^2=13ell/35 on the spreading interval, int p^2=6/(5ell), int (p')^2=12/ell^3, int B_0 p'=-int p^2, and int A^2=2h_x/3 on the patch. Hence
$$\boxed{\begin{split}
M_x\le M_{\rm spread}(\ell)=\frac{t_1^{-1}+t_2^{-1}}E\{&
(x_0-h_x-\ell)Z+\ell(Z+C_f+13F_f/35)\\
&+[12(1+\nu)U+12\nu W]/(5\ell)+12V/\ell^3+(2h_x/3)T\}.
\end{split}}\tag{G10}$$
Minimizing this expression is elementary: the ell-dependent part is A_1 ell+A_2/ell+A_3/ell^3. Here C_f=0 because g0 is linear and f has zero zeroth and first moments; A_1=13F_f/35>0 for a strict interior footprint. A_3=12V>=0. The positive critical ell is determined by A_1 ell^4-A_2 ell^2-3A_3=0; take the positive square root of (A_2+sqrt(A_2^2+12A_1A_3))/(2A_1), clipped at x_0-h_x (nondegenerate V>0 for this patch). This produces a closed stronger bound in addition to D14; take the minimum of the two. This is not the exact membrane compliance.

For the centered comparison site (410,0), choose ell=48 mm, not a calibrated parameter. Exact rational integration gives
$$M_x(410,0)\le 5298329213/77414400000000=0.00006844113256706762566\ldots\ {\rm mm/N}.$$
This is substantially below the D14 local axial-strip upper bound .0007675 mm/N. Both signs and the virtual-work conditions were explicitly checked; the new bound is a stress trial, not an assumed membrane displacement field.

## 6. Strict departure even at simultaneous hard normal and shear

At n=100000 N/mm and physical axial shear 500000 N/mm, apply the exact D3–D4 lower comparison at site (410,0), target .4905 MPa. This is between the simple first and second free levels and below sigma_C; thus the positive-complement argument holds. Use G10 with ell=48 and the 256-mode exact averaged Green integration and tails of §4. The interval enclosures at the target are
$$
4.35089508920<R_{nn}<4.35096152810,\quad
-.005630918446<R_{ns}<-.005619037172,\quad
.00002826909894<R_{ss}<.00002884277500 .
$$
The lower margin of c_sigma-(sigma-sigma0) exceeds .00032732480 MPa even with the upper bound on membrane compliance. Therefore the true unilateral stress is strictly greater than .4905 at that site, without assuming its active contact set is empty. For every larger normal and shear stiffness the lower comparison persists, by monotonicity and the hard-constraint limit.

Meanwhile Stage 13 E9 at zero shear gives a uniform strict upper bound .490104 on the normal-only stress of every site. On the midline S6 holds even at hard normal for this reference geometry; its proof uses the odd-sector gap and normal ceiling. Consequently for all k_n>=100000, k_sx>=500000, including infinite endpoints,
$$\boxed{\max_P\sigma_{\rm ns}>.4905\ {\rm MPa},\qquad
\max_{y}\sigma_{\rm ns}(L/2,y)<.490104\ {\rm MPa}.}\tag{G11}$$
This is a rigorous counterexample to a universal center or midline optimum in the simultaneous large/hard normal-shear regime. It does not imply that (410,0) is itself globally optimal. It also does not decide whether the center is optimal at *zero* shear in the hard-normal limit.

## 7. Central and end-region exclusion for every physical shear, including infinity

Improve E8 for a local membrane lower bound M_- valid throughout a site cell. At any target below the common ceiling, use the E7 pinned-gap trial with the exact common-field square elimination in the first N harmonics. Set 1/k_sx=0 for the worst case upper comparison, use barPhi<=1 and M_x>=M_-. For a polynomial gap g=Phi sin(qx) f(cos(qx);c), nonnegative everywhere and zero at c=cos(qx_0), the following is sufficient for strict upper instability:
$$\boxed{p(c)[J M_-+r(c)]+l(c)^2<0.}\tag{G12}$$
Here p,r,l are E7, including all common-field modes through N even if the gap coefficient vanishes. The denominator JM_-+r(c)>0 on the cells below: if M_-=0 use c nonzero, so the first common shear multiplier is nonzero. This is a genuine two-field admissible trial, with the membrane adjusted to cancel total slip in the hard physical shear limit. The normal work is zero for finite or hard normal. For finite shear the same negative upper trial persists by monotonicity. General polynomial f in X=cos(qx) can have asymmetric nonnegative coefficients; no need for it to depend only on (X-c)^2. The exact expansion sin(theta)cos^j(theta)=sum_l [binom(j,l)-binom(j,l-1)]sin((j+1-2l)theta)/2^j gives all gap harmonics.

At target .4905 use N=24. For the center use the Stage 9 nonnegative degree-8 Bernstein weights in (X-c)^2/4. For the left end use
$$ f(X;c)=(X-c)^2 \sum_{i=0}^5 w_i\binom5i v^i(1-v)^{5-i},
\quad v=(1+X)/2,\quad
(w_0,\dots,w_5)=(67,90,85,231,50,1000)/1000,$$
and for the right end reverse the weights. The weights were selected using exploratory numerical trial optimization and then fixed as exact nonnegative rationals; no optimality of the trial is assumed. Positivity and the hard pin condition are exact for all x and y.

The following three full closed cosine intervals pass G12 with all Bernstein coefficients strictly negative in 85-digit interval arithmetic (one cell for each):
| excluded interval in c | trial | M_- (mm/N) | upper of largest Bernstein coefficient |
|---|---|---:|---:|
| [-1/64,1/64] | S21 | .00001 | -2.24867005e-7 |
| [15/16,1] | left | 0 | -1.26932967e-6 |
| [-1,-7/8] | right | .000032 | -1.28676920e-6 |

The first M_- follows from x>=450 on the cell and D14; the last from x>=800. The negative signs are controlled without rounding the free spectral root to 14 digits: compute a high precision candidate and bracket it by endpoints separated by 2e-65, then verify the two signs independently with outward interval arithmetic, using the unique first even transverse root theorem. Exact rational sine and Chebyshev coefficients and elementary hyperbolic integrals produce the polynomial; the high precision is needed to prevent interval inflation in the power-to-Bernstein transform.

Consequently, in the simultaneous large stiffness regime G11 the **entire set of true maximizers** is contained in
$$\boxed{
\frac L\pi\arccos(15/16)<x^*<\frac L\pi\arccos(1/64)
\quad\text{or}\quad
\frac L\pi\arccos(-1/64)<x^*<\frac L\pi\arccos(-7/8)
}\tag{G13}$$
for all |y|<=70. Display: approximately (113.13408,495.02621) or (504.97379,839.13875) mm. These broad intervals exclude the central strip and both ends, but neither identify the exact x nor constrain the transverse optimizer beyond its allowed range. G12 is a strict global trial-based exclusion at the target, not a point sample. The .490104 upper bound of E9 was restricted to k_sx<=1000; it must not be reused as an upper bound for the strong-shear regime. No new universal global stress upper bound for the double-hard regime is asserted.

## 8. Verification and unresolved tasks

The standalone [placement_transition.py](../verification/placement_transition.py) was executed locally in this turn using SymPy and mpmath.iv at 85 digits. All assertions of the final version passed, including spectral/contact margins, strict global comparisons, both exact integrated Green score witnesses, exact rational complementary membrane energy, and the three polynomial sign certificates. Earlier exploratory lower-precision/shorter trial polynomial computations did not pass the end interval tests; they are not relied on. The script uses previous Stage 12 normal-only location and root brackets/R_b<2, and the Stage 13 normal-only upper bound and S6, as explicit external premises; run both earlier interval scripts to independently reproduce them. Exploratory floating-point sampled-contact and polynomial optimizations were used for selecting witnesses/trial weights, not to claim actual continuum optimizing coordinates. They do not constitute a global contact solution. No full FEM, experimental calibration or independent peer review was performed.

The exact weak/intermediate finite wedge G5, one-target threshold equation G7, certified finite interval G8, stronger membrane bound, and double-hard exclusion G11–G13 are direct progress on the placement problem. The user has not specified calibrated physical stiffnesses or modified in-plane restraint; the reference choices remain. Exact general optimizer coordinates (especially moderate/large normal stiffness, zero-shear hard center, and both-hard case) and a complete finite normal/shear phase diagram remain open. No second connector has been introduced, and no finite elementary formula for arbitrary active contact is claimed.


**Stage 15 update:** [Discontinuous global transition](15_WEAK_TRANSITION_JUMP.md) proves exact transverse edge placement throughout the bounded-ratio weak regime, derives the uniform second-order edge price and location law, and proves a discontinuous first global departure for the reference for sufficiently small positive normal stiffness. The price minimum need not be attained at the midpoint. The large-stiffness attainable stress lower bound is improved to .49070 MPa; exact post-departure and double-hard optimizer coordinates remain open.
