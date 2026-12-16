# Stage 19 — Joint Bernstein placement certificates and a coupled trial above the normal ceiling

The reference and support convention are unchanged from Stage 18. The two fully coincident Kirchhoff–Love plates have L=1000, b=150, t1=1, t2=2 mm, E=200000 MPa, nu=.3, 5 mm clearance, and a 4x4 mm shear footprint. Keep unilateral frictionless contact and the one interior normal point spring. The original interface energy includes both shear components; free relative transverse translation eliminates the transverse slip for one connector under these supports. Axial shear is retained, including the hard physical limit through membrane condensation. No second connector.

New results: the weak first-jump site is strictly in 18.75<x<43.25 mm, y=+/-70 mm, and 20.14<B_min<20.21. The exact finite-small jump has distance 456.75<500-x<481.25 mm. In the large-normal/shear regime of K7, all sites in 437<=x<=570 are suboptimal, including both hard limits. The unique interior jump and the exact hard maximizing site are not determined.

## 1. Joint Bernstein certificate, retaining cancellation between bending and membrane work

Use K1–K3 and I3. Fix a longitudinal cell [l,h] at y=y_b, with midpoint m and length d=h-l, not crossing a footprint/knot event. For one rational primal displacement trial w, denote the three Bernstein coefficients of the membrane compliance lower polynomial by
$$p_i=\alpha(1-\nu^2)(2\beta_i-w^TAw),\quad i=0,1,2.$$
Here the beta_i are the load-work coefficients of K3. Thus M(x)>=sum p_i B_i^2((x-l)/d), even if some p_i are negative. Unlike K4, do not take the minimum of the membrane coefficients separately. The tangent line of the bending polynomial has degree-elevated quadratic Bernstein coefficients
$$b_i=\mathcal B_N^{bend}(m)+(i-1)d(\mathcal B_N^{bend})'(m)/2.$$
Since the curvature bound D_N is uniform, and the omitted PSD Gram numerator bounds the bending tail below by -T_n/v, we obtain the sharper closed full-cell certificate
$$\boxed{\inf_{[l,h]}\mathcal B\ge
\min_{i=0,1,2}(b_i+r_0p_i)-D_Nd^2/8-T_n/\cos^2(qh).}\tag{L1}$$
It is valid on the left half, away from the midpoint. This retains the opposite signed slopes of the two contributions rather than subtracting their separate variation allowances. The inequality is a consequence of Bernstein positivity and Taylor's theorem, not sampling. It dominates the separate K4 comparison, because min of sums is at least the sum of separate minima. In the actual reference phase the membrane compliance increases while the bending contribution decreases, making this refinement useful.

A further exact algebraic option is to use the whole quadratic load vector f(x), rather than a single trial w. On the cell write f(x)=sum f_i B_i^2(t), and choose arbitrary coefficient vectors w_i with the same basis. For w(x)=sum w_i B_i^2(t), the polynomial 2 f(x)^T w(x)-w(x)^T A w(x) has degree at most four, with Bernstein coefficients
$$\boxed{p_k^{(4)}=\alpha(1-\nu^2)
\sum_{i+j=k}\frac{\binom2i\binom2j}{\binom4k}
(2 f_i^T w_j-w_i^T A w_j).}\tag{L2}$$
The degree-elevated bending tangent line has coefficients B_N(m)+(k/4-1/2)d B_N'(m). Their sums with r0 p_k^(4) give L1 with five coefficients. Choosing w_i=A^-1 f_i gives the exact finite-space optimum at every x (linearity of the inverse), without a separate solve at every site. Rational approximate w_i are also valid, with exact rational polynomial work. L2 is derived here but not used in the numerical localization below.

## 2. New reference first-jump location

At (30,70) choose the J1–J3 statically admissible Airy stress on longitudinal knots
0,2,4,6,9,12,16,20,24,28,32,36,40,45,50,60,75,95,120,160,220,300,450,700,1000
and transverse knots
-75,-65,-55,-45,-35,-25,-15,-5,5,15,25,35,45,50,55,59,62,64,66,67,68,69,70,71,72,73,74,75.
The piecewise bicubic Hermite coefficient matrix is chosen by a floating linear solve and rounded to multiples of 10^-9. The final complementary work is calculated with exact rational arithmetic by tensor contractions, not by floating integration. It is 1.4789228475796965 in decimal display, strictly below 1.479. Hence
$$M_x(30,70)<.0000075(1.479)\ {\rm mm/N}.$$
With the exact 512-mode regular Green coefficients and the positive-tail upper bound of J7, the upper comparison is enclosed in [20.20850812084032,20.20855645605440]. Thus
$$\boxed{\mathcal B(30)<20.21.}\tag{L3}$$
This is an upper comparison, not an enclosure of the true B(30).

Use the same 7568-coordinate two-component membrane trial space of K1, exact rational energy with coefficients rounded to 10^-7, and N=512 interval bending coefficients with 55 digits. The joint L1 comparison on quarter-mm cells gives:
* all cells in [13,17] and [53,70] strictly above 20.21; their minimum lower comparisons display 20.24198318 and 20.32128148;
* in [17,53], the only cells not passing the 20.21 exclusion are the contiguous cells with left endpoints 18.75,19,...,43 (step .25). All other cells pass. All cells in [17,53] have lower comparisons greater than 20.14 (minimum display 20.14031120).

Earlier K5/J8 strict exclusions outside [13,70] exceed 20.30 (using the J7 witness and K4 etc.). It follows from L3 and the new interval inequalities that
$$\boxed{20.14<\mathcal B_{\min}<20.21,\qquad
\arg\min\mathcal B\subset(18.75,43.25).}\tag{L4}$$
The boundary points of this open interval belong to excluded closed cells. The midpoint still ties at the first transition. By H2 and the uniform H5 expansion, the strict separation from the compact excluded set transfers to all sufficiently small positive n, possibly after decreasing its existential cutoff:
$$\boxed{18.75<x^*_{\rm jump}<43.25,\quad y^*_{\rm jump}=\pm70,\quad
456.75<500-x^*_{\rm jump}<481.25\ {\rm mm}.}\tag{L5}$$
The coefficient law H6 now has the bracket L4, not a finite-n error interval. No uniqueness or exact x=30 is claimed. The 98 unexcluded quarter-mm cells are not asserted to contain optima individually. Floating exploratory samples suggested a minimum near 30, but are not used in the proof. I8 still controls the direction of later limiting movement, and I10 gives the eventual exact corner.

## 3. Coupled nonnegative-gap trial *above* the normal compatibility ceiling

The common-field K8 trial is useful, but it does not exploit relative bending. E7 exploits relative bending below sigma_C, yet its elimination of the first common amplitude is invalid above sigma_C. Here retain that amplitude and eliminate only positive common harmonics.

For a fixed target sigma and connector center (x,y), use phi_m=sin(mqX)Phi(Y), q=pi/L. In the reference t1=1 write the normalized thin and thick harmonic coefficients
$$ A_m=m^2(\tau_m-\sigma),\quad B_m=2m^2(4\tau_m-\sigma),\quad C_m=A_m+B_m.$$
Assume C_m>0 for 2<=m<=N, with no restriction on the sign of C_1. Let a_m be sine coefficients of any of the nonnegative pinned gap polynomials of E7, with zeros appended to N. The actual gap is b sum a_m phi_m with b>=0, so g>=0 everywhere and g(x,y)=0. The coefficient b here is a trial amplitude, not plate width. In harmonic 1 use w1 amplitude v+b a_1, w2 amplitude v. In higher harmonics use w1 amplitude B_m b a_m/C_m+v_m, w2 amplitude -A_m b a_m/C_m+v_m.

Define, with L_m=mq sinc(mqh_x) cos(mqx),
$$p=A_1a_1^2+\sum_{m\ge2}\frac{A_mB_m}{C_m}a_m^2,\quad h=A_1a_1,\quad
d=\frac{t_1+t_2}{2}L_1,$$
$$\ell=\frac{t_1}{2}a_1 L_1+\sum_{m\ge2}\frac{t_1B_m-t_2A_m}{2C_m}a_m L_m,\quad
R=\sum_{m\ge2}\frac{[(t_1+t_2)L_m/2]^2}{C_m}.$$
The plate target work divided by J is exactly C_1 v^2+2h vb+p b^2+sum C_m v_m^2. The axial bending observation is barPhi(y)[dv+ell b+sum (t1+t2)L_m v_m/2]. The original physical shear is condensed exactly as in Stage 4. Minimizing over all positive common amplitudes v_m yields the two-by-two form
$$\boxed{
Q(v,b)=
\begin{pmatrix}v&b\end{pmatrix}
\left[
\begin{pmatrix}C_1&h\\h&p\end{pmatrix}
+\frac{1}{R+J(1/k_{sx}+M_x)/\bar\Phi(y)^2}
\begin{pmatrix}d^2&d\ell\\d\ell&\ell^2\end{pmatrix}
\right]\begin{pmatrix}v\\b\end{pmatrix}.}\tag{L6}$$
This is the exact Schur complement of a positive block of the finite trial energy; the first common coefficient is never inverted. For k_sx=0 the update vanishes. For hard physical shear set 1/k_sx=0; the positive membrane compliance and the reconstructed membrane field enforce total zero slip. The trial normal gap vanishes at the pin, so any finite or infinite normal stiffness is allowed. All plate gap inequalities are satisfied. If the symmetric matrix in L6 has a negative direction, reverse the sign of both amplitudes if necessary so b>=0. This preserves the negative work and proves the *actual* first stress is below the target, whether or not its own contact is active. The negative direction is nonzero in bending because the gap polynomial is nonzero and the common first carrier is independent of it.

The determinant can be tested without forming an ill-conditioned update:
$$\boxed{\det Q_{\rm mat}
=C_1p-h^2+\frac{C_1\ell^2+p d^2-2h d\ell}
{R+J(1/k_{sx}+M_x)/\bar\Phi(y)^2}.}\tag{L7}$$
For a safe site upper test replace the positive denominator by R+J M_L(x,0). This increases the rank-one update in Loewner order because M_x>=M_L(x,0) and barPhi<=1. Thus a negative direction of this upper matrix suffices even at hard shear and for all y. In particular either its first diagonal or its determinant strictly negative proves exclusion. A general unequal-thickness version uses the actual normalized harmonic coefficients and the appropriate J; no division by C_1 is needed. The test is sufficient, not necessary, and is not the full true obstacle eigenproblem.

## 4. New full-width central exclusion in the hard regime

Take sigma=.503 MPa, N=19, the exact hyperbolic profile integral of K9, and the two elementary gaps f3 and f5 of E7:
$$a^{(3)}=(c^2+1/4,-c,1/4),$$
$$a^{(5)}=(7/32+5c^2/8-c^4/4,\ c(-3/4+c^2/2),\
13/64-3c^2/8,\ c/8,-1/64),\quad c=\cos(qx).$$
For each unit-mm cell [i,i+1] contained in [437,570], use interval trigonometric evaluations and interval arithmetic of L6–L7. The denominator is verified positive, C_1<0 and all other C_m>0. For every cell at least one of the two matrices has first diagonal or determinant strictly negative (using M_L(x,0)=alpha(1-nu^2)(x-h_x/3)/b). A complete 133-cell recheck with these assertions passed. Hence every site of the full-width strip has true first stress below .503 MPa for every normal and axial shear stiffness. Combining with the previous K7 lower witness, which holds for n>=100000 and k_sx>=500000, gives
$$\boxed{x^*\notin[437,570]\ {\rm mm}
\quad(n\ge100000,\ k_{sx}\ge500000),}\tag{L8}$$
including both hard limits. This improves the unconditional K9 strip [454,546] by 41 mm in total, and the exclusion is asymmetric because the membrane support distinguishes the two ends. This is not a claim that the hinge-side site is always optimal in this large-stiffness regime. Previous end exclusions and the transverse-dependent K9 exclusions may be intersected with L8. The comparison site (410,0) remains only a witness. No new higher stress witness than K7 is asserted.

## 5. A posteriori compliance derivative certificate for exact location recovery

Write a=dimensionless coercive membrane bilinear form of K1 on the quotient, U_s its exact Riesz representer of F_s, and C=alpha(1-nu^2). The exact compliance is M=C a(U_s,U_s). For any primal displacement w and any statically admissible stress upper bound M_U, set M_L=C(2F_s(w)-a(w,w)). Square completion gives
$$M-M_L=C\|U_s-w\|_a^2\le M_U-M_L.$$
The translated axial footprint is C1 as a functional on H1: its derivative is the averaged weak axial derivative, since it is an integral of a translation of the displacement and the translated indicator is continuous in L2. Thus M_x'=2 C F_s'(U_s). By completion of the normal strains, a(w,w)>=(1-nu^2) int u_X^2, so the dual norm of F_s' is at most [4 h_x h_y(1-nu^2)]^-1/2. Therefore
$$\boxed{|M_x'-2 C F_s'(w)|\le 2\sqrt{\alpha/(4h_x h_y)}\sqrt{M_U-M_L}.}\tag{L9}$$
The prime means derivative with respect to the longitudinal site coordinate, not the physical membrane coordinate. The inequality is fully a posteriori: any certified primal/dual pair bounds the derivative even when the trial w was selected by a floating solve. It does not require differentiating the selected trial coefficients.

On any compact longitudinal interval away from the midpoint, the exact B' is the derivative of H3 (using convergent derivative tails of I10) plus r0 M_x'. Combining L9 with the bending derivative enclosure gives a direct test for excluding stationary points. Since the new jump interval is strictly interior, all its minimizers satisfy B'=0. Certified strict signs can reduce the location interval independently of value comparisons. Uniqueness would require a further strict monotonicity/curvature or equivalent global certificate; L9 alone does not establish it. L9 is an analytical result; no numerical derivative exclusion or uniqueness claim is made in this stage.

## 6. Reproduction and limits

The deposited verification/joint_placement_certificates.py combines the exact rational Airy candidate, Stage 18 two-component primal work with three Bernstein coefficients, 512-mode interval bending coefficients, and above-ceiling 19-mode two-amplitude check. Equivalent local scripts were executed separately: the rational Airy witness at x=30; all quarter-mm cells in [13,70] with L1; and a complete 133-cell recheck of L8 with a positive denominator assertion. The initial proposed upper threshold 20.185 did not pass; 20.21 is the checked bound. The script reuses the Stage 18 kernels and is not rerun as one file after assembly. K7 and previous strict exclusions remain explicit premises. No physical validation, exact jump coordinate, exact double-hard optimum, numerical small-n cutoff, or finite elementary general solution has been obtained. The all-stiffness convergent mechanism in Stage 5 is not equivalent to a finite elementary coordinate formula. 


**Stage 20 update:** [Analytic stationary sites and hard placement](20_STATIONARY_AND_HARD_PLACEMENT.md) proves analyticity and finite stationary-root reduction of the weak transition objective, exact compliance curvature, signed full-contact capacity and site directional derivative. New certified first-jump interval (21,39.75) mm and coefficient bracket (20.1686,20.208); stronger .523 MPa witness at (325,0) and central exclusion [395,626] with wider transverse strata. Exact unique jump and hard optimizer remain open.
