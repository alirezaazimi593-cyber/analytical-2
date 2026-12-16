# Stage 22 — Optimal placement by a common-mode compliance margin

[Stage 21](21_STRICT_REFLECTION_PLACEMENT.md) · [Stage 20](20_STATIONARY_AND_HARD_PLACEMENT.md) · [Kinematics](04_ONE_CONNECTOR_SHEAR.md)

## 1. Reference result

Use the Stage 21 fully overlapping plates, $L=1000$, $b=150$, $t_1=1$, $t_2=2$ mm, $E=200000$ MPa, $\nu=0.3$, free longitudinal edges, simply supported ends, axial in-plane restraint at the hinge, free roller, 5 mm clearances and a $4\times4$ mm shear patch. The origin for $x$ is the hinge and $y=0$ is the width centre. The load parameter is common prescribed compressive stress. This is a linearized critical stress.

For **one** bolt with $k_n\ge10^5$, $k_{sx}\ge5\cdot10^5$ N/mm, either or both possibly infinite, every global maximizer satisfies

$$
\boxed{191<x_*<392,\quad \lvert y_*\rvert<66,\qquad
0.523<\sigma_*<0.590\ {\rm MPa}.}\tag{O1}
$$

| Transverse position in mm | Necessary longitudinal position in mm |
|---|---|
| $0\le \lvert y_*\rvert<60$ | $191<x_*<392$ |
| $60\le \lvert y_*\rvert<65$ | $240<x_*<320$ |
| $65\le \lvert y_*\rvert<66$ | $265<x_*<295$ |

These strict outer bounds use the earlier M7 witness at $(325,0)$ and N8 exclusions. Section 5 supplies the additional certificates. The witness is feasible, with no optimality claim. Transverse reflection gives paired optima if $y_*\ne0$. Different stiffness pairs can enter the placement law separately.

## 2. A negative direction with identically zero gap

Let $a=B-\sigma G$ be free bending target work in bilinear notation and $g=w_1-w_2\ge0$ the pointwise opening. The bolt contribution before membrane elimination is

$$k_ng(s)^2+\sum_{j=x,y} k_{sj}
\left(\overline{u_{1j}-u_{2j}}+\ell_j(W)\right)^2,\quad
\ell_j(W)=\tfrac12\overline{t_1\partial_jw_1+t_2\partial_jw_2}.$$

Bars average over the patch. A free relative transverse translation cancels the sole transverse average even for a hard transverse tie. The axial membrane compliance $M_x>0$ of Stage 4 gives $\ell=\ell_x$, $\kappa=1/(M_x+1/k_{sx})$. At zero axial stiffness use $\kappa=0$. A hard normal tie imposes $g(s)=0$. These conventions retain contact everywhere and avoid point slope evaluation.

Take $\sigma_C<\sigma<\sigma_{\rm next}$, where $\sigma_C$ is the first common-field stress and the free negative index is one. Let $c=(\phi,\phi)$ be the common first carrier scaled to $G(c,c)=1$. Thus $a(c,c)=-d$, $d=\sigma-\sigma_C>0$. Define

$$H=\{h:a(c,h)=0\},\quad W=t c+h,\quad t=-a(c,W)/d.$$

This is target-work orthogonality. Geometric orthogonality would generally leave a mixed term. To verify coercivity write $c=\gamma e+v$ in the Stage 20 free splitting, $a(e,e)=-\delta<0$, positive complement form $A$. For $h=\beta e+z\in H$, $\delta\gamma\beta=A(v,z)$, so

$$a(h,h)\ge \frac{d}{\delta\gamma^2} A(z,z).$$

This controls the full bending norm since $\beta$ is bounded by the complementary norm. On $H$ put $P(h,h)=a(h,h)+k_ng_h(s)^2$. For hard normal restrict $H$ to the kernel of that observation and omit its penalty. Write $K=\{h\in H:g_h\ge0\}$ with this restriction understood. Crucially, $K$ is the **same cone for every real amplitude** $t$ since $g_c=0$ everywhere. The exact work becomes

$$-dt^2+P(h,h)+\kappa(t b_s+\ell(h))^2,\qquad b_s=\ell(c). \tag{O2}$$

## 3. Closed elimination of shear, including the active field

Let $r=P^{-1}\ell^*$ on this space. For $\eta=\pm1$ set

$$p_\eta=\Pi^P_K(\eta r),\quad H_\eta=P(p_\eta,p_\eta),\qquad H_w=\max(H_+,H_-).$$

The cone projection inequality gives $\eta\ell(h)\le P(p_\eta,h)$ on $K$ with equality at $p_\eta$. In particular $\eta\ell(p_\eta)=H_\eta$. For $tb_s\ne0$ take $\eta=-{\rm sign}(tb_s)$. The exact minimizing correction and minimized work are

$$
\boxed{h_t=\frac{|tb_s|}{M_x+1/k_{sx}+H_\eta}\,p_\eta,\qquad
Q_t=t^2\left[\frac{b_s^2}{M_x+1/k_{sx}+H_\eta}-d\right].}\tag{O3}
$$

Indeed $h_t$ belongs to the cone, and the half-gradient at it applied to $h-h_t$ equals the nonnegative factor $|tb_s|/(M_x+1/k_{sx}+H_\eta)$ times $P(p_\eta,h)-\eta\ell(h)$. Strict convexity gives uniqueness. At $tb_s=0$ the correction is zero. At zero shear use the limit. The minimizing axial force in the positive slip convention is $tb_s/(M_x+1/k_{sx}+H_\eta)$, and the finite normal spring force magnitude is $k_n g_{h_t}(s)$. Hard normal reactions need not be finite.

For a fixed target, site, sign and normal stiffness **one projection suffices for all positive axial spring stiffnesses**. The zero set of the minimizing gap on that section is independent of shear stiffness when $tb_s\ne0$. This invariance need not persist when the critical stress changes. Both signs matter. If $r$ or $-r$ is feasible, $H_w=P(r,r)$ and the bilateral calculation gives the exact threshold. Otherwise closedness and orthogonal cone decomposition give $H_w<P(r,r)$.

## 4. Inverse design and location

Define a site compliance margin in mm/N with the physical normalization above,

$$D(s,\sigma;k_n)=b_s^2/d-M_x(s)-H_w(s,\sigma;k_n).$$

For positive axial stiffness the following are equivalent by (O3) and coercivity at $t=0$:

$$\boxed{\lambda(s)\ge\sigma\ \Longleftrightarrow\
D(s,\sigma;k_n)\ge 1/k_{sx}.}\tag{O4}$$

Equality gives a nonzero critical field from (O3) with the worse sign. Strict inequality yields strict stability by attainment of the normalized minimum. The least physical axial stiffness is $1/D$ for $D>0$, hard shear alone for $D=0$, and unattainable for $D<0$. A mid-length site has $b_s=0$ and fails every above-ceiling target. Increasing normal stiffness can only decrease each $H_\eta$, since it equals the supremum of $2\eta\ell(h)-P(h,h)$ on the cone. At hard normal the same limit follows by boundedness, weak compactness and point continuity.

Let $S$ be the closed union of the three rectangles in O1 including reflected strips and their endpoints. Within the stated stiffness range the optimal stress is the **unique** root in $(.523,.590)$ of

$$\max_{s\in S}D(s,\sigma_*;k_n)=1/k_{sx},\qquad
\boxed{S_*=\{s\in S:D(s,\sigma_*;k_n)=1/k_{sx}\}.}\tag{O5}$$

For existence of the maximum at fixed target one can transport the moving patch and normal point as in Stage 20. After pullback restore membership in the moving target-orthogonal space by subtracting a multiple of the transported common carrier. This bounded isomorphism preserves all gap constraints, and varies continuously locally. More explicitly for a map $T$ transporting fields, use $h\mapsto T h-c\,a(c,T h)/a(c,c)$. It is a small perturbation of an isomorphism in transported coordinates since $T^{-1}c\to c$ in bending norm and pulled-back forms converge in operator norm. In those coordinates its inverse on the new section adds a multiple of $T^{-1}c$ to restore old orthogonality. Both changes leave gaps unchanged up to transport. Uniform local coercivity then gives continuity of the projected values by comparing their maxima on a common bounded ball. At stresses below the optimum the best site gives strict excess in O4, at the optimum equality, and above it every site gives a strict deficit. This proves uniqueness of the stress root without assuming unique coordinates or a smooth active set.

### Explicit finite-face formula

On the target-orthogonal space before adding the normal term let $R=a|_H^{-1}$ denote the inverse of the restricted form, $u(h)=g_h(s)$. Use

$$R_n=R-Ru^*(1/k_n+uRu^*)^{-1}uR$$

with the zero-stiffness limit $R$ and the hard limit $1/k_n=0$. The denominator at hard normal is positive since subtracting a multiple of $c$ leaves any smooth test gap unchanged. For finite contact tests $Lh=(g_h(z_i))$, set $F=LR_nL^*$, $v=\eta LR_n\ell^*$, $H_0=\ell R_n\ell^*$. Select a face $I$ with $F_{II}q_I=-v_I$, $q_I\ge0$, $q_{I^c}=0$, $v+Fq\ge0$. Then

$$p_{\eta,j}=\eta R_n\ell^*+R_n L^* q,\quad
H_{\eta,j}=H_0-q_I^T F_{II}q_I.\tag{O6}$$

These follow by stationarity and complementary slackness. Dependent rows may be removed by taking an independent conic representation of the same active normal, including the empty face for a feasible free response. For nested dense tests $H_{\eta,j}\downarrow H_\eta$: bounded optimizers have weak cluster points satisfying all tests by continuity of gaps, and the maximized concave functional is weakly upper semicontinuous. Thus O6 gives lower bounds on $D$; a failed finite-face test alone cannot exclude a site. Feasible primal fields give the opposite bound. O3–O4 are closed scalar formulas once the two shear-independent responses are known. O5–O6 remain a continuum characterization and a convergent evaluation, not elementary coordinates.

## 5. Reproducible outer bounds

For a trial at $s=(x,y)$ write $\theta=\pi X/L$, $z=\cos\theta$, $c_x=\cos(\pi x/L)$. Use the Stage 21 positive first transverse profile $\Phi(Y)$ normalized by its maximum and the gap

$$g(X,Y)=\Phi(Y)\sin\theta\,(z-c_x)^2
\sum_{j=0}^{14} w_j {14\choose j}
\left(\frac{1+z}{2}\right)^j\left(\frac{1-z}{2}\right)^{14-j},\qquad w_j\ge0.$$

This gap vanishes at the bolt and satisfies contact on the entire plate. Its sine expansion ends at harmonic 17. Write $g_m$ for its longitudinal coefficients, $q=\pi/L$, $l_m=\sin(2mq)\cos(mqx)/2$ for the 4 mm patch in mm units, and use $J,T_m$ from the Stage 21 roller trial. Set

$$A_m=m^2(T_m-\sigma),\quad B_m=2m^2(4T_m-\sigma),\quad C_m=A_m+B_m.$$

In the trial, the thick amplitude is $v_m$ and the thin amplitude $v_m+g_m$. Fix $v_1=\epsilon=\pm1$. Completing squares in $v_m$ for $2\le m\le40$ shifts each by $A_mg_m/C_m$ and gives the following upper bound on the minimized trial work divided by $J$:

$$
C_1+2\epsilon A_1g_1+A_1g_1^2+
\sum_{m=2}^{40}\frac{A_m B_m}{C_m}g_m^2+
\frac{\left[1.5\epsilon l_1+g_1l_1/2+
\sum_{m=2}^{40}(B_m-2A_m)g_ml_m/(2C_m)\right]^2}
{J M_L+\sum_{m=2}^{40}2.25 l_m^2/C_m}.
\tag{O7}
$$

The shear denominator follows by minimizing a diagonal positive quadratic plus one squared linear form. The exact first denominator term is $J(M_x+1/k_{sx})/\overline\Phi^2$. Replacing it by $JM_L$ increases the upper trial work, using the earlier M8/N7 lower bound for $x\ge100$, $|y|\ge y_a$,

$$M_L=7.5\cdot10^{-6}(0.91)\big[(x-2/3)(1/150+12 y_a^2/150^3)+0.53\big].$$

A strictly negative upper value excludes the target even with both ties hard. No assumption on the actual buckling shape follows from this finite trial. The positive $C_m$ checks for $m\ge2$ and the free second-level checks are repeated for each target.

| Target MPa | Minimum absolute y in mm | Closed x intervals in mm with strictly negative upper work |
|---|---:|---|
| 0.523 | 0 | [180,191], [392,395] |
| 0.523 | 66 | [191,392] |
| 0.523 | 60 | [191,240], [320,325] |
| 0.523 | 65 | [240,265], [295,320] |
| 0.590 | 0 | [191,392] |

Intersecting these exclusions with N8 proves O1, using M7 for the strict lower stress. In particular N8 itself already excludes $x\ge325$ when $|y|\ge60$. The new intervals are continuous covers, not just integer sites.

From the repository root, use Python with NumPy and SciPy, assertions enabled:

~~~sh
python verification/cone22.py
python verification/placement22.py
python verification/placement22.py --upper
~~~

All three ran successfully during development. The first checks 32 rational cases of a two-variable cone by direct stationarity and complementarity. The other two passed all listed covers. Floating solves only propose nonnegative weights rounded to multiples of $10^{-7}$. The sign test uses exact rational polynomial contraction and outward integer intervals at scale $10^{36}$. The exponential Taylor remainder on absolute arguments below one is bounded by $3/41!$, the reduced sine and cosine remainders by $1/40!$, all below one unit at this scale. Six doublings restore the angle. For the harmonic recurrence at the midpoint, the interval is widened by $m$ times the input radius using the derivative bound for cosine. Failed cells are bisected up to ten times. Candidate selection may vary by numerical library. No optimizer convergence claim is needed for a passing sign test.

An exploratory degree-six cover at .580 did not establish that upper bound. A redundant extension of the $y_a=60$ cover beyond 325 failed at the cell starting at 366; that region is already covered by N8. Earlier premises were reused, without rerunning the entire archive. Neither uniqueness of the weak first jump nor an exact maximizing coordinate for hard ties is proved. A closed evaluation of the continuum cone responses and the remaining spatial maximization is still needed for a fully explicit location law.
