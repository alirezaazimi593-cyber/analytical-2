# Stage 6 — Finite-stiffness phase criteria, contact onset and hard saturation

Continuation of Stages 1–5, 2026-12-16. Same fully overlapping finite rectangular Kirchhoff–Love plates, common prescribed axial prestress, free longitudinal edges, simply supported transverse ends, frictionless unilateral contact, interior normal point spring and finite rectangular shear footprint. Retain the Stage 4 primary membrane convention (individual axial restraint on the hinged end and free relative transverse translation). The objective is maximum first buckling stress for prescribed physical stiffnesses, not ultimate strength. Assume $t_1<t_2$ unless otherwise stated. Equal thickness is covered by the exact sector split (P7), not by the below-compatibility reduction used here.

## 1. An exact normal-plus-shear reduction at a prescribed target

For a target $\sigma<s_C=\sigma_{R,\infty}$ write the two plate operators in the joint orthonormal basis as $A_{i,\alpha}=D_i\mu_\alpha-\sigma t_i q_m^2$, with common positive operator $A_C=A_1+A_2$. At prescribed gap $g=w_1-w_2$, the normal-only common-field minimizer $Tg$ has components
$$
(Tg)_{1,\alpha}=\frac{A_{2,\alpha}}{A_{1,\alpha}+A_{2,\alpha}}g_\alpha,\qquad
(Tg)_{2,\alpha}=-\frac{A_{1,\alpha}}{A_{1,\alpha}+A_{2,\alpha}}g_\alpha .
$$
Every pair with this gap is $w=Tg+(v,v)$. Completing the free quadratic form gives $S_\sigma[g]+\langle v,A_Cv\rangle$, with $S_\alpha=A_{1,\alpha}A_{2,\alpha}/(A_{1,\alpha}+A_{2,\alpha})$. The axial shear bending observation splits as $\ell_\sigma(g)+L_Cv$, where
$$
\ell_\sigma(g)=\frac12\sum_\alpha
\frac{t_1 A_{2,\alpha}-t_2 A_{1,\alpha}}{A_{1,\alpha}+A_{2,\alpha}}
g_\alpha\,\overline{\partial_x e_\alpha},\qquad
L_Cv=\tfrac12(t_1+t_2)\overline{v_x}.
$$
The numerator of the modal ratio is exactly $(t_1D_2-t_2D_1)\mu_\alpha$; the explicit geometric stress term cancels. Let $m_C=L_CA_C^{-1}L_C^*\ge0$ and $M_x$ be the membrane compliance of Stage 4. Both observations are bounded on the indicated energy spaces; $A_C$ is coercive below $s_C$. After the membrane elimination, minimize the remaining common field using the scalar Riesz identity. The result is
$$
\boxed{Q_{\sigma,k_n,k_s}[g]=
S_\sigma[g]+k_ng(s)^2+\widehat k_s\,\ell_\sigma(g)^2,\quad
\widehat k_s=\frac{k_s}{1+k_s(M_x+m_C)}.} \tag{F1}
$$
The normal hard pin replaces its spring work by $g(s)=0$. A hard physical shear uses $\widehat k_s=1/(M_x+m_C)$, not an infinite reduced stiffness. Recover the common correction
$$v=-\widehat k_s A_C^{-1}L_C^*\,\ell_\sigma(g),\qquad w=Tg+(v,v). \tag{F2}$$
Recover the membrane field by (S1) evaluated on this $w$. Proof: minimizing $\langle v,A_Cv\rangle+\kappa_x(\ell_\sigma(g)+L_Cv)^2$ gives (F2) and coefficient $\kappa_x/(1+\kappa_x m_C)$; insert $\kappa_x=k_s/(1+k_sM_x)$. Thus $Q\ge0$ for every $g\ge0$ is necessary and sufficient for stability at the target, since the eliminated quadratic blocks are positive and their minima are attained. This reduction retains active contact. It is not valid above the common normal ceiling; use Stage 4's two-field reduction there. All physical shear stiffnesses and footprint/support compliances must use consistent units.

### Exact two-observation contact projection

Suppose $\sigma_0<\sigma<\min(s_C,\sigma_{\rm next})$, where $\sigma_{\rm next}$ is the second free stress of the two-plate system, so precisely one reduced coefficient $S_0$ is negative. Let $e=e_0>0$ be L2-normalized, $g=e+h$, $h\perp e$. Every nonzero cone gap can be normalized in this way. Write $R$ for the positive-complement inverse kernel, $C h=(h(s),\ell_\sigma(h))$, $b=(e(s),\ell_\sigma(e))$, $G=CRC^*$, $K=\operatorname{diag}(k_n,\widehat k_s)$ and
$$
Z=K^{1/2}(I+K^{1/2}GK^{1/2})^{-1}K^{1/2},\quad
c=b^TZb,\quad
g_b=e-RC^*Zb,\quad P=R-RC^*ZCR. \tag{F3}
$$
Here an inverse kernel is also interpreted as the Riesz map from bounded linear functionals. Completing the square gives the exact critical target criterion
$$
S_0+c+\lim_{j\to\infty}\max_{p\ge0}
[-2g_b(T_j)^Tp-p^TP(T_j,T_j)p]\ \ge0. \tag{F4}
$$
The minimizing gap is the strong complement-norm limit of $g_b+P(\cdot,T_j)p_j$. This follows from the convex projection proof of (A13), now with two bounded observations; the Gram formula does not require $G$ or $K$ invertible. A hard normal pin uses the limit of the rank-one normal update first, then the finite effective shear update; equivalently project onto the affine hard constraint before completing the square. Its feasibility follows from admissible smooth gaps vanishing near the pin. Equality is the critical condition. For multiple negative modes retain all of them and use the finite-face test (A15) on the reduced gap form (F1). This avoids solving two independent plate fields in the contact search.

## 2. Exact finite-stiffness inverse shear phase test

Keep the site and normal stiffness fixed, and stay in the one-negative-mode target interval of §1. For real $z$ define the extended-real convex value function
$$
V_\sigma(z)=\min_{\substack{g=e+h\ge0,\ h\perp e\\\ell_\sigma(g)=z}}
[\|h\|_+^2+k_n g(s)^2],\qquad
\|h\|_+^2=\sum_{\alpha\ne0}S_\alpha h_\alpha^2. \tag{F5}
$$
If a section is empty its value is infinity. For hard normal use the equality $g(s)=0$. Each nonempty section has a unique minimizing complement by coercivity and strict convexity. Its value is obtained by the positive-kernel projection with the additional linear equality; sampled inequalities converge by the same weak compactness and strong H2 argument as (A13). The gap constraint is never replaced by a bilateral assumption. Equation (F1) gives the exact physical target criterion
$$
S_0+\inf_{z\in\mathbb R}\{V_\sigma(z)+\widehat k_s z^2\}\ge0.
$$
Consequently define
$$
r_\sigma(s)=\max\left(0,\sup_{z\ne0,\ V_\sigma(z)<\infty}
\frac{-S_0-V_\sigma(z)}{z^2}\right). \tag{F6}
$$
Use $r_\sigma=\infty$ if the zero-observation section has $S_0+V_\sigma(0)<0$; an empty supremum contributes no positive threshold. This formula remains valid for a divergent supremum even if the zero section is stable. For finite $r_\sigma$, stability is exactly $\widehat k_s\ge r_\sigma$ provided the zero section passes. Write $M_*=M_x+m_C>0$. The smallest physical shear stiffness for the target is
$$
k_s^{req}(\sigma,s)=\frac{r_\sigma(s)}{1-M_* r_\sigma(s)}
\quad(0\le r_\sigma<1/M_*). \tag{F7}
$$
Equality with $1/M_*$ needs infinite physical shear; exceeding it or a negative zero section is unattainable even at the physical hard limit. Distinguish these cases rather than calling both attainable at infinity. The exact feasible-site set at a finite prescribed shear is the sublevel set of (F7), with unattainable targets excluded. It gives a scalar inverse threshold for all finite normal stiffnesses and hard normal in the stated target range. It is a variational/spectral closed characterization, not elementary coordinates.

For a fixed $k_n>0$ let $m(k_n)$ be the best normal-only stress on the line $x=L/2$. Suppose the odd-sector condition (S5) holds there and $m(k_n)<\sigma_U=\min(s_C,\sigma_{\rm next})$. Then the best stress on that line is independent of physical shear (S6). Define
$$
k_{\rm dep}=\inf_{m(k_n)<\sigma<\sigma_U}
\inf_{s\in P} k_s^{req}(\sigma,s). \tag{F8}
$$
Only finite attainable prices enter the infimum; use infinity if none exist. This is an exact *global departure threshold* for strict improvement over the best midpoint site: below it the midpoint line contains a global optimum; above it no midpoint site is optimal. Proof: any strict improvement gives a target in the open interval used in (F8), and any attainable target there gives strict improvement. Monotonicity in shear gives the threshold comparison, even when the optimizer jumps discontinuously. At a finite positive threshold there is no strict improvement at equality, by continuity in physical shear of the maximized Rayleigh value on the compact site set (uniform positive work bounds give local Lipschitz continuity, including at zero by comparing the free trial). At threshold zero, the zero-shear midpoint may already be suboptimal; test it separately. No finite threshold is asserted for every geometry. The formula is not a finite elementary phase surface because (F5) is an obstacle projection. It distinguishes global departure from the local curvature transition below. Other site phase comparisons can use the exact target sublevel sets or Stage 5's two-sided certificates.

## 3. Closed finite-stiffness midpoint curvature transition

Fix $y$ and $s_m=(L/2,y)$. Let $\sigma_m$ be the simple bilateral normal-spring ground stress at finite $k_n>0$, outside free poles. Assume the actual normal gap has a strictly positive weighted lower bound $g(x',y')\ge c_*\min(x',L-x')$, e.g. by (A8), and the reflection-odd sector is strictly stable at $\sigma_m$ (S5). These are sufficient conditions, not assumptions of universal contact inactivity. Use the full two-field free Green matrix for the observations $C_nw=g(s)$ and $C_sw=(t_1\overline{w_{1,x}}+t_2\overline{w_{2,x}})/2$:
$$H_{ab}(\sigma,x,y)=C_a\operatorname{diag}(A_1^{-1},A_2^{-1})C_b^*,\qquad a,b\in\{n,s\}.$$
The pure bending Green matrix uses no membrane contribution; the membrane compliance is $M_x(s)$, continuous for translated footprints inside the plate. For a symmetric footprint at the midpoint, $H_{ns}=0$ by opposite parities, and $H_{ss}>0$ because the shear observation is odd and the odd block positive. Thus near this root one can eliminate shear in the determinant:
$$
1+k_n\left[H_{nn}-\frac{k_s H_{ns}^2}{1+k_s(M_x+H_{ss})}\right]=0. \tag{F9}
$$
The expression is exact on the bilateral first branch wherever the denominator is nonzero. At the midpoint, $\partial_\sigma H_{nn}>0$, $H_{nn,x}=0$, and the stress is independent of shear. Let
$$C=H_{nn,xx}(\sigma_m,s_m),\quad B=H_{ns,x}(\sigma_m,s_m),\quad P=H_{ss}(\sigma_m,s_m)+M_x(s_m)>0.$$
These are partial derivatives at fixed target with both observation centers moving; $H_{nn,xx}$ is the smooth interior diagonal derivative, not a second derivative of the singular point-force displacement at its source. The regular diagonal is smooth by the local translation-invariant parametrix as in Stage 2. For the mixed entry the average axial slope of the sine harmonic is $q_m\operatorname{sinc}(q_mh_x)\cos(q_mx)$; its derivative and the $O(q_m^{-3})$ kernel give an absolutely convergent derivative series after the positive longitudinal footprint average. Continuity of $H_{ss}$ and $M_x$ suffices for the following second-order expansion, even if the membrane compliance is not reflection-symmetric:
$$
\boxed{\frac{\partial^2\sigma}{\partial x^2}(s_m)
=-\frac{C-2k_s B^2/(1+k_s P)}{\partial_\sigma H_{nn}(\sigma_m,s_m)}.} \tag{F10}
$$
Proof: use the implicit expansion of (F9), with $H_{ns}=B(x-L/2)+o(|x-L/2|)$, the even normal diagonal and the denominator continuous and positive. The nearby eigenvalue remains simple and first by the isolated ground-level gap and continuous bounded observation forms. Moreover the eigenfields are continuous in the end-weighted uniform norm near the midpoint: for point-force response use the uniformly summable longitudinal derivative series; for averaged axial slope forcing use the difference of the Green values at the two longitudinal footprint ends divided by $2h_x$, then the transverse average. Hence the strictly positive weighted gap at the midpoint persists in a neighborhood for each fixed finite physical shear. The bilateral branch is therefore the true unilateral minimum locally. This argument also works with limiting effective shear under the specified supports. The expansion establishes the curvature (second-order coefficient) and its sign without requiring full smoothness of membrane compliance.

If $C>0$ the normal-only midpoint is a strict longitudinal local maximum. A finite positive shear can reverse its curvature **if and only if** $2B^2>CP$. The exact threshold is
$$
\boxed{k_s^{loc}=\frac{C}{2B^2-CP}.} \tag{F11}
$$
Below it the midpoint remains a strict local maximum at fixed y; above it it is a strict local minimum at fixed y. If $2B^2\le CP$ and $C>0$, no finite physical shear reverses its negative curvature; the limiting curvature may vanish at equality. If $C\le0$ the normal local maximum is not guaranteed; if curvature is zero higher-order terms decide. In particular, a threshold satisfying (F11) is not necessarily the global transition (F8). For a midpoint site that attains the best midpoint value, its strict local loss implies global departure at or before that shear. This does not require the finite-stiffness problem to preserve longitudinal reflection symmetry, which the membrane end restraints may break. No numerical evaluation of the actual continuum $B,C,P$ or certified global phase boundary is claimed here.

## 4. Exact contact activation at fixed target and along the normal branch

Return to normal-only and the one-negative-mode interval. Use $R=R_+$ and $r=R(s,s)>0$. At a fixed target the unconstrained normalized gap is
$$g_b(z)=e(z)-\theta R(z,s),\qquad \theta=k_ne(s)/(1+k_nr).$$
It is also the unique constrained complementary minimizer iff it is nonnegative everywhere. Define the finite scalar
$$
m_\sigma(s)=\sup_{0<x<L,\ |y|\le b/2}\frac{R((x,y),s)}{e(x,y)}. \tag{F12}
$$
Finiteness follows from the uniformly bounded longitudinal derivative of the regular complementary inverse $R=G_1+G_2-e\otimes e/S_0$, its zero end traces and $e\ge c\min(x,L-x)$. At the pin the ratio is $r/e(s)$, so $m_\sigma\ge r/e(s)>0$. The exact inactive condition is
$$
\theta m_\sigma\le1.
$$
For fixed $\sigma$, the largest admissible bilateral-complement stiffness is therefore
$$
\boxed{k_{\rm open}(\sigma,s)=
\begin{cases}
\infty,&e(s)m_\sigma=r,\\
1/[e(s)m_\sigma-r],&e(s)m_\sigma>r .
\end{cases}} \tag{F13}
$$
Equality allows zero gaps with zero reaction; it is not in itself positive pressure. At fixed target this classifies admissibility for every stiffness: increasing normal stiffness cannot restore a sign-invalid unconstrained normalized gap. Along the actual critical branch the target stress varies, so this statement does not establish monotonic contact-set growth or exclude reentry.

At a bilateral root, $S_0+k_ne(s)^2/(1+k_nr)=0$; hence $\theta=-S_0/e(s)$. Thus an exact target-parametrized first-branch admissibility test is
$$
\boxed{-S_0(\sigma)m_\sigma(s)\le e(s).} \tag{F14}
$$
Equivalently $H(\sigma,z,s)\le0$ at every z, where $H=G_1+G_2$ is the full two-point kernel. Since the first bilateral gap is simple and has positive carrier coefficient, this is necessary and sufficient for equality of the unilateral and bilateral critical stresses. The first loss is the infimum of the root-branch target stresses violating (F14), mapped to stiffness by (O6), with empty set interpreted as no loss within that branch. This is a single scalar threshold test with a weighted full-field supremum; the maximizing observation point has not been classified in closed form for all geometries. In particular, checking only the pin and edge does not certify inactivity.

For hard normal stiffness at a fixed target, if its bilateral complement minimizer is admissible, every smaller stiffness complement minimizer at that *same target* is also admissible: it is a convex combination of $e$ and the hard gap. This does not automatically certify the entire critical-stress path.

## 5. Exact hard-saturation law through a scalar energy deficit

This section handles arbitrary normal contact topology, not just the inactive bilateral hard root, in the one-negative-mode interval containing the true hard stress $H=\sigma_H(s)$. Let $e=e_0$ and normalize by $\langle g,e\rangle=1$. At the fixed stress $H$, define for $a\ge0$
$$
V(a)=\min_{\substack{g=e+h\ge0,\ h\perp e\\g(s)=a}}\|h\|_{+,H}^2. \tag{F15}
$$
Every section is nonempty: a sufficiently narrow nonnegative smooth bump with value a at the pin can have carrier integral less than 1, and a nonnegative smooth function away from the pin supplies the remaining integral. For $a=0$ use a hole around the pin. Each minimizer is unique; strict convexity and coercivity of the complement give attainment. The value is convex and lower semicontinuous (bounded minimizing sequences are compact in point values). It is finite on $[0,\infty)$, continuous from the right at zero by interpolation, and $V(0)=-S_0(H)>0$, $V(e(s))=0$. Define the concave deficit
$$\ell(a)=V(0)-V(a),\qquad \ell(0)=0.$$
Its right derivative $d_+=\ell'_+(0)\in(0,\infty]$ exists. Indeed, interpolating the hard gap with $e$ gives $V(a)\le V(0)(1-a/e(s))^2$ for $0\le a\le e(s)$ and therefore $d_+\ge2V(0)/e(s)>0$.

The exact finite-spring residual at the hard stress is
$$
\boxed{\Psi(k)=\max_{a\ge0}[\ell(a)-ka^2]>0.} \tag{F16}
$$
The maximum is attained at a unique $a_k>0$ for $k>0$; $\Psi(k)\to0$, $a_k\to0$ (use bounded $\ell\le V(0)$ and continuity at 0). This is an exact scalar penalty transform of the contact problem.

Let $g_H$ be the unique normalized hard critical gap. Define the strictly positive finite sensitivity
$$
\mathcal G_H=-S'_H[g_H,g_H]=
\sum_\alpha q_m^2
\frac{t_1 A_{2,\alpha}^2+t_2 A_{1,\alpha}^2}{(A_{1,\alpha}+A_{2,\alpha})^2}
|(g_H)_\alpha|^2>0. \tag{F17}
$$
The coefficients are evaluated at $H$. This equals the total geometric work of the reconstructed field $Tg_H$. The following relative asymptotic is exact:
$$
\boxed{H-\sigma(k,s)=\frac{\Psi(k)}{\mathcal G_H}(1+o(1)).} \tag{F18}
$$
Proof: write $F_k(\sigma)=S_0(\sigma)+\min_{\langle g,e\rangle=1,g\ge0}[\|g-e\|_{+,\sigma}^2+kg(s)^2]$. At the critical stress $F_k=0$ and $F_k(H)=-\Psi(k)$. For any sequence $\sigma_k\to H$, its normalized minimizers converge strongly in H2 to $g_H$: compare with the hard trial at the moving stress, use uniform complement coercivity, weak compactness, $g(s)\to0$, strong point convergence and uniqueness of the hard minimum. Lower semicontinuity and the upper trial give convergence of the complement energies (and vanishing penalty), hence strong convergence. Apply this both at $H$ and at $\sigma(k,s)\uparrow H$. The difference of the two minimized values is bounded above and below by the differences of the forms on the two respective minimizers. The spring cancels, and $S'_\sigma$ is continuous in relative form norm near H by the common spectral gap and high-mode dominance. Dividing by $H-\sigma(k,s)$ and using the strong convergence yields (F17)–(F18). This avoids assuming a differentiable pressure or a finite pin force.

### Sharp finite-force criterion and general power laws

For the convex value $V$, a finite one-sided slope at zero is equivalent to existence of a finite $F\ge0$ such that $V(a)\ge V(0)-2Fa$ for every $a\ge0$. Equivalently $g_H$ minimizes the unpinned normalized cone energy with linear added term $2F g(s)$ at the hard target. The smallest such force is $F_*=\tfrac12 d_+$. At the hard critical stress this is the finite equality multiplier with the sign convention of Stage 3: first variation of $S_H[g]+2F g(s)$ on the normalized cone gives the nonnegative reaction functional $S_Hg_H+F\delta_s$ on all nonnegative tests, with zero work on $g_H$. To see the extension from normalized tests, subtract $\langle v,e\rangle g_H$ from an arbitrary admissible variation, using $S_H[g_H]=0=g_H(s)$. Conversely a nonnegative reaction with zero gap work gives the supporting inequality by convexity on the normalized positive complement. This characterization is of a finite variational multiplier, not of a finite contact-pressure density or finite global Radon mass.

If $d_+<\infty$, concavity gives $\ell(a)\le d_+a$ and the expansion $\ell(a)=d_+a+o(a)$ at zero. Maximizing the quadratic upper line and testing $a=d_+/(2k)$ proves
$$
\boxed{\Psi(k)\sim F_*^2/k,\qquad
H-\sigma(k,s)\sim\frac{F_*^2}{\mathcal G_H k}.} \tag{F19}
$$
Also $k a_k\to F_*$, by the unique maximizer and convergence of the scaled concave objective (or complete the square). Here $a_k$ is the minimizing opening at the fixed hard stress H, not automatically the opening at the moving finite-k critical stress. If $d_+=\infty$, then for every finite $M>0$ the trial $a=M/(2k)$ gives $\liminf k\Psi(k)\ge M^2/4$, and so
$$
\boxed{k(H-\sigma(k,s))\to\infty.} \tag{F20}
$$
Thus an unconditional inverse-stiffness law for active contact cannot be inferred merely from bounded finite-k normal work.

More generally, **if** $\ell(a)\sim c a^p$ with $c>0$ and $0<p\le1$, the sharp law is
$$
\boxed{H-\sigma(k,s)\sim
\frac{(1-p/2)c}{\mathcal G_H}
\left(\frac{cp}{2k}\right)^{p/(2-p)}.} \tag{F21}
$$
Proof: rescale a by $(cp/(2k))^{1/(2-p)}$, compare the objective with $(1\pm\varepsilon)c a^p-ka^2$ for small a, and maximize these elementary functions; the unique maximizer similarly gives the asymptotic opening at H. The exponent of the stress deficit is $p/(2-p)$, not p. No claim is made that a general hard obstacle has a power law, or that $p<1$ occurs in the reference plates. The unsolved contact regularity problem is now precisely the small-opening behavior of (F15).

### Complete hard law when the bilateral hard gap is admissible

If the simple bilateral hard root $H_b$ in the one-negative-mode interval has a nonnegative normalized gap, it equals H. At that fixed target the unconstrained minimizer at prescribed $a\in[0,e(s)]$ is exactly the convex combination of the hard gap and e, so is cone-admissible. Hence
$$V(a)=(e(s)-a)^2/r,\quad V(0)=e(s)^2/r,\quad F_*=e(s)/r.$$
The finite-slope criterion is therefore satisfied even if the hard gap touches elsewhere. Equivalently for the bilateral scalar secular function $H_d(\sigma)=G_1(s,s;\sigma)+G_2(s,s;\sigma)$,
$$
H_b-\sigma_b(k,s)=\frac{1}{k H_d'(H_b)}+O(k^{-2}),\qquad H_d'(H_b)>0. \tag{F22}
$$
The *true unilateral* leading coefficient in this admissible-hard case is the same $1/H_d'(H_b)$, even without an inactive-contact proof along the entire finite-stiffness path: $H_d'(H_b)=\mathcal G_H/F_*^2$ by differentiating the inverse operator and reconstructing the hard normalized field, which has gap $-F_* H(H_b,\cdot,s)$. Equation (F22)'s $O(k^{-2})$ remainder is asserted only for the bilateral pole-free scalar equation; (F19) gives the unilateral relative remainder. If the hard bilateral gap changes sign, (F22) is not the true unilateral saturation coefficient.

## 6. Hard optimal-value consequences

Let $H_*=\max_{s\in P}H(s)$ and $\sigma_*(k)=\max_{s\in P}\sigma(k,s)$ for normal-only. Stage 3 establishes compactness and continuity of H and the finite-k values; Dini's theorem on the increasing k sequence implies uniform convergence to H, and monotonicity extends this to arbitrary k tending to infinity. Thus $\sigma_*(k)\uparrow H_*$ and every cluster point of maximizing sites is a hard maximizing site. A further quantitative statement is valid for fixed unequal thickness and fixed positive clearances: there exists $c>0$ with $H_*-\sigma_*(k)\ge c/k$ for all sufficiently large k.

Proof of the uniform bound: take geometric-unit hard critical fields over all sites. Their bending energies equal H(s) and are uniformly bounded, hence any sequence has weak H2 and strong H1/point limits at a converging site. Each limit is hard critical by continuity and lower semicontinuity. The hard stresses lie in a compact subinterval of $(\sigma_0,s_C)$ (strict inequalities and compactness). Their gaps cannot converge to zero, since any nonzero common field has quotient at least $s_C$, and the geometric-unit limit has lower stress. Since $e>0$ and all gaps are nonnegative, the infimum of $\langle g,e\rangle$ over all these critical fields is strictly positive. Apply the admissible hard-field perturbation of (A4) at each site, with uniform bounds on $S_0(H)$, $e(s)$ and the norm of $T e$ over that compact stress interval. This yields the uniform $c/k$ bound on each site's deficit. Evaluate at a maximizing finite-k site to get the optimized statement. If at least one hard maximizing site belongs to the one-negative-mode interval and satisfies the finite-force criterion of §5, evaluating that site gives the matching $O(1/k)$ upper bound, hence $H_*-\sigma_*(k)=\Theta(1/k)$. Selecting the exact coefficient for the optimized value would require uniform local expansions near the hard optimizer set, not merely pointwise asymptotics. No elementary hard maximizing coordinates are established here.

## 7. Numerical and algebraic checks

Reference dimensions and material as before: $L=1000$, $b=150$, $t_1=1$, $t_2=2$ mm, $E=200000$ MPa, $\nu=.3$. No FE or full active contact solve is involved. The equivalent numerical checks were executed locally, with ordinary floating point, using the same anchored-exponential kernels as advanced.py. See [finite_phase_checks.py](../verification/finite_phase_checks.py).

For the near-edge site $(500,70)$ the bilateral gap at the free edge observation $(500,75)$ changes sign at the sampled two-point kernel root $\sigma\simeq0.4787269166311$ MPa. Mapping that root by (O6) yields $k\simeq35.8052038869$ N/mm (4000 harmonics; 1000 gives 35.8049062648). This is a zero of one observation, not the first full-field contact threshold. A stronger nonadmissibility witness than Stage 3 is obtained at $k=35.82$ N/mm. With 4000 harmonics, the bilateral stress center is .478727247732922 MPa. At this center plus/minus $10^{-8}$ MPa, the secular residuals are approximately $-1.24807348\,10^{-5}$ and $+1.24807355\,10^{-5}$. The A17 truncation allowance is $kT_{4000}\simeq9.75087069\,10^{-6}$. Subtracting the off-diagonal remainder and the Cauchy–Schwarz bound on its stress variation as in Stage 3 leaves positive off-diagonal margin $9.68634\,10^{-6}$ mm/N. Thus the negative gap at the observation is robust to the rigorous longitudinal truncation bound. The arithmetic of the finite kernel solves is not interval-rounded, so this is a truncation-controlled numerical witness, not an unconditional interval certificate of the endpoint. The sufficient lower bound .006486076611 N/mm remains valid; earlier full-field activation has not been excluded.

Bilateral saturation diagnostics using finite differences for $H_d'$ (step $10^{-6}$ MPa):
| Site mm | Bilateral hard root MPa, M=4000 | $1/H_d'$ MPa N/mm | $1000(H_b-\sigma_b(1000))$ MPa N/mm |
|---|---:|---:|---:|
| (500,0) | .489741011748 | .027650788577 | .027652860513 |
| (500,70) | .479527163665 | .028605490841 | .028607200945 |
| (250,70) | .392414093139 | .043895515544 | .043893610306 |

The 1000-harmonic calculations agree with the 4000-harmonic coefficients to about $10^{-9}$ MPa N/mm. These are diagnostics of (F22) only: no proof of whole-domain hard admissibility for the central site is supplied, and off-center cases must not use their bilateral coefficient as a true active-contact coefficient.

Executed independent algebraic checks: 200 deterministic random SPD common-field condensation and finite curvature threshold identities, and 12 power-law scalar penalty maximization checks against dense scalar grids. These confirm the algebra, not the continuum hypotheses or the small-opening exponent for physical contact.

## 8. Status and explicit limitations

New closed analytical laws: simultaneous common-field/membrane elimination (F1); exact finite target inverse shear threshold (F7); local finite-stiffness curvature threshold (F11) when the stated inactive and spectral conditions hold; exact fixed-target contact admissibility threshold (F13); exact saturation reduction (F18), sharp finite-multiplier criterion (F19) and conditional general exponent (F21); optimized hard deficit bound. General global departure and phase classification use the exact contact projection/value functions (F4)–(F8) and Stage 5 two-sided bounds. They do not provide a finite elementary list of optimizing coordinates for arbitrary geometry or active-contact topology. The existence of a finite hard force for every geometry, actual exponent if it is infinite, explicit hard optimizer, complete global finite-stiffness phase surfaces, directed-rounding arithmetic and independent physical validation remain open. No second screw has been introduced. No claim of proving nonexistence of an elementary solution is made; the remaining obstacle must be solved or further structure proved before such a closed solution can be claimed.


**Stage 7 update:** [Local hard-pin structure and site exclusion](07_LOCAL_CONTACT_AND_HARD_SITE.md) establishes the equivalence of finite force, finite punctured pressure mass and an isolated hard-pin zero; it derives the angular-uniform logarithmic pin gap and transfers the force limit to the moving critical branch. It also excludes broad longitudinal hard-site regions with an explicit admissible trial. Universal pin isolation and general exact hard coordinates remain open.
