# Stage 17 — Interior first-jump localization and crossing the normal compatibility ceiling

Retain the finite two fully overlapping rectangular Kirchhoff–Love plates, simply supported transverse ends, free longitudinal edges, prescribed common axial stress, unilateral contact, one strictly interior normal point spring, averaged rectangular shear observation, and Stage 4 primary membrane restraints. The physical transverse shear is eliminated by free relative transverse translation, not deleted from the starting energy. Axial shear remains. Reference L=1000, b=150, t1=1, t2=2 mm, E=200000 MPa, nu=.3, clearances 5 mm, footprint 4x4 mm.

The two new placement results are:

* At the sufficiently weak first departure of the reference, all new off-midpoint maximizing sites have **8<x<110 mm, y=+/-70 mm**. The jump is strictly between 390 and 492 mm, so the first jump is not directly to the clearance corner. The exact second-order coefficient satisfies **19.4<B_min<20.30**, using the Stage 16 lower bound. These are strict continuum location comparisons; the sufficiently-small positive normal stiffness threshold is still existential.
* For n>=100000 and physical axial shear >=500000 N/mm, including either or both infinite limits, the first coupled buckling stress at (410,0) is **strictly above .500 MPa**, which exceeds the common normal compatibility ceiling .4947039227323 MPa. Every optimizing site lies outside the entire strip 467<=x<=533 mm, for all permitted y. The normal-only common ceiling is not a coupled normal/shear ceiling. The witness is not claimed to be the optimal site.

## 1. Closed complementary-energy Airy certificate, with both membrane components

Let X,Y be membrane coordinates. For the unit axial average load let A(X) be the tail of the normalized longitudinal footprint indicator and g(Y) its normalized transverse indicator (as in G9). The elementary stress
$$\tau^b=\operatorname{diag}(A g,0)$$
satisfies weak equilibrium with the required load, zero traction on the free edges and on the roller, zero transverse traction at the hinge, and the axial hinge reaction does no virtual work. This gives D14's complementary upper bound.

A much sharper stress trial is obtained from any Airy potential psi in H2:
$$
\boxed{\tau=\tau^b+
\begin{pmatrix}\psi_{YY}&-\psi_{XY}\\-\psi_{XY}&\psi_{XX}\end{pmatrix}.}\tag{J1}
$$
Require psi=psi_Y=0 on the two transverse edges, psi=psi_X=0 at the roller, and psi_X=0 on the hinge. The Airy correction is divergence free in distributions, and the specified traces imply zero free-edge tractions and zero hinge transverse traction in the weak virtual-work identity. This can be seen by two integrations by parts, first for smooth functions and then by H2 density, or directly for the C1 piecewise polynomial functions below. No axial traction constraint is imposed at the hinge. Both actual membrane displacement components are still free in the original problem, so this stress is statically admissible for the full membrane problem, not for a restricted axial displacement model.

Put alpha=(t1^{-1}+t2^{-1})/E. By the complementary-energy principle,
$$
M_x\le\alpha\int[\tau_{XX}^2+\tau_{YY}^2-2\nu\tau_{XX}\tau_{YY}+2(1+\nu)\tau_{XY}^2].
$$
For the boundary conditions of J1, int psi_XX psi_YY=int psi_XY^2: the boundary terms vanish since psi_X=0 at the longitudinal ends and psi_X=0 along the transverse edges. Thus the expression is exactly
$$
\boxed{M_x\le\alpha\left[
F_0+2\int A g(\psi_{YY}-\nu\psi_{XX})
+\int(\psi_{XX}^2+2\psi_{XY}^2+\psi_{YY}^2)
\right],\quad F_0=(x-h_x/3)/(2h_y).}\tag{J2}
$$
No stress singularity near the footprint is assumed. J2 is valid for any allowed site, and its proof retains the Poisson coupling and shear stress.

For an explicit finite family psi=sum c_ij P_i(X)Q_j(Y) with the stated boundary conditions, define the one-dimensional Gram matrices K_X^(d)=(int P_i^(d)P_j^(d)), K_Y^(d) similarly (d=0,1,2), and load vectors f_X^(d)=(int A P_i^(d)), f_Y^(d)=(int g Q_j^(d)). Then
$$
\begin{split}
K&=K_X^{(0)}\otimes K_Y^{(2)}
+K_X^{(2)}\otimes K_Y^{(0)}
+2K_X^{(1)}\otimes K_Y^{(1)},\\
f&=f_X^{(0)}\otimes f_Y^{(2)}
-\nu f_X^{(2)}\otimes f_Y^{(0)},\\
\boxed{M_x\le\alpha(F_0-f^T K^{-1}f).}\tag{J3}
\end{split}
$$
K is positive definite on independent conforming basis functions (zero Hessian implies an affine function, excluded by the boundary traces). Completing the square proves J3. More generally the rational trial c gives the exact upper bound alpha(F_0+2f^T c+c^T Kc), even if c is far from the finite optimum. J3 can be expressed with determinants of finite matrices. It is a closed analytical upper certificate, not an assertion that a finite family solves the membrane PDE exactly.

For the explicit reference certificates use the tensor products of C1 piecewise cubic Hermite polynomials. On an interval [a,b], with h=b-a, z=(X-a)/h, the four value/derivative basis polynomials are
$$1-3z^2+2z^3,\quad h(z-2z^2+z^3),\quad 3z^2-2z^3,\quad h(-z^2+z^3).$$
Delete the hinge derivative degree of freedom and both value/derivative degrees of freedom at the right endpoint of the longitudinal support. Extend by zero beyond this right endpoint, which is permitted to lie strictly before L. Delete both degrees at each transverse boundary. All integrals in J3 are exact polynomial integrals because the knot lists include the patch endpoints. In the reference calculations an ordinary floating-point solve chooses candidate coefficients, rounded to multiples of 10^-9; the energy is subsequently evaluated **exactly with rational arithmetic**. The proof of the bound depends only on the final rational energy inequality, not on floating-point convergence or accuracy of the candidate solve. These are explicit piecewise polynomial stress witnesses, not a finite element buckling solution.

### Reference exact rational upper checks

At (20,70) use longitudinal knots
0,3,8,13,18,22,27,35,50,75,110,170,250,400,
and transverse knots
-75,-60,-40,-20,0,20,40,50,60,64,68,72,75.
The exact rational energy inside the brackets of J2 has decimal display 1.1735253442044742 and is strictly less than 1.174. Hence
$$\boxed{M_x(20,70)<.0000075(1.174)=.000008805\ {\rm mm/N}.}\tag{J4}$$
At (410,0) use longitudinal knots
0,40,100,160,220,280,330,360,380,390,400,408,412,420,430,450,480,520,600,800,
and transverse knots
-75,-60,-40,-20,-10,-5,-2,2,5,10,20,40,60,75.
The exact rational energy has decimal display 3.554037575075513 and is strictly less than 3.555, giving
$$\boxed{M_x(410,0)<.0000266625\ {\rm mm/N}.}\tag{J5}$$
This reduces the previous G10 upper bound .000068441132567... by more than 61 percent. Neither number is claimed to be the exact compliance. The stated decimal inequalities, not the displayed approximations to the energy, are the checked certificates.

## 2. Further analytical lower compliance with coupled displacement tests

The following general improvement of I2 is independent of the numerical certificates in §§3–4, which use I2 itself. It retains the second displacement component in each residual mode.

Use the orthogonal complementary stress decomposition tau=tau0+(tau-tau0) of Stage 16 and g0, f=g-g0, Z=1/b+12y^2/b^3. Let g0_j and f_j denote the cosine coefficients in the orthonormal basis h_j=sqrt(2/b)cos(k_j(Y+b/2)), j>=1. Define U_j as the scalar solution
$$-U_j''+\lambda_j^2 U_j=\chi_x,\quad U_j(0)=0,\quad U_j'(L)=0,$$
with lambda_j=k_j sqrt((1-nu)/2); it is exactly the mixed scalar Green convolution of I1. Write H_j=G_lambda_j(x)=int chi_x U_j, B_j=int U_j^2=-partial_lambda G_lambda_j/(2lambda_j), and P_j=int (U_j')^2=H_j-lambda_j^2 B_j. The derivative identity follows by differentiating the inverse of the positive scalar operator, and can be evaluated by differentiating the elementary formula I1. Put c_s=(1-nu)/2 and
$$
Q_j=P_j+\frac{c_s}{k_j^2}(\lambda_j^4 B_j-2\lambda_j^2 H_j+1/(2h_x)),
\qquad T_j=(1+\nu)P_j/2 .
$$
Use the two admissible displacement tests (U_j h_j,0) and (0,U_j' sqrt(2/b)sin(k_j(Y+b/2))/k_j). The latter is permitted at the hinge because its transverse displacement is not restrained. In strain-energy units E/(1-nu^2), their Gram matrix is [[H_j,T_j],[T_j,Q_j]]. This follows by differentiating the cosine and sine, integrating int U_j U_j''=-P_j, and using U_j''=lambda_j^2 U_j-chi_x. Their residual work vector is (f_j H_j,-nu g0_j H_j): the second entry follows by subtracting tau0_YY=nu A g0 and int A U_j'=int chi_x U_j. The matrix is positive definite by independence and positive elastic energy. Different j are mutually orthogonal for the strain form.

Completing the two-dimensional squares therefore gives the closed lower certificate
$$
\boxed{M_x\ge\alpha(1-\nu^2)\left[(x-h_x/3)Z+
\sum_{j=1}^J\left(f_j^2 H_j+
\frac{(-\nu g_{0j}H_j-f_j T_j)^2}{Q_j-T_j^2/H_j}\right)\right].}\tag{J6}
$$
It is at least I2, and all coefficients are elementary finite expressions involving I1 and its derivative. This is a strict improvement unless the additional residual work vanishes for every included mode. This analytical derivation has not been separately interval-tested or used for the location exclusion below. No exact full membrane displacement solution is inferred.

## 3. Interior first-jump location

Keep the exact transition coefficient B(x) of H3, its nonsingular Fourier representation I3, and the previous Stage 16 location theorem and lower bound B_min>19.4. At (20,70) combine J4 with the 512-mode regular positive-complement Fourier calculation at sigma0. The auxiliary first thin harmonic stress .16491130757744 and its Loewner pole-removal bound are unchanged. For x away from midpoint, the upper omitted bending tail is
$$\frac{u T_n+2\sqrt{r_0}\sin(qx)\cos(qx)T_b+r_0 v T_s}{v}$$
on the left half, where T_b=sum_i sqrt(T_{n,i}T_{s,i}) and u=sin^2(qx), v=cos^2(qx); the omitted negative midpoint diagonal is safely discarded. Outward 55-digit interval arithmetic gives the upper comparison in [20.26946442945,20.26951296648] (this encloses the computed upper comparison, not B itself). In particular
$$\boxed{\mathcal B(20)<20.30.}\tag{J7}$$
Apply I5 with 128 membrane residual modes. For the two new excluded regions the verified strict lower bounds on the entire intervals are:
| excluded x interval (mm) | bending modes | cell width (mm) | lower bound for B |
|---|---:|---:|---:|
| [5,8] | 512 | 1/16 | 20.31379549 |
| [110,125] | 256 | 1/4 | 20.41099939 |
| [125,150] | 256 | 1/2 | 20.55132254 |
| [150,215] | 256 | 1 | 20.77833000 |

These comparisons use the absolute Fourier derivative bound L_N and the exact monotonicity of I2, with the point tail allowance T_n/v evaluated at the right endpoint of each interval. Every cell sign is strict in interval arithmetic. The previous Stage 16 exclusion of [215,995] remains valid (its lower comparisons exceed 22.773). Therefore
$$\boxed{19.4<\mathcal B_{\min}<20.30,\qquad \operatorname{argmin}\mathcal B\subset (8,110).}\tag{J8}$$
For sufficiently small positive n, uniform H5, H2, and the strict separation of B(20) from all the excluded intervals imply the identical strict location bound for every new off-midpoint optimizer at the first exact finite-stiffness transition:
$$\boxed{8<x^*_{\rm jump}<110,\quad y^*_{\rm jump}=\pm70,\quad390<500-x^*_{\rm jump}<492\ {\rm mm}.}\tag{J9}$$
The mid-edge sites themselves also maximize at the threshold. As in Stage 16 the new location interval holds immediately above departure for a nonzero shear interval at each sufficiently small n. In particular the exact first jump is NOT to the clearance corner. The location interval shrinks from 210 to 102 mm, a reduction of about 51.4 percent. The exact asymptotic coefficient in H6 remains bracketed, not explicitly evaluated, and no finite-n error estimate follows without quantifying the remainder. The precise x within the interval and a numerical upper cutoff on n are not proved.

The phase envelope I8 now yields x<110 for all limiting second-order maximizing sites with delta>B_min. It does not give a universal lower bound x>8 after departure, since the eventual corner is x=5. Nor does it establish monotonicity of the exact finite-stiffness optimizer beyond the stated second-order limit. The earlier exact corner sufficient regime I10 and exact finite mid-edge regions are unchanged.

## 4. Crossing the normal-only compatibility ceiling at large normal and shear stiffness

The exact full two-field complement comparison D3 remains valid at targets above sigma_C provided the target stays below the second free level. It does not eliminate the common displacement by dividing by its target stiffness. This distinction is crucial: reduced-gap formulations that require a positive common block, e.g. F1 or E7, cannot be continued above sigma_C.

For the reference the certified lower second free level exceeds .6579 MPa, and .500 MPa is strictly between sigma0 and that level. Set sigma=.500, n=100000, k_sx=500000, site (410,0). Use the correct carrier Phi(0)=(1+beta)/den and the averaged Phi from the exact profile. Evaluate the regular D3 Gram matrix using the Stage 14 transverse Green integrals, subtract the first negative pole by adding bb^T/(sigma-sigma0), and use the positive tail enclosures with .500 (not sigma_C) in the factors beta_i*. At N=256, use J5 as the membrane upper compliance. The D4 score minus sigma-sigma0 has interval lower/upper comparison [0.00930784607914,0.01044330746907] MPa. In particular the bilateral form is strictly stable at the target, hence the unilateral coupled form is also strictly stable. The same comparison holds for every larger stiffness and the hard limits, by monotonicity of the original energy and admissible constraints. Thus
$$\boxed{
\sigma_{\rm ns}(410,0)>.500\ {\rm MPa},\quad
\max_P\sigma_{\rm ns}>\sigma_C=.4947039227323\ldots
\quad (n\ge100000,\ k_{sx}\ge500000).
}\tag{J10}$$
This is a rigorous witness that axial shear can raise the first buckling stress above the compatibility ceiling of the normal-only problem. It is not a claim that .500 is the optimal stress, or that (410,0) is the global optimal position.

A new global exclusion follows using the common first carrier as an admissible trial: w1=w2=phi, with the exact optimal membrane adjustment (S2), so g=0 identically. This satisfies every normal constraint even when hard. Its stress is
$$
\sigma_{\rm trial}=\sigma_C+
\frac{(t_1+t_2)q^2\operatorname{sinc}^2(qh_x)\bar\Phi(y)^2\cos^2(qx)}
{4\int_\Omega \phi_x^2\,[1/k_{sx}+M_x(x,y)]}.
$$
Here sigma_C is the common-field stress and the integral has no thickness multiplier (in reference t1=1, it equals J). This is an upper bound for all physical normal stiffness, and the shear denominator remains valid at hard shear by solving the exact membrane slip constraint. For k_sx=0 the second term is zero. Since barPhi<=1 and H1 bounds M below independently of y by alpha(1-nu^2)(x-hx/3)/b, a closed central-strip upper bound for any x in [x_a,L-x_a] is
$$
\boxed{\sigma_{\rm ns}\le\sigma_C+
\frac{(t_1+t_2)q^2\operatorname{sinc}^2(qh_x)\cos^2(q x_a)}
{4\int_\Omega\phi_x^2\,\alpha(1-\nu^2)(x_a-h_x/3)/b}.}\tag{J11}
$$
At x_a=467 mm, the right side is enclosed in [0.4998056174405059,0.4998056174405065] MPa, strictly below .500. Combined with J10:
$$\boxed{x^*\notin[467,533]\ {\rm mm}\quad(n\ge100000,\ k_{sx}\ge500000).}\tag{J12}$$
This is a 66-mm-wide excluded central strip for every permitted transverse coordinate, including both infinite stiffnesses. Combining it with the Stage 14 end exclusions G13 (valid at the lower target .4905, hence still excluded) gives the exact remaining longitudinal intervals
$$
\frac L\pi\arccos(15/16)<x^*<467
\quad\text{or}\quad
533<x^*<\frac L\pi\arccos(-7/8).
$$
The transverse coordinate in this large-stiffness regime remains unresolved. These are upper-trial and lower-witness comparisons with actual contact retained, not a full contact solution. In particular J10 establishes that a global theory stopping at sigma_C cannot solve this regime.

## 5. Verification and scope

The new script [interior_jump_and_ceiling.py](../verification/interior_jump_and_ceiling.py) reuses the exact integrated Green routines of Stage 16; it also evaluates the two rational Airy energies. Equivalent local code was executed: the two rational inequalities, B(20) upper comparison and [5,8] exclusion with N=512, the three further intervals with N=256, the .500 MPa witness with N=256 and the .49980562 strip upper comparison all passed. An initial 256-mode B(20) upper attempt was too loose; the 512-mode check is used. An initial above-ceiling exploration had an incorrect center carrier factor, corrected to (1+beta)/den in the final .500 calculation. The deposited combined script organizes these successful individual checks; it was not rerun as a single file in this turn. The previous Stage 16 global localization and Stage 14 end exclusions are explicit premises, not rerun by this script. J6 is an additional analytical lower bound not used in the numerical proof.

No exact first-jump x inside (8,110), exact general moderate or double-hard optimal coordinate, explicit small-n cutoff, finite elementary all-stiffness phase diagram, full active-contact computation, FE buckling analysis, physical calibration or independent peer review has been completed. All previous exact finite-small coordinates remain as stated. The aim remains one connector, and the geometric parameters, support convention and footprint remain the research reference choices, not a calibrated commercial screw. The new results directly narrow actual location candidates and expose the necessity of the full two-field spectral comparison above the normal ceiling.


**Stage 18 update:** [Cellwise and above-ceiling placement](18_CELLWISE_AND_ABOVE_CEILING.md) proves additional weak first-jump exclusions, giving 13<x<70 mm, and a coupled stress witness >.503 MPa. A two-harmonic common-field trial gives a wider central exclusion dependent on both coordinates, valid even at hard normal and shear. Exact jump and hard optimizer coordinates remain open.
