# Stage 137 — Uniform physical contact localization and complete matching in the positive logarithmic-curvature cell

[Uniform pressure tail](133_PRESSURE_TAIL.md) · [Positive-curvature classification](135_POSITIVE_CURVATURE_CELL.md) · [Dipole relation](136_DIPOLE_AND_ZERO_CURVATURE.md) · [Unbounded-force comparison](131_UNBOUNDED_FORCE.md)

## 1. Physical regime and improved localization

Keep the original two-plate problem, arbitrary positive dimensions and thicknesses, both shear components with the free relative transverse translation under the original supports, and the fixed strictly interior patch. All fields are G-unit. Use the zero-maximal-hard-flux branch. Let actual finite-normal winners W_i converge strongly in H² to a hard critical field U with positive finite normal reaction F>0. Assume
$$N_i=n_i a_i\to\infty,\quad \rho_i=\sqrt{D_r/n_i},\quad 0<c\le l_i/\rho_i\le C,\quad
\log n_i/N_i\to\tau\in(0,\infty).$$
Here a_i=g_i(s), l_i is the nearest contact distance, and D_r=D_1 D_2/(D_1+D_2). These are the positive-F comparable-scale unbounded subsequences with positive quadratic far curvature from (133.5). The results below are implications for such a subsequence if it exists.

Choose the fixed cutoff chi inside the isolated hard-gap neighborhood of the pin as in Stage 133, translate the pin to zero, and retain a smaller disk where chi=1. All local zeros in the chosen compact cutoff neighborhood converge uniformly to the pin by positivity of the limiting gap off the pin. The cutoff pressure is therefore eventually entirely inside the smaller disk. The previous estimates give m_i-N_i->-F and uniform tail T_i(R)<=C R^-alpha with the explicit alpha in Stage 133.

We prove the stronger bound
$$\boxed{\text{Every zero in a fixed sufficiently small pin disk lies within }C_1\rho_i\text{ for large }i.}\tag{137.1}$$
In particular all cutoff pressure is supported on that scale. Here C_1 can depend on the sequence's uniform bounds, F and tau, but not on i.

For a zero re with r->0, use the physical radial coefficient C_i(r,e) of Stage 60:
$$8\pi D_r g_i(re)=A_i+B_i r+r² C_i(r,e),\quad A_i=8\pi D_r a_i,$$
$$C_i(r,e)=(m_i-N_i)\log r+\int K(|\xi|/r,e\cdot\hat\xi)\chi(\xi)d\mu_i(\xi)+H_i(r,e).$$
The smooth term H_i is uniformly bounded by Stage 132. Its derivative and bounded D give |r partial_r C_i|<=C N_i on the smaller disk. At the zero, eliminate B_i using the contact value, and compare the gap at theta r for 0<theta<1:
$$C_i(r,e)/N_i\le A_i/(\theta r²N_i)+C\theta(1-\theta)^{-1}\log(1/\theta).$$
If R=r/rho_i>=2, take theta=1/R. Since A_i/N_i=8 pi rho_i²,
$$C_i(r,e)/N_i\le C\log(2R)/R.\tag{137.2}$$
For the lower bound note K(t,x)>=0 for t>=1 by Stage 60's identity K-log t=1/2+t²(v log v-v+1)/2. For 0<t<=1, its negative part is at most C sqrt(t), uniformly in direction: for t<=1/2 expand the first term around 1, use |t log t|<=C sqrt(t), and for the remaining compact range use continuity, including L log L at coincidence. The uniform tail from Stage 133 and the layer-cake formula show
$$\int [ -K(|\eta|/R,e\cdot\hat\eta)]_+\,d\nu_i(\eta)
\le C R^{-1/2}\int_{|\eta|<R}|\eta|^{1/2}d\nu_i(\eta)\le C R^{-\alpha},$$
because 0<alpha<1/2. The mass imbalance is eventually at most -F/2. Thus (137.2) implies
$$\boxed{\frac{F\log(1/r)}{2N_i}\le C R^{-\alpha}+C/N_i.}\tag{137.3}$$
Here the log(2R)/R term has been absorbed into R^-alpha.

If zeros existed with R_i->infinity, their physical radii r_i would tend to zero in the fixed disk. When R_i<=rho_i^-1/2, one has log(1/r_i)>=log(1/rho_i)/2, making the left of (137.3) bounded below by a strictly positive constant because tau>0. Its right side tends to zero. On the other hand, when R_i>rho_i^-1/2, multiply (137.3) by N_i=O(log n_i). Its right side stays bounded, whereas log(1/r_i)->infinity, again a contradiction. This proves (137.1), for all contact points, not only pressure-a.e. points.

## 2. Full moment convergence and matching to the physical material flux

The scaled cutoff pressures nu_i of Stage 132 now have a common compact support. Along a subsequence giving a balanced cell (u,nu), every polynomial moment converges. In particular
$$d_i=\int \eta\,d\nu_i\to d,\qquad M_{2,i}=\int |\eta|²d\nu_i\to M_2.$$
Their limiting unit mass, positive curvature and far matrix are
$$A_\infty=\kappa I,\qquad\kappa=F\tau/(16\pi)>0.$$
By Stage 135 there is exactly one such unit-opening cell modulo rotations. Define the canonical cell at barycenter direction (1,0) by (135.5), and denote its barycenter magnitude and second moment by D_kappa and M_kappa. Every subsequential cell has those same magnitudes. Therefore |d_i|->D_kappa and M_{2,i}->M_kappa along the original regime, independently of rotating subsequences. In particular
$$\boxed{M_\kappa=\frac{1+D_\kappa²/(8\pi)}{\kappa},\qquad D_\kappa>0.}\tag{137.4}$$
The scalar quantities are analytically evaluable by the convergent measure minimization in Stage 135. No explicit shape of the cell is required.

For actual fields, the local strong C¹ convergence and (136.3) give, in the moving-vector sense (extract rotations if necessary),
$$\boxed{\rho_i\nabla g_i(s)/a_i+2\kappa d_i\to0.}\tag{137.5}$$
Let x_i=BW_i and P(x_i) be the independent normal material flux of the pinned hard-source projection of Stage 129. Its difference from 2N_i grad g_i(s) is O(sqrt(N_i a_i)+delta_i) by Stage 131, where delta_i=H-lambda_{n_i}. Divide by N_i a_i/rho_i=N_i²/sqrt(D_r n_i). The first error ratio is O(1/N_i) and the second tends to zero by delta_i=o(n_i^-1/2). Thus
$$\boxed{
\frac{\sqrt{D_r n_i}}{N_i²}P(x_i)+4\kappa d_i\to0,\qquad
\frac{\sqrt{D_r n_i}}{N_i²}|P(x_i)|\to4\kappa D_\kappa.
}\tag{137.6}$$
Since kappa is positive, the flux never vanishes at these sources for large i. This determines the normalized hard-source flux, physical dipole and all rotation-invariant pressure moments for this regime from F and tau. It is stronger than the order bound of Stage 131. The outer pressure shape, after scaling and rotation, is specified by the unique measure minimizer; geometric zero-set convergence beyond the containment (137.1) is not inferred solely from uniform convergence.

## 3. What is and is not closed

The local positive-curvature cell is now solved, by an exact analytical existence/uniqueness theorem and a convergent evaluation, for arbitrary positive definite A (Stage 135). In particular all normalized local pressure moments in the positive-F logarithmic unbounded regime are uniquely determined up to orientation. The zero-curvature balanced equation is nonempty by Stage 136, and first-logarithmic-moment integrability would be incompatible with it. These facts identify why a local classification alone cannot prove absence of anomalous plate sequences.

We have not proved that the above logarithmic unbounded regime is physically impossible, determined tau from global energy, or treated every rank-one or zero-curvature cell. The bounded excess zero-hard-force comparable regime may have anisotropic or singular curvature. The sub-spring unbounded regime from Stage 131, the flat hard-envelope/no-gaps issue and the all-geometry equality of inverse endpoints are also not eliminated here. All implications rely on the previously derived classification, tightness and transfer theorems where invoked; no independent proof of those prior results is supplied. Stages 115–117 remain the convergent forward stress, field, pressure and placement representation in the stated rectangular family. No new reference stress or optimum coordinate is computed. No finite closed-form requirement is imposed.
