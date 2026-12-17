# Stage 124 — Outer profile of the collapsing positive-force cluster and nearby singular hard pins

[Fixed-load contact laws](122_FIXED_LOAD_CONTACT.md) · [Fixed-force criterion](120_FORCE_THRESHOLD.md) · [Placement derivative](49_SPLIT_SITE_FORCE.md)

Keep the Stage 120 fixed-load projections Z_{x,f} and the original plate model with physical axial shear at any stiffness, transverse reaction zero under the original supports, and the same frozen patch. Assume the base hard critical set has zero maximal independent normal flux, so all its forces are finite. Take x_i->BU, U in E, f>F_N(U)=F>0 fixed, a_i=g_i(s)>0, where g_i=g_{Z_{x_i,f}}. The conclusions of Stage 122 apply. Write l_i for the nearest-zero radius and e_i for its unit direction. Center coordinates at the pin. Then:

## 1. Direction and full outer-scale field

$$\boxed{
\frac{l_i\nabla g_i(0)}{a_i}+2e_i\longrightarrow0,\qquad
\frac{g_i(l_i z)}{a_i}-|z-e_i|^2\longrightarrow0
\quad\text{in }C^1_{\rm loc}(\mathbb R^2).
}\tag{124.1}$$

For the second assertion C¹ derivatives are in the variable z. The profile is a paraboloid at scale l_i; it is not the inner free-boundary profile at the much smaller contact diameter. In particular every local pressure point belongs to a cluster shrinking to a single direction e_i at this outer scale. Along e_i->e the pushforward of the local positive measure by z->z/l_i converges to (f-F) delta_e. There is no positive atom of the unscaled pressure at any finite i.

Proof. Since F>0, the limiting gap is strictly positive on a punctured fixed disk. Choose a smooth cutoff chi supported in it and equal to one on a smaller disk. Uniform convergence and Stage 122 show that the support of chi mu_i is eventually inside the smaller disk, all its points have radii l_i(1+o(1)), and its diameter is o(l_i). In particular all these points are l_i(e_i+o(1)) uniformly, and m_i=int chi dmu_i -> f-F. The point force in the local equation is N_i=f+Ma_i->f. On a smaller fixed disk use
$$8\pi D_r g_i(z)=\int\Phi(z-\xi)\chi(\xi)d\mu_i(\xi)-N_i\Phi(z)+h_i(z),
\quad\Phi(z)=|z|^2\log|z|,$$
where h_i have uniformly bounded C^{2,alpha} norms there by the local L² equation and bounded masses (as in Stage 122). For z in a fixed scaled compact set, the identity
$$\nabla\Phi(l_i z-l_i u)=2l_i(z-u)\log l_i+l_i\nabla\Phi(z-u)$$
has uniformly bounded second term after division by l_i, since grad Phi is continuous at zero. Subtract the gradient formula at the nearest zero l_i e_i, where grad g_i=0. The source terms give
$$8\pi D_r\nabla g_i(l_i z)=2l_i\log l_i(m_i-N_i)(z-e_i)+O(l_i)$$
uniformly on any compact set, with the regular term difference O(l_i). By (122.1), a_i~F l_i² log(1/l_i)/(8 pi D_r), so l_i grad g_i(l_i z)/a_i=2(z-e_i)+o(1). Integrate from e_i (where the rescaled value is zero) to obtain the value convergence. The measure assertion follows by the mass convergence and support diameter. This proof uses neither a circular inner contact nor a smooth boundary.

## 2. Necessary nearby singularity when fixed-load instability occurs

Suppose also j_f(x_i)<0 as in Stage 120. Let p_i=s+l_i e_i. Since Z_i is hard feasible at p_i with the shear patch frozen and its G tends to one,
$$H-H(p_i;s)> 2 f a_i/G[Z_i].$$
Combining with Stage 122 yields
$$\boxed{
\liminf_i \frac{H-H(p_i;s)}{l_i^2\log(1/l_i)}
\ge \frac{fF}{4\pi D_r}.
}\tag{124.2}$$
More strongly, **every** normalized hard critical field V_i at the shifted point p_i with the same frozen shear patch obeys
$$\boxed{
\liminf_i\frac{-P_N(V_i)\cdot e_i}{l_i\log(1/l_i)}
\ge \frac{fF}{4\pi D_r}.
}\tag{124.3}$$
Indeed transport V_i back to s by a smooth inner cutoff supported strictly inside the patch, uniform for p_i near s. The quotient Taylor upper bound, with uniform bounded bending norm, gives H <= H(p_i;s)-l_i P_N(V_i) dot e_i+C l_i². Insert (124.2). This is the upper touching inequality of semiconcavity, not an assumed quadratic lower support for H. By the hard-pin classification of Stage 54, all these shifted hard winners eventually have infinite supporting reactions and nonzero 3/2 slit. If A(V_i) denotes their slit amplitude with G-unit normalization, (49.4) implies
$$\liminf_i A(V_i)/\sqrt{l_i\log(1/l_i)}
\ge \frac{\sqrt{fF}}{3\pi D_r}.$$
This is a quantitative necessary spatial singularity associated with the collapsing fixed-load contact. In particular it is not enough for a counterexample merely to have a collapsing pressure cluster; a nearby logarithmic hard stress loss and singular hard fields are also necessary. Equation (124.2) recovers the positive-force test of Stage 122 while (124.1) and (124.3) add profile and flux information.

## 3. Zero hard force: a path test without a curvature assumption

For F=0, if j_f(x_i)<0 then Stage 122 gives l_i² <= (K_*D_r+o(1))a_i/f and hence
$$\liminf_i (H-H(p_i;s))/l_i²\ge 2 f²/(K_*D_r).$$
The positive-force profile (124.1) is not used. There is still a necessary nonzero-flux point along the segment from s to p_i. Let h_i(t)=H(s+t e_i;s), 0<=t<=l_i. It is Lipschitz, differentiable almost everywhere, and at differentiability its derivative equals the common e_i component of all active normal fluxes by the opposite directional formulas. Since h_i(0)-h_i(l_i)>0, the integral of -h_i' over the segment equals that loss. For any 0<c<1 there exists a differentiability point t_i in (0,l_i) with -h_i'(t_i)>=c[H-H(p_i;s)]/l_i, by the integral bound. Indeed the set with -h_i'>0 has positive one-dimensional measure. Thus at such a point every hard winner has nonzero flux and infinite hard force. Taking c arbitrarily close to one gives the corresponding lower scale for the supremum of flux along the segment. This argument also applies at positive F and needs no smoothness of contact.

## 4. Limits

All statements about the zero-flux branch in Sections 1–3 are implications for the indicated sequences, not an existence proof of j_f<0 near S for an actual plate, or a contradiction excluding it. In particular no positive or zero force fixed-load obstruction has been universally ruled out. Stage 123 provides an actual coexistence result on the distinct nonzero-flux branch. Stage 125 gives an unconditional new endpoint representation on the zero-flux branch.
