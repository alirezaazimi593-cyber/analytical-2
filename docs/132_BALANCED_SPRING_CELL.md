# Stage 132 — Uniform signed-potential remainder and a balanced spring-scale cell

[Pressure representation](60_PRESSURE_COLLAPSE.md) · [Tightness](72_PRESSURE_TIGHTNESS.md) · [Nearest radius](78_EXCESS_LENGTH_CURVATURE.md) · [Unbounded force](131_UNBOUNDED_FORCE.md)

## 1. Scope

Keep the original two fully overlapping rectangles with arbitrary positive dimensions and thicknesses, common isotropic material, prescribed common axial prestress, simply supported transverse ends and free longitudinal edges. The strictly interior point normal spring and positive-area shear patch are unchanged. Both physical shear rows enter the membrane energy; the free relative transverse translation releases one row under the prescribed supports. Effective axial shear is k=(M_x+1/k_sX)^(-1), with zero and hard endpoints. Write D_r=D_1 D_2/(D_1+D_2), n=k_n, a=g(s), N=n a, H the hard stress and delta=H-lambda_n. Fields are G-unit. Fix the physical site and shear patch.

Use the zero-maximal-normal-flux branch of Stage 55, and consider actual finite winners W_i converging strongly in H² to a hard critical field U with finite reaction F. On an excess subsequence assume N_i->f>F, where f=infinity is allowed. Put rho_i=sqrt(D_r/n_i) and let l_i be the distance to the nearest contact. Stage 78 gives l_i/rho_i bounded above. In this note the spring-scale regime means
$$0<c\le l_i/\rho_i\le C<\infty.$$
The smaller-scale regime was considered in Stages 126–127 and 131. The present arguments use the previously derived pressure equation, tightness, and force classification, not an independent proof of those theorems.

## 2. A uniformly bounded regular remainder, even for infinite limiting spring force

Translate the pin to zero. On a fixed disk strictly inside the patch the relative equation is
$$D_r\Delta^2 g_i=\mu_i-N_i\delta_0+q_i,\qquad \|q_i\|_{L^2}\le C,$$
where mu_i>=0 is supported on zeros and q_i converges in L² locally by strong H² convergence. For a fixed smooth nonnegative cutoff chi supported in the disk and equal to one on a smaller disk write m_i=int chi dmu_i. Testing with chi, xi_j chi and |xi|² chi gives, uniformly even as N_i->infinity,
$$\boxed{|m_i-N_i|+\left|\int \xi\chi\,d\mu_i\right|+\int|\xi|^2\chi\,d\mu_i\le C.}\tag{132.1}$$
Indeed the right-hand distribution after removing q_i is bounded in H^-2 by the H² norm of g_i. The second moment is nonnegative, so its signed estimate also bounds its total integral.

Use Phi(z)=|z|² log|z| with Phi(0)=0. Its Hessian is locally square integrable. The exact potential representation on a smaller disk is
$$8\pi D_r g_i(z)=\int\Phi(z-\xi)\chi(\xi)d\mu_i(\xi)-N_i\Phi(z)+h_i(z).$$
The usual O(1+N_i) estimate on the regular part can be improved:
$$\boxed{\|h_i\|_{C^{2,\alpha}(B_{r_0})}\le C_\alpha,\qquad 0<\alpha<1.}\tag{132.2}$$
To see this, in L² of any fixed bounded disk subtract Phi(z) and add grad Phi(z) dot xi inside the potential. The L² norm of the resulting translation remainder is at most C |xi|² by the integral Taylor formula in W^{2,2} on a larger disk (or smooth approximation). The sum of the subtracted constant-kernel term and first derivative term is bounded by the first two bounds in (132.1); the remaining integral is bounded by the third bound and Minkowski. Thus the whole signed potential has uniformly bounded local L² norm, not merely mass-proportional norm. The regular part has uniformly bounded L² norm, solves Delta² h_i=8 pi q_i where chi=1, and interior W^{4,2} estimates followed by Sobolev embedding give (132.2), on any suitably smaller fixed disk. All constants may depend on the fixed cutoff and physical data, not on n_i or N_i.

## 3. Exact normalized local equation and compactness

Define the scaled gap and local pressure by
$$u_i(z)=g_i(\rho_i z)/a_i,\qquad
\nu_i=N_i^{-1}(\xi\mapsto \xi/\rho_i)_*(\chi\mu_i).$$
On every fixed scaled ball, for large i,
$$\Delta^2 u_i=\nu_i-\delta_0+\widetilde q_i,\qquad
\|\widetilde q_i\|_{L^2}\le C\rho_i^3/(D_r a_i)=C\sqrt{D_r}/(N_i\sqrt{n_i})\to0.$$
Here the equation uses the restriction of nu_i to the ball where chi=1. The factor rho_i²/(D_r a_i)=1/N_i in the measure scaling is exact.

Use the affine-subtracted, quadratically compensated kernel
$$\mathcal K(z,\eta)=\Phi(z-\eta)-\Phi(-\eta)-\nabla\Phi(-\eta)\cdot z-|z|^2\log^+|\eta|.$$
Put b_i=rho_i grad g_i(0)/a_i and
$$c_i=(m_i-N_i)\log\rho_i/N_i+\int\log^+|\eta|d\nu_i(\eta).$$
The representation after subtracting its value and gradient at zero is exactly
$$8\pi u_i(z)=8\pi+8\pi b_i\cdot z+c_i|z|^2-\Phi(z)+\int\mathcal K(z,\eta)d\nu_i(\eta)+\frac{h_i(\rho_i z)-h_i(0)-\rho_i\nabla h_i(0)\cdot z}{N_i\rho_i^2}.\tag{132.3}$$
The total mass of nu_i is bounded by (132.1) and N_i bounded below. For fixed |z|<=R the kernel and its first z derivatives are uniformly bounded in eta. In H²(B_R) and C¹(B_R), the family of kernels is precompact: bounded eta uses translation continuity of Phi in H² and C¹ locally; as |eta|->infinity, Taylor's formula gives convergence, uniformly in direction, to the quadratic polynomial |z|²/2+(hat eta dot z)² up to an O_R(1/|eta|) remainder in these norms. The latter follows by bounding third spatial derivatives of Phi away from zero. The integrals against bounded positive masses are therefore precompact in both norms (approximate the compact kernel family by a finite norm net and use bounded coefficients). The final term of (132.3) is a bounded quadratic plus an o(1) remainder in both norms by (132.2) and N_i bounded below.

At any nearest zero z_i=l_i e_i/rho_i, the value and gradient of u_i vanish; z_i stays in a compact annulus by hypothesis. Substituting these into (132.3), the gradient gives 8 pi b_i=-2c_i z_i+O(1), and the value then gives c_i|z_i|²=8 pi+O(1). Thus b_i,c_i are bounded. Diagonal extraction now yields
$$\boxed{u_i\to u\quad\text{strongly in }H^2_{\rm loc}\cap C^1_{\rm loc},\qquad \nu_i\rightharpoonup\nu\quad\text{locally weakly}.}\tag{132.4}$$
The convergence notation means convergence in both local norms on every compact subdomain. In particular u>=0, u(0)=1, and there is a zero at a limit of nearest contacts. The pressure is nonnegative, has support in {u=0} by uniform convergence and local weak convergence, and the limit equation is Delta²u=nu-delta_0. The nonatomicity away from zero follows from the same interior second-difference argument as Stage 25; near zero u>0 by continuity.

## 4. The mass balance and representation of the entire cell

If f<infinity and F>0, Stage 122 gives l_i/rho_i->0, contrary to the regime under consideration. Thus for bounded excess in this regime F=0. In that case the mass of the concentrating part after division by N_i is 1-F/f=1. For unbounded excess it is also one. More precisely Stage 72 allows shrinking disks B_{R_i} with R_i/rho_i->infinity, mass in those disks tending to one and tightness in the scaled coordinates there. It follows that nu(R²)>=1, by first considering a scaled compact ball and then increasing its radius. For the reverse inequality, every fixed scaled ball eventually lies inside every fixed small physical cutoff disk; the upper bound by weak convergence in physical coordinates is 1+mu(B_epsilon)/f (use 1/f=0 for f=infinity). Let epsilon decrease using absence of a hard atom at the pin. This gives
$$\boxed{\nu\ge0,\quad \nu(\mathbb R^2)=1,\quad u\ge0,\quad u(0)=1,\quad
\Delta^2 u=\nu-\delta_0,\quad u\nu=0.}\tag{132.5}$$
The measure nu is the positive contact pressure only. No artificial positive atom at the negative point load has been introduced.

The uniform bound following from (132.3) and the bounded mass is |u(z)|<=C(1+|z|² log(2+|z|)). Indeed for z=r e, r>=1, the vector kernel equals r²[log r+K(|eta|/r,e dot hat eta)-log^+|eta|], with the scalar K of Stage 60; K-log^+ t is uniformly bounded. For the limit finite measure the compensated potential integral is well-defined with the same bound. Its biharmonic distribution together with -Phi is exactly 8 pi(nu-delta_0). The difference from 8 pi u is entire biharmonic, with growth O(r² log r); interior third derivative estimates on balls of arbitrarily large radius make every third derivative vanish, hence the difference is a polynomial of degree at most two. The constant and affine terms are fixed at zero by the affine-subtracted kernel. Therefore
$$\boxed{8\pi u(z)=8\pi+8\pi b\cdot z+z^T C z-\Phi(z)+\int\mathcal K(z,\eta)d\nu(\eta),}\tag{132.6}$$
where C is a real symmetric 2-by-2 matrix and b=grad u(0). For N_i->infinity the total masses m_i/N_i->1, so the scaled measures are tight on the whole cutoff by (132.5). Passing in (132.3) with the kernel compactness and (132.2) then shows C=c I, where c is a limit of c_i. No isotropy is claimed when f is finite; distant noncollapsing pressure and the regular part may contribute an anisotropic quadratic.

This is a new necessary limiting problem for the comparable-scale excess branch. It does not assert existence of such a branch for physical rectangles, or rule it out. In particular no inverse-limit uniqueness is inferred from compactness of the local cell alone.

Background: [Adly and Bourdin, The Derivative of a Nonlinear Positively Homogeneous Variational Inequality is a Complementarity Problem (2026)](https://doi.org/10.68381/jca33029) establishes differentiability under hypotheses and includes a counterexample to directional differentiability of a cone projection. The present proof uses direct plate potentials and does not assume these differentiability hypotheses. [Aleksanyan, Regularity of the free boundary in the biharmonic obstacle problem](https://doi.org/10.1007/s00526-019-1638-5) studies a flatness regime; no such flatness of the contact cell is used here.
