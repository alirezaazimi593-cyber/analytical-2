# Stage 52 — Exact scalar force dual and finite-normal saturation at every spectral index

[Stage 27 spectral split](27_GENERAL_PROJECTION_AND_WIDTH.md) · [Stage 42 secants](42_UNIFORM_HARD_LIMIT.md) · [Stage 50 mode selection](50_HARD_NORMAL_MODE_SELECTION.md) · [Stage 53 slit transfer](53_SHEAR_SLIT_TRANSFER.md)

## 1. Model and objective

Keep arbitrary positive L,b,t_i,E, 0<nu<1/2, coincident rectangular plates, simply supported transverse ends and free longitudinal edges, the original prescribed common axial prestress, nonnegative gap, interior point normal bolt and finite-area shear footprint. Both physical shear rows are included before membrane condensation, and relative transverse translation cancels the transverse row under Stage 4 restraints. Fix the site and any physical axial shear stiffness, including zero and hard. Set a(W)=g_W(s), K={W:g_W>=0}, K_H=K intersect ker a. The bending plus condensed shear work is A_0; G is geometric work. All quantities are continuum quantities. Let lambda_n be the first cone Rayleigh quotient of A_0+n a² against G, and H=lambda_infty.

For a prescribed target sigma use the Stage 27 coercive free spectral split of Q=A_0-sigma G=B-||J W||², where B includes condensed shear but **not** normal work. J has finitely many rows, with all free eigenvalues <=sigma included and shifted by a positive auxiliary stress. If no rows are needed the target is stable without normal stiffness; hence assume dimension m>=1. B is a coercive quadratic form on the full unpinned bending space. This split works at poles and any finite spectral index. Alternatively use Stage 33's geometry-cell split. For unit theta define the force-loaded, unpinned support
$$F(\theta,f)=\max_{W\in K}\{2\theta^TJW-B[W]-2f a(W)\},\qquad f\ge0,$$
$$F_H(\theta)=\max_{W\in K_H}\{2\theta^TJW-B[W]\}.$$
These are strictly concave quadratic maximizations over convex cones with unique fields. In particular F(theta,f) is a single unpinned Hilbert projection score in the B norm with source J*theta-f a*. It is nonnegative, convex, nonincreasing and continuous in f. No finite pressure assumption or contact shape is introduced. The general theory of convex semi-infinite optimization is useful context (see [A brief tutorial on semi-infinite optimization, 2026](https://doi.org/10.1007/s11750-026-00713-w)); the following scalar dual follows directly from convexity.

## 2. Exact force dual for any finite normal stiffness

For n>0 put
$$F_n(\theta)=\max_{W\in K}\{2\theta^TJW-B[W]-n a(W)^2\}.$$
Then
$$\boxed{F_n(\theta)=\min_{f\ge0}\left[F(\theta,f)+f^2/n\right],\qquad f_n=n a(W_n),}\tag{52.1}$$
where W_n is the unique maximizer defining F_n. To prove this, use -n a²<=-2fa+f²/n for every f. At W_n the first-order variational inequality for the penalized objective is exactly that of the force-loaded objective at f=n a(W_n). Thus W_n maximizes both and the inequality becomes equality. The scalar minimum is attained and unique by strict convexity. At n=0 use F_0=F(theta,0). By coercivity and compactness F_n decreases to F_H: compare with the hard projection, take weak limits, note a(W_n)->0, use weak closedness of the cone, and compare norms to obtain strong convergence. The same proof for the linear penalty shows F(theta,f) decreases to F_H as f->infty. These facts do not require a finite hard force. They also follow from the identity (52.1) and elementary convexity.

## 3. Necessary and sufficient normal stiffness at an arbitrary target

Define a scalar threshold N(theta) in extended nonnegative reals as follows:
* If F(theta,0)<=1, set N(theta)=0.
* Otherwise, if F_H(theta)>=1, set N(theta)=infty (meaning no finite n suffices in this direction).
* In the remaining case F_H(theta)<1<F(theta,0), put
$$\boxed{N(\theta)=\min_{\substack{f>0\\F(\theta,f)<1}}\frac{f^2}{1-F(\theta,f)}.}\tag{52.2}$$
The last minimum is attained, finite and strictly positive: the feasible interval is nonempty by convergence to F_H, is bounded away from zero by continuity at f=0, the quotient diverges at its finite open left endpoint and at infinity, since 0<=F<1.

For every finite n>=0, F_n(theta)<=1 iff n>=N(theta), with infinity interpreted as impossibility. For n>0 this follows from the attained minimum (52.1): if F0>1 a witnessing f must be strictly positive and have F<1. The endpoint F_H=1, F0>1 is indeed impossible for finite n, because F(theta,f)>=1 and equality would require f=0. At n=0 the assertion is the first case. Consequently the exact continuum **inverse normal stiffness law** is
$$\boxed{\lambda_n(s)\ge\sigma\ \Longleftrightarrow\ n\ge N_*(s,\sigma),\qquad
N_*(s,\sigma)=\sup_{\|\theta\|=1}N(\theta),}\tag{52.3}$$
for finite n. The spectral support criterion follows by maximizing the quotient ||JW||²/(B[W]+n a²) on K and applying the Stage 27 projection identity. It retains all directions and ties, without a common-block inverse. At hard normal the target is feasible iff max_theta F_H<=1, including directions with N=infty.

At sigma=H, N_* is the exact finite saturation threshold: finite saturation occurs iff N_*<infty, and all n>=N_* then give lambda_n=H. This resolves the criterion for arbitrary index as a scalar dual response plus finite-dimensional supremum. It does not evaluate that response or supremum in finite elementary operations. It improves the interpretation of the direct Rayleigh secants in Stage 42 by making the scalar threshold an attained convex-projection calculation followed by a one-dimensional minimization for each direction. For a strict directional target F_H<1 the ratio in (52.2) needs only F, not a pressure multiplier. No finite active contact partition is assumed.

## 4. Exact directional first-order coefficient, even for infinite force

Define
$$f_*(\theta)=\inf\{f\ge0:F(\theta,f)=F_H(\theta)\},$$
with infinity for an empty set. When finite the infimum is attained. If p_H is the unique hard projection, then
$$f_*(\theta)=\max\left(0,\sup_{V\in K,\ a(V)>0}
\frac{\theta^TJV-B(p_H,V)}{a(V)}\right).$$
Indeed p_H is an unpinned force-loaded maximizer precisely when its variational inequality holds on K. Homogeneity, a(p_H)=0 and B[p_H]=theta^T Jp_H give this ratio; tests with a=0 already satisfy the inequality. The coefficient is a supporting force, not an assumption of finite pressure.

The exact law at each fixed direction is
$$\boxed{n(F_n-F_H)\ \uparrow\ f_*(\theta)^2\quad(n\to\infty).}\tag{52.4}$$
The monotonicity follows directly from (52.1): n(F_n-F_H)=min_f[n(F-F_H)+f²], an infimum of nondecreasing functions. If f_*<infty it is bounded above by f_*²; any convergent subsequence of minimizing f_n must have F(f_n)->F_H and hence limit >=f_*. Since f_n²<=n(F_n-F_H)<=f_*², f_n->f_* and the limit is f_*². If f_*=infty, boundedness of n(F_n-F_H) on a sequence would force a finite cluster force with F=F_H, a contradiction. This proves the extended limit. In particular f_n=n a(W_n) converges to f_* even when infinite (in the latter case F(f_n)<=F_n->F_H prohibits any bounded subsequence).

## 5. All-index stress coefficient with a precise directional uniformity condition

At sigma=H let active directions satisfy F_H(theta)=1. They correspond exactly to B-unit hard critical projections p with Jp=theta. On such a direction f_*(theta) is the supporting force of Stage 50 in B normalization, since B(p,V)-theta^T JV=Q(p,V). Let all active f_* be finite, and assume the following upper semicontinuity at each active direction:
$$\limsup_{\eta\to\theta} f_*(\eta)\le f_*(\theta).\tag{52.5}$$
The limit includes arbitrary inactive directions. Then
$$\boxed{\lim_{n\to\infty} n(H-\lambda_n)
=\max_{W\in K_H,\ G[W]=1,\ Q[W]=0}F_N(W)^2.}\tag{52.6}$$
The maximum is attained under (52.5) by compactness of the active set and continuity of normalization; F_N is the supporting force (50.1). The lower bound is (50.2) and requires no uniformity assumption. For the upper bound take G-unit actual finite-n critical W_n. Hard compactness gives subsequences converging strongly in H2 to a hard critical W, with n a(W_n)^2->0, by weak compactness, convergence of G and equality of limiting energies. Write B_n=B+n a², delta=H-lambda_n and theta_n=JW_n/||JW_n||. For large n the denominator is nonzero, and the ray W_n gives
$$F_n(\theta_n)\ge\frac{||JW_n||²}{B_n[W_n]}=1+\frac{\delta}{B_n[W_n]}.$$
Since F_H<=1, (52.4) implies n delta<=B_n[W_n] f_*(theta_n)^2. The limit direction theta is active, with p=W/||JW|| and B_n[W_n]->||JW||². Condition (52.5) then gives the upper bound F_N(W)^2. This proves the claim on every subsequence. If any hard critical force is infinite, (50.2) already gives divergence without (52.5). The new condition is not proved universally for the plate cone.

A useful sufficient condition for finite exact saturation, requiring no simple eigenvalue, is f_*=0 at every active direction and f_*²<=C(1-F_H) at every inactive direction, for a finite constant C. Indeed F_n<=F_H+f_*²/n by (52.4), hence n>=C suffices. More generally the exact necessary and sufficient test is (52.3), even with infinite directional supporting forces off the active set.

## 6. Why zero force at every critical mode does not suffice in arbitrary cones

The Stage 50 saturation equivalence for one negative free direction cannot be promoted merely by convex-cone arguments to higher indices. A concrete finite-dimensional counterexample is
$$K=\{(x,y,z,a): x,z,a\ge0,\ xz\ge y^2\},\quad
G=x^2+y^2+z^2+a^2,\quad Q=z^2-2ay.$$
This is a closed convex cone (a rotated second-order cone times a nonnegative ray). The hard face a=0 has Q>=0, and its only G-unit hard critical field is (1,0,0,0), with zero supporting force. Use A_0=H G+Q with any H>1 so A_0 is positive definite. The hard first stress is H. Nevertheless for every n>0 choose x=1, y²=1/(2n), y>0, z=y², a=y/n. Then Q+n a²=-1/(4n²)<0, so no finite normal stiffness reaches H (n=0 follows by monotonicity). Moreover for all feasible x>0,
$$Q+n a²\ge y^4/x²-y²/n\ge-x²/(4n²),$$
and for x=0 feasibility gives y=0, so the bound remains true. With G=1, and using the displayed trial for the reverse asymptotic,
$$\boxed{\lim_{n\to\infty}n²(H-\lambda_n)=1/4.}\tag{52.7}$$
This is an abstract counterexample, not an assertion that this behavior occurs in the two rectangular plates. It shows why the directional margin in (52.3) cannot simply be dropped, and why vanishing first-order force may permit a higher-order nonsaturation law outside the one-negative interval.

## 7. Scope

All-index exact inverse threshold and directional coefficient are unconditional within the modeled cone. The stress coefficient upper law is conditional on (52.5). No universal finite special-function evaluation of F, finite saturation threshold, contact set or optimizing site has been proved. Stage 53 instead addresses the sharp singular stress law with physical shear in the one-negative-free-mode interval. The local mathematical literature on the biharmonic obstacle (e.g. [Aleksanyan, Regularity of the free boundary in the biharmonic obstacle problem](https://doi.org/10.1007/s00526-019-1638-5)) does not itself settle the extra hard point constraint. No priority claim in structural engineering is made.
