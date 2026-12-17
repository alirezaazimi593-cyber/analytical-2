# Stage 140 — Global neutral pressure work and a necessary isotropic curvature anomaly

[Neutral pressure test](87_NEUTRAL_ZERO_SET.md) · [Force peaks](130_FORCE_ENVELOPE.md) · [Finite moment obstruction](138_SINGULAR_CURVATURE.md) · [Physical curvature matching](139_ZERO_FORCE_CURVATURE.md)

This note uses the original normal and shear model. In particular Q=A_b+k ell_s²-HG includes the condensed axial term, with k=(M_x+1/k_sX)^(-1) including its hard limit. The transverse shear row is released by the original free relative translation. Let K denote the full continuous nonpenetration cone, a(W)=g_W(s), H the hard-normal stress, lambda_n the finite-normal stress and delta_n=H-lambda_n.

## 1. A global-to-local inequality valid for every feasible neutral vector

Let Z in K be any feasible bilateral null vector, a(Z)=0, Q(Z,T)=0 for all bending tests T. It need not be G-normalized. As noted in Stage 87, in the patch interior its fields are analytic because the shear load segments lie outside a sufficiently small pin disk. Hence
$$g_Z(s+z)=z^TA_Z z+o(|z|^2),\qquad A_Z=\tfrac12 D^2g_Z(s)\succeq0.$$
Alternatively this local expansion follows directly from (139.2) when Z is normalized; the scaling of A_Z is linear in Z.

Consider a sequence of actual G-unit winners W_i->U, n_i->infinity, with N_i->f>0, F_N(U)=0, comparable nearest-zero/spring scales, as in Stage 139. Assume along the sequence n_i delta_i->c_*^{\,\mathrm{seq}}<infinity. Here c_*^{seq} is a stress-deficit coefficient, not the kernel constant of Stage 65. Extract any balanced cell nu and its quadratic matrix. The finite target residual is nonnegative on K, vanishes on W_i, and equals
$$Q(W_i,T)+\delta_i G(W_i,T)+N_i a(T).$$
On Z the residual equals delta_i G(W_i,Z) because Z is bilateral null and pinned. Split Z into the compact relative lift of chi g_Z and the complementary field, both feasible and pinned, with 0<=chi<=1 equal to one near s. The compact relative lift has zero shear contribution. The same positive-residual argument as Stage 87 gives
$$0\le\int \chi g_Z\,d\mu_i\le\delta_i G(W_i,Z).$$
On any fixed scaled ball, chi=1 eventually and g_Z(s+rho_i z)/rho_i²->z^TA_Z z uniformly. Multiply by n_i and use n_i N_i rho_i²=D_r N_i. Passing on compactly supported nonnegative tests and then exhausting the plane by monotone convergence proves
$$\boxed{
\int z^T\left(\frac{D_r}{f}A_Z\right)z\,d\nu(z)
\le \frac{c_*^{\,\mathrm{seq}}}{f^2}G(U,Z).
}\tag{140.1}$$
This includes the case of infinite second moment in directions in the kernel of A_Z, because only the nonnegative quadratic moment tested is required to be finite. No convergence of the full physical moments is needed. In particular G(U,Z)=0 implies that the limiting pressure is carried by ker A_Z. The case G(U,Z)<0 is inconsistent with a strictly positive c_*^{seq}; if c_*^{seq}=0 the moment vanishes regardless.

## 2. A sharper necessary condition for anomalous upper peaks

Suppose now the limiting hard critical field U is itself a bilateral null vector, with G[U]=1 (thus F=0). Assume the upper inverse endpoint C_+=limsup n delta_n is finite and strictly greater than F_*², and this sequence realizes that endpoint. By Stage 130, f=sqrt(C_+)>0 and c_*^{seq}=f². For Z=U, (140.1) reduces to
$$\boxed{\int z^T (D_r/f) A_H z\,d\nu(z)\le1.}\tag{140.2}$$
If the limiting cell has finite second moment, Stage 138 implies A_infty is positive definite, so its pressure is compact. Its virial relation from Stage 134 and the matching (139.4) then give
$$1+\frac{|d|^2}{8\pi}=\int z^T (D_r/f) A_H z\,d\nu+\gamma M_2.$$
By Stage 135 d!=0 for every unit-opening positive-curvature cell. Consequently
$$\boxed{\gamma M_2\ge\frac{|d|^2}{8\pi}>0.}\tag{140.3}$$
In particular an anomalous finite upper peak of this type **cannot** have a finite-moment cell with zero or negative isotropic matching correction. Its limiting cell must either have infinite second moment or strictly positive gamma. More generally, for any sequence in Section 1 with bilateral-null limit U and compact cell, gamma M2>=1+|d|²/(8 pi)-c_*^{seq}/f². At an upper peak this reduces to (140.3).

For this neutral limit mu_H=0 locally, so (139.6) simplifies to
$$8\pi\gamma=\lim_i\left[(m_i-N_i)\log\rho_i/N_i+\int\log^+|\eta|\,d\nu_i(\eta)\right]-J.$$
Thus (140.3) is a quantitative necessary anomaly in the renormalized local mass and log moment, arising from the **global eigenfield** pressure test, not merely the balanced cell PDE. If both the log-weighted mass imbalance vanishes and the log moment is uniformly integrable, then gamma=0; in the compact-cell case the anomalous peak is excluded. In the singular-cell case Stage 138 instead requires an infinite second moment. When A_H is positive definite the older isolated-neutral-zero result of Stage 87 already settles the inverse law; this new inequality is particularly relevant to degenerate Hessians and nonisolated neutral zeros.

## 3. Exact scope and unresolved questions

Stages 138–140 establish a singular-curvature moment obstruction, quadratic expansion of zero-force hard gaps without an isolated-zero assumption, anisotropic matching of comparable-scale bounded-force cells, and a global pressure inequality at neutral limits. They do not give a uniform bound on all normal forces, nor do they prove log-weighted mass balance, exclude all infinite-moment cells, settle nonneutral higher-index hard limits, or eliminate sub-spring anomalous sequences. They therefore do not close the general equality of lower and upper inverse endpoints. A positive definite curvature cell is already solved up to its specified direction by Stage 135, but its global matching data are not universally determined.

Stages 115–117 supply convergent analytical representations for the forward stress, field and contact, and placement under the specified model. No finite closed-form requirement is imposed. No new reference numerical optimum, independent full continuum simulation or independent proof of all earlier local classification theorems is supplied here.
