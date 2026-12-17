# Stage 39 — A global stress plateau with two incompatible contact sets, and recovery of the free boundary

[Sector split](05_ONE_CONNECTOR_PLACEMENT.md) · [Continuum coordinates](33_CRITICAL_FIELD_COORDINATES.md) · [Optimal graph](34_JOINT_SOLUTION_TEST.md) · [Checks](../verification/contact39.py)

## 1. Which boundary is requested?

Use the original fully overlapping rectangles with arbitrary $L,b,E,t_1,t_2>0$, $0<\nu<1/2$, simply supported transverse ends and free longitudinal edges. Use the same common prestress, hinge axial restraint and free relative transverse translation. Let $S$ be a compact interior clearance rectangle for the bolt and its positive-area patch. At each site the gap $g=w_1-w_2$ is nonnegative. The normal row is $ng(s)^2$, or $g(s)=0$ when hard. Both physical shear rows act on averages of $u_1^j-u_2^j+(t_1 w_{1,j}+t_2 w_{2,j})/2$. Relative transverse translation cancels the transverse row. Axial condensation gives $k(s)=(M_x(s)+1/k_{sX})^{-1}$, with zero and hard values $0,1/M_x(s)$. The axial force is $k(s)\overline{t_1w_{1,X}+t_2w_{2,X}}/2$.

Write $P=[0,L]\times[0,b]$, $C_g=\{g=0\}$, $O_g=P\setminus C_g$ and $\Gamma_g=\partial_P C_g$. The internal free boundary is $\Gamma_g\cap\operatorname{int}P$. Geometric contact includes zero-pressure contact. It differs from the support of a pressure measure.

The correct output is a set of optimal sites with a family of contact sets indexed by the critical rays at each site. Sections 2–3 prove why a single contact set can fail even at a global optimum with strictly positive stiffnesses. Sections 4–6 apply to **all** thickness ratios, both hard limits and arbitrary mode multiplicity.

## 2. A global plateau theorem for equal thicknesses

Set $t_1=t_2=t$, $D_1=D_2=D$ in this section only. Assume $S$ contains a site off $X=L/2$. Let $B$ be the scalar plate bending form without rigidity and $G_0[w]=\int w_X^2$. From $v=(w_1+w_2)/2$ and $g=w_1-w_2$ the two exact sector stresses are

$$c(s)=\inf_{v\ne0}\frac{2DB[v]+k(s)t^2(\overline{v_X})^2}{2tG_0[v]},\qquad
r(s,n)=\inf_{g\ge0,\ g\ne0}\frac{DB[g]/2+n g(s)^2}{tG_0[g]/2}.$$

The full stress is $\min(c,r)$. Put $c_*=\max_S c$ and $A=\{s:c(s)=c_*\}$. Let $\lambda_0,\lambda_2$ be the first and next distinct scalar free stresses. Normalize the positive simple mode $\phi=\sin(qX)\Phi(Y)$ by $tG_0[\phi]/2=1$, $q=\pi/L$, as in [Stage 1](01_ZERO_CONNECTORS.md). Write

$$a[w]=DB[w]/2,\quad m[w]=tG_0[w]/2,\quad
\bar\lambda=(\lambda_0+\lambda_2)/2.$$

For $\lambda_0<\tau\le\bar\lambda$ define $R_\tau(z,s)$ as the evaluation kernel of $a-\tau m$ on the $m$-orthogonal complement of $\phi$. Equivalently, sum $\phi_j(z)\phi_j(s)/(\lambda_j-\tau)$ over the remaining $m$-orthonormal scalar modes. Define

$$d_s(\tau)=\frac{\phi(s)^2}{\tau-\lambda_0}-R_\tau(s,s),\qquad
u_{s,\tau}(z)=\phi(z)-\frac{\tau-\lambda_0}{\phi(s)}R_\tau(z,s).$$

Here the symbol $u_{s,\tau}$ denotes a scalar gap shape, not a membrane displacement.

**Theorem.** For every such rectangle and sufficiently small positive physical axial stiffness, $c_*>\lambda_0$, $d_s(c_*)>0$ and $u_{s,c_*}$ opens the entire interior for every $s\in S$. In this range the first normal stiffness attaining the common-sector optimum and **all** subsequent optimal locations are given by

$$\boxed{n_{\rm sat}=\frac1{\max_{s\in A}d_s(c_*)},\qquad
\lambda_*(n)=c_*,\quad S_*(n)=\{s\in A:n\,d_s(c_*)\ge1\}
\quad(n\ge n_{\rm sat}).}\tag{39.1}$$

At hard normal take the entire set $A$. At every optimum with strict inequality all critical gaps vanish identically. At equality the common fields have $C_g=P$, while every critical combination with a positive relative amplitude has exactly $C_g=\{0,L\}\times[0,b]$. Both types occur at **every** optimal site at $n=n_{\rm sat}$. The relative boundary in $P$ is empty for the former and the two ends for the latter. Both have empty internal free boundary. This example distinguishes contact regions and does not claim two different internal interfaces.

**Proof of the threshold.** Put $\Delta=\tau-\lambda_0$. Decompose a scalar trial as $a_0\phi+h$ with $m(h,\phi)=0$. Omitting the sign constraint temporarily, minimization of the target form at fixed $a_0$ gives

$$a_0^2\left[-\Delta+\frac{n\phi(s)^2}{1+nR_\tau(s,s)}\right].$$

This follows by completing the positive complement square along the evaluation representer. At $n=1/d_s(\tau)$ the null field is exactly $u_{s,\tau}$ with $u_{s,\tau}(s)=\Delta d_s(\tau)/\phi(s)>0$. If it is positive in the interior, the same threshold holds on the unilateral cone. For smaller $n$ this field gives strictly negative target work. For larger $n$ the full form has no null vector and the attained first quotient is strictly higher. This includes the hard pin by comparison with a finite larger spring. At equality the only relative minimizers are positive multiples of that shape.

Take $\tau=c_*$. No point outside $A$ can attain this stress. Within $A$ the test is precisely $nd_s\ge1$. Compactness and continuity give (39.1), and strict loss below the threshold follows by attainment. At equality the independent sectors can be superposed because their forms split and the gap has fixed orientation. For fixed $k_{sX}$ in the theorem the same optimal site persists as $n$ increases from first saturation while its relative mode disappears. Stress and site alone cannot select the physical mode at the tie.

## 3. Explicit sufficient range and positivity

For clarity define $m_S=\min_S\phi>0$, $m_Y=\min_{[0,b]}\Phi>0$, $\zeta=1-\bar\lambda/\lambda_2$ and

$$C_0=\frac{8\max(1,1/(qb))}{LD(1-\nu^2)\zeta q^3}.$$

One has $|R_\tau(z,s)|\le 2C_0\sin(qX_z)$ for all the indicated targets. Indeed the $j$th longitudinal sine term has zero-stress transverse work

$$\frac{LD}{4}\int\left[(f''-\nu(jq)^2 f)^2+
(1-\nu^2)(jq)^4 f^2+2(1-\nu)(jq)^2(f')^2\right].$$

Scale transverse length by $jq$. On an interval of scaled length $\ell=\min(1,jqb)$ containing the query point, $|f|^2\le2(\ell^{-1}\int f^2+\ell\int |f'|^2)$ in scaled coordinates. Since $2(1-\nu)\ge1-\nu^2$, the diagonal inverse bound on that harmonic, with sine factors removed, is $C_0/j^3$ after using $a-\tau m\ge\zeta a$ on the complement. This restriction removes only the first transverse carrier in harmonic one. Cauchy–Schwarz bounds the cross kernel. Use $|\sin(jqX)|\le j\sin(qX)$ and $\sum j^{-2}<2$.

It is enough to impose

$$0< k_{sX}\,\frac{t^2}{4}\max_S(\overline{\phi_X})^2
<\min\{\bar\lambda-\lambda_0,\ m_Sm_Y/(2C_0)\}.\tag{39.2}$$

The common trial $\phi$ gives this upper bound on $c_*-\lambda_0$ since $2tG_0[\phi]=4$. The increase is strict at an off-midpoint site by simplicity and the nonzero patch slope there. The kernel estimate proves positivity of $u_{s,c_*}$ for $0<X<L$, hence positivity of $d_s$ by evaluation. This is a sufficient interval for arbitrary rectangular dimensions. It still uses free spectral data. Equation (39.1) is a reduction to a common-sector optimization and a resolvent, not a finite expression in the physical inputs.

## 4. General two-sided distance construction for the entire boundary

For arbitrary thicknesses retain all optimal triples $(s,\tau,\theta)$ of [Stage 34, AB4](34_JOINT_SOLUTION_TEST.md) with the gap probe switched off. Here $\tau=\lambda_*=\lambda(s)$ and $\theta=CV$ selects the critical field $V$ normalized by $\|CV\|=1$ using the Stage 33 weighted coordinates. This normalization differs from Section 2. AB4 uses the converging site and stress tests, so no numerical equality cutoff is intended. Perform the following construction separately for every such triple.

For each of the Stage 34 feasible polynomial trials $Y_i(s)$ use a site lower bound $l_j\uparrow\tau$ and define
$$b_{\max}=\sum_i D_i^{-1}\left[\frac{L^3}{48b(1-\nu^2)}+\frac{Lb}{24(1-\nu)}\right],$$
where this sum runs over the two plates. By AA4,
$$\|g_V-g_{Y_i}\|_\infty\le e_{ij}=
\sqrt{b_{\max}\frac{U\|\theta-CY_i\|^2+2(\mathcal A_s[Y_i]-l_jG[Y_i])}{1-Ue}}.$$

The constant follows by separately maximizing the two nonnegative terms of $B_z$. Use the first $j$ trials and write $p_i=g_{Y_i}$. In each closed level-$j$ dyadic cell $Q$ of $P$ evaluate the midpoint $z_Q$. Bound its variation by $v_{iQ}$, for instance the sum of half side lengths times coordinate derivative bounds from absolute polynomial coefficients on the plate. Declare the cell open if for some $i\le j$,

$$p_i(z_Q)>e_{ij}+v_{iQ}.\tag{39.3}$$

Retain previous declarations by inheritance. Denote the union of certified closed cells by $A_j$ and the union of remaining closed cells by $B_j$. They can meet along grid lines. At finite precision use outward upper bounds for the right side and a lower bound for the left. For the convergence assertion bounds must tighten for each fixed trial. A fixed enclosing box for $\theta$ must likewise shrink to the selected direction.

Then $A_j\uparrow O_g$ and $B_j\downarrow C_g$ in the union/intersection sense. Indeed every contact point belongs only to uncertified cells. At any positive gap point, trial density in the energy space supplies one fixed trial with limiting $e_{ij}$ less than one quarter of that gap. Its cell variation vanishes upon refinement. Eventually **all** cells incident on the point are certified. The same argument works uniformly on compact subsets of $O_g$. It needs no lower growth exponent of opening at the interface.

For a closed box $Q=[a_1,b_1]\times[a_2,b_2]$ define
$$d_Q(z)=\sqrt{\sum_{k=1}^2\max(a_k-z_k,0,z_k-b_k)^2}.$$
Compute $d_{A_j},d_{B_j}$ by taking minima over their boxes, using $+\infty$ on an empty list. If the opening is nonempty then after the first certified cell,
$$d_{A_j}\downarrow d_{\overline{O_g}},\qquad d_{B_j}\uparrow d_{C_g}\quad\text{uniformly on }P.$$
The first limit follows from the dense union in the closure. For the second, nearest points in decreasing compact sets have subsequences converging into their intersection. Both limits are continuous and monotonicity on the compact plate gives uniform convergence.

In a convex plate a shortest segment to the opposite phase reaches its relative boundary. Consequently
$$\boxed{d_{\Gamma_g}(z)=\max(d_{C_g}(z),d_{\overline{O_g}}(z))
=\lim_j\max(d_{B_j}(z),d_{A_j}(z)).}\tag{39.4}$$

Thus take the zero set and intersect with the open plate for the internal free boundary. For full contact the opening is empty, the boundary distance is identically infinite, and no cell will ever be declared open. A finite empty list is inconclusive.

A second form uses **only grid interfaces** $F_j=A_j\cap B_j$. For nonempty opening, once both lists are present, $F_j$ converges in Hausdorff distance to $\Gamma_g$. Any limit of interface points belongs to both $C_g$ and $\overline{O_g}$. Conversely near each boundary point choose an open point arbitrarily close. Eventually the segment between them joins a point in $B_j$ to a point in $A_j$, hence meets their intersection by connectedness. Compactness makes the conclusion uniform by a finite cover. Take the limit on the closed plate before stripping off the edges. This recovers isolated zeros too. The argument does not supply a stopping tolerance for unresolved small openings.

## 5. Image persistence of the open region

A recent methodological input is the image persistence construction in [Henneuse, Persistence Diagram Estimation: Beyond Plug-in Approaches (2024)](https://arxiv.org/abs/2405.18005). Here the uncertainty is deterministic energy error and the filtration parameter can be **physical distance from contact**. No statistical rates are transferred and no novelty priority is asserted.

Define $O^{(r)}=\{z:d_{C_g}(z)>r\}$ and $O_j^{(r)}=\{z:d_{B_j}(z)>r\}$. These are certified open cores with $O_j^{(r)}\uparrow O^{(r)}$. For $r>t\ge0$ use the image of the inclusion-induced homology map over a fixed field from radius $r$ to $t$. A finite sandwich is possible whenever an upper approximation to the contact distance is available. For example let $H$ be a nonempty certified subset of contact, containing the support ends and, at hard normal, the pin. Set $O_H^{(r)}=\{d_H>r\}$. With ranks taken in any one degree, inclusion gives

$$\operatorname{rank}(O_j^{(r)}\to O_H^{(t)})
\le\operatorname{rank}(O^{(r)}\to O^{(t)})
\le\operatorname{rank}(O_H^{(r)}\to O_j^{(t)})\tag{39.5}$$

for the **upper** inequality only when $O_H^{(r)}\subseteq O_j^{(t)}$. Indeed the corresponding maps factor through the intervening inclusions. The lower inequality is unconditional. The sufficient check $\max_{z\in B_j}d_H(z)\le r-t$ implies the required inclusion by the triangle inequality. If both ranks agree, the persistent rank is exact even if the free boundary is not yet resolved. Degree zero counts distinct components of the larger open set reached from the smaller one. Degree one detects surviving holes. No equality of topology at zero distance is inferred.

## 6. Scope and verification

The [checks](../verification/contact39.py) use rational arithmetic for the rank-one threshold and test closed-cell recovery against polynomial and piecewise polynomial gaps with known contact, including isolated and extended contact. They also check a finite degree-zero inclusion sandwich. These are mathematical unit tests, not continuum eigenvalue computations.

The site and stress inputs to Section 4 are characterized by the convergent joint graph in Stage 34. Equations (39.3)–(39.4) replace a neighborhood test by explicit cell and distance limits. They do not turn those limits into a finite expression in the physical parameters. No general finite closed solution for all three requested outputs or impossibility theorem for every special function has been established.
