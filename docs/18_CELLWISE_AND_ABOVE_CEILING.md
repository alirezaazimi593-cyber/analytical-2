# Stage 18 — Cellwise two-component membrane certificates and above-ceiling placement

The reference model and all physical parameters of Stage 17 are unchanged: two finite fully overlapping Kirchhoff–Love plates, simply supported ends, free longitudinal edges, common prescribed axial prestress, unilateral contact, one strictly interior normal point spring, 4x4 mm averaged shear footprint, and primary membrane restraints. L=1000, b=150, t1=1, t2=2 mm, E=200000 MPa, nu=.3, 5 mm clearances. The original energy includes normal and both shear components; the transverse one condenses out through the free relative transverse translation, while axial shear remains. No second screw.

**Results:** At the first sufficiently weak global departure, every new off-midpoint maximizing site lies in 13<x<70 mm, y=+/-70 mm. Thus the jump exceeds 430 mm and is less than 487 mm. This uses the previous strict Stage 17 certificate, not a numerical minimizer. For n>=100000 and physical axial shear>=500000 N/mm, including both infinite limits, the actual first stress at (410,0) exceeds .503 MPa. A new common-field two-harmonic trial excludes the full strip 454<=x<=546 for every y and wider strips for sites closer to the free longitudinal edges. The exact maximizing interior jump and hard-regime coordinates are still unresolved.

## 1. Primal two-component membrane compliance lower bound on an entire site cell

Use the unit-thickness dimensionless plane stress strain form
$$
\mathfrak a(u,v)=\int_\Omega[u_X^2+v_Y^2+2\nu u_Xv_Y+c_s(u_Y+v_X)^2],\qquad c_s=(1-\nu)/2.
$$
Here u(0,Y)=0 and a transverse rigid translation is quotiented out; there is no extra transverse essential support. Let $F_{x,y}(u)$ be the rectangular footprint average. The actual combined membrane compliance is
$$M_x(x,y)=\alpha(1-\nu^2)\sup_{(u,v)}[2F_{x,y}(u)-\mathfrak a(u,v)],\quad \alpha=(t_1^{-1}+t_2^{-1})/E.$$
This is the square completion for the Riesz representer, with the two plate thickness factors included. Any single admissible pair gives a lower bound. In particular this bound uses both in-plane displacement components, not an imposed axial-only physical model.

Use continuous tensor-product piecewise linear hat functions $P_i(X)Q_j(Y)$ on finite partitions of the member. Write the one-dimensional matrices
$$M_{ij}=\int P_iP_j,\quad K_{ij}=\int P_i'P_j',\quad B_{ij}=\int P_i'P_j,$$
and analogously for Y. Delete the u degrees of freedom at X=0, and one transverse value degree to fix the rigid translation in this finite subspace. The exact dimensionless matrix is
$$
\boxed{
A=\begin{bmatrix}
K_X\otimes M_Y+c_s M_X\otimes K_Y&
\nu B_X\otimes B_Y^T+c_s B_X^T\otimes B_Y\\
\nu B_X^T\otimes B_Y+c_s B_X\otimes B_Y^T&
M_X\otimes K_Y+c_s K_X\otimes M_Y
\end{bmatrix}.}\tag{K1}
$$
The rectangular footprint load f has u block equal to the Kronecker product of the two averaged hat vectors and v block zero. For a coefficient vector w, the primal lower certificate is
$$\boxed{M_x\ge\alpha(1-\nu^2)(2 f^Tw-w^TAw).}\tag{K2}$$
With rational knots, site and coefficients these are rational operations: element mass, stiffness and mixed matrices are respectively $h[[2,1],[1,2]]/6$, $[[1,-1],[-1,1]]/h$, and $[[-1,-1],[1,1]]/2$. One can choose w by a floating linear solve and round it rationally, since K2 needs no accuracy guarantee for that solve. In contrast, $f^TA^{-1}f$ is the exact finite-subspace supremum, which is a lower bound on the actual membrane compliance, not its exact continuum value.

Fix transverse coordinate y, and a longitudinal site interval [l,h] on which neither moving footprint endpoint crosses a knot in its interior. The load work $F_{x,y}(u_w)$ is a polynomial of degree at most two in x: the footprint average is an integral of a piecewise affine function with endpoints moving linearly. Let $W_l,W_m,W_h$ denote its values at the endpoints and midpoint. Its three quadratic Bernstein coefficients are $W_l,2W_m-(W_l+W_h)/2,W_h$. Thus a single trial vector gives the exact full-cell estimate
$$\boxed{
\inf_{l\le x\le h}M_x(x,y)\ge
\alpha(1-\nu^2)\left[2\min\{W_l,2W_m-(W_l+W_h)/2,W_h\}-w^TAw\right].
}\tag{K3}$$
This is not sampling or assuming monotonicity of the exact compliance. The inequality uses positivity and partition of unity of Bernstein basis polynomials. Intervals containing an endpoint crossing can simply be split at that crossing.

## 2. Joint bending and membrane localization

Use the same 512-mode cosine polynomial of Stage 16/17,
$$B_N^{bend}(x)=\sum_{j=0}^N c_j\cos(2j(qx-\pi/2)).$$
In addition to the first derivative bound, use the explicit second derivative bound
$$D_N=4q^2\sum_{j=1}^Nj^2|c_j|.$$
For a cell of width h-l centered at m, Taylor's inequality and the omitted positive Gram tail of I4 away from the midpoint give
$$\boxed{
\inf_{[l,h]}\mathcal B\ge
B_N^{bend}(m)-|(B_N^{bend})'(m)|(h-l)/2-D_N(h-l)^2/8
-\frac{T_n}{\cos^2(qh)}+r_0 M_{\rm cell}
}\tag{K4}$$
on the left half, with $M_{\rm cell}$ the exact K3 lower. The tail inequality holds since the omitted quadratic Gram numerator is nonnegative before subtracting the omitted center normal diagonal. This preserves the normal–shear mixed observation in all harmonics, rather than treating shear as a prescribed small correction.

Reference partitions: X=0,1,...,113,120,130,145,160,180,200,230,260,300,350,400,500,600,700,800,900,1000; Y=-75,-60,-45,-30,-15,0,15,30,40,45,50,54,57,60,61,...,75. The finite test space has 7568 independent coordinates. Use integer assembly (common denominators 4200 and 60 for the one-dimensional matrices) and round the candidate coefficients to multiples of 10^-7. The final quadratic work is accumulated with Python arbitrary-size integers, so no machine integer overflow enters the energy evaluation. The footprint integrals are rational. The bending calculation uses 55-digit intervals, the signed free root bracket and regular first-harmonic pole removal from Stage 17. It gives $D_N<.717802$. The following comparisons were actually executed in equivalent local scripts:

| additional excluded interval | cell width mm | comparison |
|---|---:|---|
| [8,13] | 1/4 | every lower bound strictly >20.30 |
| [70,110] | 1 | every lower bound strictly >20.43394 |

In the exploratory test of [8,14], three cells beginning at 13.25, 13.5 and 13.75 did not pass the 20.30 inequality (lower bounds 20.29857, 20.29165 and 20.28376); they are deliberately not excluded. The first wider run timed out before finishing its far interval, so a separate complete 70–110 run was made and passed. No failed or unexecuted cell is included in the claimed exclusions. With J7's strict witness B(20)<20.30 and J8's strict previous exclusions, this proves
$$\boxed{\arg\min\mathcal B\subset(13,70),\qquad 19.4<\mathcal B_{\min}<20.30.}\tag{K5}$$
The numerical coefficient bracket is unchanged from Stage 17. By H2 and uniform H5, strict cell separation transfers to all sufficiently small positive n: every new off-midpoint maximizing site at the first exact finite-stiffness departure satisfies
$$\boxed{13<x^*<70,\quad y^*=\pm70,\qquad 430<500-x^*<487\ {\rm mm}.}\tag{K6}$$
The original mid-edge locations tie at that threshold. The same new interval holds just above departure for a nonzero shear interval at each sufficiently small fixed n by strict price separation. It is not a universal interval after departure: the eventual corner remains x=5. The second-order phase envelope implies x<70 for fixed delta>B_min in its limiting optimum, but not the lower restriction x>13 away from the transition.

This is a proof of localization, not of uniqueness or an exact minimizing coordinate. The basis of K1 is a finite variational test (equivalent to conforming bilinear membrane shape functions); there is no FE buckling calculation or assumption that the test displacement is the physical solution. The finite algebraic formulas and interval tests supplement, rather than replace, the continuum analysis.

## 3. New stress witness beyond the normal ceiling

Use the full free positive complement of D3–D4, which is valid above the common normal compatibility ceiling provided sigma remains below the second free level. At (410,0), n=100000 and physical axial shear=500000 N/mm, set sigma=.503 MPa and use J5's rational Airy upper M=.0000266625 mm/N. With the exact 256-mode integrated Green kernel, positive omitted-tail bounds evaluated at .503, and the correct center carrier, the interval score margin is
$$c_\sigma-(\sigma-\sigma_0)\in[.00132019510195,.00244699316289]\ {\rm MPa},$$
where the rounded endpoints are outward display bounds. Strict positivity gives bilateral stability and hence actual unilateral stability at the target. Monotonicity extends this to larger stiffnesses and either infinite endpoint:
$$\boxed{\max_P\sigma_{\rm ns}\ge\sigma_{\rm ns}(410,0)>.503\ {\rm MPa}\quad(n\ge100000,\ k_{sx}\ge500000).}\tag{K7}$$
This is not an optimizer evaluation; it improves the feasible witness .500 of Stage 17. The M premise is the previous exact rational stress trial; it is not a newly calculated exact compliance. No assumption of inactive contact is needed for the lower stability comparison.

## 4. A two-harmonic common trial valid above the normal ceiling and at both hard limits

A common-field trial has zero normal gap identically and so is admissible for every normal stiffness, finite or hard, and for unilateral contact. Take $\phi_m(X,Y)=\sin(mqX)\Phi(Y)$ and $w_1=w_2=\phi_1+\sum_{m=2}^N v_m\phi_m$. At a fixed target define
$$a_m=(D_1+D_2)B[\phi_m]-\sigma(t_1+t_2)G[\phi_m],\qquad
b_m=\frac{t_1+t_2}{2}mq\,\operatorname{sinc}(mqh_x)\bar\Phi(y)\cos(mqx).$$
The symbol b_m here denotes the common shear work coefficient, not the mixed Gram coefficient of I3. Longitudinal orthogonality diagonalizes the plate form. After exact membrane elimination, the trial work is
$$a_1+\sum_{m\ge2}a_m v_m^2+\frac{(b_1+\sum_{m\ge2}b_m v_m)^2}{1/k_{sx}+M_x}.$$
If all a_m>0 for m>=2, minimizing over v_m gives the **exact finite trial** value
$$\boxed{Q_{\rm common}^{(N)}=
a_1+\frac{b_1^2}{1/k_{sx}+M_x+\sum_{m=2}^N b_m^2/a_m}.}\tag{K8}$$
The first coefficient a1 can be negative (indeed it is for sigma>sigma_C); it is held at amplitude 1, never inverted. Thus the result avoids the invalid elimination of a negative common first block that would occur by continuing E7 above the ceiling. The minimizing coefficients are
$$v_m=-\frac{b_m}{a_m}\frac{b_1}{1/k_{sx}+M_x+\sum_{j=2}^N b_j^2/a_j}.$$
For zero shear the fraction is zero; for hard physical shear set 1/k_sx=0, using M_x>0. The eliminated membrane field enforces the total hard slip exactly. A strictly negative value proves the actual critical stress is less than the target. Increasing N within the positive range can only improve the trial upper certificate. Replacing M_x by a proved lower bound increases the fraction, thus gives a safe upper test. This theorem is independent of the actual contact set.

For N=2, define $T=t_1+t_2$, $J_0=\int\phi_{1,X}^2$, and $\sigma_{C,2}=(D_1+D_2)B[\phi_2]/(4TJ_0)$. Then $a_1=TJ_0(\sigma_C-\sigma)$, $a_2=4TJ_0(\sigma_{C,2}-\sigma)$. For any $x_a$ in (L/4,L/2), and $0\le y_a\le y_b$, the whole rectangle strip
$$x_a\le x\le L-x_a,\quad |y|\ge y_a$$
has trial work bounded above by
$$\boxed{
U_{\sigma}(x_a,y_a)=
a_1+\frac{(Tq\,\operatorname{sinc}(qh_x)\cos(qx_a)/2)^2}{
\alpha(1-\nu^2)(x_a-h_x/3)(1/b+12y_a^2/b^3)
+[Tq\,\operatorname{sinc}(2qh_x)\bar\Phi(0)\cos(2qx_a)]^2/a_2
}.
}\tag{K9}$$
Proof: use H1, monotonicity of x-hx/3 and y^2, $\bar\Phi(y)\le1$, $\bar\Phi(y)\ge\bar\Phi(0)$, the maximum of cos^2(qx) and minimum of cos^2(2qx) on the symmetric central strip, and drop the nonnegative 1/k_sx. All inequalities have the correct direction for an upper trial comparison. This certifies every normal and shear stiffness, including both hard limits. No approximation to membrane stiffness or to the true bending field is necessary for the inequality.

At reference sigma=.503 MPa, the exact profile integration gives thin second-harmonic trial stress .69558782831014... MPa (hence $\sigma_{C,2}=3$ times this), not the true second eigenvalue. Interval evaluations of K9:
| minimum abs(y) mm | excluded x strip mm | upper bound on U_sigma (outward rounded) |
|---:|---|---:|
| 0 | [454,546] | -.00077929 |
| 30 | [446,554] | -.00043235 |
| 50 | [435,565] | -.00046047 |
| 60 | [428,572] | -.00016938 |
| 70 | [421,579] | -.00010909 |

All are strictly negative in the stress-work units of the trial. Combined with K7 these exclude those strips from the optimizer for the stated large-normal/shear region. In particular the unconditional central exclusion is 92 mm wide, versus 66 mm in Stage 17. Near the permitted free-edge offset it widens to 158 mm. These are nested site exclusions, not a proof of the actual transverse coordinate or symmetry of the physical membrane compliance. The pointwise version K8 with H1 is also an explicit continuous two-coordinate exclusion test. The prior Stage 14 longitudinal end exclusions still hold, since their target was lower than .503.

## 5. Exact convergent representation versus finite closed coordinates

The primal finite tests in K1–K3 can be combined with the complementary Airy tests J1–J3 to bound M from both sides. Nested dense primal spaces give monotone lower compliances tending to the exact Riesz value: the exact solution is approximated in the strain-energy norm, and square completion gives the error equal to the squared energy norm of the projection residual. This follows from standard piecewise polynomial density in the H1 displacement space with the given essential axial trace and transverse rigid quotient. The Airy bound remains a valid upper certificate at each finite order; a matching density/convergence theorem for a particular stress trial family is not asserted here. K3 provides an independently checkable cellwise lower bound with no need for a regularity assumption on the full membrane solution beyond H1. Neither the two-component finite trial nor the full Green score removes the unknown active-contact optimization at arbitrary stiffness.

The new exact inequalities K1–K9 advance the location bounds and a coupled above-ceiling comparison. No unique x for first jump, no exact double-hard optimizing location, no numerical cutoff for sufficiently small n, no finite elementary universal phase diagram, and no independent mathematical or physical validation are claimed. Geometry, footprint and membrane supports are retained research choices, not a calibrated commercial screw. The deposited script organizes the equivalent separately executed checks; it was not executed end-to-end after assembly. Earlier J7/J8/J5 and Stage 14 exclusions are explicit premises. The two-component finite test is new; the independent 19.4 lower coefficient remains the previous certificate.


**Stage 19 update:** [Joint Bernstein placement](19_JOINT_BERNSTEIN_PLACEMENT.md) narrows the first jump to 18.75<x<43.25 mm and 20.14<B_min<20.21. A two-amplitude pinned-gap trial valid above the normal ceiling excludes the full strip 437<=x<=570 in the K7 regime. Exact jump and hard optimizer coordinates remain open.
