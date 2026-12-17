# Stage 139 — Zero-force hard curvature and exact anisotropic matching

[Physical pressure equation](60_PRESSURE_COLLAPSE.md) · [Uniform potential remainder](132_BALANCED_SPRING_CELL.md) · [Far matrix](133_PRESSURE_TAIL.md) · [Singular moment obstruction](138_SINGULAR_CURVATURE.md)

## 1. A quadratic expansion of every zero-normal-reaction hard gap

Retain the original physical model and fixed site/patch, including normal and condensed axial shear at all stiffness endpoints, with the free transverse translation as before. Let U be a G-unit hard critical field at zero maximal hard normal flux with finite reaction F_N(U)=0. Translate the pin to zero. In a disk strictly inside the patch, the earlier local pressure equation takes the form
$$D_r\Delta^2 g_U=\mu_H+q_H,\qquad \mu_H\ge0,\quad \mu_H\{0\}=0,\quad q_H\in L^2.$$
Here mu_H is the punctured pressure extended by zero at the pin, and the zero normal reaction removes the negative point source. We use the finite-force dichotomy and the pressure representation already proved in the project. Take a fixed smooth nonnegative cutoff chi equal to one near zero, supported inside the disk, and a smaller disk on which
$$8\pi D_r g_U(z)=\int\Phi(z-\xi)\chi(\xi)d\mu_H(\xi)+h_H(z),\quad
\Phi(z)=|z|^2\log|z|,$$
with h_H in C^{2,alpha}, 0<alpha<1. The measure in this representation is finite, the kernel is C¹, and g_U is C¹ locally. Since the pinned gap is nonnegative, both g_U(0) and grad g_U(0) vanish.

We prove first
$$\boxed{\int |\log|\xi||\,\chi(\xi)d\mu_H(\xi)<\infty.}\tag{139.1}$$
Choose fixed length units and, if needed, a cutoff of radius less than one in those units. For z=re, |e|=1, subtract the constant and linear terms from the representation and divide by r². The kernel part is exactly int [log r+K(|xi|/r,e dot hat xi)] chi dmu_H, where K is Stage 60's scalar kernel. For t>=1, K(t,x)-log t is uniformly bounded. For 0<=t<=1, K itself is uniformly bounded by the elementary formula, with t log t interpreted continuously at zero. Thus the radial coefficient is int log(max(r,|xi|)) chi dmu_H+O(1), uniformly in e, including the bounded smooth remainder. If (139.1) failed, monotone convergence of the negative logarithms would make this coefficient tend to minus infinity, in contradiction with g_U(re)>=0. This argument does not assume an isolated zero, or a pressure density near the pin.

For fixed xi!=0, the quadratic term in the Taylor expansion of Phi at -xi is
$$z^T\{(\log|\xi|+1/2) I+\hat\xi\hat\xi^T\}z.$$
The same kernel bound gives an integrable dominating function C+|log|xi|| for the normalized remainder for all sufficiently small r. Convergence of the coefficient to its Taylor expression is uniform in e for each xi!=0. Hence dominated convergence gives the full pointwise quadratic expansion, uniform in direction:
$$\boxed{g_U(z)=z^T A_H z+o(|z|^2),\qquad A_H\succeq0,}\tag{139.2}$$
$$8\pi D_r A_H=\int[(\log|\xi|+1/2)I+\hat\xi\hat\xi^T]\chi\,d\mu_H+\tfrac12 D^2h_H(0).\tag{139.3}$$
Nonnegativity of A_H follows from the gap sign on every ray. Equation (139.2) asserts a second-order expansion at the pin, not continuous second derivatives throughout a neighborhood. In particular this result also applies where hard contact accumulates. It is specific to zero hard normal reaction; the nonzero finite reaction has the logarithmic quadratic term already treated in earlier stages.

## 2. Matching to a bounded excess sequence at comparable spring scale

Let W_i be actual G-unit finite winners converging strongly in H² to U as above, n_i->infinity, N_i=n_i a_i->f>0, a_i=g_i(0), and rho_i=sqrt(D_r/n_i). Suppose the nearest zero distance divided by rho_i stays between positive finite constants. Extract a balanced cell (u,nu) by Stage 132, with far matrix A_infty. Write
$$m_i=\int\chi\,d\mu_i,\quad
\nu_i=N_i^{-1}(\xi\mapsto \xi/\rho_i)_*(\chi\mu_i),\quad
J=\int\log^+|\eta|\,d\nu.$$
The pressure mass outside the concentrating part need not vanish on the fixed physical cutoff. In particular it is not justified to replace the full nu_i by a tight sequence of probabilities. The exact matching is
$$\boxed{A_\infty=(D_r/f)A_H+\gamma I,}\tag{139.4}$$
where gamma is a real scalar depending on the subsequence. Thus the entire deviatoric part is fixed by the hard field:
$$\boxed{\operatorname{dev} A_\infty=(D_r/f)\operatorname{dev} A_H.}\tag{139.5}$$
This holds also if A_H or A_infty is singular. It fixes the eigendirections when the hard quadratic matrix is not isotropic, and fixes the difference of the two eigenvalues. It does not fix the trace.

Proof. Bounded N and the cutoff identity give weak convergence of chi mu_i to chi mu_H+f delta_0. Subtracting N_i Phi from the corresponding potentials cancels this atom in the limit. The translated Phi kernels on the fixed bounded physical cutoff form a compact family in C¹ and H² on any fixed smaller disk, so the signed potentials converge strongly in those norms. The regular remainders h_i converge to h_H in L² and solve Delta²(h_i-h_H)=8 pi(q_i-q_H) locally, with q_i->q_H in L² by strong plate convergence. The interior W^{4,2} estimate therefore yields strong C^{2,alpha} convergence on a smaller disk, for 0<alpha<1.

In (132.3) the compensated scaled kernel tends, at |eta|->infinity, to
$$z^T[(1/2)I+\hat\eta\hat\eta^T]z,$$
uniformly in directions on compact z sets in C¹ and H². The bounded scaled-source part converges to the compensated potential of nu. To identify the escaped part, split the integrals into |eta|<=R, R rho_i<|xi|<epsilon, and |xi|>=epsilon. Use radii with null boundary measure. The first part converges locally, and the last part has the displayed quadratic limit with directions xi/|xi| and measure chi mu_H/f, by physical weak convergence. The middle mass has upper limit bounded by mu_H(B_epsilon)/f+1-nu(B_R), by total mass convergence and the two other parts. It can be made arbitrarily small by increasing R and reducing epsilon since nu has mass one and mu_H has no atom at the pin. The compensated kernels are uniformly bounded on compact sets in the indicated norms, so this proves the escaped contribution is exactly
$$(1/f)z^T\int[(1/2)I+\hat\xi\hat\xi^T]\chi\,d\mu_H\,z.$$
The regular term in (132.3) contributes z^T D²h_H(0) z/(2f). After extracting c_i->c in that equation, the quadratic polynomial coefficient of (132.6) is therefore
$$C=c I+(1/f)\left(\int[(1/2)I+\hat\xi\hat\xi^T]\chi\,d\mu_H+\tfrac12D^2h_H(0)\right).$$
Stage 133 identifies A_infty=(C-J I)/(8 pi). Combining with (139.3) yields (139.4) and the exact scalar expression
$$\boxed{8\pi\gamma=c-J-\frac1f\int\log|\xi|\,\chi\,d\mu_H,}\tag{139.6}$$
$$c=\lim_i\frac{\int \log(\max(\rho_i,|\xi|))\chi\,d\mu_i-N_i\log\rho_i}{N_i}.$$
The latter expression follows algebraically from c_i in Stage 132. The combination in (139.6) is independent of the choice of admissible cutoff, since (139.4) involves the actual two quadratic matrices. The value of gamma is not established to be zero: a small mass imbalance multiplied by log rho_i, or loss of logarithmic integrability across scales, cannot be discarded by weak convergence alone.

For example, when the hard pressure vanishes on the cutoff disk, if (m_i-N_i) log rho_i->0 and the scaled cutoff pressures are uniformly integrable against log^+|eta|, then c=J and gamma=0. These are sufficient additional matching conditions, not automatic. The same assumptions do not need a prescribed shape of contact.

All physical results are restricted to the original rectangular family and use earlier classification/compactness theorems, rather than independently reproving them. No proof of absence of the bounded excess branch, or of all-geometry inverse uniqueness, is inferred from the anisotropic matching.
