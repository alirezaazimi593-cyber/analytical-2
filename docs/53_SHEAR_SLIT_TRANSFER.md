# Stage 53 — Two-sided sharp slit transfer with physical shear and tied critical signs

[Stage 10 normal-only transfer](10_GLOBAL_SLIT_TRANSFER_AND_SELECTION.md) · [Stage 11 exact unrestricted cell](11_EXACT_SLIT_CELL_AND_RELEASE.md) · [Stage 49 split configurational force](49_SPLIT_SITE_FORCE.md) · [Stage 50 spectral sections](50_HARD_NORMAL_MODE_SELECTION.md) · [Stage 51 pressure rigidity](51_PRESSURE_REGULAR_VARIATION.md)

## 1. Main theorem and limits

The matching upper transfer left open in Stage 49 is proved here in the one-negative-free-mode interval, including arbitrary finite or hard physical shear, either critical carrier sign, and ties. No inverse of the common block, fixed global contact boundary or finite total pressure is needed. The strong slit hypothesis on each singular critical ray is still required; it follows, for example, under the conditions of Stage 49 or 51, but is not proved for every hard pin.

Use the original general rectangular model and supports. Let H be the hard-normal stress at the given site, fixed physical shear, and assume lambda_1^0<H<lambda_2^0 with simple first free eigenfield e normalized by G[e]=1. Set A_0=bending+condensed shear, Q=A_0-H G, a(W)=g(s), K={g>=0}, c(W)=G(W,e). Use the two sections c(W)=i, i=+1,-1, of Stage 50. The hard minimizer W_i of each section is unique; active sections I have Q[W_i]=0. Put G_i=G[W_i]. On c=0 the form Q is strictly coercive in the two-field H2 norm, by the spectral gap and positive shear. This is the only global spectral assumption in the transfer.

For an active section with nonzero strong slit
$$r^{-3/2}g_i(s+r z)\to A_i G_{\rm slit,e_i}(z)\quad\text{strongly in H2 on compact annuli},\quad A_i>0,\tag{53.1}$$
define C_inf=9pi/2^(5/3), C_i=D_r A_i^(4/3) C_inf, where G_slit=r^(3/2)|sin(theta/2)|³ rotated to ray e_i, and D_r=D_1 D_2/(D_1+D_2). Under (53.1) the convergence holds on compact balls by dyadic summation as in Stage 48. We prove that the *full* section energy deficit at fixed target H with specified opening a is
$$\boxed{\ell_i(a)=-\min_{W\in K,\ c(W)=i,\ a(W)=a} Q[W]\sim C_i a^{2/3}.}\tag{53.2}$$

## 2. Global section minimizers and recovery

For sufficiently small a>=0 the section is nonempty: interpolate the hard W_i with an admissible nonnegative opening field, correcting its carrier by a common field (both plates equal). Such common field with nonzero carrier exists because e is the first mode of one plate and the two plates share scalar geometry. The common correction does not change the gap. The affine section, positivity and opening conditions are closed convex; Q is coercive and strictly convex on c=i by complement coercivity, so the minimum is attained uniquely. Denote it W_{i,a}.

Use stiffness-weighted v=(D_1w_1+D_2w_2)/(D_1+D_2), g=w_1-w_2. The bending energy splits into D_C B[v]+D_r B[g]. Hold v fixed and add a compact feasible cell perturbation to g, as in Stage 49: for delta>0 use b=a/(1+delta), r=(b/A_i)^(2/3) and b(w+delta zeta)((z-s)/r), where w is a compact feasible unit-opening perturbation of G_slit and zeta is a nonnegative smooth margin equal to one on its support and at zero. Positivity follows by local uniform convergence (53.1), and outside the support of w the addition is nonnegative. Correct the carrier using the fixed common field with coefficient O(b r²): integration by parts against the smooth free eigenfield converts the compact slope perturbation into its L1 integral. If desired the estimate o(b/r) suffices for the quadratic work. Reversible common variations at a hard critical field have zero cross work Q(W_i, common). The compact perturbation is strictly inside the physical shear patch for small a; its average longitudinal derivative vanishes, so the direct shear change is zero, and the carrier correction costs o((b/r)²), including its shear work. The lower-order geometric terms cost o((b/r)²), by compact support and the L2 prestress density. Thus the rescaled negative work of the recovery field tends to the exact cell functional
$$\mathscr J(w)=-2\langle\Delta^2G_{\rm slit},w\rangle-\|\Delta w\|_2^2$$
after delta->0. Taking its supremum over compact feasible perturbations, equal to C_inf by Stages 10–11, proves liminf ell_i(a)/(D_r(a/r_a)²)>=C_inf with r_a=(a/A_i)^(2/3). In particular ell_i(a)>0 for small positive a.

## 3. Upper transfer without common-block elimination

Suppress i. Let h=W_a-W_i, d=g_a-g_i, r=(a/A)^(2/3), X=||h||_{H2}/(a/r). The bilinear residual T(V)=Q(W_i,V) is nonnegative on the hard cone. For any smooth cutoff 0<=chi<=1 equal to one near s and supported in the interior,
$$T((1-\chi)h)\ge0.\tag{53.3}$$
Indeed (1-chi)W_a is a hard feasible field (cutoff multiplication on both displacements); chi W_i and (1-chi)W_i are hard feasible and their nonnegative residuals sum to T(W_i)=0. This far-field sign works with active shear and arbitrary outer contact. Reversible common variations give T=0 on any common field, including compact cutoff common fields. In the support of a small local cutoff inside the patch, the shear observation of the relative lift is exactly zero. Hence the local residual on chi h equals
$$D_r\int\Delta g_i\Delta(\chi d)+\int f_i\chi d,$$
where f_i is the L2 prestress density of Stage 25; the determinant part is a null Lagrangian for compact tests. This identity is valid without solving for the common field, even above the common pole.

At scale r put w_a(z)=d(s+r z)/a. On each fixed ball the Hessian norm is at most a fixed multiple of X; w_a(0)=1 and w_a>=-g_i(s+r z)/a give local affine bounds by the same second-order Poincare argument as Stage 10: the value at zero controls the constant and opposite-point lower bounds control the two slopes. Thus ||w_a||_{H2(B_2)}<=C(1+X). The strong slit bound on g_i gives, for chi supported on B_{2r},
$$|T(\chi h)|\le C(a/r)^2(1+X).$$
The L2 forcing contribution is O(ar(1+X)), negligible at this scale. Since ell(a)=-2T(h)-Q[h]>=0 for small a and Q[h]>=c_0||h||² on the zero-carrier complement, (53.3) implies c_0 X²<=C(1+X). Hence
$$\boxed{\|W_a-W_i\|_{H2}=O(a/r)=O(a^{1/3}).}\tag{53.4}$$

Take a subsequence realizing the upper limit. The rescaled relative difference w_a converges weakly locally H2 and uniformly on compact balls to w, with w(0)=1, G_slit+w>=0 and globally square-integrable Hessian. For a cutoff chi_B at radius rB, (53.3) gives
$$\limsup\frac{-2T(h)}{D_r(a/r)^2}\le
-2\langle\Delta^2G_{\rm slit},\chi_B w\rangle.$$
Strong H2 convergence of the hard slit and weak H2 convergence of the compactly cut perturbation justify the pairing. Let B->infty; on the contact ray w>=0, so the tail passes by monotone convergence with a nonincreasing radial cutoff profile. The pairing near zero is integrable by a local Hölder exponent >1/2. If the negative tail were infinite it would contradict the positive recovery lower bound.

For the sharp quadratic lower bound put Z_a=h/(a/r), bounded in the original two-field energy space, with weak subsequential limit Z_*. Both have zero carrier. Bilinearity gives
$$Q[Z_a]=Q[Z_*]+Q[Z_a-Z_*]+o(1),\qquad Q[Z_*]\ge0.$$
The negative prestress part is compact by H2->H1. The condensed shear term is finite rank, hence also compact (and nonnegative in Q). The bending term splits into positive common and relative densities; discard the common term and restrict the relative term to B_{rB}(s). The relative bending norm of Z_* on this shrinking ball tends to zero by absolute continuity. Rescaling and weak lower semicontinuity give the bending norm of w on B_B, then let B->infty. The entire-plane identity B[w]=||Delta w||² follows from Stage 10's completed-class cutoff argument; it holds for feasible w with finite Hessian and the ray integral. Therefore
$$\liminf Q[h]/(D_r(a/r)^2)\ge\|\Delta w\|_2^2.$$
Combining with the residual bound proves limsup ell(a)/(D_r(a/r)^2)<=mathscr J(w)<=C_inf. The recovery bound proves (53.2).

No assumption on total pressure, on the geometry of the common displacement field, or on invertibility of its unconstrained spectral block was used. This is the missing matching upper transfer for the physical shear model in the stated spectral interval.

## 4. Penalty and moving stress, with ties

For a slit section the fixed-H penalized minimizer W_{i,n} has opening a_{i,n} and deficit Psi_i(n)=-min(Q+n a²) on c=i. Coercivity and hard-limit compactness give W_{i,n}->W_i and a_{i,n}->0. Thus the exact scalar envelope Psi_i=max_a(ell_i(a)-n a²), and (53.2) with the unique scalar limiting maximizer yield
$$\boxed{\Psi_i(n)\sim\frac{2C_i^{3/2}}{3\sqrt3}\,n^{-1/2},\qquad
a_{i,n}\sim(C_i/(3n))^{3/4}.}\tag{53.5}$$
The proof is the sandwich by (1±epsilon)C_i a^(2/3)-n a² for small openings, scaling by (C_i/(3n))^(3/4). For an active finite-supporting-force section, Stage 50 gives Psi_i=O(n^-1) instead. Inactive sections eventually have strictly positive penalized minima at H.

Assume that every active section is either a nonzero strong slit or has a finite supporting force, and at least one is a slit. This is a classification hypothesis, not a universal regularity result. The Stage 50 Rayleigh comparisons with actual finite-n critical fields then give
$$\boxed{\lim_{n\to\infty}\sqrt n\,(H-\lambda_n)
=\max_{i\in I_{\rm slit}}\frac{2C_i^{3/2}}{3\sqrt3\,G_i}
=\sqrt{\frac{2\pi D_r}{3}}\,
\max_{i\in I_{\rm slit}}|\mathbf P_N(W_i/\sqrt{G_i})|.}\tag{53.6}$$
Indeed on every active section the actual normalized denominator tends to G_i and the section minimum bounds the target deficit in both directions. The normal flux formula (49.4), quadratic in the field amplitude, gives the last identity. All actual finite-n critical signs eventually belong to the subset of slit signs attaining the maximum coefficient (otherwise the strict leading-order comparison contradicts criticality). If all active forces are finite instead, Stage 50 supplies the inverse-n law or saturation. If an active section is neither classified, (53.6) is only a lower bound from known slit sections and no equality is inferred.

The flux identity (49.2) now gives, at a unique-ray interior hard optimum satisfying (53.1), the sharp fixed-site law with shear
$$\boxed{\lim_{n\to\infty}\sqrt n\,(H-\lambda_n)
=\sqrt{\frac{2\pi D_r}{3}}\left|2F_X\nabla_s\ell_s-F_X^2\nabla_s M_x\right|,}\tag{53.7}$$
using G-unit normalization. This is not a statement about reoptimization of the site at finite n. At tied hard optimizers one cannot simply substitute individual shear slopes for normal slopes because stationarity is a convex-hull condition.

## 5. Contact release and normal force at an actual moving critical stress

For a governing slit section (as specified above), equality of the upper and lower cell estimates implies the limit w is the unique unrestricted cell maximizer of Stage 11. In the proof of Section 3, retaining Q[Z_*]>=0 shows Z_*=0 by coercivity: otherwise the upper limit would be strictly below C_inf. Equality also forces the global normalized bending cost to converge to the entire-plane relative cell energy, since the residual upper bound and total objective attain their sharp limits. Nonnegative common energy cannot absorb a positive excess. Weak convergence and equality of the relative Hessian energy on balls, using complementary annuli and exhaustion, give strong local H2 convergence. Thus for the fixed-H section with opening a,
$$g_a(s+r z)/a\to U(z)=G_{\rm slit}+w_*(z)\quad\text{strongly in H2_loc},\qquad r=(a/A_i)^{2/3}.$$
The same holds for W_{i,n} at its own opening.

Let W^c_n be an actual finite-n critical field on a governing section normalized to c=i. Write Z=W^c_n-W_{i,n} and delta=H-lambda_n=O(n^-1/2). The variational inequalities for the two strictly convex section objectives at H and lambda_n imply
$$c_0\|Z\|_{H2}^2+n a(Z)^2\le\delta\,|G(W^c_n,Z)|\le C\delta\|Z\|_{H2}.$$
Here a is the linear gap evaluation, signed on differences, and the field norms are bounded by hard compactness. Consequently ||Z||=O(delta), |a(Z)|=O(delta/sqrt n)=O(n^-1), so the actual opening has the same asymptotic (53.5). After rescaling by r_n=(a_n/A_i)^(2/3)~constant*n^-1/2, the relative Hessian difference is O((r_n/a_n)n^-1/2)=O(n^-1/4); the gradient difference tends to zero in local L2 by the H2->W^(1,p) embedding for any p>4 (rate O(n^-1/4+1/p)); the difference at zero tends to zero by the opening estimate. Poincare and continuity of point evaluation then yield strong local H2 convergence to U at the actual moving stress. Normalized openings and forces here use c=i; for G-unit fields divide their leading amplitude by sqrt(G_i).

The rescaled pressure is positive and converges locally weakly to the exact softened cell pressure by the distribution equation: the local shear contribution vanishes inside the patch, the scaled L2 prestress term is O(r_n³/a_n)=o(1), and the scaled normal spring force n r_n²/D_r tends to C_inf/3. The cell gap is positive off its closed contact ray x>=d, d=4^(2/3), and its pressure has positive mass on every neighborhood of each ray point x>d. As in Stage 11, uniform field convergence excludes zeros within the smaller rescaled ball d-epsilon, and weak pressure convergence forces actual zeros arbitrarily close to points with x>d. Thus the distance d_n to the nearest actual contact zero satisfies
$$\boxed{d_n\sim\sqrt{6\pi D_r/n},\qquad
F_{N,n}=n a_n\sim (C_i/3)^{3/4}n^{1/4}.}\tag{53.8}$$
The distance is independent of the amplitude normalization, physical shear stiffness and global dimensions in its leading factor except through D_r. The contact ray direction, stress coefficient and opening amplitude depend on shear through the hard mode and normal flux. There is local rescaled contact-set convergence in the same precise sense as Stage 11, not a claim that the global contact set is a straight line.

## 6. Outstanding questions

The matching sharp transfer with physical shear in the one-negative-free-mode interval is complete under the explicit strong-slit/finite-force classification hypotheses. Stage 49's lower bound remains valid at every index. At higher index the critical section parameter is vector-valued and near-critical directions can approach the active set on the same scale as the penalty deficit; the present complement argument for a fixed scalar carrier sign does not control this motion. Stage 52 gives an exact dual criterion, not a proof of the required uniform asymptotics. Universal hard-pin scale bounds, classification beyond regular variation, and general finite evaluation of the active-contact profile and maximizing site remain unproved. No reference stress or optimum coordinate is revised.

The checks in [one_bolt_52_53_checks.py](../verification/one_bolt_52_53_checks.py) test the scalar dual on a ray, a curved-cone obstruction, and exact cell constants. They are not a numerical solution of the physical continuum or a proof by computer of the strong blow-up hypothesis.
