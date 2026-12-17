# Stage 138 — Singular far curvature forces an infinite second moment

[Balanced cell](132_BALANCED_SPRING_CELL.md) · [Far curvature](133_PRESSURE_TAIL.md) · [Positive-curvature solution](135_POSITIVE_CURVATURE_CELL.md) · [Slope law](136_DIPOLE_AND_ZERO_CURVATURE.md)

The underlying physical model remains the two fully overlapping Kirchhoff–Love rectangles, arbitrary positive dimensions and thicknesses, common prescribed axial stress, simply supported transverse ends and free longitudinal edges, continuous frictionless nonpenetration, and an interior normal point and positive-area shear footprint. Both physical shear rows enter the original work; the free relative transverse translation releases the transverse row. Effective axial stiffness is k=(M_x+1/k_sX)^(-1), including zero and hard endpoints. Here we analyze the entire-plane limit equation of Stage 132, not a different plate model.

## 1. The finite-second-moment obstruction

Let u,nu be any balanced cell of Stages 132–133, so u>=0, u(0)=1, Delta²u=nu-delta_0, nu is a positive probability carried on zeros, and the quadratic matrix at infinity A=A_infty is positive semidefinite. Assume only
$$M_2=\int |\eta|^2d\nu(\eta)<\infty.$$
Then
$$\boxed{A\succ0.}\tag{138.1}$$
Equivalently, every singular-curvature balanced cell, including rank one, has infinite second moment. In particular it cannot have compact pressure support. Conversely for positive definite A the pressure is compact by Stage 133. Thus the balanced class has finite second moment if and only if its far quadratic matrix is positive definite.

Proof: finite second moment implies a finite first logarithmic moment. The representation and integrated gradient identity in Stage 136 give
$$u(z)=1+v\cdot z+z^TAz+\int[\Gamma(z-\eta)-\Gamma(\eta)]d\nu(\eta)-\Gamma(z),\quad
\nabla u(0)=-2Ad,$$
where Gamma(z)=|z|² log|z|/(8 pi) and d=int eta dnu. At r=|z|>=2 one has the uniform expansion
$$\boxed{u(z)=z^TAz+v\cdot z-\nabla\Gamma(z)\cdot d+O(\log(2+r)).}\tag{138.2}$$
This is the same split estimate as (135.2), and requires no second logarithmic moment. For clarity the remainder is the integral of Gamma(z-eta)-Gamma(eta)-Gamma(z)+grad Gamma(z) dot eta plus the constant 1. On |eta|<=r/2, Taylor expansion at z bounds its absolute value by C(1+|eta|²)log(2+r). On |eta|>r/2, use
$$|\Gamma(z-\eta)-\Gamma(\eta)|\le C r|\eta|\log(2+|\eta|)\le C|\eta|²\log(2+r)$$
and bound the remaining Gamma(z) and grad Gamma(z) dot eta by C|eta|² log(2+r). Integrating gives (138.2). The constants depend on M2, not on direction.

If A=0, the slope identity contradicts the strictly positive slope lower bound of Stage 136. Otherwise if A is singular, choose axes in which A=diag(kappa,0), kappa>0. On z=(0,±R), first divide (138.2) by R log R and use nonnegativity on both rays. This forces d_y=0. Then divide by R to force v_y=0. The slope bound gives d_x!=0. Now choose a curved path
$$z_R=(x_R,R),\qquad x_R=\frac{d_x}{8\pi\kappa}\log R.$$
Using grad Gamma(z)=(2log|z|+1)z/(8 pi), one obtains
$$u(z_R)=\kappa x_R^2-\frac{d_x x_R}{4\pi}\log R+O(\log R)
=-\frac{d_x^2}{64\pi^2\kappa}(\log R)^2+O(\log R).$$
This is negative for sufficiently large R, a contradiction. In particular a test restricted to straight rays would miss this obstruction. No regularity of the free boundary, prescribed shape, or isotropy of A is required.

## 2. Necessary loss of moment compactness as curvature degenerates

Let A_j be positive definite matrices converging to a finite singular nonnegative A, and let (u_j,nu_j) be any associated unit-opening balanced cells (including any changing directions). Then
$$\boxed{\int |z|^2d\nu_j\longrightarrow\infty.}\tag{138.3}$$
Suppose otherwise and extract a bounded-second-moment subsequence. Tightness of the probabilities and uniform integrability of their first logarithmic moments follow from the second-moment bound: sup_{r>R} log(2+r)/r tends to zero. Pass to a weak limit probability nu with finite second moment. The barycenters converge. The integrated gradient formula in Stage 135 gives
$$v_j=\int \nabla\Gamma(\eta)d\nu_j(\eta)-2A_jd_j.$$
Thus v_j converges as well. On each fixed compact set the subtracted kernel Gamma(z-eta)-Gamma(eta) has C¹ and H² norms bounded by C_R(1+|eta|log(2+|eta|)), using smooth Taylor estimates for distant sources and the locally H², C¹ translation continuity of Gamma for bounded sources. The uniform integrability just proved and compactness of the bounded-source kernel family yield convergence of the representations in C¹ and H² locally. The limit has u(0)=1 and u>=0. It solves the balanced equation and complementarity (use compact tests and local uniform convergence). Formula (138.2) applies to the limit, so its far quadratic matrix is A. This contradicts (138.1). No convergence of the second moments themselves was assumed.

For isotropic A_j=kappa_j I with kappa_j->0 this is also immediate from the earlier virial lower bound M2>=1/kappa_j. Equation (138.3) extends the loss of moment compactness to degeneration toward rank one, with arbitrary orientations. It does not classify all singular cells of infinite second moment; the explicit slit of Stage 136 is consistent with the theorem.

The approach is a direct thin-plate potential argument. The distinct free-boundary flatness hypotheses of Aleksanyan, [Regularity of the free boundary in the biharmonic obstacle problem](https://doi.org/10.1007/s00526-019-1638-5), are not used. The classical thin-plate kernel background is discussed, for example, in [Doubling the rate: improved error bounds for orthogonal projection with application to interpolation](https://doi.org/10.1007/s10543-024-01049-2). Neither source is invoked as a theorem proving (138.1). No novelty priority claim is made.
