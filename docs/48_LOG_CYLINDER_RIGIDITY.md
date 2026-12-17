# Stage 48 — Log-cylinder dissipation and rigidity of subquadratic hard-pin blow-ups

[Local slit classification](09_SINGULAR_CONTACT_AND_SITE_SENSITIVITY.md) · [Exact softened cell](11_EXACT_SLIT_CELL_AND_RELEASE.md) · [Physical shear residual](25_FORCE_SIGNS_AND_CONTACT.md) · [Stage 49 flux](49_SPLIT_SITE_FORCE.md) · [Checks](../verification/slit48_checks.py)

## 1. Purpose and scope

The previous exact slit cell and its global transfer required a nonzero strong homogeneous blow-up at the actual hard pin (T5). Here an independent logarithmic-cylinder dissipation identity removes the assumption of homogeneity, and supplies compactness and rigidity under a scale bound. The remaining scale bound is explicit; it is **not** proved for every hard pin. In particular we do not claim that infinite reaction alone implies a 3/2 slit, or that all stationary hard sites have finite reaction.

Mathematical motivation: frequency and monotonicity arguments in recent obstacle research, e.g. Andreucci, Focardi and Spadaro, [On the free boundary for thin obstacle problems with Sobolev variable coefficients](https://arxiv.org/abs/2407.16211) (2024); Carducci and Velichkov, [An epiperimetric inequality for odd frequencies in the thin obstacle problem](https://doi.org/10.1016/j.jfa.2025.111115) (2025); and the fourth-order setting of Danielli, Haj Ali and Petrosyan, [The obstacle problem for a higher order fractional Laplacian](https://arxiv.org/abs/2305.07201). Those are different operators or obstacle geometries. No monotonicity or frequency theorem for them is transferred without proof. The cylinder identity below is derived directly for this planar plate equation. Priority in mechanics has not been established.

Use the original fully coincident rectangular family of arbitrary positive dimensions and thicknesses, isotropic Kirchhoff–Love bending, prescribed common axial prestress, simply supported transverse ends, free longitudinal edges, Stage 4 in-plane convention, a strictly interior point normal bolt and a positive-area rectangular shear patch centered on it. Physical shear in both directions is included before eliminating the free relative transverse translation; the surviving axial stiffness can be zero, finite or hard. Work at hard normal, with any G-unit critical field W, including mode ties and any spectral index.

Write D_C=D_1+D_2, D_r=D_1 D_2/D_C, g=w_1-w_2>=0, v=(D_1w_1+D_2w_2)/D_C. Let s be the pin, and choose a disk strictly inside the shear footprint and plate. In this disk the shear average has no residual on compact tests (the integral of a derivative of a compactly supported test is zero). The exact relative distribution of Stage 25 is
$$D_r\Delta^2 g+f=\mu\quad\text{off }s,\qquad
f=\frac{H}{D_C}(t_1D_2 w_{1,XX}-t_2D_1 w_{2,XX})\in L^2.$$
Here H is the hard critical stress, and mu is a locally finite nonnegative measure on the punctured disk supported on {g=0}. This follows by using the lift (D_2 psi,-D_1 psi)/D_C and one-sided feasible tests; no common-block inverse, finite hard reaction or contact topology is needed. Translate s to zero, divide by D_r, and write
$$\Delta^2g=\nu+q,\quad q=-f/D_r\in L^2,\quad \nu=\mu/D_r\ge0,\quad g(0)=0.$$
Only the punctured equation is required; the full residual can be singular at zero.

## 2. Interior H3 estimate away from the pin and patch perimeter

We first establish the local regularity needed to justify the cylinder identity. Suppose u>=0, u in H2 on a bounded open planar region, Delta^2 u=eta+p, p in L2, eta nonnegative supported on {u=0}. For any nested compact interior subregions the local H3 norm of u is bounded in terms of the H2 norm, L2 norm of p, and their separation distances. This estimate is local, so no regularity of the actual free boundary is assumed.

Indeed on a fixed interior ball a smooth nonnegative cutoff bounds the mass of eta on a smaller ball by the equation paired with the cutoff, hence by the H2 and L2 norms. Localize the positive measure to that smaller ball, with a cutoff equal to one on a still smaller region, and represent u there as
$$u(z)=\int\Gamma_R(z-\xi)d\widetilde\eta(\xi)+h(z),\qquad
\Gamma_R(z)=|z|^2\log(|z|/R)/(8\pi).$$
Choose R larger than the diameter of the localization. The potential of the finite measure is locally H2, with a norm bounded by the mass since the translates of the logarithmic Hessian have uniformly bounded L2 norm on bounded sets. The remainder solves Delta^2 h=p locally and has bounded local W4,2 and C2 norm by interior elliptic estimates. All constants are uniform on the smaller compact region.

At any zero z in this region, subtract the value at z and take the circular mean at radius r. The elementary identity L5 of Stage 7 yields
$$0\le \frac{\operatorname{avg}_{|y-z|=r}u(y)}{r^2}
=\frac{\Delta h(z)}4+o(1)+
\frac1{8\pi}\int[\log(\max(r,|\xi-z|)/R)+B(r,|\xi-z|)]d\widetilde\eta,$$
where 0<=B<=1. The error is uniformly bounded because h has a bounded C2 norm. Monotone convergence therefore bounds the logarithmic potential at every such zero, uniformly:
$$\int\log(R/|\xi-z|)d\widetilde\eta(\xi)
\le C(\|h\|_{C^2}+\widetilde\eta(\Omega)).$$
In particular no atom occurs there. For a further compactly supported cutoff eta_0 of the measure, integrate this estimate on its support (all zeros) against eta_0. Its logarithmic self-energy is finite and uniformly bounded. This implies eta_0 in H^-1(R2): the Bessel kernel of (1-Delta)^-1 has the heat representation
$$K(x)=\int_0^\infty e^{-t}(4\pi t)^{-1}e^{-|x|^2/(4t)}dt
\le C(1+\log_+(1/|x|))$$
on the bounded difference set. The Fourier expression for the squared H^-1 norm equals the kernel self-energy, first for smoothed measures and then by Tonelli/approximation. Thus interior regularity for Delta^2 u with H^-1 right-hand side gives H3 on the innermost region. Cover a fixed annulus with finitely many balls for a uniform annular estimate. This argument also yields C1,alpha locally for each alpha<1, by the two-dimensional Sobolev embedding. At every contact point the gradient is zero by nonnegativity.

## 3. Exact cylinder operator and dissipation identity

For 1<kappa<2, let a=kappa-1 in (0,1), t=log r (a fixed length unit is understood), theta the polar angle, and write
$$g(r,\theta)=r^\kappa u(t,\theta),\qquad P=\partial_{\theta\theta},\quad D=\partial_t.$$
On every finite cylinder strip the transformed equation is
$$\mathcal L_a u=\widetilde\nu+b,\qquad
\mathcal L_a=[(D+a-1)^2+P][(D+a+1)^2+P],\qquad
b(t,\theta)=e^{(4-\kappa)t}q(e^t,\theta).$$
The measure tilde nu is a positively weighted polar pushforward, defined by this distributional equation. It is locally finite, nonnegative, and supported on {u=0}. More explicitly the polar pushforward of nu is multiplied by e^{(2-kappa)t}; this follows from dx=e^{2t}dt dtheta. No unweighted global mass is implied.

Expanding the commuting operators gives
$$\mathcal L_a=D^4+4aD^3+A D^2+B D+C,$$
$$A=6a^2+2(P-1),\quad B=4a(a^2+P-1),\quad
C=P^2+2(a^2+1)P+(a^2-1)^2.$$
Use angular real L2 inner products and define the a.e. cylinder energy
$$\begin{aligned}
\mathscr E(t)={}&\langle u_{ttt},u_t\rangle-\tfrac12\|u_{tt}\|^2
+4a\langle u_{tt},u_t\rangle\\
&+(3a^2-1)\|u_t\|^2-\|u_{t\theta}\|^2\\
&+\tfrac12\|u_{\theta\theta}\|^2-(a^2+1)\|u_\theta\|^2
+\tfrac12(a^2-1)^2\|u\|^2.
\end{aligned}$$
All terms are locally integrable by Section 2. The exact identity, in distributions in t and hence for the locally absolutely continuous representative, is
$$\boxed{\mathscr E'(t)=4a\big[\|u_{tt}\|^2+
\|u_{t\theta}\|^2+(1-a^2)\|u_t\|^2\big]
+\langle b,u_t\rangle.}\tag{48.1}$$

Proof: multiply the cylinder equation by eta(t)u_t for arbitrary smooth compactly supported eta. Section 2 gives H3 on the strip, so the test belongs to H2 and is continuous. The measure work vanishes because u_t=0 on the zero set, by C1 regularity and nonnegativity. The fourth derivative term is the t derivative of <u_ttt,u_t>-||u_tt||²/2; the cubic term gives the derivative of 4a<u_tt,u_t> minus 4a||u_tt||². The self-adjoint A and C terms give derivatives of their half quadratic forms, after angular integration by parts. The B term equals -4a[(1-a²)||u_t||²+||u_ttheta||²]. These calculations hold first for smooth functions, and local mollification converging in H3 justifies the distributional identity: L_a u is H^-1 locally and the test converges in H2. The measure pairing with the actual test agrees with its continuous representative. The forcing term is locally L1. This proves (48.1), with a nonnegative dissipation for exactly the subquadratic interval 1<kappa<2. The energy itself need not be nonnegative.

## 4. Subquadratic scale rigidity theorem

Assume a scale bound at the actual pin for **some** 1<kappa<2:
$$\sup_{0<R<R_0}\|R^{-\kappa}g(R\,\cdot)\|_{H^2(\{1/2<|z|<2\})}<\infty.\tag{48.2}$$
No homogeneous limit or contact ray is assumed. By covering larger fixed annuli with rescaled copies, the H2 norms on all translated finite cylinder strips are uniformly bounded. The rescaled forcing on each fixed annulus has L2 norm bounded by R^{3-kappa}||q||_2, tending to zero. Section 2 yields a uniform H3 bound on every translated unit strip, using an enlarged strip for the estimate. In particular the translated fields are precompact in H2 on compact strips, and their C0 values converge along the same subsequences.

On consecutive unit strips towards t=-infinity, ||b||_2<=C exp((3-kappa)t)||q||_2. The scale bound controls ||u_t||_2 uniformly there. Consequently <b,u_t> is absolutely integrable over the negative cylinder tail. Subtract its primitive from E; (48.1) makes the corrected energy nondecreasing. Its integral of absolute value on each unit strip is uniformly bounded by the H3 bound. A monotone function with uniformly bounded unit-interval averages has finite limit at -infinity (and is bounded on the tail). Therefore
$$\boxed{\int_{-\infty}^{T}\big(\|u_{tt}\|^2+\|u_{t\theta}\|^2+(1-a^2)\|u_t\|^2\big)dt<\infty.}\tag{48.3}$$
Every sequence t_j->-infinity has a subsequence on which u(t_j+.,theta) converges strongly in H2 on every compact strip by diagonal compactness. By (48.3) its limit is independent of t. The rescaled positive measures pass to locally weak limits off zero, since their masses on compact subannuli are bounded by the equation and smooth cutoffs; uniform convergence of the fields and complementarity preserve support on the limiting zero set. The limit in physical polar variables is thus a homogeneous nonnegative solution of the punctured principal equation. It is H2 across zero because kappa>1, with value zero there, by dyadic summation.

The elementary classification S13 (Stage 9) now applies, and implies the following:
$$\boxed{\text{Every nonzero subsequential blow-up under (48.2) has }\kappa=3/2,\quad
g_*(r,\theta)=A r^{3/2}|\sin((\theta-\theta_0)/2)|^3,\ A>0.}\tag{48.4}$$
In particular, if (48.2) holds and the rescaled L2 norm on one fixed annulus has strictly positive limsup, then kappa=3/2. If kappa differs from 3/2 every limit is zero, hence the whole rescaled family tends strongly to zero on compact annuli. This excludes every *nonzero scale-bounded pure subquadratic exponent* other than 3/2 without assuming a homogeneous blow-up at the start.

For kappa=3/2 the scale bound alone still permits zero limits or different rotations/amplitudes. Stage 49 uses the exact local translation flux to remove that ambiguity: if the normal configurational force is nonzero, every subsequential limit is the same nonzero slit and the full limit exists. Strong H2 on rescaled balls follows from the uniform annular bound by the summable factors 2^{-j(5-2m)} for derivatives of order m=0,1,2.

## 5. Precisely what is not proved

The essential new input (48.2) is a scale-specific regularity assumption, not a consequence of the global H2 bound. Neither (48.1) nor finite dissipation under (48.2) proves that an arbitrary infinite-reaction pin satisfies such a bound. In particular variable-scale concentration, non-power growth or vanishing rescaled amplitude remain possible as far as this proof goes. No universal finite optimizer formula or complete classification of all active contact sets follows. The local equation and conditional rigidity apply equally with physical shear and mode ties, and do not use a fixed rectangular aspect ratio. They also apply locally to other planforms if the same constant-coefficient principal part, positivity and L2 remainder hold.
