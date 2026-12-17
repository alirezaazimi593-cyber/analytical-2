# Stage 92 — Exact transverse half-domain reduction, parity ties, and a doubly centered inverse law

[Earlier midlength theorem](04_ONE_CONNECTOR_SHEAR.md) · [Common ceiling](26_GENERAL_ONE_BOLT.md) · [Improved ceiling](88_HINGED_CLAMPED_CEILING.md) · [Hard flux](54_PIN_DICHOTOMY.md)

## 1. Exact reflection reduction without a contact approximation

Use the original arbitrary rectangular family, centered transverse coordinate Y in [-b/2,b/2], and center the bolt and its rectangular shear footprint at y=0, with arbitrary x in the permitted interval. Include both physical shear rows before the free relative transverse translation is eliminated. The effective axial stiffness k=(M_x+1/k_sX)^(-1) is a scalar, so there is no need to reflect the membrane hinge in X. At a fixed site the condensed form A, including finite normal or the linear hard pin condition, splits orthogonally into transverse reflection-even and reflection-odd parts W_e,W_o. The two connector observations vanish on odd fields; in particular the normal spring sees only W_e and the axial slope average is zero on W_o. For hard normal the condition is on W_e alone. The geometric work splits too. The full gap is nonnegative exactly when
$$\boxed{g_e(X,Y)\ge |g_o(X,Y)|\quad\text{everywhere}.}\tag{92.1}$$
Indeed compare the gap at each point with its reflected value. The even part is always feasible.

Let lambda_e(n,k) be the unilateral first stress in the even subspace, and omega_o the first **free bilateral** stress in the odd subspace. By the orthogonal split,
$$\min(\lambda_e,\omega_o)\le\lambda\le\lambda_e.$$
Consequently whenever lambda_e<=omega_o, the full stress is exactly lambda_e. If lambda_e<omega_o, every critical field is even. At equality the complete critical set consists of sums of an even critical field (or zero) and an odd free eigenspace field at omega_o (or zero), subject to (92.1) and the chosen total normalization. This follows from the separate nonnegative target works, each of which must vanish at a full critical field. It includes neutral ties and allows odd additions only if the even gap dominates their absolute value. No assumption of bilateral opening or smooth contact is needed.

For unequal thicknesses a pure odd critical field is impossible: its odd nonnegative gap would be identically zero, contrary to Stage 26's strict common ceiling. Thus if lambda_e>omega_o the full stress is strictly greater than omega_o by attainment, but it need not equal lambda_e. Conversely lambda<=omega_o implies lambda=lambda_e<=omega_o for unequal plates. This is an exact threshold criterion, not a claim that odd mixing always lowers the stress above threshold.

For an even feasible field U and any odd direction Z, define the extended amplitude cap
$$a_{\max}=\inf_{|g_Z|>0}g_U/|g_Z|$$
(empty infimum infinity). The whole family U+a Z is feasible exactly for |a|<=a_max. Orthogonality gives quotient (A[U]+a² A[Z])/(G[U]+a²G[Z]), strictly monotone in a² unless the two sector quotients coincide. Thus the exact minimizing amplitude is zero if the odd quotient is higher, the cap if it is lower (a pure odd limit if the cap is infinite), and arbitrary allowed amplitude at equality. This is a useful scalar elimination of amplitudes, but optimizing the field directions and evaluating the pointwise cap still require the continuum.

## 2. Explicit geometry test for every normal and shear stiffness

Write t=min(t_1,t_2), D=Et³/[12(1-nu²)], q=pi/L. In an odd transverse function the transverse mean is zero, so Neumann Poincare plus the bending square completion gives
$$\omega_o\ge\frac Dt[(1-\nu²)q²+2(1-\nu)(\pi/b)^2].$$
The hinged-clamped trial of Stage 88 is transverse even and gives
$$\lambda_e\le\frac{Dz_0²}{t\,l(x)^2},\qquad l(x)=\max(x-h_x,L-x-h_x),$$
with z_0 the first positive nonzero root of tan z=z. It is feasible also for hard normal and hard shear. Therefore the following **explicit sufficient** test guarantees all winners are even at the centerline, at all stiffnesses:
$$\boxed{(1-\nu²)q²+2(1-\nu)(\pi/b)^2>z_0²/l(x)^2.}\tag{92.2}$$
If the inequality holds with l(x) replaced by (L-2h_x)/2, the conclusion is uniform over all longitudinal sites on the centerline. Equivalently a sufficient uniform width ratio is
$$\frac bL<
\sqrt{\frac{2(1-\nu)\pi²}{4z_0²/(1-2h_x/L)^2-(1-\nu²)\pi²}}.$$
For the reference nu=.3 and h_x/L=.002 the right side is approximately .4367671092, greater than the reference .15. This is an evaluation of the explicit formula; strictness for that reference also follows by elementary rational bounds on z_0. It is not a claim that the global optimizer is on the centerline.

Under (92.2), the half-domain Y>=0 with an even H² extension is exact, with the essential symmetry trace w_i,Y=0 on Y=0 and the inherited weak natural condition. Contact remains enforced at every point of the half-domain. No independent artificial edge condition is imposed at Y=0. At hard normal every even critical ray has zero transverse component of independent normal flux by reflection, regardless of possible nonzero longitudinal flux.

## 3. Double-center result with a unique ray, finite reaction and inverse coefficient

At s=(L/2,0), use additionally longitudinal reflection. The bending and G forms split into the four parities, the normal observation acts on the even-even sector, and the axial slope average acts only on the longitudinal-odd/transverse-even sector. The shear coefficient need not be symmetric as a function of site, since the argument is at the fixed midpoint. The earlier Stage 4 (S5)-(S6) proves midlength shear neutrality from a longitudinal-odd lower bound. We extend that argument to both parities, give a mode-uniqueness result and combine it with the force law.

Assume unequal thicknesses t_1=t<t_2=rt with r>1, and define C=(D_1+D_2)/(t_1+t_2)=(D/t)(1-r+r²). Let mu_1 be the scalar free first quotient B/G_0; mu_1<=q² by the Y-independent sine trial. Suppose the following explicit sufficient inequalities hold:
$$\boxed{1-r+r²<\min\{4(1-\nu²),\ (1-\nu²)+2(1-\nu)(L/b)^2\}.}\tag{92.3}$$
The common first shape is even-even, with zero normal and shear work, giving a target C mu_1 independent of stiffness. Every excluded parity has free stress bounded below by the right side of (92.3) times (D/t)q², from the odd longitudinal harmonics or the transverse Poincare bound. Since the fully symmetrized gap is feasible, the first stress is attained only by even-even fields at every n including hard, for every physical shear. Their axial shear observation vanishes. Thus the full problem reduces to a quarter-domain, all finite and hard stresses equal their normal-only counterparts, and the shear reaction is exactly zero. The normal-only strict ceiling H<C mu_1 is Stage 26 (or Stage 3).

Moreover the second free pair stress is bounded below by the minimum of the first thick stress r² (D/t)mu_1 and the two thin bounds in (92.3), by Stage 3 (A5). Each strictly exceeds C mu_1. Hence for n>0, including hard, the target lies strictly between the simple first thin free stress and the next free pair stress. This includes any physical shear, because the actual connected target is the same normal-only value and the shear form is nonnegative.

For any actual critical field, normalize the positive scalar free first shape phi by G_0[phi]=1 and put p_i=G_0(w_i,phi). The reversible common variation yields
$$-A p_1+B p_2=0,\quad A=t_1(\lambda-\lambda_T)>0,\quad B=t_2(\lambda_B-\lambda)>A.$$
Here lambda_T and lambda_B are the first thin and thick free stresses, and the strict A<B follows from lambda<C mu_1. The gap is nonzero (Stage 26), nonnegative, and phi_XX=-q²phi, so p_1-p_2=q² int g phi>0. Hence p_1>0. On the convex section p_1=1 the target quadratic has strictly positive coercive complement, because lambda is below the second free stress. There is only one minimizing field on this section by strict convexity. This proves uniqueness of the oriented critical ray for all positive normal stiffnesses including hard; at zero normal the simple free thin mode gives uniqueness as well. The same proof allows either finite or hard physical shear at this site.

At hard normal both independent normal flux components vanish by reflection invariance of the actual fields, or of the flux formula of Stage 49. Stage 54 gives finite supporting normal reaction. The positive-carrier test (phi,0), using zero shear force, yields the strict quantitative bound
$$\boxed{F_N(V)\ge t_1(H-\lambda_T)p_1/\phi(s)>0.}\tag{92.4}$$
Thus the hard pin is an isolated local gap zero by the logarithmic expansion of Stage 25/54. With G-unit unique V, the one-negative comparison of Stage 79 now gives
$$\boxed{H-\lambda_n=F_N(V)^2/n+o(1/n),\qquad n g_n(s)\to F_N(V)>0.}\tag{92.5}$$
These conclusions do not require a separate zero-flux assumption in this doubly centered family. There is no finite exact normal saturation. The reference r=2, L/b=1000/150, nu=.3 satisfies (92.3) with strict rational margins. The all-stiffness midlength shear-neutrality itself was already known from Stage 4; the simultaneous transverse reduction, characterization of parity ties, and combined uniqueness/force conclusion are the extensions here. We have not proved that the full contact set consists only of the pin (isolation is local), nor evaluated the unique hard field or its force in finite closed form.

## 4. Limits

Symmetry is imposed only where mathematically forced by the inequalities; it is not assumed for eccentric sites or for all geometries. Longitudinal reflection of the physical membrane compliance across different sites is not used. No new global optimum coordinate or reference stress has been computed. The results are exact sector and coefficient reductions in the stated arbitrary-parameter families, not a universal finite closed form for the original continuum problem.
