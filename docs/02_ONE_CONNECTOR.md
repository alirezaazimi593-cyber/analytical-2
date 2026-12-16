# Stage 2 — One interior connector

Source: preceding Persian research conversation, 2026-12-16, “پس از آن، با اضافه کردن اولین پیچ ...”. Technical reconstruction retaining derivations, proofs, example tables and open questions. See [zero-connector reference](01_ZERO_CONNECTORS.md). Same finite fully overlapping geometry, common prescribed stress, material, contact and end conditions; no imposed pre-contact pressure. Assume $t_1<t_2$ (swap plates and reverse sign for the other ordering), unless stated otherwise.

## 1. Model

A single screw at $s_0=(x_0,y_0)$ is permitted in the compact rectangle
$$P=[\epsilon_x,L-\epsilon_x]\times[-b/2+\epsilon_y,b/2-\epsilon_y],$$
with $0<\epsilon_x<L/2$, $0<\epsilon_y<b/2$. Start with a linear normal point spring $k=k_n\ge0$ (N/mm). No point slope or point in-plane displacement is used. Set $g=w_1-w_2$, $F=kg(s_0)$. The plate equations are
$$D_1\Delta^2w_1+\sigma t_1w_{1,xx}=p-F\delta_{s_0},\qquad
D_2\Delta^2w_2+\sigma t_2w_{2,xx}=-p+F\delta_{s_0},$$
with $g\ge0$, $p\ge0$, $\int g\,dp=0$ in the contact interpretation. The precise primary formulation is the Rayleigh minimum on the cone of admissible fields (see §8), with natural boundary conditions, so pressure need not be assumed a finite measure for all hard-contact limits.

## 2. Exact plate Green function

Define $\mathcal L_i(\sigma)=D_i\Delta^2+\sigma t_i\partial_{xx}$. Away from free spectral poles its inverse kernel is
$$G_i(s,\xi;\sigma)=\frac2L\sum_{m\ge1}\sin(q_mx)\sin(q_m\xi_x)\,\mathscr G_{i,m}(y,\xi_y;\sigma),\quad q_m=m\pi/L.$$
The transverse kernel satisfies
$$[D_i(\partial_y^2-q_m^2)^2-\sigma t_iq_m^2]\mathscr G_{i,m}=\delta(y-\xi_y)$$
and the two exact free-edge conditions at each edge. For the state $Y=(W,W',W'',W''')^T$ let
$$A_{i,m}=\begin{pmatrix}0&1&0&0\\0&0&1&0\\0&0&0&1\\\sigma t_iq_m^2/D_i-q_m^4&0&2q_m^2&0\end{pmatrix},\quad
T(z)=\exp(zA_{i,m}),$$
$$B_m=\begin{pmatrix}-\nu q_m^2&0&1&0\\0&-(2-\nu)q_m^2&0&1\end{pmatrix},\qquad
V_m=\begin{pmatrix}1&0\\0&1\\\nu q_m^2&0\\0&(2-\nu)q_m^2\end{pmatrix}.$$
Here $B_mV_m=0$; $e_j$ denotes the j-th coordinate vector in $\mathbb R^4$. The jump in $W'''$ is $1/D_i$ and the first three state components are continuous. With $a=b/2$,
$$
\mathscr G_{i,m}(y,\xi)=\frac1{D_i}e_1^T\left[
\mathbf 1_{y\ge\xi}T(y-\xi)-T(y+a)V_m[B_mT(b)V_m]^{-1}B_mT(a-\xi)
\right]e_4. \tag{O1}
$$
This solves each transverse boundary problem exactly; the matrix exponential includes repeated-root limits automatically. The full Green function is a convergent analytic series, not a finite elementary expression. For high modes use scaled/anchored exponential bases to avoid overflow and cancellation (see verification script).

## 3. Exact scalar secular equation and field on the inactive-contact branch

Initially consider the bilateral normal spring (no contact reaction). If $p=0$ and $\sigma$ is not a free pole,
$$w_1(s)=-FG_1(s,s_0;\sigma),\quad w_2(s)=FG_2(s,s_0;\sigma).$$
Writing $H(\sigma,s_0)=G_1(s_0,s_0;\sigma)+G_2(s_0,s_0;\sigma)$ gives
$$1+kH(\sigma,s_0)=0. \tag{O2}$$
This is exact outside free poles; dark modes and degeneracies at poles must be tested separately. Define $\sigma_0=\sigma_1^0$ and the free first shape $\phi$ from Stage 1 with edge amplitude 1. Let
$$J_1=t_1\int_\Omega\phi_x^2=\frac{t_1\pi^2}{2L}\int_{-a}^a\Phi^2\,dy,\quad
\mathcal A(s_0)=\phi(s_0)^2/J_1.$$
The first pole can be subtracted:
$$G_1(s,s_0;\sigma)=-\frac{\phi(s)\phi(s_0)}{J_1(\sigma-\sigma_0)}+G_1^{reg}(s,s_0;\sigma).$$
Put $\mathcal R(\sigma,s_0)=G_1^{reg}(s_0,s_0;\sigma)+G_2(s_0,s_0;\sigma)$. Then
$$d:=\sigma-\sigma_0=\frac{k\mathcal A(s_0)}{1+k\mathcal R(\sigma,s_0)}. \tag{O3}$$
For $\sigma$ between $\sigma_0$ and the next free spectral pole the complementary resolvent is positive, $\mathcal R>0$, and $H$ is strictly increasing (sum of positive squared observations divided by squared spectral denominators, including the first pole). The first bilateral eigenvalue near onset is the root continuous from $\sigma_0$; its uniqueness locally follows from the simple isolated ground level and the implicit equation. If a dark next pole intervenes, the scalar root need not be the lowest eigenvalue beyond that level.

The amplitude $A$ specifies the free-mode component, equivalently $F=AJ_1d/\phi(s_0)$. Exact full fields:
$$w_1=A\left[\phi-\frac{J_1d}{\phi(s_0)}G_1^{reg}(\cdot,s_0;\sigma)\right],\qquad
w_2=A\frac{J_1d}{\phi(s_0)}G_2(\cdot,s_0;\sigma). \tag{O4}$$
The arbitrary linear-mode scale $A>0$ is not a physical postbuckling amplitude.

## 4. Weak-stiffness expansions and contact proof

Taylor expansion of (O3):
$$\sigma(k,s_0)=\sigma_0+k\mathcal A(s_0)-k^2\mathcal A(s_0)\mathcal R(\sigma_0,s_0)+O(k^3),$$
$$\mathcal A(s_0)=\frac{2L\sin^2(\pi x_0/L)\Phi(y_0)^2}{t_1\pi^2\int_{-a}^{a}\Phi^2\,dy}.$$
The fields obey
$$w_1=A[\phi-k\phi(s_0)G_1^{reg}(\cdot,s_0;\sigma_0)]+O(k^2),\qquad
w_2=Ak\phi(s_0)G_2(\cdot,s_0;\sigma_0)+O(k^2),$$
with normalization fixed. The thick plate is no longer identically flat for $k>0$ on this branch. This is not an assumed single-mode approximation.

For true unilateral contact one needs positivity throughout the domain, including arbitrarily close to the transverse supports. High harmonics of the one-dimensional Green kernel satisfy $\|\mathscr G_{i,m}\|_\infty\le Cq_m^{-3}$: rescale transverse distance by $q_m$, use coercivity of the scaled energy and bounded point evaluation on the scaled interval. The large-m inverse has physical prefactor $1/(D_iq_m^3)$. Removal of the single free pole makes the remaining finite modes bounded on a sufficiently small closed stress neighborhood. Thus the regular kernels and their first longitudinal derivatives converge uniformly (majorants $\sum m^{-3}$ and $\sum m^{-2}$). Constants can be taken uniform on the compact permitted site set. Since the kernels vanish at $x=0,L$,
$$|G_1^{reg}(s,s_0;\sigma)+G_2(s,s_0;\sigma)|\le C\min(x,L-x).$$
On the other hand $\phi(s)\ge c\min(x,L-x)$ with $c>0$ by strict transverse positivity. Using $F/A=O(k)$ gives
$$g(s)/A\ge(c-C'k)\min(x,L-x)>0,\quad 0<x<L,$$
for sufficiently small $k>0$. The bilateral ground field is then admissible in the unilateral cone, and the bilateral minimum is a lower bound for that cone. They coincide exactly, with $p=0$ in the interior. The proof establishes a positive interval, not a numerical endpoint. For arbitrary stress an exact branch test is the sign of (O4)'s gap everywhere, provided the root is the bilateral ground eigenvalue. A negative gap invalidates this particular orientation/branch; it is not itself a complete classification of all contact modes.

## 5. Optimal placement for weak normal stiffness

The leading gain is maximized by
$$s_0^*=(L/2,\ \pm(a-\epsilon_y)). \tag{O5}$$
Indeed $\sin^2(\pi x/L)$ has a strict maximum with negative second derivative at mid-length, and $\Phi(y)$ is strictly increasing in $|y|$ away from 0. Both locations are strictly inside the physical plate.

For fixed geometry and clearance, the exact bilateral eigenvalue is smooth in the interior site coordinates near the weak-stiffness branch: the regular diagonal resolvent is smooth there after removal of the translation-invariant local fundamental singularity of the constant-coefficient plate operator (the singularity tends to zero at coincidence; the diagonal remainder solves the homogeneous interior equation locally). Equivalently use a local parametrix plus a smooth interior boundary correction. On compact interior sets the expansion in §4 is uniform in the coordinate derivatives up to order two. This regularity is for the diagonal, not an assertion that arbitrary point-force fields are $C^2$ at the force. Reflection symmetries give $\sigma(k,x,y)=\sigma(k,L-x,y)=\sigma(k,x,-y)$. The strict leading gaps exclude sites away from the two maxima, and the leading negative x curvature and strict outward y derivative persist locally for sufficiently small k. Hence the two exact maximizers remain (O5) throughout some positive stiffness interval. The contact proof of §4 is uniform on $P$, transferring the result to the unilateral problem. No explicit universal stiffness cutoff is asserted.

The normalized placement sensitivity map is $\sin^2(\pi x/L)\Phi(y)^2/\Phi(a-\epsilon_y)^2$; this is a map of the derivative at $k=0$, not of finite-stiffness optimality. The chat's interactive heat map used $\epsilon_y=0.05b$ and normalized transverse coordinate $2y/b$.

## 6. Exact inverse stiffness on the branch

For a target $\sigma=\sigma_0+d$ on the first inactive-contact branch,
$$k^*(\sigma,s_0)=-1/H(\sigma,s_0)=\frac{d}{\mathcal A(s_0)-d\mathcal R(\sigma,s_0)}. \tag{O6}$$
The denominator must be positive, the first spectral branch must be verified, and the reconstructed gap must be admissible. For small $d>0$,
$$k^*\sim\frac{J_1d}{\sin^2(\pi x_0/L)\Phi(y_0)^2},\qquad
k^*_{\min}\sim\frac{J_1d}{\Phi(a-\epsilon_y)^2}.$$
These formulas are exact implicit/spectral or leading asymptotic as labeled, not a guarantee for every target.

## 7. Reference calculation and numerical results

Same dimensions and material as Stage 1; take $\epsilon_x=\epsilon_y=5$ mm. $J_1=0.7323254143764154$, $\Phi(0)=0.9919875813352034$, $\Phi(70)=0.9989602370818705$, $\Phi(75)=1$. The leading optimal locations are $(500,\pm70)$ mm.

| Site (mm) | $\mathcal A$ (MPa/(N/mm)) |
|---|---:|
| (500,70) | 1.362675029 |
| (500,0) | 1.343718711 |
| (250,70) | 0.681337514 |
| (250,0) | 0.671859355 |

Moving from the mid-width to near-edge site increases initial sensitivity by about 1.41%; moving from quarter-length to mid-length doubles it. For longer/slender plates transverse sensitivity may be much less pronounced than longitudinal sensitivity. No general ranking for all geometries and stiffnesses follows from this one example.

The following roots of (O2) were independently recomputed at 4000 longitudinal harmonics:

| $k$ (N/mm) | $(500,70)$ MPa | $(500,0)$ MPa | $(250,70)$ MPa |
|---:|---:|---:|---:|
| 0 | 0.164901307577 | 0.164901307577 | 0.164901307577 |
| 0.0001 | 0.165037549474 | 0.165035659250 | 0.164969429070 |
| 0.001 | 0.166261421469 | 0.166243004601 | 0.165581420034 |
| 0.005 | 0.171650600912 | 0.171569154287 | 0.168277456274 |
| 0.01 | 0.178271495823 | 0.178134507480 | 0.171592971399 |

These are bilateral first-branch values (below the next free pole in this example), not certified unilateral results at every table entry. The gap sign was not checked numerically over the whole domain, and the series comparison is floating-point, not directed-rounding certification. The unrestricted bilateral minimum is a lower bound for the unilateral minimum. The displayed fields in chat were illustrative, not numerical Green fields. See [verification](../verification/README.md).

## 8. Arbitrary normal stiffness and the hard ceiling

Define the actual critical stress
$$\sigma(k,s_0)=\inf_{\substack{w_1,w_2\in V,\ g\ge0\\t_1G[w_1]+t_2G[w_2]>0}}\frac{D_1B[w_1]+D_2B[w_2]+kg(s_0)^2}{t_1G[w_1]+t_2G[w_2]}.$$
It is nondecreasing and concave in $k$ (infimum of affine functions), and continuous for $k>0$. Compactness gives attainment in the normalized cone. Define $\sigma_{R,1}(s_0)$ by the same quotient with $g(s_0)=0$ and no spring work. Then $\sigma(k,s_0)\uparrow\sigma_{R,1}$ as $k\to\infty$: normalized minimizers have bounded energy, $g(s_0)\to0$, weak $H^2$ compactness and strong $H^1$ and point convergence, giving the reverse bound to the hard trial upper bound.

If $t_1\ne t_2$, every $k>0$ strictly increases the free critical stress, since equality would require the unique admissible free ground field and simultaneously zero opening at an interior site, which is impossible. The full normal-compatibility ceiling (free in-plane slip) is
$$\sigma_{R,\infty}=\frac{D_1+D_2}{t_1+t_2}q_1^2\eta_1^2
=\frac{E\pi^2\eta_1^2}{12(1-\nu^2)L^2}(t_1^2-t_1t_2+t_2^2).$$
For $\rho=t_2/t_1>1$, $\sigma_{R,\infty}/\sigma_0=1-\rho+\rho^2$. We have
$$\sigma_0<\sigma(k,s_0)\le\sigma_{R,1}(s_0)<\sigma_{R,\infty}. \tag{O7}$$
For the strict last inequality take $(w_1,w_2)=(\phi+\varepsilon h,\phi)$ at $\sigma_{R,\infty}$, with smooth nonnegative $h$ compactly supported away from $s_0$ and $\int\phi h>0$. It satisfies cone and hard-site conditions. The common field has zero energy; its first variation in plate 1 is $2\varepsilon(\sigma_0-\sigma_{R,\infty})t_1q_1^2\int\phi h<0$, which dominates the quadratic term. Thus the hard single screw cannot attain full normal compatibility. The exact hard ceiling value remains open. Concavity is not a claim of strict monotonicity at all stiffnesses.

## 9. Exact one-field reduction with active contact

Take a real $L^2(\Omega)$-orthonormal joint basis $e_\alpha$ of the biharmonic form with the stated plate boundary conditions and the longitudinal sine modes (index $\alpha=(m,j)$). Write $\mu_\alpha$ for its biharmonic eigenvalue and $q_m^2$ for its axial squared wave number. Set
$$A_{i,\alpha}=D_i\mu_\alpha-\sigma t_iq_m^2.$$
For $\sigma<\sigma_{R,\infty}$, $A_{1,\alpha}+A_{2,\alpha}>0$ for every mode. At prescribed $g=w_1-w_2=\sum_\alpha g_\alpha e_\alpha$ minimize the joint quadratic form over the common field; this gives exactly
$$w_1=\sum_\alpha\frac{A_{2,\alpha}}{A_{1,\alpha}+A_{2,\alpha}}g_\alpha e_\alpha,\quad
w_2=-\sum_\alpha\frac{A_{1,\alpha}}{A_{1,\alpha}+A_{2,\alpha}}g_\alpha e_\alpha.$$
The remaining contact-constrained quadratic form is
$$Q_{\sigma,k}[g]=\sum_\alpha S_\alpha(\sigma)|g_\alpha|^2+kg(s_0)^2,\quad
S_\alpha=\frac{A_{1,\alpha}A_{2,\alpha}}{A_{1,\alpha}+A_{2,\alpha}},\quad g\in V,\ g\ge0. \tag{O8}$$
The original problem is stable (nonnegative form) iff $Q_{\sigma,k}[g]\ge0$ for every such g. The exact inverse target cost is
$$k^*(\sigma,s_0)=\max\left(0,\sup_{g\in V,\ g\ge0,\ g(s_0)>0}\frac{-\sum_\alpha S_\alpha|g_\alpha|^2}{g(s_0)^2}\right). \tag{O9}$$
Use extended real values, and set cost to infinity if a zero-site field has negative energy. Such a field also yields divergence of the quotient by adding a vanishing positive-site admissible perturbation. Even if no zero-site negative field exists, the supremum may be infinite. The formula is exact for the stated stress interval; it does not solve the remaining infinite-dimensional constrained optimization in elementary closed form. The common field has been eliminated without dropping complementary harmonics.

## 10. Equal thickness

If $t_1=t_2$ and prestress is common, $(A\phi,A\phi)$ has zero normal connector work at every site, so $\sigma(k,s_0)=\sigma_0$ for all normal stiffnesses. At $k>0$ the zero-energy family of Stage 1 is restricted to $A_1=A_2$ for an interior site, since $\phi(s_0)>0$. The result does not automatically extend to eccentric shear.

## 11. Simple shear extension (conditional on in-plane restraints)

Let $\mathbf u_i$ denote incremental mid-surface in-plane displacement. For upper plate 1 and lower plate 2 the interface slip is
$$\mathbf s=\mathbf u_1-\mathbf u_2+\frac{t_1}{2}\nabla w_1+\frac{t_2}{2}\nabla w_2.$$
Take bounded averages of the slip on a fixed small positive-area footprint around the screw (not point values of an $H^1$ membrane field or point slopes of an $H^2$ bending field). Add
$$2U_c=kg(s_0)^2+k_{sx}\bar s_x^2+k_{sy}\bar s_y^2.$$
The positive membrane energy must also be retained. If independent relative rigid translations in both directions are admissible and cost no energy, they cancel the average slip of a single screw exactly; the shear contribution condenses to zero and the normal-only buckling solution is unchanged. If one or both relative translations are fixed by the in-plane supports, shear may contribute; its exact effect depends on the support and footprint. This conditional statement does not establish shear irrelevance for the specified hinge/roller without defining their in-plane constraints. For a bilateral model with a fixed membrane reference and bounded observations, a 3x3 Green matrix gives the secular determinant $\det(I+\mathbb H\mathbb K)=0$ away from poles; handle null rigid modes and contact separately.

## 12. Open problems at the end of Stage 2

**Update:** [Stage 3](03_ALL_STIFFNESS_CONTACT.md) now provides strict monotonicity, explicit sufficient inactive-contact bound, a convergent active-contact solution and all-stiffness site recovery; [Stage 4](04_ONE_CONNECTOR_SHEAR.md) supplies the membrane condensation and shear theorems. The list below is the historical starting point, not the current status.

1. Obtain explicit certified cutoffs for the inactive-contact and weak-stiffness location intervals, and classify the first occurrence of active contact for general geometry.
2. Determine the exact optimal site for finite/large stiffness and the hard-ceiling function $\sigma_{R,1}(s_0)$, including possible changes of the optimizer.
3. Evaluate the exact constrained inverse (O9) and pressure in the active regime; distinguish attainable targets from strict feasibility.
4. Specify in-plane supports and shear footprint and solve the resulting coupled membrane–bending problem.
5. Validate the full continuum contact solution independently; no FE, experiment, or postbuckling calculation is claimed.

All geometry-dependent results are for fixed positive clearances and fixed prescribed prestate; no uniform limit in vanishing clearance, thickness contrast or arbitrary load partitions has been asserted.
