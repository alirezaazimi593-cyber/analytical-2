# Stage 44 — Unconditional a priori contact-grid error by positive smoothing and hard-pin repair

[Hard limit](42_UNIFORM_HARD_LIMIT.md) · [A posteriori certificate](43_ALL_MODE_CONTACT_ERROR.md) · [Finite dual matrix](36_POSITIVE_CONTACT_QUADRATURE.md) · [Checks](../verification/nodal44_checks.py)

## 1. Statement

The continuum Rayleigh problem with only finitely many contact inequalities (but **no** truncation of the displacement space) admits a uniform, explicit error bound tending to zero. This removes the conditional pressure mass in Stage 36 and the unknown directional integral of Stage 43 from an **a priori** bound on the critical stress. The same rate holds for every site, thickness ratio fixed but arbitrary, both physical shear stiffnesses under the original support convention, and finite or hard normal restraint. For each fixed finite normal stiffness the bound is algebraic in the contact mesh scale; the uniform all-stiffness bound is logarithmic. Neither rate is asserted sharp.

Recent mathematical context: [A generic discretisation of fourth-order obstacle problems](https://doi.org/10.1007/s43994-025-00253-2) (2025) analyzes approximation of fourth-order variational inequalities, and [A nodally bound-preserving finite element method](https://doi.org/10.1093/imanum/drad055) (2024) treats nodal bounds for a different elliptic discretization. The argument here is not a finite element regularity estimate: it repairs an arbitrary H2 nodally admissible field using a positive smoothing kernel and the Stage 42 capacitary cutoff, without assuming the contact pressure exists as a finite measure or any additional regularity. No cited convergence theorem or priority claim is required for the proof.

Use the whole original rectangular model, now write the physical domain as (0,L)x(0,b) by a transverse shift. Use notation D,D_i,d_r,d=(1-nu)d_r,U,K_0,lambda_0,c_G,c_ell from Stage 42. The common weighted field v=(D_1w_1+D_2w_2)/D is held fixed in every repair. Both physical shear rows are included before membrane condensation; the free transverse relative translation removes its single transverse average. Use the actual condensed axial k<=K_0 (including hard axial shear), point normal n or g(s)=0 for hard normal. Let R>0 be a uniform interior square margin for every allowed s.

Split the rectangle into 2^j equal intervals along each axis and impose g>=0 only at the vertices Z_j. Denote the attained relaxed first stress by lambda_j(s) and the true one by lambda(s). The hard pin equality, when prescribed, is retained exactly. The common trial giving U is feasible in both problems. The direct compactness argument for G=1 gives existence of relaxed minimizers as well. Then
$$\lambda_0\le\lambda_j(s)\le\lambda(s)\le U,\qquad
\|\nabla^2g\|_2\le E_*=\sqrt{U/d}.$$
Here and below g is a relaxed G-unit minimizer. No spectral index restriction is made.

## 2. Nodal positivity bounds the undershoot without bounding affine gradients

Set
$$a_j=2^{-j}\frac{\max(L,b)^2}{\sqrt{Lb}},\qquad \delta_j=8a_j E_*.$$
For a cell subtract the affine function whose gradient and mean equal those of g. The rectangular estimate of Stage 36 gives supremum error at most 4a_j times its local Hessian norm. At each of the four vertices the affine function is at least minus that error. Since the affine value inside is a convex combination of the corner values, the field is at least minus twice the error everywhere. Thus
$$\boxed{g\ge-\delta_j\quad\text{on }\bar\Omega.}\tag{44.1}$$
This avoids a global pointwise gradient estimate, which would not be available in H2 in two dimensions.

## 3. Positive repair preserving the end conditions

Put h=sqrt(L a_j), tau=h/L. In the following use j sufficiently large that
$$0<h\le\min(L/9,b/4,R/3,R^2/L).$$
Smaller j use the trivial stress error U-lambda_0. Write a=1-2h/b>=1/2. Define the two averaging operators
$$T_y f(X,Y)=\frac1{2h}\int_{-h}^h f(X,aY+h+t)\,dt,\qquad
T_x f(X,Y)=\frac1{2h}\int_{-h}^h f_{\rm odd}(X+t,Y)\,dt,$$
where f_odd is the odd 2L-periodic reflection in X. For f in H2 with zero end traces the extension is H2: the traces of f and its tangential derivative vanish, and the normal derivative matches across the reflection. The averaging preserves the zero end traces. No essential derivative restraint is imposed on the long edges.

The transverse operator averages inside the original interval. The longitudinal operator is positive on the original interval even though it uses odd reflection: its kernel for X,Z in [0,L] is
$$\frac{\mathbf1_{|X-Z|\le h}-\mathbf1_{X+Z\le h}-\mathbf1_{2L-X-Z\le h}}{2h}\ge0.$$
The two subtractions cannot overlap for h<L/2, and each occurs only where the first indicator is one. Endpoint indicator values on sets of measure zero do not affect the integral. The kernel mass is
$$T_x1=\min(1,X/h,(L-X)/h)\le\frac{L}{2h}\sin(\pi X/L).$$
The last inequality uses sin(pi X/L)>=2 min(X,L-X)/L. From (44.1), T_x T_y g>=-delta_j T_x1. Define q=pi/L and the repaired field
$$\boxed{g^+=T_x T_y g+p_h\sin(qX),\qquad
p_h=\delta_j L/(2h)=4hE_*.}\tag{44.2}$$
It is globally nonnegative with both end traces zero. No finite-dimensional field space is imposed.

## 4. Explicit bending, geometric and pin changes

Use q(H) as in Stage 42, distinguished from the scalar wavenumber by its matrix argument. The longitudinal averaging is a contraction for the bending norm: on the extended period use Jensen for the constant positive quadratic form of the Hessian, followed by translation invariance. The Hessian components Hxx,Hyy are odd in X and Hxy is even; the integrand is even, so the full-period inequality divides by two.

For the transverse operator the Hessian of a pullback is diag(1,a) H diag(1,a). Its difference from H has Frobenius norm at most 2(1-a)|H|_F. The q norm of the transformed Hessian is consequently at most
$$[1+2\sqrt{(1+\nu)/(1-\nu)}(1-a)]\sqrt{q(H)}
\le [1+4(1-a)]\sqrt{q(H)}.$$
The change of variables contributes a factor a^{-1} in the squared norm and Jensen applies to averaging. Put
$$A_h=\frac{1+4(1-a)}{\sqrt a},\quad
Z_h=4hE_* q^2\sqrt{Lb/2},\quad
P_h=d_r\left[(A_h\sqrt{U/d_r}+Z_h)^2-U/d_r\right].$$
The triangle inequality for the bending norm, exact bending decoupling (42.1), and monotonicity of the difference (A_h sqrt(x)+Z_h)^2-x for x>=0 give
$$d_r(B[g^+]-B[g])\le P_h,\qquad
\|\nabla^2g^+\|_2\le E_+=\frac{A_h\sqrt{U/d_r}+Z_h}{\sqrt{1-\nu}}.$$
In particular E_+>=E_*.

For the gradient estimates, the longitudinal convolution error on the extended period is bounded by h times the Hessian norm by the fundamental theorem of calculus in L2, then divided by sqrt(2) by parity. For each transverse pullback, interpolate the argument from Y to aY+h+t: the difference of the arguments is at most 2h, and the Jacobian of each intermediate map is at least a. Thus the L2 change of the unscaled gradient is at most 2h a^{-1/2} E_*<=3hE_*. The derivative scaling contributes at most (1-a)a^{-1/2}||g_Y||_2<=3h(L/b)E_*. Here ||grad g||_2<=L E_* follows from the longitudinal Poincare inequalities for g_X (zero line mean) and g_Y (zero end traces). Also the Hessian norm of T_y g is at most a^{-1/2}E_* by the Frobenius contraction of the diagonal scaling. Combining and adding the sine gradient gives the safe bound
$$\boxed{\|\nabla(g^+-g)\|_2\le
D_h=5h(1+L/b)E_*+4hE_*q\sqrt{Lb/2}.}\tag{44.3}$$

At the pin, no reflection is used since h<R. All arguments in T_x T_y g(s) are within 3h of s. On the square of half-side r=sqrt(Lh) about s, the affine remainder supremum is at most 8r E_* and the mean affine gradient has magnitude at most ||grad g||_2/(2r)<=L E_*/(2r). By the choice of h, r<=R and r>=3h. Hence
$$|g(z)-g(s)|\le16rE_*+3h L E_* /(2r)
\le 17.5 E_*\sqrt{Lh}$$
for all arguments z used. The sine bias adds at most 4hE_*<=4E_*sqrt(Lh). Therefore
$$\boxed{|g^+(s)-g(s)|\le v_h=22E_*\sqrt{Lh}.}\tag{44.4}$$
These estimates concern arbitrary relaxed fields, including sign changes and near-pin singularities.

## 5. All finite normal stiffnesses

Reconstruct w_1^+=v+alpha g^+, w_2^+=v-beta g^+ with alpha,beta from Stage 42. The actual axial shear observation changes by at most c_ell D_h. The shear energy increment is bounded by
$$S(D_h)=2\sqrt{UK_0}\,c_\ell D_h+K_0 c_\ell^2 D_h^2.$$
The geometric norm of the new pair is at least 1-c_G D_h. Since the original normal energy n g(s)^2<=U (n finite), the normal work increment is at most 2 sqrt(Un) v_h+n v_h^2. The normal gap is now nonnegative everywhere. Define the function
$$\mathcal D(P,D)=
\min\left(U-\lambda_0,\frac{P+S(D)+U(2c_G D-(c_G D)^2)}{(1-c_G D)^2}\right)$$
when c_G D<1, and U-lambda_0 otherwise. Its arguments are a non-shear energy increment and a gradient change bound, both nonnegative. Rayleigh comparison proves
$$\boxed{0\le\lambda(s)-\lambda_j(s)
\le \mathcal D(P_h+2\sqrt{Un}v_h+n v_h^2,D_h).}\tag{44.5}$$
For each fixed finite n (including zero) this is O(sqrt(h))=O(2^{-j/4}) as j grows, uniformly in site and physical shear stiffness. It can be sharper at n=0. No continuum pressure enters.

## 6. A uniform all-stiffness rate, including hard normal

For a uniform bound take the threshold
$$n_c=(d/L^2)\tau^{-1/2},\quad
a_{\max}=\sqrt{U/n_c}+v_h,\quad
N_h=\left\lfloor \log(R E_+/a_{\max})\right\rfloor.$$
Use the finite normal estimate (44.5) with n_c for every n<=n_c. Since sqrt(U/n_c)=E_* L tau^(1/4) and v_h=22 E_* L sqrt(tau), the additional normal work in this case is bounded by 44 U tau^(1/4)+484 U sqrt(tau).

For n>=n_c, including hard normal, the original gap obeys |g(s)|<=sqrt(U/n_c), with zero at a hard pin. Thus the repaired nonnegative g^+ has opening no larger than a_max. If N_h>=1 the positivity-controlled cutoff of Stage 42 applies to g^+ with E_+ in place of E_* (its proof requires only the Hessian bound and the small opening). Let g^{++}=chi g^+ be the resulting nonnegative field vanishing near s. The total modifications of the original gap satisfy
$$D'_h=D_h+4500 R E_+/N_h,\qquad
P'_h=P_h+d_r(1+\nu)38500^2 E_+^2/N_h$$
as upper bounds on gradient difference and bending work increase. No normal work remains in this trial. It is valid at finite or hard normal. Shear is compared directly to the original relaxed trial using S(D'_h), so its original work bound U still applies. The quotient bound is mathcal D(P'_h,D'_h). If N_h<1 use the trivial bound for this branch.

Set
$$\boxed{\Delta_j=\max\{\mathcal D(P_h+2\sqrt{Un_c}v_h+n_cv_h^2,D_h),\
\mathcal D(P'_h,D'_h)\}.}\tag{44.6}$$
With the specified trivial substitutions this gives
$$\boxed{0\le\lambda(s)-\lambda_j(s)\le\Delta_j
=O(1/j)}\tag{44.7}$$
uniformly in all allowed sites and both normal and shear stiffnesses. Indeed A_h=1+O(h), E_+ tends to E_*, and a_max<=23 E_* L tau^(1/4), so N_h is bounded below by (1/4)log(1/tau) minus a geometry constant. The remaining small-stiffness terms are O(tau^(1/4)). The constants are explicit from dimensions, rigidity, patch and clearance, but very conservative, especially at realistic grid sizes. No sharp rate is asserted. For a fixed finite normal stiffness (44.5) is usually preferable.

## 7. Global stress and location certificates with a prescribed contact resolution

There are (2^j+1)^2 contact vertices. The relaxed value still uses full continuum fields; Stage 36's finite matrix target test computes it conditional on certified response entries. Equations (44.5)–(44.7) give its error independently of any such entries or unknown pressure. For the optimized stresses,
$$0\le\lambda_*-\sup_{s\in S}\lambda_j(s)\le\Delta_j.$$
No continuity of the relaxed profile at a moving hard pin coinciding with a grid vertex is presumed. If a site is epsilon-optimal for the relaxed profile, its true stress is within epsilon+Delta_j of the true optimum. For every true optimum its relaxed deficit from the relaxed supremum is at most Delta_j. This controls objective deficits, not Euclidean distance to the true maximizing set.

For a finite site cover of radius r_site and nodes s_i, let [l_i,u_i] be certified intervals for the relaxed stresses. The true global value lies in
$$[\max_i l_i,\ \max_i u_i+\Delta_j+D_s r_{\rm site}],$$
where D_s is the true-profile Lipschitz bound of Stage 37. A site ball can be excluded if its upper bound u_i+Delta_j+D_s r_site is strictly below max_i l_i. Thus contact-grid resolution, site resolution and response evaluation error are explicitly separated; all can be made small without assuming finitely many modes, finite contact pressure, simple roots or inactive contact. This is a finite-tolerance analytical solution, not a finite exact coordinate evaluation. The Stage 39 limiting free-boundary formula and Stage 43 ray-specific field certificates remain necessary for general contact reconstruction.

## 8. Scope and verification

The positivity repair uses the original rectangular domain and simply supported transverse end traces; it allows every positive rectangular aspect ratio and thickness ratio, not a fixed geometry. For arbitrary planforms an appropriate positive smoothing operator respecting the essential traces would have to be established separately. Stage 42's local hard-pin cutoff has the more general domain scope stated there.

The [rational checks](../verification/nodal44_checks.py) test positivity and exact mass of the reflected box kernel, the bending factor inequality and the threshold algebra. They are not continuum eigenvalue simulations and do not claim new numerical reference exclusions. No finite general closed formula for the optimizing coordinates, contact set, or sharp hard normal exponent follows. The main new result is the unconditional a priori stress-error bound for contact-node relaxation, including hard constraints.
