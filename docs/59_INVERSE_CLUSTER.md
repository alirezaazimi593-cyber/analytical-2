# Stage 59 — Inverse-stiffness coefficient, hard-mode growth and all cluster values

[Force lower bound](50_HARD_NORMAL_MODE_SELECTION.md) · [Earlier dual](52_ALL_INDEX_FORCE_DUAL.md) · [Sharp singular branch](55_MOVING_HARD_COMPARISON.md) · [Scalar trials](57_UNIVERSAL_TRIAL.md) · [Checks](../verification/universal57_59.py)

## 1. Scope and result

Fix the site and any physical shear, including hard shear. Use the condensed bending space of Stage 55, with $A_0$ bending plus effective shear, $G$ geometric work, $H$ hard-normal stress, $Q=A_0-HG$, $K$ the nonnegative gap cone and $K_0$ its zero-opening face. Put $a(W)=g_W(s)$, and
$$
E=\{V\in K_0:G[V]=1,\ Q[V]=0\},\qquad F_*=\sup_{V\in E}F_N(V).
$$
All norms below are the pair $H^2$ norm. Consider the hard-only condition
$$
Q[Y]\ge\alpha\,\operatorname{dist}(Y,E)^2\quad(Y\in K_0,\ G[Y]=1,\ \operatorname{dist}(Y,E)<\rho) \tag{59.1}
$$
for some $\alpha,\rho>0$. It is a property of the hard solution set, not growth around one arbitrarily selected mode. For related second-order methodology see [Wachsmuth and Walter (2024)](https://arxiv.org/abs/2403.12001). Their measure-norm results are not used as a plate theorem.

Under (59.1), at **any index**,
$$
\boxed{n(H-\lambda_n)\longrightarrow F_*^2.} \tag{59.2}
$$
If $F_*<\infty$ the actual normalized forces $n a(W_n)$ tend to $F_*$. If $F_*=0$ there is exact saturation at a finite stiffness. No bounded forces on inactive directional projections are required. If $F_*=\infty$ the divergence in (59.2) already follows from (50.2) without growth. Section 4 gives all cluster values without (59.1), including a criterion to distinguish a single coefficient from distinct lower and upper coefficients.

## 2. A local repair lemma for the hard face

Assume $F_*<\infty$. Let $W_j\in K$ be $G$-unit, $Q[W_j]<0$, $a_j=a(W_j)\to0$. Bending is bounded and by compactness, lower semicontinuity and the hard stress inequality every subsequence has a further strongly converging subsequence to $E$. Hence for a nearest $V_j\in E$ put $h_j=W_j-V_j$, $d_j=\|h_j\|\to0$, $z_j=h_j/d_j$. The distance is positive and $E$ is compact. Write $F_j=F_N(V_j)$.

First consider a subsequence with $a_j/d_j\to0$, $z_j\rightharpoonup z$. Thus the gap of $z$ vanishes at the pin. Define the relative projection
$$
PZ=(D_2,-D_1)g_Z/(D_1+D_2).
$$
For a smooth cutoff $0\le\chi\le1$ equal to one near the pin in a small interior disk, define
$$
M_\chi=I-\chi P,\qquad Y_j=V_j+M_\chi h_j.
$$
Its gap is $\chi g_{V_j}+(1-\chi)g_{W_j}$, so $Y_j\in K_0$. The functional $Q(V_j,\cdot)+F_j a(\cdot)$ is nonnegative on $K$ and vanishes on $V_j$. It vanishes on $\chi P V_j$ because this and $V_j-\chi P V_j$ have nonnegative gaps summing to that of $V_j$. Applying it to $\chi P W_j$ gives
$$
Q[W_j]+2F_j a_j\ \ge\ Q[Y_j]+d_j^2\{Q[z_j]-Q[M_\chi z_j]\}. \tag{59.3}
$$

For fixed $\chi$ put $v_j=z_j-z$. Rellich compactness gives $v_j\to0$ in $H^1$. Thus
$$
Q[z_j]-Q[M_\chi z_j]
=Q[z]-Q[M_\chi z]+D_r\int (2\chi-\chi^2)\,q_b(D^2g_{v_j})+o_j(1),
$$
where $q_b(Z)=(1-\nu)|Z|^2+\nu(\operatorname{tr}Z)^2$. The common bending is unchanged, terms differentiating the fixed cutoff contain only lower derivatives of $v_j$, and shear and prestress are compact. In particular the integral dominates $c\|\chi P v_j\|^2+o_j(1)$ for a fixed $c>0$ independent of the cutoff, since $2\chi-\chi^2\ge\chi^2$.

Choose logarithmic cutoffs $\chi_k$ tending to zero off the pin with $\|\chi_k Pz\|\to0$. Here are details at the borderline dimension. In centered polar coordinates $r=e^{-t}$ in fixed units, take $\chi_k=\eta(t/k)$ with $\eta=0$ below 1 and $\eta=1$ above 2, smooth between. Write $f=g_z$. The angular $L^2$ norm of $\partial_t\nabla f$ is square integrable on the positive tail by the Hessian bound. Integration from a fixed late slice and Cauchy–Schwarz give $\|\nabla f(e^{-t}\cdot)\|_{L^2_\theta}=o(\sqrt t)$. Integrating the radial derivative to zero using $f(0)=0$ yields $\|f(e^{-t}\cdot)\|_{L^2_\theta}=o(e^{-t}\sqrt t)$. Thus both cutoff derivative costs squared are bounded by $Ck^{-2}\int_k^{2k}o(t)\,dt=o(1)$, and the remaining Hessian tail vanishes. This proof applies to signed differences.

For each fixed $k$ first let $j$ grow, then let $k$ grow. A slowly increasing diagonal $k(j)$ gives hard fields $Y_j$ with
$$
Q[W_j]+2F_j a_j\ge Q[Y_j]+c'\|W_j-Y_j\|^2-o(d_j^2),\qquad c'>0. \tag{59.4}
$$
Indeed use $\|\chi P v_j\|^2\ge\|\chi P z_j\|^2/2-\|\chi P z\|^2$, and $Q[z]-Q[M_\chi z]\to0$. One can also require $\|\chi_{k(j)}P z_j\|\le C$ by the fixed-cutoff expansion of its norm and the uniform bound on the leading Hessian term. Thus $Y_j-W_j=O(d_j)$. No uniform bound on the derivatives of the changing cutoffs was assumed.

## 3. Consequences for multimode finite forces

By (59.1) and (59.4),
$$
Q[W_j]+2F_j a_j\ge c_1 d_j^2-o(d_j^2)
$$
on the subsequences just considered. Indeed normalize $Y_j$ by $\sqrt{G[Y_j]}$ near one. The distance from $W_j$ to this normalization is at most $C\|W_j-Y_j\|$, and the triangle inequality bounds $d_j$ by that term plus the normalized distance to $E$. If instead $a_j/d_j$ stays bounded below on a subsequence, use directly $Q[W_j]+2F_j a_j\ge Q[h_j]\ge-C d_j^2=o(a_j)$ in the sense of a lower error bound. Every sequence admits these subsequence alternatives. Hence
$$
\limsup_{a(W)\downarrow0,\ G[W]=1,\ W\in K,\ Q[W]<0}
\frac{-Q[W]}{2a(W)}\le F_* . \tag{59.5}
$$
For actual unsaturated modes,
$$
n(H-\lambda_n)\le 2(F_*+o(1))\,n a(W_n)-(n a(W_n))^2.
$$
The lower bound (50.2) proves (59.2) and the squared difference forces $n a(W_n)\to F_*$. Saturated modes have zero opening for every stiffness strictly above the saturation threshold by comparison with a smaller saturated stiffness.

For $F_*=0$, suppose there were no finite saturation. Actual modes would satisfy $Q[W_n]<-n a_n^2$ and $Q[W_n]\ge-Cd_n^2$ by the supporting inequality. Hence $a_n/d_n\to0$ and the strict lower bound from (59.4) contradicts negativity. The converse follows by (50.2).

A sufficient test for (59.1) at finitely many normalized hard modes is positivity of $Q$ on every nonzero $z$ in the closed tangent cone of $K_0$ at each $V\in E$ with $G(V,z)=Q(V,z)=0$. Otherwise a sequence violating growth at one such mode, divided by its distance to that mode, has a weak unit-bounded tangent limit. Normalization gives $G(V,z)=0$ and $0\le Q(V,Y-V)=O(\|Y-V\|^2)$ gives the second orthogonality. Weak lower semicontinuity gives $Q[z]\le0$, so $z=0$. Compactness of $G$ and coercivity of $A_0$ then contradict $Q[(Y-V)/\|Y-V\|]\le o(1)$. This test does not require the entire unconstrained complement to be positive.

## 4. General coefficient test using only unpinned trials

The following formulas do not assume growth or a finite number of modes. Use Stage 57 full membrane trials $Y_T$ at **zero normal stiffness**, keeping the prescribed shear. Let $A$ be their full elastic work including shear. For $G[Y_T]>0$ write
$$
y_T=\frac{a(Y_T)}{\sqrt{G[Y_T]}},\quad
d_T=H-\frac{A[Y_T]}{G[Y_T]},\qquad R_T=\frac{d_T}{2y_T}
$$
using only $y_T,d_T>0$ and ignoring other trials. Here $H$ is (57.2) with the hard factor. For a test level $c>0$, attach to every $R_T^2>c$ the open interval
$$
I_T(c)=\left(\frac{R_T-\sqrt{R_T^2-c}}{y_T},\
\frac{R_T+\sqrt{R_T^2-c}}{y_T}\right).
$$
Use empty intervals for discarded trials. Define $J_c(n)={\bf1}_{\langle{\bf1}_{n\in I_T(c)}\rangle>0}$. These are exact scalar tests since all the strict inequalities persist on open shift sets. Completing the square gives
$$
J_c(n)=1\quad\Longleftrightarrow\quad n(H-\lambda_n)>c,\qquad
nd_T-n^2y_T^2=R_T^2-(ny_T-R_T)^2 .
$$
No finite-normal eigenvalue is needed to evaluate $J_c$. For a measurable binary function $j$, let
$$
\mathcal D(j)={\bf1}_{\int_1^\infty j(n)\,dn/n=\infty}.
$$
The starting stiffness is any positive unit. Infinite comparisons can equivalently use $\int_0^1{\bf1}_{\int_1^{1/(1-v)}j(n)\,dn/n>t}\,dv>0$ for every $t>0$, tested by integrating the indicator of failure against $e^{-t}dt$ and comparing to zero. Then
$$
\boxed{C_-=\int_0^\infty[1-\mathcal D(1-J_c)]\,dc,\qquad
C_+=\int_0^\infty\mathcal D(J_c)\,dc.} \tag{59.6}
$$
The entire extended cluster set of $n(H-\lambda_n)$ is $[C_-,C_+]$. In particular the inverse coefficient exists iff the endpoints coincide, and then equals either integral. To prove this let $\delta(n)=H-\lambda_n$, continuous and nonincreasing by the lower envelope of affine work functions. If $n\delta(n)>c'>c>0$ at arbitrarily large $n$, then $m\delta(m)>c$ throughout $(nc/c',n]$. Disjoint such intervals of fixed logarithmic length force $\mathcal D(J_c)=1$. Above the limsup it is zero. If $n\delta(n)<c'<c$ arbitrarily late, use $[n,nc/c')$ instead to obtain $\mathcal D(1-J_c)=1$. Below the liminf it is zero. Endpoint levels do not change the integrals. Continuity supplies all intermediate cluster values.

Equivalently the upper endpoint is the limiting squared upper envelope of $R_T$ as $y_T\downarrow0$ (empty positive envelope zero). Indeed each trial peaks at $n=R_T/y_T$, while a positive contribution at large $n$ requires $ny_T^2<d_T\le H$. This shows exactly where growth was used in Section 3. The finite saturation threshold also equals $\sup_T d_T/y_T^2$ on the retained trials, with empty supremum zero, by the same strict tests.

These endpoint formulas are general quadratures with exact comparisons. They do not prove that the endpoints coincide for every rectangular plate or that (59.1) always holds. They supply a force formula and finite-saturation theorem under a hard-set condition, plus a separate test covering degeneracy. No distinct-endpoint example for these plates is asserted.

## 5. Evaluating the growth condition and force supremum without a mode list

There is a scalar test for the hypotheses above, even if $E$ has zero surface measure in the direction coordinates. In this section only, use the **full** membrane plus bending space with transverse gauges fixed as in Stage 57. Write $A$ for full zero-normal work with the given shear and $Q_f=A-HG$. Use $U_t$ for hard-normal trials of Stage 57 normalized by $\sqrt{G}$ and $Z_v$ for the unpinned trials with the same shear. Ignore zero denominators. Use independent shifts in every average.

On the normalized hard cone let $E_f=\{Q_f=0\}$. This is the graph over $E$ of the unique minimum-work membrane representative. The graph map is bounded linear before restriction by coercivity and the linear shear constraint. For each bending field, subtract its minimizing membrane lift. The work splits orthogonally into condensed work and the squared membrane residual norm, since the residual lies in the homogeneous shear space at hard shear. In these coordinates the squared distance to $E_f$ in the $A$ norm is the sum of the condensed squared distance to $E$ and that residual norm squared. Consequently (59.1) is equivalent to local quadratic growth in the full $A$ norm. Local growth here implies global growth on the normalized hard cone. Indeed a sequence with ratio tending to zero cannot escape to infinity since $Q_f=A-H$ there and every member of $E_f$ has norm $\sqrt H$. On bounded sets such a sequence has $Q_f\to0$, hence has a strongly convergent subsequence to $E_f$ by compactness and equality of norms.

For a continuous functional $f$ on the full normalized hard cone, define
$$
B_f(z)=\int_0^1{\bf1}_{\langle{\bf1}_{Q_f[U_t]<u,\ f(U_t)<z}\rangle_t=0}\,du.
$$
Here $Q_f$ denotes the fixed full form throughout, independent of the test function. If $z>\min_{E_f} f$, every $u>0$ admits a strict witness by density and $B_f(z)=0$. If $z<\min_{E_f} f$, compactness of minimizing sequences gives $B_f(z)>0$. The endpoint is immaterial. Therefore for $f\ge0$,
$$
m(f)=\int_0^\infty {\bf1}_{B_f(z)>0}\,dz=\min_{E_f} f .
$$
For signed $f$ apply the same rule to $\exp f$ and take the logarithm. In particular $D(Y)=m(V\mapsto A[Y-V])$ is the squared distance. The growth test is
$$
\int_0^1{\bf1}_{\langle{\bf1}_{Q_f[U_t]<\alpha D(U_t)}\rangle_t=0}\,d\alpha>0 .
$$
Strict violations are open in the shift parameter and dense trials detect them. This tests positivity of a growth modulus without assuming a lower bound for it.

Finally the supporting ratio on full test fields equals the condensed ratio since the hard critical field is membrane-stationary and every feasible bending test has a membrane lift. For $c\ge0$,
$$
F_*>c\quad\Longleftrightarrow\quad
\left\langle{\bf1}_{m(V\mapsto Q_f(V,Z_v))+c\,a(Z_v)<0}\right\rangle_v>0 .
$$
A strict violation must have positive opening and persists by continuity. Integrating the indicator of this test over positive $c$ gives $F_*$ in extended units. This avoids applying an area average directly to a possibly isolated critical direction. As in Stage 57, exact zero comparisons remain essential.
