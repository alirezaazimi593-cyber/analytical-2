# Stage 50 — Exact hard-normal saturation and mode-tie selection with physical shear

[Stage 6 scalar deficit](06_FINITE_PHASE_AND_SATURATION.md) · [Stage 25 force signs](25_FORCE_SIGNS_AND_CONTACT.md) · [Stage 42 hard limit](42_UNIFORM_HARD_LIMIT.md) · [Stage 49](49_SPLIT_SITE_FORCE.md)

## 1. Setting and result

A finite normal spring approaching a hard point has a stress deficit whose sharp behavior depends on the hard critical fields. The earlier finite-reaction selection was derived in specific reduced-gap spectral ranges or for normal-only. This note establishes an exact fixed-site result with physical shear, either sign of the critical carrier, and all ties in the **one-negative-free-mode** interval, without inverting the common block. It also gives an unconditional lower bound at any spectral index. It does not assume a finite pressure measure at the pin.

Use the original geometry and supports for arbitrary positive dimensions and thicknesses. At fixed site and physical shear, let
$$A_0[W]=D_1B[w_1]+D_2B[w_2]+k(s)\ell_s(W)^2,\quad
a(W)=g_W(s)\ge0,\quad K=\{W:g_W\ge0\},$$
$$Q[W]=A_0[W]-H G[W],\qquad H=\lambda_{\infty,k_{sX}}(s).$$
Use the associated symmetric bilinear Q(U,V). The exact physical shear condensation includes both rows, with the transverse row canceled by the specified free relative translation; hard axial shear uses k=1/M. The cone K is unpinned; the hard cone is K intersect {a=0}. By definition Q>=0 there. At any hard critical W, Q[W]=0, and Q(W,V)>=0 for every V in the hard cone (one-sided variation). For a nonzero hard critical field define its supporting normal force in its chosen amplitude normalization:
$$\boxed{F(W)=\max\left(0,\sup_{\substack{V\in K\\a(V)>0}}
\frac{-Q(W,V)}{a(V)}\right)\in[0,\infty].}\tag{50.1}$$
This is precisely the least nonnegative coefficient F such that Q(W,V)+F a(V)>=0 on the unpinned cone, with complementarity at W. Common variations are reversible, so it agrees with the relative residual supporting force of Stages 7/25 when finite. Positive scalar rescaling of W rescales F by the same factor.

## 2. Unconditional lower bound, including all mode ties

For every G-unit hard critical W and every test V in K with b=a(V)>0 and d=-Q(W,V)/b>0, the field W+epsilon V is admissible at finite normal stiffness. At target H its work is
$$Q[W+\epsilon V]+n a(W+\epsilon V)^2=-2\epsilon d b+
\epsilon^2(Q[V]+nb^2).$$
Choose epsilon=d/(nb). Then the target equals -d²/n+O(n^-2), and G[W+epsilon V]->1. This proves
$$\boxed{\liminf_{n\to\infty} n[H-\lambda_{n,k_{sX}}(s)]
\ge \sup_{\substack{W\ \mathrm{hard\ critical}\\G[W]=1}}F(W)^2.}\tag{50.2}$$
The statement includes infinity. In particular **any** critical ray with infinite force implies a slower-than-inverse-n stress deficit even if another ray has finite force. A necessary condition for finite exact normal saturation is F(W)=0 on every hard critical ray. In fact if finite n reaches H, all hard critical fields also minimize the finite-n problem, and first variation of the finite-normal energy, whose normal derivative is zero at a(W)=0, gives this condition directly. No single-negative-mode assumption was used for (50.2).

## 3. Exact inverse-stiffness coefficient and saturation when one free direction is negative

Let lambda_1^0 be the simple first free two-plate stress and lambda_2^0 the next free stress counted with multiplicity. Assume
$$\lambda_1^0<H<\lambda_2^0.\tag{50.3}$$
This is a spectral interval, not a geometric restriction to a particular aspect ratio. It excludes equal-thickness first-mode degeneracy and other higher-index cases, which remain covered by Section 2. Let e be the G-unit free first eigenfield and c(W)=G(W,e). The free form minus H G is strictly coercive on c=0 in the bending norm, and adding the condensed shear preserves this property. Thus Q is strictly convex and coercive on the complement, although it is not globally convex.

For each sign i in {+1,-1} use the convex section K_i=K intersect {c(W)=i}. Its hard subset is nonempty: a common displacement (both plates equal) in the free first scalar shape has nonzero first thin carrier and can be scaled with either sign, and has zero gap. Under (50.3) the simple first free field belongs to only one plate; both plates share the scalar geometry, so this construction applies. Every nonzero critical field has nonzero carrier, since Q is positive on the complement. Minimization of Q on each hard section attains a unique field W_i by coercivity and strict convexity; denote its value h_i>=0. Let I={i:h_i=0}. It is nonempty. These are exactly all oriented hard critical rays, up to positive scaling; thus there are at most two, and both must be retained if tied.

For each active section put
$$\Psi_i(n)=-\min_{W\in K_i}[Q[W]+n a(W)^2]\ge0,\qquad F_i=F(W_i),\quad G_i=G[W_i]>0.$$
All section minima exist uniquely by complement coercivity, and as n->infinity their minimizing fields converge strongly in H2 to the corresponding W_i, even for inactive sections. To see this, compare with the hard minimizer; bounded complement norm gives a weak limit, n a² bounded gives a->0, compactness preserves the cone and carrier, and lower semicontinuity plus the upper trial forces convergence of the values and the quadratic complement norm. This yields strong convergence and vanishing penalty. Inactive section penalized minima thus eventually stay strictly positive at H.

The exact asymptotic of each active section follows from (50.1). If F_i is finite, every W in K_i obeys
$$Q[W]=2Q(W_i,W)+Q[W-W_i]\ge-2F_i a(W),$$
because W-W_i has zero carrier and Q[W_i]=0. Consequently Psi_i(n)<=F_i²/n. Conversely choose any V in K with b=a(V)>0 and d=-Q(W_i,V)/b>0. The carrier-preserving perturbation
$$W_\epsilon=(1-\epsilon c(V)/i)W_i+\epsilon V$$
is feasible in K_i for sufficiently small positive epsilon and has opening epsilon b. Its target work is -2epsilon d b+epsilon² Q[V-(c(V)/i)W_i]+n epsilon² b². Take epsilon=d/(nb), then let the test ratios approach F_i. This proves
$$\boxed{\lim_{n\to\infty}n\Psi_i(n)=F_i^2}\tag{50.4}$$
in the extended real sense (if F_i=infinity the lower bound alone suffices). If F_i=0 the upper inequality proves Psi_i(n)=0 for every n>=0; if F_i>0 any finite n gives strict negative target on a sufficiently small perturbation, so Psi_i(n)>0.

Relate these section deficits to the **moving critical stress**, not just the fixed hard-target work. A section minimizer at H has G tending to G_i and Rayleigh comparison gives H-lambda_n>=Psi_i(n)/G[W_{i,n}]. For the reverse comparison, take a G-unit actual finite-n critical field. Its carrier magnitude is bounded below by
$$|c(W)|^2\ge\frac{\lambda_2^0-H}{\lambda_2^0-\lambda_1^0}>0$$
from free spectral comparison and nonnegative connector work. Rescale positively to c=i. Along subsequences the rescaled fields converge strongly to an active W_i by the hard-limit compactness argument (the target stress tends to H by Stage 42, normal penalty vanishes in the energy limit). No inactive section can give negative target work for large n. At the rescaled finite-n field, (H-lambda_n)G[W]=-Q[W]-n a²<=Psi_i(n). These bounds establish, with no uniform pressure assumption,
$$\boxed{\lim_{n\to\infty}n[H-\lambda_{n,k_{sX}}(s)]
=\max_{i\in I}\frac{F_i^2}{G_i}.}\tag{50.5}$$
If the maximum is infinite, the conclusion is divergence; if it is positive finite, this is the exact first-order stress coefficient; if it is zero, the following stronger statement holds:
$$\boxed{\exists n_0<\infty:\lambda_{n,k_{sX}}(s)=H\ \forall n\ge n_0
\quad\Longleftrightarrow\quad F_i=0\text{ for every }i\in I.}\tag{50.6}$$
Indeed if all forces vanish, every active section is stable for all n and inactive sections are stable for sufficiently large n; the zero-carrier section is strictly stable. Homogeneity then gives global target stability. Necessity follows from Section 2. This theorem does not require the hard stress to be below the normal compatibility ceiling, nor a positive free common block, nor a prescribed sign of the critical ray.

If both critical rays have finite force, the larger squared force per geometric norm controls the actual stress deficit, rather than an arbitrary ray or the smaller force. More generally the above comparison gives the exact equivalent of the deficit to max_i Psi_i(n)/G_i when that maximum is positive for large n, even if no finite 1/n coefficient exists. It follows by sandwiching the finite number of denominators converging to their G_i. The functions Psi_i remain convex-section obstacle responses; a universal sharp exponent for the infinite-force class has not been evaluated by (50.5).

## 4. Limits of the new result

Equation (50.2) is unconditional for all spectral indices and equal thickness. Equations (50.5)–(50.6) require (50.3). At multiple negative free directions the section parameter is vector-valued and near-critical directions can affect the upper coefficient; finiteness of individual reactions does not by itself prove a uniform upper law. Optimization over site is another distinct question: a pair of tied rays can split when the site moves, so maximizing over site cannot simply be interchanged with the maximum in (50.5). No such interchange is asserted.

The local finite-force criterion, the cylinder rigidity theorem of Stage 48 and the slit lower coefficient of Stage 49 apply in the presence of the same physical shear. The outstanding question is a scale bound and nondegeneracy theorem for every infinite-reaction hard pin (or a classification of additional possibilities), plus the matching transfer beyond the already established cases. The finite normal saturation test and the coefficient are exact mathematical identities in the stated interval but still need the actual hard critical fields to evaluate their numerical values. The general finite elementary/special-function solution of the active-contact profile and optimizing coordinates remains open. No new reference value is claimed.
