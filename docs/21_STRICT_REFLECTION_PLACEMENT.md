# Stage 21 — Strict reflection selection and adaptive nonnegative-gap placement

The Stage 20 reference is unchanged: fully coincident two finite Kirchhoff–Love plates, L=1000, b=150, t1=1, t2=2 mm, E=200000 MPa, nu=.3, 5 mm clearances, 4x4 mm shear footprint, free longitudinal edges, simply supported transverse ends, unilateral frictionless contact, prescribed common axial prestress, one strictly interior normal spring/pin and the primary membrane restraints of Stage 4. Both physical shear components occur in the initial energy. Free relative transverse translation eliminates transverse slip for this single connector; axial shear remains, including its hard limit.

**Main result:** for every kn>=100000 and ksx>=500000 N/mm, including either or both hard limits, all global maximizing sites satisfy **180<x<395 mm, |y|<69 mm**. If |y|>=60, they must also have 230<x<325 mm. The entire remaining roller-side branch of Stage 20 is strictly excluded. No unique hard optimizer or y=0 optimum is proved. The weak first-jump interval (21,39.75) mm and coefficient bracket (20.1686,20.208) remain unchanged. The earlier attainable-stress witness >.523 MPa at (325,0) remains the premise, not a claimed maximum.

## 1. Strict shear increase above the normal ceiling

Let C_s be the bending/contact cone with the normal pin or finite normal penalty fixed at s. After membrane elimination use kappa=(1/ksx+M_x)^-1; the effective shear can also be varied independently. Define lambda_s(kappa) as the minimum normalized full two-field Rayleigh quotient on C_s. It is nondecreasing. In fact:
$$\boxed{\sigma_C<\lambda_s(\kappa_0)<\sigma_{\rm next},\quad
\kappa_1>\kappa_0\quad\Longrightarrow\quad
\lambda_s(\kappa_1)>\lambda_s(\kappa_0).}\tag{N1}$$
Here sigma_next is the next free two-field level, and the first thin carrier is simple. No inactive-contact or smooth contact boundary hypothesis is made. Proof: set the target sigma=lambda_s(kappa_0) and d=sigma-sigma0. On each signed carrier section W=epsilon e+h of M10, write the objective as f(h)+kappa ell(W)^2, where f is the positive-complement quadratic plus the finite normal spring, or its hard-normal constrained counterpart. The feasible section is convex and closed. At kappa0 both capacities are at least d. If either capacity at kappa1 were d, its attained minimizer h would also minimize at kappa0 with value d and ell(W)=0. The common first carrier with the same signed thin amplitude, Wc=(epsilon phi/sqrt(J),epsilon phi/sqrt(J)) in the reference normalization, is feasible on that section even at hard normal: its gap vanishes everywhere. Its free target work is strictly negative because sigma>sigma_C, and its normal work is zero. Consequently f(hc)<d=f(h). Along the segment from h to hc, convexity gives a strictly negative upper bound on the right derivative of f. The derivative of kappa0 ell^2 is zero at h since ell(W)=0. This contradicts minimality at kappa0. Thus both capacities strictly exceed d at kappa1. The zero-carrier subspace is positive. Attainment of the normalized critical minimum (coercivity and compactness) implies strict improvement of the critical stress. The one-negative-mode hypothesis is essential to this proof; N1 is not asserted above sigma_next.

## 2. Exact reflection comparison for the full coupled contact problem

Under longitudinal reflection s=(x,y) -> s'=(L-x,y), reflect both bending fields. The plate and geometric forms, the full nonnegative-gap cone and the normal observation are preserved, and the axial bending shear observation changes sign. Therefore the only reflected parameter in the condensed model is the membrane compliance. In particular M_x(s)<M_x(s') implies kappa(s)>kappa(s') for 0<ksx<=infinity. Hence
$$\boxed{M_x(s)<M_x(s'),\quad
\sigma_C<\lambda(s')<\sigma_{\rm next}
\quad\Longrightarrow\quad\lambda(s)>\lambda(s').}\tag{N2}$$
The strict conclusion follows from N1, not merely monotonicity of the Rayleigh minimum. The comparison preserves unilateral contact and the normal stiffness exactly. It is not a universal assertion that compliance is monotone in x or that the hinge side wins in all stiffness regimes.

## 3. Local Airy stress certificate, extendible analytically to all reflected sites

Use a local longitudinal coordinate X in [0,300], with connector centered at X=150, and transverse coordinate Y in [-75,75]. Let A be the longitudinal tail of the footprint density, g the normalized transverse patch indicator centered at y, and let
$$g_0(Y)=1/b+12yY/b^3,\quad f=g-g_0,\quad Z(y)=1/b+12y^2/b^3.$$
Write H(Y)=int_{-75}^Y (Y-t)f(t)dt and G=H'. Both H,G vanish at the transverse endpoints. For z=Y+75, k=12y/b^3, c=1/b-75k, d_+=(Y-y+2)_+, d_-=(Y-y-2)_+,
$$H=(d_+^2-d_-^2)/8-cz^2/2-kz^3/6,\qquad
G=(d_+-d_-)/4-cz-kz^2/2.$$
As in J1, put tau=diag(A g,0)+Airy(psi), with Airy(psi)=[[psi_YY,-psi_XY],[-psi_XY,psi_XX]]. Impose
$$\psi(0,Y)=-H(Y),\quad\psi_X(0,Y)=0;\quad
\psi(300,Y)=\psi_X(300,Y)=0;\quad
\psi=\psi_Y=0\text{ on }Y=\pm75.$$
Then the stress components (tau_XX,tau_XY) at the local left section are (g0,0), and the right traction is zero. Extend the stress to the full member by diag(g0,0) to the left of the local box and by zero to the right, with the local box starting at x-150. For 150<=x<=850 the box lies in the member. Normal tractions match across the two internal sections. The left axial traction does no virtual work under the axial hinge restraint; all free-edge tractions are zero. Thus the extended tensor is statically admissible, including its transverse stress and shear stress.

Since psi_X vanishes at the two local longitudinal sections and along the transverse edges, integration by parts gives int psi_XX psi_YY=int psi_XY^2 on the local box, even though psi has nonzero left trace. Let the dimensionless local complementary energy be
$$e_{\rm loc}(y)=\frac{150-2/3}{4}
+2\int A g(\psi_{YY}-\nu\psi_{XX})
+\int(\psi_{XX}^2+2\psi_{XY}^2+\psi_{YY}^2).$$
The extended complementary stress energy yields
$$\boxed{M_x(x,y)\le\alpha[(x-150)Z(y)+e_{\rm loc}(y)],\quad
\alpha=(t_1^{-1}+t_2^{-1})/E.}\tag{N3}$$
The actual solution is not assumed to be this stress trial. The local energy can be computed exactly by the J3 one-dimensional polynomial contractions with nonzero prescribed boundary coefficients.

For the reference, use local longitudinal cubic Hermite knots
0,20,40,60,80,100,115,125,135,140,145,148,150,152,155,160,165,175,185,200,220,250,280,300.
Define the fraction list F=(0,15,30,45,60,70,80,86,90,93,95,97,98,99,100)/100.
For a given y, transverse knots are -75+(73+y)F for F in this list, then y,y+2, then y+2+(73-y)(1-F) with F in reverse list excluding its first reversed member. Thus the patch edges are knots and all element lengths are a rational multiple of one of 73+y, 4, 73-y. For each of the ten y intervals [0,5],...,[45,50], choose rational free bicubic Hermite coefficients at the two endpoints by rounding a sparse floating solve to multiples of 10^-8. Interpolate the free coefficient vectors linearly across that interval; prescribe the left-boundary Hermite values and physical derivative degrees by the exact -H,-G at the moving knots, with psi_X=psi_XY=0 there. All other clamped boundary coefficients are zero.

The resulting psi is conforming and statically admissible for every y in the entire interval, not just at its endpoints. On an element mapped to [0,1]^2 its polynomial coefficients in y have degree at most four: H has degree at most four and G at most three at the moving knots; physical derivative Hermite degrees are multiplied by the corresponding affine element length. With the local X knots fixed, psi_XX has a polynomial numerator of degree <=4, psi_XY is divided by the transverse element length and psi_YY by its square. The integration Jacobian contributes one power of that length. Therefore after multiplication by D(y)=(73+y)^3(73-y)^3>0, the local energy is a polynomial of degree at most 15. The A g cross integrals occur only in the patch, where transverse element lengths are constant. The same degree bound holds for D times the difference between e_loc and any quadratic in y. This permits exact rational interpolation, not a sampled approximation: 16 distinct rational evaluations determine the whole polynomial, and its Bernstein coefficients on the interval can be computed exactly by divided differences and binomial conversion.

Use the M8 lower compliance (independently rechecked in this stage) at the reflected right site L-x, x in [160,374]. The difference of the lower right bound and N3, divided by alpha, is bounded below by T(y)-e_loc(y), where
$$T(y)=[.91(626-2/3)-224] Z(y)+.91(.53).$$
For each of the ten y cells verify every Bernstein coefficient of the degree-15 polynomial D(y)[T(y)-e_loc(y)-1/2] is positive. Exact rational checks succeeded on all ten cells using the actual conforming coefficient family. The smallest Bernstein coefficient on each cell divided by 73^6 has the following decimal displays (only exact rational signs are used):

| y cell | normalized minimum Bernstein coefficient |
|---|---:|
| 0–5 | .4643135 |
| 5–10 | .4784626 |
| 10–15 | .5169577 |
| 15–20 | .5711430 |
| 20–25 | .6277576 |
| 25–30 | .6714499 |
| 30–35 | .6651257 |
| 35–40 | .5995802 |
| 40–45 | .4947894 |
| 45–50 | .3636888 |

The first exploratory choice of a constant interior coefficient vector on [0,5] failed; linear interpolation of endpoint trial vectors is used in the final proof. Reflection in Y preserves the membrane form and support convention, so negative y is covered too. We have proved
$$\boxed{M_x(L-x,y)-M_x(x,y)>
\alpha/2=3.75\,10^{-6}\ {\rm mm/N}\quad
(160\le x\le374,\ |y|\le50).}\tag{N4}$$
This uses exact elementary polynomial energy, rational interpolation and Bernstein positivity. The sparse solve only chooses trial coefficients; it is not assumed exact. Neither a finite membrane PDE solution nor a finite element buckling solution is inferred.

## 4. A strict upper bound on every residual roller-side site

For N2 verify the one-negative-mode target hypothesis. Use the full coupled nonnegative pinned-gap trial L6–L7 at target .58 MPa, with N=40 common harmonics, the f3 and f5 gap families, and M8 with its .53 residual contribution. For every cell [i,i+1] contained in [626,840], compute the target coefficients exactly by the hyperbolic profile integrals. The first common coefficient is negative, the other 39 are positive, and the upper trial denominator is positive. At least one trial's first diagonal or determinant is strictly negative on each cell in 55-digit interval arithmetic. The bound uses y=0 in M8 and barPhi<=1, hence it holds for all allowed y and for any finite or hard physical stiffness:
$$\boxed{\lambda(x,y)<.58\ {\rm MPa}\qquad 626\le x\le840.}\tag{N5}$$
All 214 closed unit cells passed. The second-free-level lower bound of Stage 12 is min(4 sigma0, (D1/t1) min(4 c0 q^2,c0 q^2+2(1-nu)(pi/b)^2)), exceeding .6579 in the reference. Thus .58 is strictly below the second free level (the transverse term is much larger).

Suppose a global maximizer in the large-stiffness range of M7 lies in the remaining roller-side interval of M9. Then its critical stress is >.523>sigma_C by M7 and <.58<sigma_next by N5. M9 and the |y|>=50 exclusion imply 626<x<L arccos(-7/8)/pi<840, |y|<50. Its reflected site has 160<x'<374. By N4, the reflected site's effective shear is strictly larger for every physical ksx in the range, including infinity. N2 gives a strictly larger critical stress, a contradiction. Thus:
$$\boxed{\operatorname{argmax}_P\lambda\subset
\{(x,y):L\arccos(15/16)/\pi<x<395,\ |y|\le70\}}
\tag{N6}$$
for kn>=100000 and ksx>=500000, including either or both hard endpoints. This is a strict elimination of the entire remaining roller branch, not merely an existence theorem for a left optimizer. It uses the actual unilateral Rayleigh minimum in N1–N2.

## 5. Adaptive closed nonnegative pinned-gap family

To advance the remaining hinge-side localization, replace the two fixed gap shapes in L6 by the positive polynomial cone
$$g(X,Y)=\Phi(Y)\sin(qX)(\cos(qX)-c)^2
\sum_{j=0}^{p}w_j\binom pj v^j(1-v)^{p-j},\quad
v=(1+\cos(qX))/2,\quad c=\cos(qx),\quad w_j\ge0.$$
The gap is exactly nonnegative throughout the plate and zero at the normal pin for every site. Natural bending boundary conditions are not imposed on these variational upper trials; the essential end trace is zero. For p=6, only harmonics 1..9 enter the gap. The other common harmonics (through N=40 in the certificate) are eliminated as in L6. Let a_m(c,w) be the exact sine coefficients. They are quadratic polynomials in c, linear in w, with rational coefficients from the identity
$$\sin\theta\cos^k\theta=
\sum_{\ell=0}^{\lfloor k/2\rfloor}
2^{-k}[\binom{k}{\ell}-\binom{k}{\ell-1}]
\sin((k+1-2\ell)\theta).$$
For fixed sign v_c=+1 or -1 of the first common amplitude and gap amplitude 1, use the scalar target work
$$\boxed{Q(v_c,w)=C_1+2v_c h+p_g+
\frac{(v_c d+\ell)^2}{R+J M_L(x,y_a)}}\tag{N7}$$
where h,p_g,d,ell,R are the L6 coefficients for the chosen gap, and
$$M_L(x,y_a)=\alpha(1-\nu^2)[(x-h_x/3)(1/b+12y_a^2/b^3)+.53].$$
Use a transverse stratum |y|>=y_a and x>=100. N7 is a safe upper target work for every physical shear and normal stiffness because the exact positive denominator of L6 is at least the displayed one (barPhi<=1); the normal observation is zero. If Q<0 the actual stress is strictly below the target, with unilateral contact and both hard constraints respected. A zero gap vector is allowed and gives the common trial. For a fixed sign, the trial energy is a quadratic polynomial in w, so a finite constrained numerical search may choose coefficients; it does not have to find a global minimum for a valid negative-work certificate. Round chosen weights to nonnegative rational multiples of 10^-7. Recombine their exact polynomial coefficients in c before interval evaluation; then certify the strict scalar inequality on each closed x cell with 55-digit intervals. Bisect any failed cell, to depth at most six. Only fully covered intervals are claimed.

At .523 MPa, all of these interval covers succeeded:

| Minimum absolute y (mm) | New excluded x intervals (mm) |
|---:|---|
| 0 | [113,180] |
| 69 | [180,395] |
| 60 | [180,230], [325,395] |

The independent redundant y_a=70 cover on [180,395] also passed. The attempted y_a=68 cover failed on cells [272,273],...,[280,281] and is not asserted. An attempted y_a=65 cover on [180,250] failed on [249,250] and is not asserted. These failures mean only that the selected trials did not certify the proposed exclusion. They do not prove an optimizer in those cells. Combining with M7, N6 and earlier exclusions gives
$$\boxed{180<x^*<395,\quad |y^*|<69\ {\rm mm},\qquad
|y^*|\ge60\Longrightarrow230<x^*<325.}\tag{N8}$$
This is valid at every kn>=100000, ksx>=500000 and at the hard limits. No exact optimum stress or unique longitudinal or transverse optimizer follows. In particular (325,0) is still only a lower witness; the actual optimum can depend on both stiffnesses. The new exclusions are strict; endpoints are included in the certified suboptimal sets.

## 6. Reproduction, scope and remaining task

New scripts:
- verification/local_reflection_certificate.py: local Airy stress, moving transverse knots, exact rational energy and exact degree-15 Bernstein positivity on ten 5 mm transverse intervals.
- verification/roller_upper_certificate.py: independent repeat of M8's uniform residual lower bound, second-free-level check and all 214 roller upper cells at .58.
- verification/adaptive_gap_certificate.py: positive degree-six Bernstein weights, exact sine coefficient maps, interval scalar trial signs and adaptive cell covers.

The rational reflection cells were actually executed in several local runs, and all ten passed. The roller upper script and M8 checks were executed separately; residual minimum >.53584355836118. All claimed adaptive covers were executed, including the two separate y_a=60 intervals. The first constant-coefficient reflection attempt and the attempted y_a=68 and 65 extensions failed as described and are not used. The committed scripts reproduce the local routines; they have not been independently rerun from a fresh repository checkout as one combined regression. M7's .523 witness and the earlier end and transverse exclusions in M9/G13 are explicit previous premises. No new hard stress witness, weak-root uniqueness, exact weak jump coordinate, exact hard optimizer, universal finite elementary phase diagram, full active-contact numerical solution, physical calibration or independent peer review is claimed. The exact signed capacity and site sensitivity of Stage 20 and the two-sided recovery mechanism of Stage 5 remain available for the unresolved region. The present stage solves the strict longitudinal side selection, not the complete one-screw placement problem.
