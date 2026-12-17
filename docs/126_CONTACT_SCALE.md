# Stage 126 — Contact localization whenever the nearest zero is below the opening length

[Fixed-load local law](122_FIXED_LOAD_CONTACT.md) · [Outer profile](124_CLUSTER_PROFILE.md) · [Pressure tightness](72_PRESSURE_TIGHTNESS.md) · [Exact logarithmic energy](127_LOG_TILT_ENERGY.md)

## 1. Scope

Retain the original two coincident rectangular Kirchhoff–Love plates with arbitrary positive dimensions and thicknesses, common prescribed stress, simply supported transverse ends, free longitudinal edges, continuous nonpenetration, an interior point normal connector and positive-area shear patch. Both physical shear rows enter the original model; relative transverse translation releases the transverse row. Keep the physical axial effective stiffness k=(M_x+1/k_sX)^(-1), with zero and hard endpoints, and the shear patch fixed. All lengths in logarithms use fixed units.

This stage uses the existing local pressure and compactness theorems (Stages 54, 60, 72, 78 and 122); it is not an independent proof of their hard-pin classification. In the zero-maximal-flux branch consider a sequence W_i converging strongly in H² to a G-unit hard winner U of finite reaction F>=0. W_i may be an actual G-unit finite-normal winner, or the coercive fixed-load solution Z_{x_i,f_i} of Stage 120 with x_i->BU and f_i->f>F. For the actual winner put N_i=n_i a_i, and for the projection put N_i=f_i+Ma_i. In both cases assume N_i->f>F finite, a_i=g_i(s)>0, and let l_i>0 be the distance to the nearest contact, e_i its unit direction. Translate s to zero.

Stage 122's nearest-zero argument applies with these converging loads (rather than a constant sequence), including actual finite winners: the only inputs there are the local equation D_r Delta²g_i=mu_i-N_i delta_0+q_i, strong local L² convergence of q_i, positive pressure and zero gradients at contact, strong H² convergence, and the pressure tightness at n_i'=N_i/a_i. It gives
$$8\pi D_r a_i/(l_i^2\log(1/l_i))\to F.$$
In particular the additional scale condition
$$\boxed{l_i^2=o(a_i)}\tag{126.1}$$
is automatic if F>0. For F=0 it is a subregime, not asserted automatically.

## 2. A uniform local expansion without a shape assumption

For a fixed smooth cutoff chi, equal to one near zero and supported strictly in the patch, the kernel representation is
$$8\pi D_r g_i(z)=\int\Phi(z-\xi)\chi(\xi)d\mu_i(\xi)-N_i\Phi(z)+h_i(z),
\quad\Phi(z)=|z|^2\log|z|.$$
The cutoff mass m_i is bounded, and h_i is uniformly C^{2,alpha} on a smaller fixed disk by the local L² equation. Define the scalar
$$c_i(r)=(m_i-N_i)\log r+\int\log^+(|\xi|/r)\chi(\xi)d\mu_i(\xi).$$
For each fixed R and all sufficiently small r, uniformly in i,
$$8\pi D_r g_i(rz)=8\pi D_r a_i+8\pi D_r r\nabla g_i(0)\cdot z+r^2c_i(r)|z|^2+O_R(r^2)\quad (|z|\le R),\tag{126.2}$$
with the same error bound for first derivatives in z. Indeed, expand each kernel about -xi after scaling by r. For |xi|/r<=2R+2 use the continuous first derivative of Phi on a bounded set. For larger ratios the Hessian of Phi minus 2 log(|xi|/r) times the identity is uniformly bounded along the segment, as are the first-derivative remainder and the quadratic remainder after subtracting that isotropic logarithm. The scaling identity for Phi supplies the log r term. The smooth remainder has the required Taylor bounds. Also
$$|c_i(r)-c_i(t)|\le C|\log(r/t)|$$
because log^+ is 1-Lipschitz in the logarithmic variable and the masses and forces are bounded. Neither result assumes a particular contact geometry.

At z=e_i, g_i(l_i e_i)=0 and its first derivatives vanish. Substituting these into (126.2) yields
$$l_i^2 c_i(l_i)=8\pi D_r a_i+O(l_i^2),\quad
8\pi D_r l_i\nabla g_i(0)=-2l_i^2 c_i(l_i)e_i+O(l_i^2).$$
Hence (126.1) implies
$$\boxed{g_i(l_i z)/a_i-|z-e_i|^2\to0\ \text{in }C^1_{\rm loc},\qquad
l_i\nabla g_i(0)/a_i+2e_i\to0.}\tag{126.3}$$
This extends Stage 124's paraboloid to the zero-force subregime (126.1).

## 3. Entire concentrating mass lies near that same scaled point

Fix C>0. At any contact radius r between l_i and C sqrt(a_i), (126.2) used at scale r gives
$$8\pi D_r a_i/r^2=c_i(r)+O(1).$$
The variation from c_i(l_i) is at most O(1+log(a_i/l_i²)), which is o(a_i/l_i²). Therefore r/l_i->1 uniformly over these contacts. By (126.3) their positions divided by l_i approach e_i uniformly. Stage 72 tightness says the mass collapsing at the pin but outside C sqrt(a_i) tends to zero as C increases (the bounded positive limiting N makes this scale equivalent to the spring scale). At fixed cutoff the limiting measure is mu+(f-F)delta_0. Taking first the sequence limit and then C->infinity, the mass inside C sqrt(a_i) tends to f-F in this ordered sense: the lower bound is tightness, and the upper bound follows from weak convergence and the absence of an atom of mu at zero.

It follows that the local pushforward measures at the nearest-zero scale converge on compact sets, along e_i->e, to
$$\boxed{(\xi\mapsto \xi/l_i)_*\mu_i\rightharpoonup(f-F)\delta_e.}\tag{126.4}$$
For compact tests this follows by localization in C sqrt(a_i), then increasing C; any noncollapsing pressure lies outside every fixed scaled compact in the limit. In particular a ball of any fixed positive radius around e_i in scaled coordinates carries asymptotically all the excess mass, while no finite-i pressure atom has been introduced. For F=0 this assertion is conditional on (126.1); when l_i² is comparable to a_i, the logarithmic-dominance proof does not apply.

These are results for actual continuous plate fields or the specified fixed-load projections, not just for abstract cone examples. No universal existence or exclusion of the zero-flux excess sequences is claimed.
