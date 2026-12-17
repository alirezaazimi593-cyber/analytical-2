# Stage 134 — Exact pressure moment, asymmetry and a convex measure principle for compact balanced cells

[Entire cell](132_BALANCED_SPRING_CELL.md) · [Far curvature](133_PRESSURE_TAIL.md) · [Affine-annihilating kernel](98_CIRCLE_PROBE_DISK.md)

Let u,nu be any balanced limiting cell of Stage 132, with quadratic matrix A_infty of Stage 133. In particular u(0)=1, u>=0, nu is a probability measure supported on zeros, Delta²u=nu-delta_0, and u is C¹ and locally H². No prescribed contact shape is used. Write Gamma=Phi/(8 pi).

## 1. A universal exact virial relation

Suppose nu has compact support, or more generally int |z|² log(2+|z|) dnu<infinity. Then the compensated representation can be written
$$u(z)=c_0+v\cdot z+z^T A_\infty z+\int\Gamma(z-\eta)d\nu(\eta)-\Gamma(z),\qquad
c_0=1-\int\Gamma(\eta)d\nu(\eta).$$
The affine term v absorbs the affine subtraction. Define the pressure barycenter d=int z dnu and second moment M2=int |z|² dnu. Complementarity gives
$$0=1+v\cdot d+\int z^T A_\infty z\,d\nu+\iint\Gamma(z-\eta)d\nu(z)d\nu(\eta)-2\int\Gamma(z)d\nu(z).$$
At every contact grad u=0. Integrate z dot grad u against nu; symmetrizing the convolution gradient and using
$$z\cdot\nabla\Gamma(z)=2\Gamma(z)+|z|²/(8\pi),\qquad
\frac12\iint|z-\eta|²d\nu(z)d\nu(\eta)=M2-|d|²,$$
gives a second equality, namely
$$0=v\cdot d+2\int z^T A_\infty z\,d\nu+\iint\Gamma(z-\eta)d\nu(z)d\nu(\eta)-2\int\Gamma(z)d\nu(z)-|d|²/(8\pi).$$
The moment hypothesis justifies the integrations including the symmetrization (Gamma and the first derivatives weighted by |z| are integrable by the indicated log moment and elementary product bounds). Subtracting proves
$$\boxed{\int z^T A_\infty z\,d\nu(z)=1+\frac{|d|²}{8\pi}.}\tag{134.1}$$
This is an exact force-normalized mechanical balance for the whole pressure, not an assumed local contact law.

In particular A_infty=0 excludes compact support and even the stated finite second logarithmic moment. It does not by itself exclude finite second moment without the logarithm. For positive isotropic curvature A_infty=kappa I, it gives kappa M2=1+|d|²/(8 pi), hence M2>=1/kappa. For the positive-F comparable unbounded subsequences of (133.5) with tau>0,
$$M2=\frac{16\pi}{F\tau}\left(1+\frac{|d|²}{8\pi}\right).$$
For tau=0 their limiting pressure must be unbounded in support, with divergent second logarithmic moment. These conclusions distinguish two necessary geometries of the unbounded branch; neither is asserted realized by a physical plate.

## 2. Uniqueness of a compact-pressure cell at fixed curvature and dipole

Suppose two balanced cells have the same A_infty and pressure barycenter d and both pressures compactly supported. Put sigma=nu_1-nu_2. Its total mass and first moments vanish. The potential h=Gamma*sigma has locally H² regularity; Taylor expansion at infinity using these moment cancellations gives h=O(1+log r), grad h=O(1/r), Hessian h=O(1/r²) away from the common support. In particular its squared Laplacian is integrable. Integration by parts with cutoffs equal to one on balls of radius R gives
$$\int h\,d\sigma=\int_{\mathbb R^2}|\Delta h|².$$
The cutoff errors vanish since h and its first two derivatives have the stated growth on annuli (the H² tests and finite measure pairings are justified by local Sobolev embedding and density).

The difference u_1-u_2 equals h plus an affine polynomial; the affine polynomial pairs to zero with sigma. Since nu_j is supported where u_j=0,
$$0\le\int|\Delta h|²=\int(u_1-u_2)d(\nu_1-\nu_2)
=-\int u_2 d\nu_1-\int u_1 d\nu_2\le0.$$
Thus Delta h=0, sigma=Delta²h=0, and u_1-u_2 is affine. At any common pressure point both gradients vanish; the affine slope is zero. Its constant is zero by u_1(0)=u_2(0)=1. This proves uniqueness of both pressure and field for these prescribed data. When A_infty is positive definite compactness is automatic by (133.4).

## 3. A conditional exact measure minimization

For a compact-pressure balanced cell, its pressure is the unique minimizer, among compactly supported probability measures m with int z dm=d, of
$$\boxed{\mathcal I(m)=\frac12\iint\Gamma(z-\eta)dm(z)dm(\eta)
-\int\Gamma(z)dm(z)+\int z^T A_\infty z\,dm(z).}\tag{134.2}$$
For m-nu the two moment cancellations just proved show that the interaction quadratic is the nonnegative squared bending energy of its potential. Expanding I(m)-I(nu), the linear term is int u d(m-nu) since the affine parts cancel. This is nonnegative by u>=0 and complementarity. Equality forces m=nu by the strictly positive interaction on nonzero moment-annihilating compact signed measures. Thus this is a convex measure principle using the classical conditional positive definiteness of the two-dimensional thin-plate kernel, established here by integration by parts. No existence of a compact minimizer for arbitrary externally supplied A_infty,d, or identification of those data from the global plate, is asserted. For an existing cell it is an exact reconstruction of its pressure from just these data. It does not require pressure to be atomic or have a density.

## 4. Mandatory asymmetry of the balanced compact cell with isotropic curvature

Suppose A_infty=kappa I with kappa>0. If d=0 then all orthogonal images of a cell have the same prescribed data, hence uniqueness from Section 2 makes u and nu radial. This is impossible. Indeed continuity and u(0)=1 give a positive radius to the first zero R, and the support of nu is nonempty. On 0<r<R the radial equation with the negative unit point source and continuity at zero gives
$$u(r)=1+c r²-r²\log r/(8\pi).$$
There is no log r term because u is continuous, and the coefficient of r² log r is fixed by the point source. At the first zero both u(R) and u'(R) vanish. But the exact formula yields
$$R u'(R)-2u(R)=-2-R²/(8\pi)<0,$$
a contradiction. Hence
$$\boxed{\kappa>0,\ A_\infty=\kappa I:\quad d\ne0,\qquad M2>1/\kappa.}\tag{134.3}$$
The cell is invariant under reflection in the line spanned by d, again by uniqueness at the same curvature and dipole. This is not a claim of symmetry of the entire plate, uniqueness of the nearest finite-stiffness contact, or uniqueness of d. The reflected field is the same cell because the reflection fixes its prescribed data.

These results solve a conditional measure reconstruction for the compact balanced cell and rule out a radial balanced pressure there. They do not prove that the curvature and dipole data select a unique global critical branch, that the zero-curvature cell cannot occur, or that all spring scales have the same inverse coefficient. In particular the unbounded-force and bounded zero-hard-force comparable regimes are not eliminated by the virial relation. The all-geometry uniqueness of the next coefficient remains open, while Stages 115–117 already supply ordered convergent expressions for the forward continuum stress, fields and site optimization. No closed-form requirement, numerical geometry, or added shear restraint was imposed here.
