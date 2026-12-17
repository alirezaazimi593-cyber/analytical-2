# Stage 51 — Pressure-growth equivalence and regular-variation rigidity at a hard pin

[Stage 8 radial restrictions](08_RADIAL_CONTACT_AND_SITE_BOUNDS.md) · [Stage 48 cylinder rigidity](48_LOG_CYLINDER_RIGIDITY.md) · [Stage 49 normal flux](49_SPLIT_SITE_FORCE.md) · [Checks](../verification/force50_checks.py)

## 1. Main result and hypotheses

This note reduces the explicit scale-bound assumption of Stage 48 to a scalar cumulative pressure bound. It also proves a stronger classification under regular variation of the pressure, **without any angular convergence, homogeneous blow-up or constant-amplitude assumption**. In the regularly varying class with exponent strictly between zero and one, the exponent and the slowly varying factor are both determined: the only possibility is the actual strong nonzero 3/2 slit, with amplitude and ray given by the normal configurational force.

The mathematical inputs are the renormalized biharmonic potential, Stage 48's cylinder dissipation, and classical Karamata regular variation and Potter bounds (Bingham, Goldie and Teugels, [Regular Variation](https://doi.org/10.1017/CBO9780511721434), Theorem 1.5.6). Recent obstacle work cited in Stage 48 motivates the rigidity argument, but no regularity or blow-up result for a different obstacle problem is imported. This theorem is conditional on regular variation; it does not prove that the actual pressure always has that property.

Use the same general one-bolt model, with any fixed G-unit hard critical field, all physical shear stiffnesses under the original in-plane supports, any aspect and thickness ratio and any spectral index. Translate the hard pin to zero and choose a disk strictly inside the plate and shear footprint. In that disk use Stage 48 notation
$$\Delta^2 g=\nu+q\quad\text{off }0,\qquad g\ge0,\quad g(0)=0,\quad g\in H^2,\quad q\in L^2,$$
where nu=mu/D_r is the nonnegative punctured pressure divided by relative bending rigidity, supported on the zero set. The physical shear source vanishes on compact tests inside the footprint and the prestress is included in q. Choose a fixed small outer radius R_0 with no circle mass (the choice affects only finite additive constants), and define
$$M(r)=\nu(\{r<|z|<R_0\}),\quad 0<r<R_0.$$
Unlike an unweighted total reaction this is finite for every r>0, even in the singular class. All lengths are in compatible fixed units.

## 2. A renormalized potential estimate

Suppose first M(r)=O(r^-beta), 0<beta<1. Then every weighted moment integral of t(1+|log t|)^m against a localized measure is finite, by summing dyadic annuli, since beta<1. Use a smooth nonnegative cutoff of nu equal to one near zero and supported in the disk, denoted nu_c. The integral
$$P(z)=\int[\Gamma(z-\xi)-\Gamma(z)]d\nu_c(\xi),\qquad
\Gamma(z)=|z|^2\log(|z|/R_0)/(8\pi),$$
converges absolutely in local H2. Indeed the translated Hessian difference on fixed bounded sets is bounded in L2 by C t(1+sqrt(|log t|)), t=|xi|; the lower derivatives are easier using the explicit logarithmic kernel. To verify the Hessian estimate split into |z|<=2t, where scaling cancels the isotropic log t terms in the difference and the rescaled logarithmic singularities are square integrable, and |z|>2t, where the difference is bounded by C t/|z|. Integration in polar coordinates gives the stated bound. This also proves absolute convergence of the distribution integral of (delta_xi-delta_0), tested against smooth functions. Its punctured source is nu. Thus the difference Delta²(g-P)-q is supported at zero locally and is in H^-2. As in Stage 7, the Fourier characterization of H^-2 in two dimensions excludes derivatives of delta; the difference is a scalar delta. Consequently locally
$$g=P+c\Gamma+h,\qquad h\in W^{4,2}_{loc},$$
for a finite real c and Delta² h=q. The coefficient c is a renormalized distribution parameter, not the total hard normal force.

For a small r the sharper Hessian bounds for the same kernel difference restricted to B_r are
$$\|D^2(\Gamma(\cdot-\xi)-\Gamma)\|_{L^2(B_r)}
\le
\begin{cases}
C_\gamma r(t/r)^\gamma,& t\le2r,\quad \gamma<1,\\
Cr[1+\log(t/r)],&t>2r.
\end{cases}\tag{51.1}$$
For the first line use C t(1+sqrt(log_+(r/t))) by the preceding split and absorb the logarithm into (t/r)^(gamma-1); t between r and 2r follows by scaling on a fixed ball. For the second, the explicit Hessian at z-xi has isotropic part proportional to log t plus a bounded anisotropic part. Subtract the Hessian at z, rescale B_r, and use the square integrability of log(|z|/r).

Choose beta<gamma<1 and sum (51.1) using dyadic shells inward and outward from r. The inner sum is bounded by C r^(1-beta) sum 2^(-j(gamma-beta)), and the outer sum by C r^(1-beta) sum (1+j)2^(-j beta). The c Gamma and h terms contribute O(r(1+|log r|)), lower order because beta>0. Hence
$$\|D^2g\|_{L^2(B_r)}\le C r^{1-\beta}.\tag{51.2}$$
The positivity-based affine estimate of Stage 42 applies on squares about zero with g(0)=0: subtract the affine function with the same mean and mean gradient; its remainder has supremum bounded by C r times the local Hessian norm; using g>=0 at opposite points bounds the affine slope by C times that norm. Thus (with a slightly enlarged ball for the square)
$$\|\nabla g\|_{L^2(B_r)}\le C r^{2-\beta},\qquad
\|g\|_{L^2(B_r)}\le C r^{3-\beta}.$$
This avoids assuming a classical gradient at zero or a pointwise Hessian bound.

## 3. Equivalence of the field and pressure scale bounds

For every 0<beta<1 put kappa=2-beta. The preceding estimates and rescaling give one implication of the following equivalence:
$$\boxed{M(r)=O(r^{-\beta})\quad\Longleftrightarrow\quad
\sup_{0<r<r_0}\|r^{-(2-\beta)}g(r\,\cdot)\|_{H^2(\{1/2<|z|<2\})}<\infty.}\tag{51.3}$$
For the converse take a nonnegative smooth cutoff equal to one on a dyadic shell r<=|z|<=2r and supported on a slightly wider punctured shell. Its Hessian L2 norm is O(r^-1), and its L2 norm is O(r). Pair the distributional equation with it. By the annular field bound the shell pressure is bounded by C r^(kappa-2)+O(r||q||_2)=O(r^-beta). Sum dyadic shells outward to a fixed radius; the geometric series converges after division by r^-beta. The remaining outer pressure is finite. A finite cumulative measure also satisfies the upper bound; this theorem does not equate an upper bound with a nonzero pure power law.

If r^beta M(r) has a positive limsup under the upper bound, the rescaled field has a nonzero subsequential limit. Otherwise all limits would be zero (strong annular H2 by Stage 48), and each shell mass would be o(r^-beta) by the same cutoff estimate. Dominated summation of outer shells would give r^beta M(r)->0, a contradiction. It follows from Stage 48 that beta must be 1/2 whenever the upper bound and positive limsup hold. At beta=1/2, by (49.5) either the normal flux is zero, the field rescaling tends to zero and r^(1/2)M(r)->0, or the flux is nonzero and the full strong slit holds. In the latter case the weak rescaled pressure convergence on annuli and the geometric tail bound give
$$\boxed{\lim_{r\downarrow0}\sqrt r\, M(r)=3A,\quad
\lim_{r\downarrow0}\sqrt r\,\mu(\{r<|z|<R_0\})=3D_r A.}\tag{51.4}$$
For clarity the mass on any scaled shell 1<|z|<B tends to the slit value 3A(1-B^-1/2); the scaled outer tail is at most C B^-1/2 plus a vanishing finite-radius part. The slit pressure has no mass on circles, so shell mass convergence is valid. Taking B->infinity proves (51.4).

## 4. Stronger theorem: regularly varying pressure without a pure-power bound

Assume only that M is regularly varying at zero with index -beta, 0<beta<1, meaning
$$\frac{M(cr)}{M(r)}\longrightarrow c^{-\beta}\quad\text{for every }c>0.\tag{51.5}$$
Thus M(r)=r^-beta L(r) with positive slowly varying L, which may initially vanish, diverge, or oscillate. No angular behavior is assumed. The regular-variation theorem is
$$\boxed{\beta=\tfrac12,\qquad
L(r)\longrightarrow \sqrt{\frac{4|P_N(W)|}{\pi D_r}}>0,\qquad
r^{-3/2}g(r\,\cdot)\longrightarrow
A G_{\rm slit,e}\text{ strongly in }H^2_{\rm loc},}\tag{51.6}$$
where A and e are exactly (49.5). In particular no nonconstant slowly varying correction survives in the leading pressure coefficient. We prove it in three steps.

**Step 1: scale-normalized compactness.** Choose epsilon>0 with beta-epsilon>0 and beta+epsilon<gamma<1. The Potter bound gives for all sufficiently small r,t
$$M(t)/M(r)\le C\max\{(t/r)^{-\beta+\epsilon},(t/r)^{-\beta-\epsilon}\}.$$
In particular the weighted potential converges as in Section 2. In (51.1), divide the inner and outer sums by r M(r) and use the two powers above. Both geometric sums converge uniformly; shells outside a fixed small radius and c Gamma contribute O(r(1+|log r|))=o(r M(r)), since M grows faster than a smaller positive power. Consequently
$$\|D^2g\|_{B_r}\le C r M(r),\quad
\|\nabla g\|_{B_r}\le C r^2 M(r),\quad
\|g\|_{B_r}\le C r^3 M(r).$$
Define U_r(z)=g(rz)/(r² M(r)). For each fixed R the preceding bounds at radius rR yield bounded H2 on B_R, and Section 2 of Stage 48 yields precompact H2 on compact punctured annuli (the rescaled L2 forcing tends to zero, its norm being at most C_R r||q||_2/M(r)). Dyadic summation using the Potter bound also controls the rescaled Hessian norm on shrinking balls uniformly by C R^(1-beta-epsilon); lower derivatives follow from the same positivity estimates. Hence subsequences converge strongly in H2 on every compact ball, and locally uniformly. Their limit U is a nonnegative principal obstacle solution, U(0)=0.

The rescaled punctured pressure nu_r=(z->z/r)_# nu / M(r) has a locally weak limit off zero. Its radial pushforward is uniquely determined by (51.5):
$$\nu_*(\{a<|z|<b\})=a^{-\beta}-b^{-\beta}\quad(0<a<b).$$
Indeed the radial measures converge vaguely to beta t^(-beta-1)dt by the convergence of tails on every fixed positive interval; the limiting radial measure has no atoms, so the shell identities pass to the weak limit. Positivity, uniform field convergence and the equation give Delta²U=nu_* off zero and complementarity. The limit cannot be zero since the shell mass is nonzero. Moreover, for every R>0, the norm estimates for g at rR and the exact fixed-R ratio in (51.5) imply
$$\|D^2 U\|_{B_R}\le C R^{1-\beta},\quad
\|\nabla U\|_{B_R}\le C R^{2-\beta},\quad
\|U\|_{B_R}\le C R^{3-\beta}.$$
The constant is the same for all R after taking the limit; this is a global scale bound on U, not a pure-power assumption on g.

**Step 2: two-ended cylinder rigidity.** Put kappa=2-beta and use the cylinder of Stage 48 for U, now defined for all real t with zero forcing. Its H2 and H3 unit-strip bounds are uniform on the whole line by the preceding global estimates and local positivity regularity. The energy (48.1) is nondecreasing and has uniformly bounded unit-interval averages, so it has finite limits at both infinities and the total dissipation is finite. As in Stage 48, every translation sequence to either infinity has a subsequence converging strongly in H2 on compact strips to a t-independent profile. None of these limits is zero: every further rescaling R^-kappa U(Rz) has the same nonzero radial shell pressure law because beta=2-kappa, and weak distribution convergence preserves it. The homogeneous classification S13 therefore forces kappa=3/2, beta=1/2. Every homogeneous limit is a slit with the **same amplitude** 1/3 since its shell pressure is 3A(a^-1/2-b^-1/2) and the radial law has coefficient one.

The cylinder energy of a stationary slit depends only on its amplitude, not its rotation (all angular integrals are rotation invariant). Along each limiting sequence the unit-strip averages of the energy converge to that value: all terms involving at most second derivatives converge strongly, and the term <u_ttt,u_t> vanishes in the average because u_t tends strongly to zero and u_ttt is bounded in L2. Therefore the two energy limits are equal. By monotonicity and the strict positive coefficients of (48.1) the dissipation is identically zero, hence U itself is t-independent. We have proved that **every** original scale-normalized subsequential limit U_r is a pure slit of amplitude 1/3, without assuming any angular asymptotic or excluding a rotating/nonhomogeneous profile by hypothesis.

**Step 3: force selects the slowly varying factor and orientation.** With beta=1/2, U_r=g(rz)/(r^(3/2)L(r)). Evaluate the exact radius-independent normal translation flux (49.3). The common and geometric remainder in Stage 49 can be bounded by O(r^alpha) for some alpha>0, using common v in C2,1/2 and the gradient Lp estimate with p=8. Since a positive slowly varying function and its reciprocal grow more slowly than every negative power, r^alpha/L(r)^2->0. Scaling the principal flux and dividing by L(r)^2 gives
$$\frac{P_N(W)}{L(r)^2}=\mathcal J(U_r)+o(1),$$
where J is the fixed annular relative-bending flux including D_r. Along every subsequence admitting a limit U, (49.4) at amplitude 1/3 gives J(U)=-(pi D_r/4)e. Thus
$$\frac{|P_N(W)|}{L(r)^2}\longrightarrow\pi D_r/4.$$
If P_N were zero this would be impossible; it follows that L has the positive finite limit in (51.6). The vector identity then selects the same direction e=-P_N/|P_N| for every subsequential limit. All scales therefore converge strongly with the amplitude A=L_limit/3 and the direction (49.5). This proves (51.6), including full convergence rather than merely a subsequential homogeneity statement.

## 5. Consequences and unresolved issue

At a unique critical interior hard optimum, P_N=-P_S by Stage 49. If its infinite punctured pressure is regularly varying with an exponent strictly between zero and one, the above theorem determines the actual slit amplitude and orientation from the shear placement slope. In the normal-only case P_S=0, so no such regularly varying infinite-pressure law is possible at a stationary unique-mode interior optimum. For a nonstationary hard pin with regular variation in the stated class, the normal-only transfer of Stage 11 applies whenever its separate one-negative-mode hypotheses hold. With physical shear and any spectral index, (49.7) gives the proved lower stress coefficient. The matching arbitrary-index upper transfer is not claimed.

Neither global H2 control nor (48.1) has yet established regular variation, a pure-power bound or nondegeneracy at every infinite-reaction pin. Borderline growth at beta=1, irregular oscillating growth without a regular-variation limit, and the full exact global placement and contact boundary remain unresolved. The slowly varying unbounded case beta=0 was treated by the separate slow-growth exclusion of Stage 8 under its hypotheses; it is not included in this proof. The result is a restriction on actual admissible hard critical fields, not a universal finite elementary optimizer formula.
