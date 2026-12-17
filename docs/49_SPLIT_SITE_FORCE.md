# Stage 49 — Separate normal and shear placement forces; unique slit and a sharp local lower coefficient

[Stage 25](25_FORCE_SIGNS_AND_CONTACT.md) · [Stage 37](37_QUADRATIC_PLACEMENT.md) · [Stage 48](48_LOG_CYLINDER_RIGIDITY.md) · [Stage 11](11_EXACT_SLIT_CELL_AND_RELEASE.md)

## 1. Separate the two mathematical observation centers

Retain the original general one-bolt model, with any thickness ratio, finite positive shear footprint, both physical shear components before membrane elimination, and hard normal. This note uses a temporary independent center p of the point normal constraint and center s of the shear patch. The physical single bolt is always p=s; independent centers are only a device for taking derivatives, not a second bolt or a changed physical design problem.

At fixed critical stress H and a G-unit hard critical field W let
$$v=(D_1w_1+D_2w_2)/D_C,\quad g=w_1-w_2,\quad D_C=D_1+D_2,\quad D_r=D_1D_2/D_C,$$
$$\ell_s(W)=\tfrac12\overline{t_1w_{1,X}+t_2w_{2,X}},\quad
k(s)=(M(s)+1/k_{sX})^{-1},\quad F_X=k\ell_s(W).$$
At zero shear k=0, at hard physical shear k=1/M. M is the two-plate axial membrane compliance. The free relative transverse translation eliminates the other row under the Stage 4 supports. These definitions are for arbitrary fixed physical shear stiffness.

Choose a smooth cutoff chi_R centered at p=s, equal to one near the pin, zero outside a disk inside the patch, with derivative support in R/2<|z-s|<R. For any direction d transport both bending fields by the inverse of z->z+epsilon chi_R(z)d, transporting the point with them. The cone and hard point are preserved, as are the essential end conditions. The compactly supported displacement modifications do not alter the integral of a longitudinal derivative over the patch, even for a nearby translated patch containing the support. Thus this inner transport has exactly zero change in the averaged shear observation with patch frozen.

Define the vector P_N(W) by the first derivative of the condensed target (bending minus H times geometric work) along this transport. It is independent of the chosen cutoff: the difference of two velocity fields vanishes near the pin, is supported inside the patch, and generates a reversible deformation preserving the hard point, contact and frozen shear. Criticality makes its first variation zero. Linearity of the material derivative gives independence. This holds ray by ray without differentiability of the minimized stress or uniqueness of the mode.

## 2. Explicit slope contribution of the physical shear patch

Let A_s^m be the linear axial membrane average on the quotient by rigid translations and m the membrane work. Then M(s)=A_s^m m^{-1}(A_s^m)^*. These averages are C1 in s in the bounded operator norm on H1: the derivative is the average of the corresponding weak first derivative, by translating the integration domain; its operator-norm continuity follows from L2 continuity of translated indicator functions. The analogous statement holds for ell_s on the bending H2 space. Thus
$$\partial_j\ell_s(W)=\tfrac12\overline{t_1 w_{1,Xj}+t_2w_{2,Xj}},\qquad
\partial_j M=2(\partial_j A_s^m)m^{-1}(A_s^m)^*.$$
Differentiating the condensed physical shear term at fixed field gives the **exact** shear placement slope
$$\boxed{P_S(W)=2F_X\nabla_s\ell_s(W)-F_X^2\nabla_s M(s).}\tag{49.1}$$
This includes hard shear and the membrane-compliance variation. A derivative computed using only the footprint slope and neglecting M is generally incorrect.

To move the actual bolt, use the inner transport of Section 1 for the pin and simultaneously translate the footprint. Its support stays inside both patches for sufficiently small displacement, so the shear observation of the transported fields equals the observation of the original fields on the translated patch. The remaining derivative is (49.1). Therefore the touching material slope at the actual bolt is
$$\boxed{P_{\rm tot}(W)=P_N(W)+P_S(W).}\tag{49.2}$$
The Stage 20/37 compactness argument for moving constrained Rayleigh quotients applies to this transport and to the C1 condensed shear form: at a hard pin the right directional derivative of the minimized stress along d is min_W P_tot(W) dot d over G-unit critical fields. At an interior optimizer zero belongs to the convex hull of these total slopes; at a boundary use the normal cone as in (37.4). The slope test is necessary, not sufficient for global placement. For a unique critical ray at an interior optimum P_tot=0. The independent-center device imposes no additional physical design variable.

## 3. The normal force flux and the hard-pin slit

The bending work splits exactly into D_C B[v]+D_r B[g]. Near the pin, reversible common variations give a constant-coefficient biharmonic equation for v with L2 forcing (prestress terms); the shear source vanishes on compact tests inside the patch. Thus v is locally W4,2 and C2,alpha for alpha<1. The contribution of v to the inner material translation tends to zero as R->0: terms with first derivatives of chi_R are bounded by O(R) for bounded Hessian, and for second derivatives of chi_R the constant part of (Delta v) grad v integrates to zero against Delta chi_R, while its oscillation tends to zero. The null-Lagrangian determinant in B has zero variation under compactly supported changes. The geometric-work slope tends to zero as well, since gradients of H2 fields are in every finite Lp and terms with first derivatives of the cutoff are bounded by O(R^(1-4/p)) for p>4. Hence P_N(W) is the small-radius limit of the relative bending translation flux alone.

For clarity that relative derivative in direction d is
$$D_r\int\left[
(d\cdot\nabla\chi_R)(\Delta g)^2
-4\Delta g\sum_{ij}g_{,ij} d_j\chi_{R,i}
-2\Delta g(d\cdot\nabla g)\Delta\chi_R\right].\tag{49.3}$$
It follows by differentiating the transported Laplacian and Jacobian. Every term is on the annulus, and its scaling at g~R^kappa is R^(2kappa-3). For a nonzero 3/2 slit of amplitude A and contact-ray unit direction e, the exact Stage 9 angular calculation gives, with the present G=1 normalization,
$$\boxed{P_N(W)=-\frac{9\pi D_r}{4}A^2 e.}\tag{49.4}$$
Indeed the angular integral of L_f² cos(theta)-2L_f X_f is 9pi/4, with L_f=(3/2)sin(theta/2), X_f=-(3/2)sin³(theta/2); the radial integral of chi' is -1, the other radial integral is zero, and reflection cancels the transverse component. Strong H2 annular convergence suffices to pass all products in (49.3). The coefficient does not involve the physical shear stiffness, but the amplitude and ray do.

**Unique slit theorem.** Suppose a hard critical field satisfies the upper bound (48.2) at kappa=3/2. By Stage 48 all subsequential annular limits are either zero or slits. On any such subsequence (49.3) and cutoff independence imply either P_N=0 (zero limit), or (49.4). If P_N is nonzero, zero limits are impossible and every slit has the same uniquely specified amplitude and direction
$$\boxed{A=\sqrt{\frac{4|P_N|}{9\pi D_r}},\qquad e=-P_N/|P_N|.}\tag{49.5}$$
Subsequence compactness implies convergence of the entire family, strongly in H2 on annuli and balls as in Stage 48. If P_N=0 all limits at this scaling are zero, so the whole 3/2 rescaling tends to zero. This does not imply finite force, since growth between this scale and the quadratic logarithmic scale has not been excluded. For a bound (48.2) at kappa>3/2 the scaling of (49.3) forces P_N=0.

For finite punctured pressure in a pin neighborhood the full relative residual is a finite measure plus a scalar delta at the pin, as in Stages 7 and 25. The coefficient is -N_* with N_*>=0 by nonnegativity of the gap. If N_*>0 the pin is isolated and the local expansion is (N_*/(8pi D_r)) r² log(R/r) plus a C2 remainder. Substitution into (49.3) gives P_N=0. If N_*=0 the local pressure is nonnegative including the pin; Section 2 of Stage 48 gives H3 and C1,alpha. Nonnegativity gives grad g(s)=0. The first-derivative-cutoff terms in (49.3) tend to zero by H3 -> Hessian in Lp for every finite p>4. The last is bounded by C R^(alpha-2/p) using grad g=O(R^alpha), so also tends to zero by choosing p large. Thus
$$\boxed{\text{finite supporting hard normal reaction}\ \Longrightarrow P_N(W)=0.}\tag{49.6}$$
No converse is asserted.

An important change from normal-only placement is now explicit. For a unique critical ray at an interior hard optimum with shear, stationarity is P_N=-P_S, not P_N=0. If P_S is nonzero and the 3/2 upper bound holds, (49.5) forces a nonzero slit even at that optimum. Without the upper bound, nonzero P_S still excludes a finite supporting normal reaction by (49.6). Conversely finite normal reaction requires P_S=0 at such an optimum. At ties apply the convex-hull slope condition instead of an individual zero-gradient test. These are necessary local statements; no claim that a particular reference optimizer satisfies P_S nonzero is made.

## 4. Sharp cell-based lower bound on the actual stress deficit, at any index

Let W be any G-unit hard critical field at the given site, with a nonzero strong 3/2 slit (for example via (49.5)). Let lambda_n be the true finite-normal first stress with the same physical shear. Then the exact unrestricted slit-cell coefficient C_infty=9pi/2^(5/3) from Stage 11 yields
$$\boxed{\liminf_{n\to\infty}\sqrt n\,[H-\lambda_n]
\ge\frac{2(D_r A^{4/3}C_\infty)^{3/2}}{3\sqrt3}
=\sqrt{2\pi/3}\sqrt{D_r}\,|P_N(W)|.}\tag{49.7}$$
This is a one-sided theorem for all spectral indices, including active contact and shear; it is not the matching upper transfer at arbitrary index.

Proof: take any compactly supported feasible cell perturbation w with w(0)=1 and G_slit+w>=0, where G_slit is the unit homogeneous slit, not the geometric work. Add a positive margin delta zeta with a nonnegative smooth cutoff equal to one on its support and at zero. For desired pin opening a0>0 set b0=a0/(1+delta), r0=(b0/A)^(2/3), and add b0(w+delta zeta)((z-s)/r0) to the actual gap, holding the stiffness-weighted common field v fixed. The strong H2 ball blow-up and its uniform convergence ensure positivity on the compact support of w for small a0, and the added gap is nonnegative outside that support. The point opening is a0. The support is inside the shear patch for small a0, so ell and the shear work are unchanged exactly. The essential end traces are unchanged.

In the target at H the principal relative work change, divided by D_r(b0/r0)^2, tends to 2<Delta²G_slit,w+delta zeta>+||Delta(w+delta zeta)||². The lower-order cross term is bounded by C b0 r0 using the L2 prestress density, and the quadratic geometric change by C b0²; both are negligible at this scale. The geometric normalization tends to one because the gradient perturbation has norm O(b0). Let delta tend to zero, then take cell perturbations with objective arbitrarily close to C_infty, using the density of compact feasible perturbations established in Stage 10. Consequently for every c<D_r A^(4/3) C_infty and sufficiently small openings there are admissible trials with target work at most -c a0^(2/3)+n a0², with G tending to one. Choose a0=(c/(3n))^(3/4). Rayleigh comparison gives liminf sqrt(n)(H-lambda_n)>=2c^(3/2)/(3sqrt3); let c increase to the stated coefficient. The last equality uses (49.4). For tied critical fields the supremum of these lower bounds over the slit rays is valid.

The matching stress coefficient and release distance of Stage 11 were proved for the normal-only model with its one-negative-mode transfer hypotheses. We do not assert that the upper bound or the full softened contact convergence has already been transferred to arbitrary multiple-mode shear problems. The above construction proves the lower coefficient without assuming a finite pressure tail, a prescribed contact geometry, or a positive common block.

## 5. Scope

All results use arbitrary dimensions and thickness ratios in the original rectangle family; (49.3)–(49.7) are local and also hold with the same principal operator on other domains with suitable compactly supported variations. The scalar physical shear derivative is for the original supports; a different restraint retaining both shear rows requires differentiation of the corresponding compliance matrix. The unknown scale bound and the remaining global contact/placement calculation are not replaced by a claimed universal closed form.
