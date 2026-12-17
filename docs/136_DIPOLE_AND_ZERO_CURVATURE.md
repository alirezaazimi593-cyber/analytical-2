# Stage 136 — Exact dipole law, nonzero slope, and a zero-curvature obstruction

[Existence and classification](135_POSITIVE_CURVATURE_CELL.md) · [Balanced cell](132_BALANCED_SPRING_CELL.md) · [Pressure tail](133_PRESSURE_TAIL.md) · [Exact slit](11_EXACT_SLIT_CELL_AND_RELEASE.md)

## 1. A slope identity at the nearest contact for every balanced cell

Use the original continuum model and normalization of Stage 132, with both physical shear rows retained before condensation and no added supports. Consider any entire balanced cell u,nu satisfying (132.5)–(132.6), including singular A_infty>=0. Let l>0 be the distance to its nearest zero (finite since the pressure has total mass one), and e its direction. In the radial representation 8 pi u(re)=8 pi+B_e r+r² C_e(r), the balanced mass identity gives r C_e'(r)=-int D(|eta|/r,e dot hat eta)dnu. At r=l both value and gradient are zero. Eliminate C_e(l) from these two equations:
$$\boxed{-\nabla u(0)\cdot e=\frac2l+\frac{l}{8\pi}\int D(|\eta|/l,e\cdot\hat\eta)d\nu(\eta).}\tag{136.1}$$
Every pressure point has radius at least l. With c_*=2-euler_e/2>0 the sharp bound of Stage 65 (also Stage 78) yields
$$\boxed{-\nabla u(0)\cdot e\ge2/l+c_*l/(8\pi),\qquad
|\nabla u(0)|\ge\sqrt{c_*/\pi}.}\tag{136.2}$$
The last inequality is the minimum over l>0. The coincident point in D is interpreted by continuity. The proof uses no moment condition other than the unit mass and the representation, and no contact shape. The notation euler_e denotes the base of natural logarithms, not the unit direction.

## 2. The dipole identity under only a first logarithmic moment

Suppose
$$\int |z|\log(2+|z|)\,d\nu(z)<\infty.$$
The compensated representation becomes the same formula as in Stage 135, with A=A_infty and the subtracted integrand Gamma(z-eta)-Gamma(eta). The latter is integrable for each fixed z under this first logarithmic moment, and differentiation with respect to z is justified locally by an integrable bound C(1+|eta|log(2+|eta|)). Also the double gradient integral is absolutely integrable because |grad Gamma(z-eta)|<=C[1+|z|log(2+|z|)+|eta|log(2+|eta|)]. Hence the proof of (135.3), which needs no second moment, gives
$$\boxed{\nabla u(0)=-2 A_\infty d,\qquad d=\int z\,d\nu.}\tag{136.3}$$
Combining with (136.2),
$$\boxed{2(A_\infty d)\cdot e\ge2/l+c_*l/(8\pi),\qquad
|A_\infty d|\ge\tfrac12\sqrt{c_*/\pi}.}\tag{136.4}$$
Consequently if A_infty=0 then the first logarithmic moment must be infinite. This improves the second-logarithmic-moment obstruction of Stage 134; it still does not imply infinite first moment alone. If A has rank one and the first logarithmic moment is finite, the pin slope is constrained to its range and the barycenter cannot be in its kernel. If A=kappa I with kappa>0, the slope points exactly opposite the barycenter. At all such cells the nearest-contact direction has strictly positive projection on the barycenter, irrespective of how many nearest zeros there are.

## 3. A verified counterexample to exclusion based only on the local cell

Zero quadratic far curvature is actually possible for the balanced entire-plane equation. Use U from Stage 11 with unit opening, slit start d_0=4^(2/3), and point-force magnitude F_0=3 pi/(2 sqrt(d_0)). It has
$$\Delta^2 U=-F_0\delta_0+\frac{3}{2x\sqrt{x-d_0}}\mathbf1_{x>d_0}\,dx\,\delta_{y=0},\quad U\ge0,\quad U(0)=1.$$
Define
$$u(z)=U(z/\sqrt{F_0}),\qquad
\nu=F_0^{-1}(z\mapsto\sqrt{F_0}z)_\#\mu_0.$$
The dilation of the biharmonic distribution in dimension two divides its total source mass by F_0, so (u,nu) satisfies (132.5). The known Stage 11 growth O(r^(3/2)) gives A_infty=0, and the pressure ray begins at
$$\boxed{l=d_0\sqrt{F_0}=\sqrt{6\pi}.}\tag{136.5}$$
Integration of the explicit ray density gives the tail for R>=l:
$$\boxed{T(R)=\frac2\pi\arctan\sqrt{\frac{l}{R-l}}\sim\frac{2\sqrt l}{\pi\sqrt R}.}\tag{136.6}$$
The endpoint value at R=l is one by continuity. This has finite moments of orders less than 1/2 and infinite moments of orders at least 1/2, in agreement with (136.3)–(136.4). The field has local H² and C¹ regularity by Stage 11. The compensated representation (132.6) follows from its finite log moment, growth bound and the entire biharmonic polynomial argument in Stage 132; no nonzero quadratic term survives at infinity. Thus the abstract local conditions already proved in Stages 132–133 do not rule out a zero-curvature balanced cell, even with exact nonpenetration and positive probability pressure.

This is **not** a counterexample to the inverse law for the actual finite rectangles at zero hard flux. The slit was originally obtained in a different hard-flux regime. Its use here is only to show that a purely local exclusion argument for the balanced equation cannot succeed without additional global matching information. Nor is the slit asserted to be the only zero-curvature cell. The physical realizability and classification of all zero- or rank-one-curvature cells remain open.
