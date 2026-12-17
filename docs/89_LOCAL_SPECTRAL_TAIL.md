# Stage 89 — Exact local high-frequency bending-energy laws for normal and axial shear forces

[Local equilibrium](25_FORCE_SIGNS_AND_CONTACT.md) · [Infinite separation rank](35_FINITE_RANK_OBSTRUCTION.md) · [Neutral contact reduction](87_NEUTRAL_ZERO_SET.md)

## 1. Model and Fourier convention

Keep all original model assumptions and arbitrary rectangular dimensions, thicknesses, physical normal and shear stiffness. Both physical shear components enter the condensation; the free relative transverse translation removes the transverse row, and F_X=k ell_s with k=(M_x+1/k_sX)^(-1), including zero and hard shear. Write D_C=D_1+D_2, D_r=D_1D_2/D_C, T=t_1+t_2. Normalize the field by G=1. The result is a full local two-dimensional Fourier law, not a mode truncation hypothesis.

For a compactly supported H² field u on R² use hat u(xi)=int exp(-i xi dot z) u(z) dz. Define its unresolved bending seminorm
$$\mathcal T_R(u)=(2\pi)^{-2}\int_{|\xi|>R}|\xi|^4|\hat u(\xi)|^2\,d\xi.$$
Here R is a wave-number cutoff, not a physical radius. The bending form on the whole plane has exactly this Fourier symbol, regardless of nu, since the integrated Hessian and Laplacian squares coincide. This result quantifies the local high-frequency portion of the physical field, not the global eigenvalue error of any particular discretization.

## 2. Exact normal-force coefficient

For a finite normal stiffness n>0 with actual reaction N=n g(s)>0, continuity ensures an open-gap disk about the bolt strictly inside the footprint. In particular every unsaturated finite winner at n>0 has N>0: zero opening would make it hard feasible and hence attain H. Alternatively take a hard critical field with finite strictly positive supporting force N=F_N>0. Its local isolated contact follows from the logarithmic expansion of Stages 25 and 54; off the pin its gap is strictly positive in a small disk. In either case in that disk the individual equations are
$$D_1\Delta^2 w_1+\lambda t_1 w_{1,XX}=-N\delta_s,\qquad
D_2\Delta^2 w_2+\lambda t_2 w_{2,XX}=N\delta_s.$$
There is no local shear line source strictly within the patch; shear still affects the global field, stress and N. Use any smooth cutoff chi equal to one near s and compactly supported in that disk. The fields are smooth away from the pin there by constant-coefficient elliptic regularity. Multiplication and the displayed equations give
$$\Delta^2(\chi w_i)=c_i\delta_s+f_i,\quad
c_1=-N/D_1,\ c_2=N/D_2,\quad f_i\in L^2(R²).$$
The lower-order prestress term belongs to L² since w_i is H²; all cutoff derivative terms are supported away from the point. In Fourier coordinates,
$$|\xi|^4\widehat{\chi w_i}=c_i e^{-i\xi\cdot s}+\hat f_i.$$
The exact radial integral is int_|xi|>R |xi|^-4 dxi=pi/R². The squared remainder contribution is O(R^-4)||hat f_i||², and the mixed term is O(R^-3) by Cauchy--Schwarz. Therefore
$$\boxed{\lim_{R\to\infty} R²\,\mathcal T_R(\chi w_i)=\frac{N²}{4\pi D_i²},\qquad
\lim_{R\to\infty}R²\sum_i D_i\mathcal T_R(\chi w_i)=\frac{N²}{4\pi D_r}.}\tag{89.1}$$
In particular for the gap and bending-weighted common displacement,
$$\boxed{\lim R²\mathcal T_R(\chi g)=\frac{N²}{4\pi D_r²},\qquad
\lim R²\mathcal T_R(\chi v)=0,\quad v=(D_1w_1+D_2w_2)/D_C.}\tag{89.2}$$
For v the leading point sources cancel exactly, leaving the stronger O(R^-4) bound. All limits refer to a fixed physical field and fixed cutoff, not a joint n,R limit. No assertion for an infinite hard reaction is made.

This implies the exact leading best band-limited local bending approximation error: among functions with Fourier support in |xi|<=R the squared error in the whole-space bending seminorm is precisely T_R of the localized field, by Fourier orthogonal projection. It also gives a lower bound for every such approximant. Ordinary global plate sine-mode truncation after multiplying by chi is not exactly band-limited, so (89.1) is not by itself a sharp rate for a finite plate basis or a stress error.

## 3. Exact shear-line coefficient despite unknown contact

At a vertical side of the rectangular shear footprint, use the stiffness-weighted common field v above. By reversible common variations the pressure and normal reactions cancel at every contact topology. The common weak equilibrium of Stage 35 gives
$$\Delta^2 v=-\lambda(t_1 w_{1,XX}+t_2 w_{2,XX})/D_C
-\frac{T F_X}{2D_C|A_s|}(\delta_{\rm right}-\delta_{\rm left}).$$
Choose a smooth compact interior cutoff chi supported in a neighborhood of a single vertical patch side, which may contain a corner, but no other side or the pin. On the side X=x_0 write h(Y)=chi(x_0,Y) times the indicator of its finite side interval; h is L² including at an endpoint. The distribution of arclength density h on a line is locally H^-1 by the trace inequality for H¹ on a straight line. The equation thus gives v locally H³ by elliptic regularity, even when individual pressure is singular. Therefore commutator terms of order at most three in Delta²(chi v) belong to L². We obtain
$$\Delta^2(\chi v)=c\,h(Y)\delta_{x_0}(X)+f,\qquad
|c|=\frac{T|F_X|}{2D_C|A_s|},\quad f\in L².$$
The line Fourier transform is exp(-i xi_X x_0) hat h(xi_Y). For each fixed eta,
$$R^3\int_{\xi_X^2+\eta^2>R²}(\xi_X²+\eta²)^{-2}\,d\xi_X\to 2/3.$$
The scaled integrals are uniformly bounded in eta: for |eta|<=R/2 integrate the bound xi_X^-4 beyond sqrt(3)R/2; for |eta|>R/2 use the whole-line integral pi/(2|eta|³). Dominated convergence using one-dimensional Plancherel, int |hat h|²=2pi int |h|², gives the squared line contribution c²||h||²/(3pi R³). The L² remainder is O(R^-4) and the cross term O(R^-7/2), lower order. Hence
$$\boxed{\lim_{R\to\infty} R³ D_C\mathcal T_R(\chi v)
=\frac{T² F_X²}{12\pi D_C|A_s|²}\int_{\text{one side}}\chi²\,d\mathcal H^1.}\tag{89.3}$$
This applies with finite or hard physical shear, any normal stiffness including hard, any contact set and all spectral indices. If F_X=0 it gives zero coefficient. It is a common-field law; the corresponding individual or relative shear-side spectrum can also include contact pressure and is not claimed to have the same coefficient.

## 4. Interpretation

Equations (89.1) and (89.3) distinguish the localized bending energy tails from a point normal force (R^-2) and a finite line shear force (R^-3). In the normal case only the relative field has the leading singular tail. In the shear case the common field retains the line tail independently of the contact reaction. The coefficients are exact and use the actual modal forces, which still depend on the complete global solution. This quantifies a limitation of finite-field approximations without assuming separability or a prescribed contact region.

As mathematical background, duality and error identities for fourth-order obstacle problems are discussed by [Apushkinskaya and Repin, Biharmonic obstacle problem: guaranteed and computable error bounds for approximate solutions (2020)](https://arxiv.org/abs/2003.09261). The present Fourier tail computations follow directly from the localized physical equilibrium and Plancherel; no obstacle error theorem for another model is imported. No novelty priority or finite closed-form global evaluation is asserted. The remaining unequal-thickness zero-flux inverse case and complete exterior disk constant are unchanged except for the exact neutral reduction of Stage 87.
