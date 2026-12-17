# Stage 135 — Existence and classification of every positive-curvature balanced cell

[Balanced spring cell](132_BALANCED_SPRING_CELL.md) · [Far curvature](133_PRESSURE_TAIL.md) · [Conditional measure principle](134_CELL_MOMENT_PRINCIPLE.md)

## 1. Scope and theorem

The physical setting remains the two fully overlapping Kirchhoff–Love rectangles of arbitrary positive dimensions and thicknesses, with common prescribed stress, simply supported transverse ends, free longitudinal edges, continuous unilateral frictionless contact and strictly interior normal point and positive-area shear patch. Both physical shear components enter the original work; the free relative transverse translation releases one row. The axial effective stiffness remains k=(M_x+1/k_sX)^(-1), including zero and hard endpoints. No new physical restraint is imposed.

This stage solves an entire-plane auxiliary problem that occurs in Stage 132. Denote the prescribed quadratic matrix at infinity by A=A_infty (not the coercive field form of Stage 119), and set Gamma(z)=|z|² log|z|/(8 pi), Gamma(0)=0. Assume A is symmetric positive definite. For every prescribed barycenter d in R² there exists a unique pair (U,nu) of a nonnegative C¹, locally H² field and a compactly supported probability measure such that
$$\Delta^2U=\nu-\delta_0,\quad U\nu=0,\quad \int z\,d\nu=d,\quad r^{-2}U(rz)\to z^TAz.$$
Here the opening U(0) is determined by the prescribed data, not imposed separately. It is zero exactly when d=0. In that case nu=delta_0 and U(z)=z^TAz; the two point measures cancel. For d!=0, U(0)>0 and the pressure does not charge the origin. Consequently:
$$\boxed{\text{For every }A\succ0\text{ and every unit barycenter direction }e,\text{ there is exactly one unit-opening cell.}}\tag{135.1}$$
In the isotropic case A=kappa I, kappa>0, all unit-opening cells are rotations of one cell, so their pressure radius distribution and all rotationally invariant moments are unique. This is a local cell classification, not a proof that a physical zero-flux plate sequence realizes such a cell.

## 2. Compact minimization with a uniform support bound

For R>|d|+2, minimize on the compactly supported probabilities in the closed ball B_R with barycenter d:
$$I_A(m)=\tfrac12\iint\Gamma(z-\eta)\,dm(z)dm(\eta)-\int\Gamma(z)\,dm(z)+\int z^TAz\,dm(z).$$
The ball admits delta_d. Compactness in weak measure topology and continuity of the kernel on the bounded product give existence. Strict convexity on this affine mass-and-mean section follows from Stage 134: the interaction energy E(sigma)=int (Gamma*sigma) d sigma is strictly positive on nonzero compact signed measures with zero mass and first moments. Indeed it is the squared Laplacian energy, by integration by parts. This gives a unique minimizer m_R.

The second moments are uniformly bounded as R increases. Expand I_A at delta_d:
$$I_A(m)-I_A(\delta_d)=\tfrac12 E(m-\delta_d)+\int [V_d(z)-V_d(d)]\,dm(z),\quad V_d(z)=z^TAz+\Gamma(z-d)-\Gamma(z).$$
The energy is nonnegative, and |Gamma(z-d)-Gamma(z)|<=C_d(1+|z|log(2+|z|)) by the mean-value estimate. If alpha is the smallest eigenvalue of A, then V_d(z)>=alpha |z|²/2-C. Using I_A(m_R)<=I_A(delta_d) yields int |z|² dm_R<=C(A,d), independent of R. The constants can be chosen uniformly for d in a fixed bounded set and A in a compact subset of positive definite matrices.

Introduce the first variation potential
$$\psi_R(z)=z^TAz-\Gamma(z)+\int[\Gamma(z-\eta)-\Gamma(\eta)]\,dm_R(\eta).$$
For each bounded z this is uniformly bounded in R by the second moment bound, since the integrand is O_z(1+|eta|log(2+|eta|)). More precisely, for r=|z|>=2,
$$\boxed{\psi_R(z)=z^TAz-\nabla\Gamma(z)\cdot d+O(\log(2+r)).}\tag{135.2}$$
The error constant is uniform in R. To verify it, split the measure at |eta|=r/2. For the inner part Taylor expansion at z has quadratic remainder O(|eta|² log(2+r)), and the subtracted Gamma(eta) is bounded by C(1+|eta|² log(2+r)). For the outer part use
$$|\Gamma(z-\eta)-\Gamma(\eta)|\le C r|\eta|\log(2+|\eta|)\le C|\eta|²\log(2+r).$$
The second bound uses the boundedness of r log(2+t)/(t log(2+r)) for t>=r/2. The remaining terms Gamma(z) and grad Gamma(z) dot eta on this outer part are bounded after integration by the same O(log(2+r)), using the second moment and r/2 threshold. Add the inner and outer linear terms, which integrate to -grad Gamma(z) dot d. This proves (135.2) with no bound on a second logarithmic moment needed.

The first variation of I_A along convex combinations implies that m_R minimizes the linear functional int psi_R dm among the same constrained probabilities. The minimum equals the convex envelope of psi_R on B_R at d: the closed convex hull of its graph is compact, and its bottom fiber is the constrained minimum. Because d is interior, the finite convex envelope has a supporting affine function L_R there. Thus L_R<=psi_R on B_R and
$$\int(\psi_R-L_R)\,dm_R=0.$$
The affine functions are uniformly bounded in coefficients. Indeed L_R(d)=int psi_R dm_R is bounded below by the uniform global lower bound from (135.2) and above by psi_R(d) (test delta_d). Evaluate the supporting inequality at d±e_j for each coordinate unit vector to bound the slopes, using the uniform bounded-set estimate on psi_R. It follows that
$$\psi_R(z)-L_R(z)\ge\alpha |z|²-C(1+|z|\log(2+|z|)).$$
Hence there is a fixed R_0(A,d) such that every m_R is supported in B_R0, for all sufficiently large R. This argument proves actual uniform compact support, not only tightness.

Take any R>R_0+|d|+2 sufficiently large. All minimizers for larger radii belong to its feasible set; uniqueness on that ball implies they are identical. Therefore m_R stabilizes exactly as R increases and yields a unique minimizer nu of I_A among **all** compactly supported probabilities with barycenter d. The same affine certificate for a sufficiently large ball is global: outside the ball the preceding uniform quadratic lower bound is strictly positive. Set U=psi_R-L_R. The distributional equation, complementarity, C¹ regularity, local H² regularity and far quadratic term follow from the potential representation and compact support (the second-order logarithmic kernel is locally square integrable). Uniqueness of U for fixed nu and A follows because two such fields differ by an entire biharmonic function of growth O(r²), hence a polynomial of degree at most two, with zero quadratic part by the specified far field. Its affine slope vanishes at a common pressure point, since both gradients vanish there, and its value is zero there. Conversely, every balanced cell with positive A is compactly supported in pressure by Stage 133 and satisfies the minimization certificate of Stage 134. This proves existence and uniqueness for the stated data.

## 3. Exact recovery of opening and slope, including d=0

Write the constructed solution as
$$U(z)=U(0)+v\cdot z+z^TAz+\int[\Gamma(z-\eta)-\Gamma(\eta)]\,d\nu(\eta)-\Gamma(z).$$
On every pressure point grad U=0 by nonnegativity. Integrating the gradient, the double convolution term vanishes by oddness of grad Gamma, so
$$v=\int\nabla\Gamma(z)d\nu(z)-2Ad,\qquad
\boxed{\nabla U(0)=-2Ad.}\tag{135.3}$$
All integrals are absolutely convergent by compact support. The virial calculation of Stage 134 with the constant 1 replaced by U(0) gives
$$\boxed{U(0)=\int z^TAz\,d\nu(z)-|d|²/(8\pi).}\tag{135.4}$$
If U(0)=0, its gradient must vanish; (135.3) implies d=0 by positive definiteness. Conversely for d=0 the expansion at delta_0 gives
$$I_A(m)=\tfrac12 E(m-\delta_0)+\int z^TAz\,dm(z)\ge0,$$
with equality only at delta_0. Then U=z^TAz. This proves the claimed exact distinction. For d!=0 the opening is positive and the origin is in an open gap neighborhood, so no atom occurs there. Ordinary positive atoms at other points are excluded by the interior argument of Stage 25 (a positive r² log r singularity is incompatible with a zero minimum).

## 4. Unit opening and classification

For L>0 set U_L(z)=L² U(z/L) and nu_L=(z->Lz)_#nu. The equation, nonnegativity, complementarity and unit total pressure are preserved; A is unchanged, d becomes Ld, and U_L(0)=L² U(0). Thus if (U_e,nu_e) is the uniquely determined solution for d=e, the unique unit-opening solution in direction e is
$$\boxed{
L_e=U_e(0)^{-1/2},\qquad u_e(z)=L_e² U_e(z/L_e),\qquad
\mu_e=(z\mapsto L_e z)_\#\nu_e.
}\tag{135.5}$$
Every unit-opening solution with A positive definite has d!=0 and must equal this one in its barycenter direction. In particular for A=kappa I, rotational covariance of the measure problem proves uniqueness up to rotation. No circular or prescribed contact boundary is assumed. The classification also retains anisotropic A. The dependence of the unit solutions on e is continuous in the compact-pressure weak topology and locally in C¹ and H²: for e_i->e use the common support bound, extract a weak limit and compare the minima with a translate of the unique limiting competitor by e_i-e, which preserves the required barycenter and converges in energy. Uniqueness forces the entire measure convergence; continuity of the translated kernels in C¹ and H² on compact sets gives convergence of the fields through (135.3)–(135.4). The opening at d=e is continuous and strictly positive on the unit circle, so the scale in (135.5) stays bounded above and below.

## 5. Convergent analytical evaluation without a presumed contact set

On a square containing the uniform support and the prescribed d, take nested Cartesian grids including its boundary. Solve the finite strictly convex quadratic programs I_A with nonnegative nodal weights, total mass one, and barycenter exactly d (strict convexity here means on the affine section, by E). The minimum over the discrete measures converges to the continuum value: transfer the mass of each grid cell to its four vertices by bilinear barycentric weights. This preserves mass and both first moments exactly, and the transported measure converges weakly with energy convergence by kernel continuity on the compact product. Conversely every weak cluster of discrete minimizers has the limiting minimum, hence equals nu. Formulas (135.3)–(135.5) then recover the field and the opening; the same compact kernel argument gives local C¹ and H² convergence. For unknown support bound one can first exhaust each square with its grids, then increase the square; for all sufficiently large squares the exact continuum minimizer is the same. A nodal zero or nodal pressure is not declared to be the finite-grid physical free boundary. This provides a convergent analytical solution of the positive-curvature cell for every A and direction, not a finite expression in elementary functions.

Background on the kernel is the classical theory of Duchon's surface splines and conditional positive definiteness of order two; see [Doubling the rate: improved error bounds for orthogonal projection with application to interpolation (2025)](https://doi.org/10.1007/s10543-024-01049-2) for the kernel example. Existence, support control and the pressure classification above are derived directly from the measure principle rather than an interpolation theorem. No novelty priority claim is made. The singular and zero-curvature problems are not covered by the coercive support argument, and the global plate inverse coefficient remains open.
