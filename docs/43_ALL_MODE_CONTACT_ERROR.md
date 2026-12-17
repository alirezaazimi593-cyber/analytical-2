# Stage 43 — Pressure-free all-mode contact error and certified global recovery

[Stage 27](27_GENERAL_PROJECTION_AND_WIDTH.md) · [Stage 33](33_CRITICAL_FIELD_COORDINATES.md) · [Stage 36](36_POSITIVE_CONTACT_QUADRATURE.md) · [Stage 42](42_UNIFORM_HARD_LIMIT.md) · [Checks](../verification/hard_contact42_43_checks.py)

## 1. Scope and mathematical inputs

This result extends the contact error certificate from the finite-pressure/one-low-mode setting of Stage 37 Section 6 to arbitrary spectral index, all mode ties, and both hard rows. The new input is a single computable integral gap between finite primal and dual supports; the error bound does not require the mass or even a measure representation of the pressure. It is an a posteriori bound, not an a priori algebraic rate in the number of contact nodes.

Relevant recent work includes [Error estimates for perturbed variational inequalities of the first kind](https://doi.org/10.1007/s10092-025-00660-1), Calcolo 62 (2025), and Henrion–Rudi, [Solving moment and polynomial optimization problems on Sobolev spaces](https://doi.org/10.1137/24M163133X) (2025). These address different VI perturbations and moment hierarchies. Here a finite-rank spectral observation and a spherical integral convert a directional primal/dual certificate into a uniform error. The proof below derives this estimate directly; neither a Laplacian obstacle regularity theorem nor an SOS convergence rate is transferred to the biharmonic buckling cone. No novelty priority claim is made.

Keep the general original rectangular family and support convention, including strictly interior positive-area patch, point normal, two physical shear rows before membrane elimination, and the nonnegative gap. In the proof any coercive Hilbert bending form with bounded gap evaluations, a closed feasible cone and finite-rank observation suffices. Use either Stage 27's free-mode split, including zero/pole modes, or the geometry-only Stage 33/36 split
$$B=A_s-\sigma R,\quad J=\sqrt{\sigma}C,\quad R=G-\|C\cdot\|^2\ge0,\quad Q_\sigma=B-\|J\cdot\|^2.$$
Here A_s is the condensed physical work, not the shear patch. The working space includes the hard pin if prescribed. Choose 0<sigma<=U with the Stage 33 grid ensuring B>=A_s/2. All notation B in this note denotes this target-positive form, not the scalar plate form. Let m be the number of Euclidean observation coordinates of J; discard unused zero directions if desired. Define
$$b_0=\|J\|_{B\to\mathbb R^m}^2,\quad b\ge b_0>0.$$
For the geometry grid one can take b=2U/l_0 using A_s>=l_0 G and ||C W||^2<=G; an exact smaller b is the largest eigenvalue of JPJ*, P=B^{-1}. If J=0 the support is zero and strict stability follows from B>0.

## 2. Two convex supports and a finite primal lower function

Let K be the full cone g>=0 and K_Z the relaxation at a finite list Z of gap evaluation nodes; the linear hard conditions remain in both spaces. For theta in R^m (not necessarily unit) define
$$r_\theta=P J^*\theta,\quad p(\theta)=\Pi_K^B r_\theta,\quad p_Z(\theta)=\Pi_{K_Z}^B r_\theta,$$
$$F(\theta)=\|p(\theta)\|_B^2,\quad F_Z(\theta)=\|p_Z(\theta)\|_B^2.$$
By the projection theorem,
$$F=\max_{W\in K}(2\theta^T JW-B[W]),\qquad
F_Z=\max_{W\in K_Z}(2\theta^T JW-B[W]).$$
These are finite-valued convex differentiable functions on the entire direction space. The gradients are 2Jp and 2Jp_Z respectively. To see differentiability without assumptions on active sets, compare the objectives at the old and new projections; the remainders are bounded by 2||theta'-theta|| ||J(p'-p)||. Metric nonexpansiveness gives ||p'-p||_B<=sqrt(b)||theta'-theta||. Consequently both gradients are 2b-Lipschitz. The functions are positively homogeneous of degree two (the cones need not be symmetric).

For any finite admissible list Y_i in K, define the computable lower function
$$L(\theta)=\max_i \frac{[(\theta^T JY_i)_+]^2}{B[Y_i]},$$
including zero, excluding zero denominators. Maximizing along each nonnegative ray proves L<=F<=F_Z. All finite dual scores F_Z follow exactly from Stage 36's active subset formula, with continuum response entries as inputs. The finite primal entries are known for any supplied feasible trials. Let dmu be normalized surface measure on the sphere and compute or upper-bound
$$I=\int_{\mathbb S^{m-1}}(F_Z-L)\,d\mu.$$
A certified upper bound I^+ is enough. For example partition the sphere into cells of diameter at most rho, select points theta_i, and use weights equal to cell surface probabilities. Since each F_Z and L is 2b-Lipschitz on the unit ball (the maximum in L preserves this bound), I^+=sum weights*(F_Z-L)(theta_i)+4b rho is safe. Certified weights and response values may be enclosed as well. No probability sampling assumption is needed.

## 3. Uniform error from one scalar integral

**Theorem.** Set
$$c_m=\frac{|B^{m-1}|}{2^{m-1}|\mathbb S^{m-1}|},\qquad
\mathcal E=\min\left\{b,\left(\frac{2 I^+(6b)^{(m-1)/2}}{c_m}\right)^{2/(m+1)}\right\}.$$
The zero-dimensional volume is one and S^0 has mass two before normalization. Then for every unit theta,
$$\boxed{0\le F_Z(\theta)-F(\theta)\le\mathcal E,\qquad
\|p_Z(\theta)-p(\theta)\|_B\le\sqrt{\mathcal E}.}\tag{43.1}$$
Also the sharper pointwise bound F_Z-L is always available.

**Proof.** Set D=F_Z-F. It is nonnegative, differentiable, homogeneous of degree two for positive scaling and has 4b-Lipschitz gradient. On the sphere 0<=D<=b. Let E=max D, attained at theta_*. For E=0 the result follows. At a maximizer the tangential gradient vanishes and homogeneity gives grad D(theta_*)=2E theta_*. The two-sided quadratic Taylor bound for a 4b-Lipschitz gradient gives, at unit theta,
$$D(\theta)\ge E+2E\theta_*^T(\theta-\theta_*)-2b\|\theta-\theta_*\|^2
=E-(E+2b)\|\theta-\theta_*\|^2.$$
Thus D>=E/2 within chordal distance r=sqrt(E/(6b))<=1. In coordinates centered on theta_*, the spherical graph (sqrt(1-|u|^2),u), |u|<=r/2, lies inside this cap and has area element at least du. Its normalized measure is at least c_m r^(m-1), also valid for m=1 by counting one of two points. Integrating gives I^+>=I>=E c_m(E/(6b))^((m-1)/2)/2, proving the claimed bound. Finally the projection optimality inequality on the larger cone gives ||p_Z-p||_B^2<=F_Z-F because p belongs to K_Z. No finite multiplier, nondegeneracy or differentiability of a contact boundary is used.

The exponent is 2/(m+1), not a claim of sharpness. The bound can be weak in high dimension. The Stage 27 free-mode split reduces m at a given target, while the fixed cell split permits purely geometric selection and the simple stress bound below.

## 4. Direct stress enclosure at arbitrary spectral index

Let h_Z=max_sphere F_Z, which is exactly a finite matrix/face-eigenvalue calculation given response entries by Stage 36. Set
$$h_L=\max\{0,h_Z-\mathcal E,\max_i\|JY_i\|^2/B[Y_i]\}.$$
Then h_L<=h=max_sphere F<=h_Z. The last lower term is the exact maximum of L over the sphere; it needs no directional optimization. In the geometry grid split,
$$\boxed{\max\{\lambda_0,\sigma/\max(1,h_Z)\}
\le\lambda(s)\le
\min\{U,\sigma/\min(1,h_L)\}.}\tag{43.2}$$
Use U for the upper bound if h_L=0. Indeed h=sup_{W in K} sigma||CW||^2/(A_s[W]-sigma R[W]). The lower estimate is Stage 36's inequality. For the upper estimate if h>=1 then the sign test gives lambda<=sigma. Otherwise choose a maximizing nonzero W (or a maximizing sequence with h>0); A_s= sigma R+sigma||CW||^2/h at the maximum. Since G=R+||CW||^2, the quotient is at most sigma/h. Replacing h by h_L proves (43.2).

At a relaxed critical target sigma=lambda_Z(s), h_Z=1. In particular, if Ecal<1,
$$\boxed{0\le\lambda(s)-\lambda_Z(s)
\le\sigma\,\mathcal E/(1-\mathcal E).}\tag{43.3}$$
This is a direct error on the **continuum** critical stress, with no restriction on the negative spectral index. It does not require knowing the true critical target or assuming a pressure with finite total mass. A finite trial certificate may of course give a stronger upper bound than (43.2). The scalar integral is useful particularly for uniform field error, not a claim that it is always cheaper than evaluating h_Z.

At the true critical target, each maximizing direction F(theta)=1 selects p(theta) with B[p]=1 and Jp=theta. If d_z is a gap evaluation, or any other bounded observation, then
$$|d_z(p_Z-p)|\le\sqrt{d_z P d_z^*\,\mathcal E}.\tag{43.4}$$
This bounds the gap, signed shear observation, and finite normal force (multiply the pin observation by n) for each critical ray, not just a selected simple mode. A strictly positive lower gap certifies opening. A small computed gap does not certify contact; use the exact limiting contact construction of Stage 39. There is no finite hard normal reaction asserted here.

## 5. Exact convergence and finite tolerance for global placement

At fixed s,sigma, nested dense contact dictionaries yield F_Z down to F: their cones decrease to K by continuity of gaps, bounded projection sequences have weakly convergent subsequences, and norm comparison gives convergence to the unique projection. Dense feasible ray lists of Stage 24/34 yield L up to F by continuity of the objective. All three are continuous in theta, so both convergences are uniform on the sphere by Dini's theorem. Hence I tends to zero and (43.1) certifies all directions at once. This works at hard pins even if all finite pressure approximations have unbounded masses. With certified response entries and trial integration, each prescribed positive directional error is eventually certified; the number of nodes is not given in advance. No uniform rate in the dictionary size is inferred.

For a strict stability or instability target the finite tests h_Z<1 or h_L>1, respectively, terminate along these refinements, since h differs strictly from one. Equality cannot be guaranteed to terminate in finite arithmetic. Bisection with the two-sided interval or enumerating rational targets gives finite site-stress intervals to any prescribed positive accuracy. For completeness, with rational targets and positive error tolerance, one can interleave all target refinements until a certified lower and upper target are within that tolerance; strict tests on both sides of any interior true stress eventually succeed, and the endpoints lambda_0,U are available as non-strict bounds. This avoids waiting on a query exactly equal to a root.

Now take a finite site cover of radius delta, nodes s_i, and site intervals l_i<=lambda(s_i)<=u_i. Let D_s be any certified global Lipschitz constant from Stage 37. The exact continuum optimizer value satisfies
$$L_*=\max_i l_i\le\lambda_*\le U_*=\max_i u_i+D_s\delta.$$
A ball centered at s_i of radius delta may be removed from the possible optimizer set wherever its upper bound u_i+D_s delta<L_*. More generally the intersection of the upper envelopes min_i(u_i+D_s|s-s_i|) >= L_* contains every maximizing site. Refining nested covers and intervals, keeping all preceding necessary sets, recovers the full maximizing set including ties. Given any positive desired stress tolerance, choose delta so D_s delta is smaller than half the tolerance and make each site interval narrower than the other half. This is a finite termination statement for stress tolerance conditional on certified response evaluation; it does not promise a coordinate distance rate or finite exact site selection. The all-stiffness Stage 42 bound additionally permits finite-normal/finite-shear approximations of the double-hard profile with an explicit error contribution, independent of site.

## 6. What remains

Stages 42–43 remove a finite-pressure and single-low-mode restriction from quantitative **a posteriori** stress/field certification, and give an unconditional hard-normal modulus. The exact general continuum response functions, the contact geometry and the optimizing coordinates still require limits or successful special-case certificates. The obstruction results of Stages 27, 30 and 32 exclude specific finite formula classes, not all conceivable special functions. A finite universal closed-form evaluation, a sharp hard-normal exponent for the active-contact problem and a complete analytic classification of the free boundary have not been established. The construction is not a finite approximation of those unknowns mislabeled as exact coordinates.

The [checks](../verification/hard_contact42_43_checks.py) verify algebra and a synthetic cone example with a strict contact relaxation gap. They do not solve the physical continuum response functions.
