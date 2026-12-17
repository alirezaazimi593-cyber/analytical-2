# Stage 79 — Shear-shifted spectral index and inverse law at a neutral pole

[Stage 50 signed sections](50_HARD_NORMAL_MODE_SELECTION.md) · [Stage 59 growth](59_INVERSE_CLUSTER.md) · [Stage 72 force continuity](72_PRESSURE_TIGHTNESS.md) · [Stage 76 projection](76_MOVING_PROJECTION_FORCE.md)

## 1. Use the actual shear-condensed spectrum, rather than the free plates

Keep the original rectangular pair with all dimensions and thicknesses arbitrary, finite-area interior physical bolt patch, nonnegative gap, prescribed common prestress and hinge/roller in-plane restraints. The two physical shear rows are included before releasing the free relative transverse translation; the retained axial shear contributes k ell_s², with k=(M_x+1/k_sX)^(-1) including its finite hard limit. Let A_0 be the bending-plus-shear quadratic form with **normal stiffness zero**, not the bending-only free spectrum. Consider its unconstrained generalized eigenvalues alpha_j against geometric work G, counted with multiplicity. These are bilateral spectral values; the unilateral no-normal first stress may be higher.

The variational spectral decomposition follows from coercivity of A_0 and compactness of G. The free bending-only eigenvalues lambda_j^0 obey
$$\lambda_j^0\le\alpha_j\le\lambda_{j+1}^0$$
by the min-max principle: the nonnegative condensed shear has rank at most one, and intersecting the first j+1 free directions with the kernel of ell leaves at least j directions. Thus the relevant negative index may be reduced by physical shear. No inequality asserting that this reduction always occurs is used.

Let H denote the first hard-normal cone stress, Q=A_0-HG, K the nonnegative gap cone, a(W)=g_W(s), and E the compact normalized hard critical set. When H=alpha_1 the entire form Q is nonnegative and every normal stiffness, including zero, attains H by a hard trial. Otherwise assume
$$\boxed{\alpha_1<H\le\alpha_2.}\tag{79.1}$$
This means precisely one strictly negative direction, with possibly arbitrarily many neutral directions at the equality endpoint. The eigenfield e of alpha_1 is simple and G-unit. Put c(W)=G(W,e). Then Q is positive semidefinite on c=0, strictly coercive there when H<alpha_2. This condition is weaker than the bending-only one-negative interval of Stage 50; in particular that earlier condition did not include neutral poles or the shifted eigenvalues.

Assume zero leading normal flux (all hard reactions finite by Stage 54). Stage 72 gives finite F_*=max_E F_N. Under the strict inequality H<alpha_2 no further condition is needed for the conclusions below. At H=alpha_2 impose the following **sign coverage** condition: for each sign i in {+,-} for which some W in K has Q[W]<0 and sign c(W)=i, there exists V_i in E with sign c(V_i)=i. It is enough that both signs have nonzero-carrier hard critical fields; the condition is weaker when only one sign can give negative work. It does not assert such coverage at every pole.

Then
$$\boxed{\lim_{n\to\infty} n(H-\lambda_n)=F_*^2,\qquad
\lim_{n\to\infty} n a(W_n)=F_*}\tag{79.2}$$
for all G-unit actual finite winners. Moreover finite exact normal saturation occurs iff F_*=0. At a covered pole with F_*=0 there is in fact saturation already at n=0. These statements require no quadratic growth, discrete critical set or finite-contact topology.

## 2. A direct spectral comparison without selecting section minimizers

For any V in E with nonzero carrier and any W in K with the same carrier sign, put t=c(W)/c(V)>0. Then W-tV has zero carrier, so
$$Q[W]=2t Q(V,W)+Q[W-tV]\ge -2t F_N(V)a(W).$$
Here Q[V]=0, and the last inequality is the definition of the finite supporting force. For G-unit actual finite W at normal stiffness n, write N=n a(W) and delta=H-lambda_n. The exact inequality is
$$\boxed{n\delta+(N-tF_N(V))^2+nQ[W-tV]\le t^2 F_N(V)^2.}\tag{79.3}$$
This holds also when the zero-carrier complement has a neutral subspace: all terms on the left are nonnegative. No common-block inverse, strictly convex carrier section, or hard-feasible perturbation with arbitrary sign is required. If c(W)=0 then Q[W]>=0 directly. Any V in E with c(V)=0 belongs to the kernel of Q on the entire space: the spectral expansion has no negative contribution on the complement, so Q[V]=0 implies all its components of positive Q weight vanish, and Q(V,e)=0. Its supporting force is zero.

## 3. Limit and saturation

By compactness every sequence of G-unit actual finite winners has a strongly convergent subsequence to W in E. Consider an unsaturated sequence (delta>0); then Q[W_n]<0 and c(W_n) is nonzero. If c(W) is nonzero, choose V=W in (79.3), with t->1, so limsup n delta<=F_N(W)^2<=F_*². This always applies under H<alpha_2 because a G-unit member of E cannot have zero carrier with strict complement positivity. At H=alpha_2 the remaining possibility is c(W)=0. Pass to a constant sign subsequence of c(W_n) and use the covered V_i. Then t->0 and (79.3) gives n delta->0. Combining the upper bounds with the unconditional Stage 50 lower bound proves the first limit in (79.2). Saturated sequences have zero deficit, so they do not affect the upper bound. Concavity secants as in Stage 76 prove the second limit for every actual finite winner, not merely differentiable stiffnesses. When F_*>0, neutral hard cluster fields are excluded on unsaturated sequences by the positive lower bound; all cluster fields maximize the hard force.

If saturation occurs at any finite n, every hard critical field is also a finite minimizer there; its normal opening is zero, so first variation forces F_N=0 (Stage 50). Conversely let F_*=0. If H<alpha_2 and arbitrarily large stiffnesses are unsaturated, the preceding comparison with their nonzero-carrier hard limit gives Q[W_n]>=0 for all sufficiently late members, a contradiction. Monotonicity then gives saturation at some finite threshold. If H=alpha_2 with sign coverage, any W with Q[W]<0 would admit the comparison with a covered V of the same sign and force zero, again a contradiction. Thus Q>=0 on the whole unpinned gap cone, and saturation already holds at zero. No claim is made that sign coverage is necessary for the inverse law.

If an infinite hard reaction exists, n delta diverges by Stage 50 and the square-root law of Stage 55 applies; the present finite-force proof is not used. At a neutral pole with an uncovered negative-work sign, actual finite winners can approach neutral hard fields while the signed comparison lacks a nonzero-carrier hard test in that sign. The result does not resolve that case, nor higher negative index in general. Evaluation of the full finite-spring contact eigenfield and optimizing coordinates in a finite special-function class is still open; the present result expands the rigorously solved inverse-asymptotic region, not the finite closed-form region.
