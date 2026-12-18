# Stage 164 — A second-order pressure term on arbitrary interior contact

[Area and line equilibrium](101_AREA_CURVE_PRESSURE.md) · [Kernel at a zero](139_ZERO_FORCE_CURVATURE.md) · [Hard growth](59_INVERSE_CLUSTER.md) · [Repair](118_LOG_REPAIR.md)

Use Stage 161's model with zero maximal hard flux. Here no positive pin curvature, isolated pin, exterior definability, smooth interface, density of the pressure or bound on the negative index is assumed. We derive a necessary condition for failure of the inverse prediction. The idea of separating second-order constraint cost from the smooth Hessian is related to [Wachsmuth and Walter, No-gap second-order conditions for minimization problems in spaces of measures](https://arxiv.org/abs/2403.12001). Their hypotheses and equivalence theorem are not used for the plate cone.

## 1. Interior pressure and gradient traces

Fix a normalized hard mode $U$, gap $g$, and positive contact pressure $\mu$ excluding the negative bolt atom. On the punctured open rectangle $\Omega'=\Omega\setminus\{s\}$, at **each** interior zero $z$ there is an expansion
$$
g(z+h)=\tfrac12 h^T K_z h+o(|h|^2),\qquad K_z\succeq0.
$$
On compact subsets of $\Omega'$ these matrices are bounded, and for the contact zeros in such a compact set the logarithmic potential of any compact restriction of $\mu$ in $\Omega'$ is uniformly bounded above using kernel $\log^+(1/|z-\xi|)$.

Indeed localize (101.1) on a disk of diameter less than one. The potential of the volume term is locally $C^{2,\alpha}$ by the interior estimate. The signed finite segment loads have continuous second derivatives after convolution with the fundamental solution: the Hessian kernel is bounded by $C(1+|\log r|)$ and its integral over a segment within distance $\epsilon$ is uniformly $O(\epsilon(1+|\log\epsilon|))$, including at endpoints. The remaining smooth term and these contributions have bounded Hessian on a smaller disk. The positive pressure potential is $C^1$, so each zero has zero gradient. Subtract value and linear term there. As in Stage 139 the pressure part of the quotient by $|h|^2$ is
$$
(8\pi D)^{-1}\int\log(\max(|h|,|z-\xi|))\,d(\chi\mu)(\xi)+O(1)
$$
uniformly on smaller disks. Nonnegativity gives the uniform logarithmic bound by monotone convergence. A finite covering and the bounded far kernel give the compact assertion. Dominated convergence at each fixed zero as in (139.3) gives the matrix and its bound. This argument also gives $0\le g(z+h)\le C|h|^2$ uniformly on the smaller disks, and no interior positive pressure atoms.

For a compact restriction $\nu$ of $\mu$ in $\Omega'$, the restriction of an $H^1$ function to $\nu$ is continuous into $L^2(\nu)$ in the norm sense. To see this, the kernel of $(1-\Delta)^{-1}$ in the plane is
$$
\int_0^\infty e^{-t-|x|^2/(4t)}\frac{dt}{4\pi t}
\le C(1+\log^+(1/|x|)).
$$
Split at $|x|^2$ and 1 for small $|x|$. By the uniform potential bound and $2|ab|\le a^2+b^2$, the kernel energy of $\psi\nu$ is at most $C_\nu\|\psi\|_{L^2(\nu)}^2$. This energy equals the squared $H^{-1}$ norm by Fourier transformation of the heat kernel and integration in time (first truncate the time integral, then use the absolute bound). Duality gives the trace after localizing with a cutoff. For related background see [Jamróz on logarithmic energy and negative Sobolev regularity](https://www.numdam.org/item/10.1016/j.crma.2015.04.010.pdf).

In particular for a weakly convergent sequence $v_i\rightharpoonup v$ in $H^2$, any constant vector $w$, bounded measurable weight $\psi$ on this compact restriction and $\epsilon_i\downarrow0$,
$$
\int\psi(z)\frac{v_i(z+\epsilon_i w)-v_i(z)}{\epsilon_i}\,d\nu
\longrightarrow\int\psi\,w\cdot{\rm Tr}_\nu\nabla v\,d\nu . \tag{164.1}
$$
For smooth fields integrate the translated gradient along the segment. The translations of $\psi\nu$ converge strongly in $H^{-1}$ uniformly over the segment by translation continuity, and gradients converge weakly in $H^1$ locally. Approximation proves the identity for $H^2$ since point values converge uniformly for each fixed difference quotient. This avoids assuming pointwise convergence of gradients on unknown contact.

## 2. Lower price and contact geometry

Write $p_z={\rm Tr}_\mu\nabla g_Z(z)$ for a variation $Z$, using compact exhaustion. Define
$$
\mathcal R_U(Z)=\int_{\Omega'}\sup_{w\in\mathbb Q^2}
\{-2w\cdot p_z-w^TK_z w\}\,d\mu(z).
$$
The integrand is $p_z^T K_z^\dagger p_z$ if $p_z$ belongs to the range of $K_z$, and infinity otherwise, by diagonalization. The dagger is the Moore–Penrose inverse. For every $Z_i\rightharpoonup Z$ in bending space with $U+\epsilon_i Z_i\in K\cap\ker a$,
$$
\boxed{\liminf_i\frac{Q[U+\epsilon_iZ_i]}{\epsilon_i^2}
\ge Q[Z]+\mathcal R_U(Z).} \tag{164.2}
$$

Indeed for any compact restriction $\nu$ as above, $Q(U,Z_i)\ge\int g_{Z_i}\,d\nu$. Apply the supporting residual to $U+\epsilon_i Z_i$, subtracting its relative gap lift times a cutoff between zero and one equal to one on the compact set. The remainder is feasible and pinned. The cutoff work equals $\epsilon_i\int\chi g_{Z_i}\,d\mu$ since $g_U=0$ on the pressure support. On contact $g_{Z_i}\ge0$. Nonpenetration at $z+\epsilon_i w$ gives
$$
\frac{2g_{Z_i}(z)}{\epsilon_i}
\ge -2\frac{g_{Z_i}(z+\epsilon_i w)-g_{Z_i}(z)}{\epsilon_i}
-2\frac{g(z+\epsilon_i w)}{\epsilon_i^2}.
$$
Use any finite measurable partition and a constant rational vector on each piece, integrate and apply (164.1) and the uniform quadratic bound. Choose the partition attaining a finite pointwise maximum for the limiting integrand, including $w=0$. Increase the lists and compact restrictions by monotone convergence. Add weak lower semicontinuity of $Q$ (the negative geometric term is compact). Pressure on the free edges, if present, was only discarded in this lower estimate.

At positive definite $K_z$ the zero is isolated, hence such zeros are countable and $\mu$-null. Where $K_z=0$ a finite price forces zero gradient trace. The remaining rank-one points lie on countably many Lipschitz graphs. Indeed choose for each nonzero matrix a direction from a countable dense family and a narrow cone around it where its quadratic form on unit directions is bounded below by a positive rational constant. The expansion excludes every other zero in that double cone within some rational radius. Group the points by the chosen cone, bound and radius and split into countably many boxes of smaller diameter. Within each box differences avoid the cone, so the coordinate along its axis is Lipschitz in the orthogonal projection. Extend this scalar function by the Lipschitz infimum formula. On the rank-one set $K_z=\kappa_z n_z n_z^T$ the finite price is exactly $(n_z\cdot p_z)^2/\kappa_z$ with tangential component zero. The graph statement makes no absolute continuity assumption.

## 3. Exclusion of exceptional inverse behavior

Let $\mathcal T_U$ be the closed tangent cone of $K\cap\ker a$ at $U$ (closure of its radial directions). Test
$$
Q[Z]+\mathcal R_U(Z)>0\quad
(0\ne Z\in\mathcal T_U,\ G(U,Z)=Q(U,Z)=0). \tag{164.3}
$$
If this holds at each normalized hard winner, then
$$
c(n)\to F_*^2,\qquad N_n\to F_*
$$
for every choice of normalized winners. In contrast with a test on $Q$ alone the pressure term may compensate negative directions.

To prove this, failure of local quadratic growth from $U$ would give normalized pinned feasible $Y_i\to U$, $\epsilon_i=\|Y_i-U\|>0$ and $Q[Y_i]=o(\epsilon_i^2)$. Extract $Z_i=(Y_i-U)/\epsilon_i\rightharpoonup Z$ in the tangent cone. Normalization gives $G(U,Z)=0$, and the expansion gives $Q(U,Z)=0$. The weak limit cannot vanish because $Q(U,Z_i)\ge0$ and $Q[Z_i]\le o(1)$ would contradict coercivity of the elastic part and compactness of $G$. Equation (164.2) now contradicts (164.3). Thus every such $U$ is isolated among normalized winners, and if all pass the test, compactness gives finiteness and uniform growth. Apply Stage 59. Conversely a failure of the predicted inverse law therefore requires a mode and a nonzero critical direction with $Q[Z]+\mathcal R_U(Z)\le0$.

Modes need not all pass the same test. At any mode with the local growth just proved, a separated sequence of spring winners cannot converge to it by the repair (118.1), since its repaired fields approach that mode and the local growth absorbs the logarithmic error (or use the contradiction (118.4) along that sequence). At a mode satisfying (163.1), the local threshold comparison of Stage 120 gives the same exclusion. Thus coverage by the union of these two tests suffices, even with ties. Neither coverage nor strict positivity for every geometry is asserted.
