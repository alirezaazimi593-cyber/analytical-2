# Stage 3 — All-stiffness normal contact, hard ceiling and exact design recovery

2026-12-16. Continuation of [Stage 2](02_ONE_CONNECTOR.md), with identical geometry, free longitudinal edges, simple transverse supports, common prescribed axial stress and frictionless unilateral contact. Assume $0<\nu<1/2$, $t_1<t_2$; exchange plate labels/sign otherwise. These are continuum analytical results, not finite-element or postbuckling results. A convergent spectral/active-set representation is distinguished from a finite elementary closed form.

## 1. Strict monotonicity and the hard endpoint

Use the notation of (O8): $V=H^2$ with zero deflection at $x=0,L$, $g\ge0$, $e_\alpha$ real L2-orthonormal simultaneous bending/axial modes. The full-compatibility ceiling is $s_C=\sigma_{R,\infty}$ and the free first stress is $s_0$. Let $e=e_0>0$ in the open longitudinal interval be the first free field with unit L2 norm. Below $s_C$ define $S_\alpha=A_{1,\alpha}A_{2,\alpha}/(A_{1,\alpha}+A_{2,\alpha})$ as in Stage 2, and write $S_\sigma[g,h]$ for the associated bilinear form. Direct differentiation gives
$$
S'_\alpha(\sigma)=-q_m^2\frac{t_1 A_{2,\alpha}^2+t_2 A_{1,\alpha}^2}{(A_{1,\alpha}+A_{2,\alpha})^2}<0. \tag{A1}
$$
For $s_0<\sigma<s_C$, $S_0<0$, since the thick first free level exceeds $s_C$.

**Theorem A (no finite saturation).** For every interior site $s$ and any finite $k>0$, every normalized unilateral first critical field has strictly positive gap at the screw. Consequently $\sigma(k,s)$ is strictly increasing for finite $k\ge0$, and
$$s_0<\sigma(k,s)<\sigma_H(s)<s_C,\qquad \lim_{k\to\infty}\sigma(k,s)=\sigma_H(s). \tag{A2}$$
Here $\sigma_H$ is the true hard unilateral ceiling. Every target $s_0<\sigma<\sigma_H(s)$ has a unique finite positive stiffness, and no finite stiffness attains $\sigma_H(s)$.

Proof. Stage 2 proves existence, convergence and $s_0<\sigma(k,s)\le\sigma_H(s)<s_C$. At the finite critical stress, the reduced quadratic form $Q=S_\sigma+k\delta_s^*\delta_s$ is nonnegative on the cone and zero at a minimizing gap $g$. Since $e$ is admissible, testing $g+\varepsilon e$, $\varepsilon>0$, gives
$$
0\le Q[g,e]=S_0\langle g,e\rangle+k g(s)e(s).
$$
The gap cannot vanish identically below $s_C$, so $\langle g,e\rangle>0$. Thus
$$F=k g(s)\ge -S_0\langle g,e\rangle/e(s)>0. \tag{A3}$$
If $k_2>k_1$, the minimizer at $k_2$ is a strictly lower Rayleigh trial at $k_1$ because its connector observation is nonzero. Strict increase and the limit prove (A2). Continuity follows from concavity (including at zero by the free trial), yielding uniqueness of inverse stiffness. Equivalently the cost at or above the hard endpoint is infinite, even when the hard constraint itself is stable at equality.

A further lower bound on the approach to saturation follows without postulating a finite hard multiplier. At $\sigma_H$, take any hard critical field $w^*$ and its gap $g^*$, and reconstruct the field for gap $e$ by the exact common-field minimizer at the same stress, denoted $T e$. Use $w^*+\delta T e$ with $\delta>0$. The quadratic form at $\sigma_H$ on this trial is $2\delta S_0\langle g^*,e\rangle+\delta^2(S_0+k e(s)^2)$. Set $\delta=-S_0\langle g^*,e\rangle/(k e(s)^2)$. Dividing by the geometric norm $G_{\rm tot}$ gives
$$
\liminf_{k\to\infty} k(\sigma_H-\sigma(k,s))\ge
\frac{(S_0(\sigma_H)\langle g^*,e\rangle)^2}{e(s)^2 G_{\rm tot}[w^*]}>0. \tag{A4}
$$
This is a lower bound on the deficit, not a universal inverse-stiffness asymptotic or upper bound.

## 2. Explicit inactive-contact interval

The existence argument of Stage 2 can be made quantitative. Let $q=\pi/L$, $c_0=1-\nu^2$, $D_i=Et_i^3/[12c_0]$, and $\Phi$ and $J_1$ as in Stage 2. A lower bound on the next free level of plate 1 is
$$
\ell_1=\frac{D_1}{t_1}\min\{4c_0 q^2,\ c_0q^2+2(1-\nu)(\pi/b)^2\}. \tag{A5}
$$
For $m\ge2$ use the completed-square bound of Stage 1. For the second transverse eigenvalue in $m=1$, min-max with the codimension-one subspace of zero transverse mean and the Neumann Poincare inequality gives the second expression. Set $\ell_2=\sigma_2^0$, and choose any $\bar\sigma$ strictly between $s_0$ and $\min(\ell_1,\ell_2)$ if this interval is nonempty. If the elementary lower bound is insufficient, use any proven larger lower bound on the next free level.

Let $\ell=\min(1,q_m b)$. On a scaled transverse interval of length at least $\ell$, choose a subinterval of length $\ell$ containing the observation point. The fundamental theorem and averaging give $|f(z)|\le \ell^{-1/2}\|f\|_2+\ell^{1/2}\|f'\|_2$. The zero-stress bending form after scaling is at least $D_i q_m^3 c_0\int(|f|^2+|f'|^2)$. Therefore its point inverse kernel has absolute value at most $2\max(1,1/(q_m b))/(D_i c_0 q_m^3)$, using Cauchy–Schwarz for off-diagonal entries. The same bound holds for the zero-stress inverse restricted to the complement of the first plate-1 mode. At $\sigma\le\bar\sigma$, on the stable complements the resolvent is bounded in form order by its zero-stress inverse times $(1-\bar\sigma/\ell_i)^{-1}$; apply Cauchy–Schwarz again for off-diagonal entries. The restriction uses the common L2 transverse eigenbasis for each longitudinal mode.

For $R_f=G_1^{reg}+G_2$ in the notation of Stage 2, the complete derivative bound is
$$
\|\partial_x R_f\|_\infty\le M=
\frac4{L c_0}\left[\frac1{D_1(1-\bar\sigma/\ell_1)}+
\frac1{D_2(1-\bar\sigma/\ell_2)}\right]
\left[(L/\pi)^2\zeta(2)+\frac{(L/\pi)^3}{b}\zeta(3)\right]. \tag{A6}
$$
Here max$(1,z)\le1+z$ was used to sum the sine series; the result covers all interior source sites. With the allowed rectangle $P$ of Stage 2 let $y_b=b/2-\epsilon_y$, $A_{\max}=\Phi(y_b)^2/J_1$. Define
$$
k_{\rm safe}=\min\left\{\frac{\bar\sigma-s_0}{A_{\max}},\
\frac{2\Phi(0)}{L M\Phi(y_b)}\right\}. \tag{A7}
$$
For every site in $P$ and $0<k<k_{\rm safe}$, the bilateral ground is below $\bar\sigma$ by the free-mode trial. It is the first pole branch, and $F/A=k\phi(s)/(1+k\mathcal R)\le k\Phi(y_b)$, since the regular complementary diagonal $\mathcal R>0$. From zero end values of $R_f$ and $\sin(\pi x/L)\ge2\min(x,L-x)/L$,
$$
g(x,y)/A\ge [2\Phi(0)/L-k\Phi(y_b)M]\min(x,L-x)>0. \tag{A8}
$$
Thus the bilateral scalar equation and full fields are exactly the unilateral solution on this explicit interval. The endpoint is sufficient, not the exact first-contact stiffness. For the reference $1000\times150$ mm, $t_1=1,t_2=2$ mm, $E=200000$ MPa, $\nu=.3$, both clearances 5 mm: $\ell_1=0.657973626739$, $\ell_2=0.659605230310$, $\bar\sigma=0.411437467158$ MPa, $M=0.306200541963$, the two terms in (A7) are $0.180920728959$ and $0.006486076611$ N/mm. Values are floating-point evaluations of rigorous formulas, not interval-rounded certificates. In particular the earlier table's first three positive stiffnesses (through .005) are inside the analytical sufficient interval with a substantial margin; .01 is not certified by this bound.

## 3. Quantitative placement criterion on the inactive branch

The weak-stiffness proof can be turned into a target-stress certificate. On $s_0<\sigma\le\bar\sigma$ let $d=\sigma-s_0$ and $R(\sigma,x,y)=\mathcal R$ of Stage 2. The inverse price on the inactive branch is $d/(\mathcal A-dR)$, so for fixed target the best site maximizes $\mathcal A-dR$ wherever the bilateral first-branch root is finite and admissible. Define
$$
c_x=\frac{4\Phi(0)^2}{J_1 L^2},\qquad
c_y=\frac{\Phi(y_b)^2-\Phi(0)^2}{J_1 y_b}.
$$
Then $\mathcal A_{\max}-\mathcal A(x,y)\ge c_x(x-L/2)^2+c_y(y_b-|y|)$. This uses the cosine bound and convexity of $\Phi^2$ on $[0,y_b]$. Symmetry of the regular diagonal in both coordinates gives
$$
|R(\sigma,L/2,y_b)-R(\sigma,x,y)|\le \tfrac12 M_{xx}(x-L/2)^2+M_y(y_b-|y|),
$$
where $M_{xx}=\sup|\partial_{xx}R|$, $M_y=\sup|\partial_yR|$ over the compact site/stress set. The derivatives here are of the diagonal with both arguments moving, not field derivatives at a point load. The smooth local translation-invariant singular part cancels on the diagonal; the interior regular remainder is smooth in site and stress after pole subtraction. Thus these constants are finite. If
$$d\,\max\{M_{xx}/(2c_x),M_y/c_y\}<1, \tag{A9}$$
the two sites $(L/2,\pm y_b)$ uniquely maximize the denominator on $P$. If the target is small enough that *all* site prices lie below (A7), this proves exact global unilateral optimality. An explicit sufficient common target check is $d<\min_{s\in P}[\sigma(k_{\rm safe}/2,s)-s_0]$ using the exact bilateral root, or its lower bound from (O3), replacing $\mathcal A$ by its minimum and $R$ by its maximum on the interval. For fixed stiffness one may instead use $d\le k A_{\max}$ together with (A7) and (A9), comparing sites at the winning target. This is an exact derivative-bound criterion; numerical certified values of $M_{xx},M_y$ have not been established here. No claim that these sites stay optimal for all stiffnesses.

## 4. Exact solution with active contact: one negative mode

At a fixed target $\sigma<s_C$ away from the first free pole and below the next free stress, $S_0<0$ and all other $S_\alpha>0$. This range includes the entire interval $(s_0,s_C)$ for the reference example by (A5). Define the positive-complement Hilbert norm $\|h\|_+^2=\sum_{\alpha\ne0}S_\alpha h_\alpha^2$, and its evaluation kernel
$$R_+(s,t)=\sum_{\alpha\ne0}e_\alpha(s)e_\alpha(t)/S_\alpha.$$
This is the inverse reduced-gap form restricted to the complement, not the regular pole-subtracted kernel of Stage 2. It is bounded and continuous by ellipticity and compact H2 embedding. Since $e>0$, every nonzero admissible gap can be normalized $\langle g,e\rangle=1$, giving $g=e+h$. A zero gap belongs to the stable common-field sector. For finite $k$ let $r=R_+(s,s)>0$ and
$$
c_k=\frac{k e(s)^2}{1+kr},\quad h_b(t)=-\frac{k e(s)}{1+kr}R_+(t,s),\quad
P_k(t,u)=R_+(t,u)-\frac{kR_+(t,s)R_+(s,u)}{1+kr}. \tag{A10}
$$
At $k=\infty$ substitute $k/(1+kr)=1/r$; the kernel becomes the positive norm inverse on $h(s)=0$. In both cases put $g_b=e+h_b$. Completing the square in the complement gives exactly
$$C_k=c_k+\min_{g_b+v\ge0}\|v\|_k^2,\quad
\|v\|_k^2=\|v\|_+^2+kv(s)^2 \tag{A11}$$
with the hard interpretation $v(s)=0$, norm $\|\cdot\|_+$. Then the target is stable iff $S_0+C_k\ge0$. The feasible set is nonempty (for the hard case choose a smooth nonnegative field vanishing near $s$, normalized against $e$), convex and closed; the minimizer is unique. The critical value and field are specified by the root $S_0+C_k=0$ and the exact reconstruction (O8). Strict decrease of the minimized form in stress follows from (A1) and the fixed first coefficient; on any compact stress interval the first term alone gives a strict decrease. Together with (A2) this characterizes the unique root for every $k>0$ including the hard case within the one-negative-mode interval. If a critical stress lies outside that interval use §6.

**Exact dual and algebraic contact recovery.** Choose nested finite dense sets $T_j$ of points in the closed domain, including the free edges; the prescribed ends can be omitted. For each set define $P_j=(P_k(t_i,t_l))$, $b_j=(g_b(t_i))$. The finite inequality problem has the exact dual
$$
D_j=\max_{p\ge0}\{-2b_j^T p-p^T P_j p\}. \tag{A12}
$$
It is the projection onto a nonempty intersection of finitely many closed half-spaces in the Hilbert complement. The normal cone of a polyhedron yields the multiplier even when Slater fails. For an active set $I$ solve $P_{II}p_I=-b_I$, with $p_I\ge0$, $p_{I^c}=0$, $b+Pp\ge0$. Enumerate all subsets; use the Moore–Penrose inverse plus the nullspace when singular and check feasibility. The value is $-b^Tp$ at any such solution, and the field is $g_j=g_b+\sum_i p_iP_k(\cdot,t_i)$. Different multipliers yield the same unique field. Therefore
$$
C_k=c_k+\lim_{j\to\infty}D_j,\qquad
g=g_b+\lim_{j\to\infty}\sum_i p_i^{(j)}P_k(\cdot,t_i). \tag{A13}
$$
The limits are monotonically increasing in value and strong in the complement norm for the fields. Proof: the projections onto the nested sets have bounded norm, subsequences converge weakly and uniformly in the physical domain, and every limit obeys all dense constraints hence the whole cone. Lower semicontinuity identifies the unique projection; convergence of norms yields strong convergence. The result is independent of the chosen dense sequence, and is an exact convergent expression in the Green kernel and finite algebraic inverses, not a finite elementary formula for the unknown contact boundary.

At a finite-k critical root, the reaction is recovered in the distributional sense as $p=S_\sigma g+k g(s)\delta_s$; positivity on nonnegative admissible tests follows from the cone first variation, and $p(g)=0$. Locally inside the domain a positive distribution is a Radon measure. The finite multipliers of (A12) converge to this reaction against smooth compactly supported tests: the residual in the full space equals the nodal reaction plus the carrier multiplier, and the latter is $S_0+c_k+D_j$ by pairing with $g_j$; it tends to zero at the critical root. In the hard case the signed reaction at the pinned site must be separated; no finite global hard multiplier or contact-density regularity is claimed. Away from the pin the hard first variation defines a positive distribution on compactly supported tests, supported where the gap is zero. The reconstruction of both fields always uses (O8).

## 5. Exact contact onset test and hard-ceiling bounds

In the rank-one interval the bilateral gap $g_b$ is known explicitly from (A10). At its bilateral critical root, equality with the unilateral critical stress holds **if and only if** $g_b\ge0$ everywhere, because the bilateral zero eigenspace is one-dimensional and the normalized gap has positive first coefficient. Equivalently $D_j=0$ for every $j$ in (A12). This tests the entire domain, not just bolt opening. The first loss of admissibility is characterized by the infimum of the positive stiffnesses for which the normalized bilateral gap takes a negative value (if none, use infinity). This definition does not assume a unique contact transition or monotonicity of the gap. At the boundary of that set the gap may still be nonnegative; zero gap alone does not imply nonzero pressure.

At a hard bilateral root, $g_b(s)=0$. If its interior gradient is nonzero at the pin, it changes sign, and the unilateral hard ceiling is strictly greater than the bilateral one (compactness and simplicity). For sufficiently large finite stiffness the same sign change persists by uniform convergence of the bilateral first eigenfields to the hard one; hence the unilateral branch must have departed. The hard Green point singularity is of type $r^2\log r$, so first derivatives at an interior point exist. This is a useful conditional diagnostic, not a universal contact-onset classification.

An independent explicit upper bound for the true hard ceiling is obtained with admissible trials $(w_1,w_2)=(A\phi+B h,A\phi)$, $A,B\ge0$, with $h\ge0$, $h(s)=0$, e.g.
$$h_x=\phi(x,y)(x-x_0)^2/L^2,\qquad h_y=\phi(x,y)(y-y_0)^2/b^2.$$
Let $G(u,v)=\int u_xv_x$ and $B(u,v)$ be the bending form without $D$. Set
$$M_{11}=(t_1+t_2)G(\phi,\phi),\ M_{12}=t_1G(\phi,h),\ M_{22}=t_1G(h,h),$$
$$K_{11}=s_C M_{11},\quad K_{12}=s_0 M_{12},\quad K_{22}=D_1B(h,h).$$
The smaller generalized eigenvalue
$$U_h=\frac{T-\sqrt{T^2-4\det M\det K}}{2\det M},\quad
T=K_{11}M_{22}+K_{22}M_{11}-2K_{12}M_{12} \tag{A14}$$
satisfies $s_0<U_h<s_C$. At $s_0$ the trial form is positive definite; at $s_C$ its determinant is negative because $M_{12}=t_1 q_1^2\int\phi h>0$. At the first root the off-diagonal of $K-\sigma M$ is negative and both diagonal terms positive; its nullvector has entries of the same sign, so the trial is cone-admissible. Thus $\sigma_H^{bil}\le\sigma_H\le\min(U_{h_x},U_{h_y})<s_C$. All integrals in (A14) are separable and elementary (polynomials, sinusoids, hyperbolic functions). They are bounds, not a numerical solution of the true hard obstacle.

Reference checks (MPa, 4000 harmonics for the bilateral root, approximate floating point):
| site | bilateral hard root | $U_{h_x}$ | $U_{h_y}$ |
|---|---:|---:|---:|
| (500,0) | .489741011748 | .493372627737 | .494687392666 |
| (500,70) | .479527163665 | .493372627737 | .494502230886 |
| (250,70) | .392414093139 | .486508623668 | .494502230886 |

The full compatibility ceiling is .494703922732 MPa. The bilateral near-edge site has lower hard stress than the center, reversing the small-k bilateral ranking, but these bounds overlap for the unilateral model, so the actual unilateral site ranking is unresolved. The first derivatives of the hard gap per unit normal force were checked numerically: for (500,70), approximately $(0,-.00557186)$; for (250,70), $(.00567219,-.00485467)$; center derivatives vanish by symmetry. These floating-point derivative diagnostics suggest loss of contact admissibility at the off-center sites; they are not certified derivative enclosures. No active-contact hard numerical root is claimed.

## 6. General geometry: any finite number of negative directions

When additional free levels cross the target, a one-carrier convex reduction alone is not sufficient. The following construction handles any stress $\sigma<s_C$, including free poles, and all finite or hard normal stiffnesses.

Choose a finite spectral set $J$ containing all indices with $S_\alpha\le0$ (plus the first mode if necessary). The remaining complement is positive and coercive, since $S_\alpha$ is asymptotic to $D_1D_2\mu_\alpha/(D_1+D_2)$ at high frequencies uniformly on compact stress intervals. Split $g=\sum_{J}a_\alpha e_\alpha+h$, $h$ in the positive complement. At a finite contact test set $T_j$, all observations (including the spring site) depend only on $a$ and on the projection of $h$ onto the span of the complementary Riesz representers at those points. Orthogonal residuals add strictly positive energy and cannot change any observation. Use a Gram matrix of their kernel to obtain an orthonormal basis of that finite span (omit zero eigenvalues). The exact relaxed quadratic form in these coordinates is
$$ a^T\operatorname{diag}(S_\alpha) a+\|z\|^2+k(\ell_s^T(a,z))^2,\quad
\ell_t^T(a,z)\ge0\quad(t\in T_j). \tag{A15}$$
For hard stiffness replace the last energy term by $\ell_s^T(a,z)=0$. Test nonnegativity on this finite polyhedral cone as follows: intersect each of its faces with the Euclidean unit sphere in its linear span. Any negative global minimum occurs on the relative interior of a face and is a negative eigenvalue of the quadratic matrix restricted to that face span with an eigenvector in the face. Enumerate faces, solve restricted real symmetric eigenproblems, test whether their negative eigenspaces intersect the relevant face (linear feasibility with a nonzero coordinate normalization). Thus each test is a finite algebraic operation on analytical kernel entries. All nonnegative forms pass; any negative eigenvector in a face witnesses failure. This does not assume simple eigenvalues. An empty face sphere is ignored.

The relaxed critical stresses $\sigma_j(k,s)$ can equivalently be defined by the original two-field Rayleigh minimum with $g(t)\ge0$ at the finite nodes only (and the same hard point equality if applicable); common-field elimination proves the same target test below $s_C$. They are nondecreasing in $j$ and bounded above by the true critical stress. The original normalized minimizers have uniformly bounded H2 norm because elastic work is coercive and connector work nonnegative. Weak H2, strong H1 and uniform convergence yield a normalized limit satisfying all point inequalities and hence all contact inequalities. Therefore $\sigma_j\uparrow\sigma$. A finite relaxed failure is not an actual instability certificate until a cone-admissible trial is constructed; a finite relaxed stability test is sufficient for actual stability. For target tests at strict distance from the actual critical stress the monotone limiting decision separates the signs. Equality needs the limit; no finite termination assertion is made.

## 7. Exact optimization over site (all stiffnesses)

For finite $k$, continuity of $\sigma(k,s)$ follows from uniform H2 bounds on normalized minimizers and the bounded Hölder modulus of evaluation: $|\sigma(k,s)-\sigma(k,t)|\le C k|s-t|^\alpha$ for any fixed $0<\alpha<1$ on the compact rectangle, with a geometry-dependent $C$. For hard stiffness the liminf under site movement follows from compactness; for the reverse bound transport any hard trial by a smooth local diffeomorphism mapping one nearby site to the other, identical near the domain boundary and converging to the identity in $C^2$. It preserves nonnegativity and both end traces, and the energy/normalization converge. Hence $\sigma_H(s)$ is continuous. The same compactness argument for relaxed contact nodes, allowing varying $s_j$, gives uniform convergence $\sigma_j(k,s)\to\sigma(k,s)$ on $P$, for fixed finite or hard stiffness. If uniform convergence failed, take a convergent sequence of sites, normalized relaxed minimizers and use the dense constraints to contradict continuity of the true minimum.

For nested site grids $P_j$ with mesh tending to zero the exact all-stiffness design value is consequently
$$
\sigma_{\rm best}(k)=\lim_{j\to\infty}\max_{s\in P_j}\sigma_j(k,s),\quad
\sigma_{H,\rm best}=\lim_{j\to\infty}\max_{s\in P_j}\sigma_j(\infty,s). \tag{A16}
$$
Any cluster point of maximizing sites is a true optimizer; the full optimizer set is recovered by allowing near-maximizing sites with tolerances dominating the relaxation and grid errors, or by the zero set of $\sigma_{\rm best}-\sigma(k,\cdot)$. For each target below the best hard ceiling, the minimum finite stiffness is the unique root of $\sigma_{\rm best}(k)=\sigma$ (strict increase follows by comparing at a maximizing site for the smaller k; convergence to the best hard value follows using a hard maximizing site). Above or at that ceiling no finite stiffness suffices by compactness and (A2). This gives an exact convergent analytical-algebraic characterization of all design variables for every geometry, not explicit coordinates in elementary functions for general k. It is substantially stronger than a formal infinite-dimensional inverse quotient: each finite step uses finite face eigenproblems, with proven recovery of the true continuum value and sites. No finite contact topology or finite stopping tolerance with certified rate has been proved in the general active regime.

## 8. Status

Closed formula: strict no-saturation theorem, explicit inactive-contact stiffness bound, two-dimensional hard upper bound. Exact spectral/algebraic solution: active contact and fields, all-stiffness site optimization and inverse design, including more than one negative direction, with convergence proof. Still unresolved: explicit contact-transition curves and closed elementary hard values/optimal coordinates for arbitrary geometry, numerical certified derivatives for the sharp placement interval, quantified active-set convergence, and independent physical validation. See [Stage 4](04_ONE_CONNECTOR_SHEAR.md) for the membrane/shear extension.

### Additional single-contact-point analytical bounds

For one sample point $t\ne s$, (A12) has the elementary value $D=\min(b,0)^2/P_k(t,t)$ whenever $P_k(t,t)>0$, with multiplier $p=\max(-b,0)/P_k(t,t)$. This is a genuine continuum relaxation (only one contact inequality is retained), so its exact critical root is a lower bound to the true unilateral root. In the hard reference example the following approximate roots were evaluated with 1000 harmonics:
| pin s | contact test t | relaxed hard root MPa |
|---|---|---:|
| (500,70) | (500,75) | .487022989532 |
| (250,70) | (200,75) | .412269219918 |
| (250,70) | (200,70) | .410456027431 |
| (500,0) | (500,75) | .489741018167 |

The near-edge hard bilateral prediction is .47952717 MPa; enforcing even one free-edge contact inequality raises the relaxed hard prediction to .48702299 MPa. This demonstrates why a determinant without contact cannot generally be used as a hard normal design law. The values are floating-point checks, not interval enclosures. At pin (500,70), the finite bilateral root at k=100 N/mm is approximately .479240938037 MPa, with opening per unit force at (500,75) equal to -.0179489565 mm/N, indicating nonadmissibility. The same point gives positive opening at k=10, but that does not certify the whole gap there. The analytic sufficient inactive interval in (A7) is unaffected. The exact first contact threshold is still not numerically bracketed with a certified upper endpoint.

### Explicit truncation control and reference loss of admissibility

For any fixed $\sigma\in[0,s_C]$ and truncation after $M$ longitudinal harmonics, suppose $\lambda_{i,M+1}=(D_i/t_i)c_0 q_{M+1}^2>s_C$ for both plates. The proof of (A6) bounds every omitted observation pair, without pole subtraction because the omitted modes are stable. Integral tests for $\sum_{m>M}m^{-3}$ and $\sum_{m>M}m^{-4}$ give the uniform bound
$$
|H_{\rm full}(u,v;\sigma)-H_M(u,v;\sigma)|\le
T_M=\frac{4}{L c_0}(L/\pi)^3\left(\frac1{2M^2}+\frac{L}{3b\pi M^3}\right)
\sum_{i=1}^2\frac1{D_i(1-s_C/\lambda_{i,M+1})}. \tag{A17}
$$
Here $H_{\rm full}=G_1+G_2$ denotes the two-point kernel. This also controls the omitted part of the pole-removed kernel. For the reference at $M=4000$, $T_M\simeq2.7221861\,10^{-7}$ mm/N.

On an interval $[\sigma_-,\sigma_+]$ with no free poles, $H_{\rm full}(\sigma_+)-H_{\rm full}(\sigma_-)$ is positive semidefinite: each spectral denominator contributes a positive difference (or integrate the positive resolvent derivative). Hence for any intermediate stress the variation of its off-diagonal entry is at most the square root of the product of its full diagonal increments. Bound each increment by its truncated difference plus $2T_M$. This controls the gap sign without assuming its monotonicity.

Using $k=36$ N/mm, pin $s=(500,70)$ and test point $t=(500,75)$, the bilateral root is bracketed, subject to rounding of the finite-series arithmetic, by
$$[.47873025387437,.47873225387437]\ {\rm MPa}.$$
At these endpoints the computed secular residuals are -.00125436322 and +.00125436835, versus the truncation allowance $kT_M<.000009800$. The computed off-diagonal at the lower endpoint is .00011641003 mm/N. The two truncated diagonal increments are .00006968699 and .00006984323 mm/N. Subtracting the bound on variation and $T_M$ leaves a positive off-diagonal margin about .0000458283 mm/N. Thus the evaluated bilateral field has negative gap at the test point; the sign is robust to the analytical truncation estimate, although finite-sum arithmetic has not been enclosed by directed rounding. This improves the numerical upper diagnostic for the first loss of admissibility from 100 to 36 N/mm. It is not the exact onset (earlier negative-gap regions have not been excluded). The lower sufficient analytical bound is still (A7).

For the three bilateral hard roots in §5, the numerical centers plus/minus $10^{-6}$ MPa give residual magnitudes exceeding $2.27\,10^{-5}$ mm/N, also well above $T_M$. This establishes the size of the truncation margins independently of the empirical 1000/4000 comparison. No interval-arithmetic certification of finite matrix solves is claimed. The true unilateral hard root still requires the contact correction in (A13).
