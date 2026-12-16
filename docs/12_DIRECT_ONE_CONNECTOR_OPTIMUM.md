# Stage 12 — Direct global placement of one normal–shear connector

2026-12-16. Return to the principal design objective: maximize the first buckling stress over the entire admissible rectangle. Keep the finite fully overlapping Kirchhoff–Love plates, free longitudinal edges, simply supported transverse ends, prescribed common axial prestress, unilateral frictionless contact, point normal spring, and positive-area rectangular shear footprint. The primary membrane convention remains Stage 4: both plates' axial displacement is restrained on the hinged end, relative transverse translations are free, and other incremental membrane tractions are natural. Thus physical transverse shear is included but its work condenses to zero for this single connector; physical axial shear survives. Different in-plane restraints change this result and require the general matrix condensation (S1). No second connector is introduced.

**Main finite-stiffness result.** For the reference $L=1000$, $b=150$, $t_1=1$, $t_2=2$ mm, $E=200000$ MPa, $\nu=.3$, clearances 5 mm and footprint $4\times4$ mm, every physical stiffness pair
$$
\boxed{0<k_n\le .001\ {\rm N/mm},\qquad 0\le k_{sx}\le4000k_n}
\tag{D1}
$$
has exactly two globally maximizing sites, alternatives for the same connector:
$$\boxed{(x^\star,y^\star)=(500,\pm70)\ {\rm mm}.} \tag{D2}$$
This is an exact finite-stiffness continuum theorem with interval-checked sufficient inequalities, not a limiting carrier optimum, a sampled search, or a bilateral assumption. At $k_n=.001$ the optimal stress lies strictly between $.166261421$ and $.166261422$ MPa for every axial shear in D1 (up to 4 N/mm). The range is sufficient and conservative, not claimed to be the largest such range, and is not a calibration of real screw stiffness.

## 1. Exact two-observation target comparison on the first free complement

Let $G$ be total geometric work; use geometric-normalized free two-plate modes. For $t_1<t_2$, let $W_0=(\phi/\sqrt J,0)$ be the simple first carrier, $J=t_1\int\phi_x^2$, $\phi=\sin(qx)\Phi(y)$, $q=\pi/L$, and $\sigma_0$ its free stress. Denote the free quadratic form at target $\sigma$ by $A_\sigma=B_D-\sigma G$. Fix $\bar\sigma$ strictly below the second free level and above $\sigma_0$. The inverse $R_\sigma^+$ on the $G$-orthogonal complement of $W_0$ exists and is positive for $\sigma\in[\sigma_0,\bar\sigma]$. This is the full two-field free complement, not the reduced gap complement of F3; it is well-defined also when the common-gap elimination is inappropriate.

The observations are $C_n W=g(s)$ and $C_s W=(t_1\overline{w_{1,x}}+t_2\overline{w_{2,x}})/2$. Define
$$
b=(a(y)\sin(qx),\,d(y)\cos(qx))^T,\quad
a(y)=\Phi(y)/\sqrt J,\quad
d(y)=\frac{t_1q}{2\sqrt J}\operatorname{sinc}(qh_x)\bar\Phi(y).
$$
Let $R_{ij}=C_i R_\sigma^+ C_j^*$ and $\mathcal R=R+\operatorname{diag}(0,M_x(s))$, where $M_x$ is the exact membrane compliance of S2. Put $K=\operatorname{diag}(n,s_h)$, $n=k_n$, $s_h=k_{sx}$. Completing the positive-complement square and including the membrane compliance (or eliminating both blocks successively) yields the exact bilateral first-target comparison:
$$Z=K^{1/2}(I+K^{1/2}\mathcal R K^{1/2})^{-1}K^{1/2},\quad
c_\sigma(x,y)=b^T Zb,\quad
\boxed{\text{bilateral stability at }\sigma\ \Longleftrightarrow\
c_\sigma(x,y)\ge\sigma-\sigma_0.} \tag{D3}$$
Indeed for carrier coefficient $p$, the minimum of the full quadratic form over the complement and membranes is $p^2[\sigma_0-\sigma+c_\sigma]$; for $p=0$ the original positive complement remains positive. The minimizing bending field for $p=1$ is
$$W=W_0-R_\sigma^+C^*Zb.$$
All quantities have finite limits for zero stiffness by the square-root form of Z. For general in-plane restraints and a second active shear observation, replace the scalar membrane term by the matrix condensation of S1, use the corresponding effective observation stiffness matrix, and apply exactly the same square completion; the location comparison then involves up to three observations. The specific coordinates below refer to the primary restraint, not to that different matrix problem.

Scalar elimination of the normal observation in D3 gives the useful exact expression
$$
\begin{split}
c_\sigma&=c_n+\frac{s_h e_s^2}{1+s_h T_s},\\
c_n&=\frac{n b_n^2}{1+nR_{nn}},\\
e_s&=b_s-\frac{nR_{sn}b_n}{1+nR_{nn}},\\
T_s&=M_x+R_{ss}-\frac{nR_{sn}^2}{1+nR_{nn}}\ge0 .
\end{split}\tag{D4}
$$
Positivity of $T_s$ follows from the positive semidefinite Gram matrix and the normal Schur update. This expression treats the effect of shear exactly, including the membrane compliance, without assuming its magnitude is negligible. At mid-length $R_{sn}=b_s=0$ by bending reflection parity, irrespective of possible longitudinal asymmetry of $M_x$. Therefore the exact target score on the midline is purely normal. This is not true at a general site.

For a contact-free target (see §2), an exact finite physical shear price for improving a competing target is obtained directly: let $D=\sigma-\sigma_0-c_n$. If $D\le0$, no shear is required. If $D>0$, the price is
$$s_h^{req}=\frac{D}{e_s^2-D T_s}\tag{D5}$$
provided the denominator is strictly positive. At equality with a nonzero $e_s$ only the hard physical shear limit reaches equality (if $T_s>0$); otherwise the target is unattainable by shear. If $e_s=0$ and $D>0$ it is unattainable, including at infinite stiffness. The comparison is exact at sites where the bilateral target minimizer is admissible or where the bilateral first root is known to equal the unilateral first root. With active contact use F4/F6 or the full two-field finite-face test; D5 by itself is not an active-contact theorem. In particular the all-site optimization can be formulated as an explicit scalar threshold inequality without iterating over stress at every site in a contact-free target range.

## 2. Uniform contact-free certificate with both physical stiffnesses

Define $c_0=1-\nu^2$ and
$$\ell_1=\frac{D_1}{t_1}\min(4c_0q^2,c_0q^2+2(1-\nu)(\pi/b)^2),\qquad \ell_2=\sigma_2^0,\qquad
\beta_i=1-\bar\sigma/\ell_i>0.$$
Use the Stage 3 trace estimate (A6), but retain the exact maximum rather than replacing it by a sum. For $q_m=mq$ let
$$\gamma_m=\frac{2\max(1,1/(q_m b))}{c_0q_m^3},\quad
S_j=\sum_{m\ge1}\frac{\max(1,1/(q_m b))}{q_m^j},\quad j=2,3.$$
The latter are elementary finite sums plus $\zeta(j)$ tails (split at $m=\lfloor 1/(qb)\rfloor$). Each stable per-plate transverse inverse kernel has absolute value at most $\gamma_m/(D_i\beta_i)$, including the restricted first thin transverse complement. This follows from A5–A6. Its entire longitudinal kernel derivative in the observation-field coordinate is bounded by
$$M_i=\frac{4S_2}{L c_0D_i\beta_i}.$$
Since the end values vanish, the entire point response is bounded by $M_i\min(x',L-x')$. The axial footprint observation is the difference of the two footprint-end value averages divided by $2h_x$, times $t_i/2$. Thus for the gap responses to unit normal and shear force respectively the same end-weighted bounds are
$$M_n=M_1+M_2,\qquad M_s=\frac{t_1M_1+t_2M_2}{2h_x}.$$
Set $a_b=a(y_b)$, $d_b=d(y_b)$, $y_b=b/2-\epsilon_y$. Their squares are the respective maximum free-carrier observation works without spring stiffness. Assume the entire footprint lies inside the plate for all permitted sites. For arbitrary positive $n,s_h$ the following explicit two conditions suffice for every site to have its true first unilateral mode on the bilateral branch:
$$
\boxed{
\sigma_0+n a_b^2+s_h d_b^2<\bar\sigma,\qquad
\sqrt{(nM_n^2+s_hM_s^2)(n a_b^2+s_h d_b^2)}
<\frac{2\Phi(0)}{L\sqrt J}.} \tag{D6}
$$
Proof. The free trial bounds the first bilateral stress by the first expression. At its first root, choose carrier coefficient 1, which is possible because the complement is strictly stable. Write $Zb=K^{1/2}T K^{1/2}b$ with $T=(I+K^{1/2}\mathcal R K^{1/2})^{-1}$, $0\preceq T\preceq I$. Cauchy–Schwarz bounds $M_n|(Zb)_n|+M_s|(Zb)_s|$ by the product in the second inequality. The free gap is at least $2\Phi(0)\min(x',L-x')/(L\sqrt J)$, so the reconstructed gap is strictly positive off the supported ends. The root is thus admissible, and the bilateral lower bound and the admissible trial imply equality of the two first stresses. The same estimate at any target in the interval makes its normalized complement minimizer admissible, so D3–D5 can also be used as exact cone stability comparisons there. No bound or approximation for $M_x$ is needed except its nonnegativity. Conditions D6 are sufficient, not the exact boundary of contact inactivity.

## 3. Explicit analytic derivative bounds for the regular Green entries

These are diagonal observation-center derivatives, not second derivatives of the singular spatial displacement at its point load. This distinction is essential.

For $q_m=mq$ use the transverse free form
$$B_{q_m}[W]=\int[(W'')^2-2\nu q_m^2W''W+q_m^4W^2+2(1-\nu)q_m^2(W')^2].$$
It satisfies $B_{q_m}\ge c_0 q_m^4\|W\|^2$, $B_{q_m}\ge2(1-\nu)q_m^2\|W'\|^2$, $B_{q_m}\ge(1-\nu)\|W''\|^2$. With $h_m=\min(b,1/q_m)$, the elementary fundamental-theorem trace bound for $W'$ yields
$$|W'(y)|^2\le\gamma'_m B_{q_m}[W],\qquad
\gamma'_m=\frac{1/(h_m q_m^2)+2h_m}{1-\nu}.$$
Consequently by Cauchy–Schwarz on the positive inverse kernels, uniform bounds for the normal diagonal and its transverse derivative are
$$
R_{nn}\le R_0=\frac4{L c_0}S_3\sum_i(D_i\beta_i)^{-1},\qquad
|R_{nn,y}|\le R_y=\frac4L\sum_i(D_i\beta_i)^{-1}\sum_{m\ge1}\sqrt{\gamma_m\gamma'_m}. \tag{D7}
$$
The tail of the last sum is exactly $\sqrt{6/(c_0(1-\nu))}\sum q_m^{-2}$ once $q_m b\ge1$. Bounds are valid uniformly in the entire stress interval.

For the mixed entry $R_{ns}$ use the longitudinal factors $\sin(q_m x)$ and $q_m\operatorname{sinc}(q_m h_x)\cos(q_m x)$ and the averaged transverse point kernel. Its x derivative is uniformly absolutely summable since $|\operatorname{sinc}(q_m h_x)|\le1/(q_m h_x)$. Thus
$$
|R_{ns,x}|\le R_X=\frac2{L c_0h_x} S_2\sum_i \frac{t_i}{D_i\beta_i}. \tag{D8}
$$
In particular $R_{ns}=0$ on the midline.

A naive absolute sum for the second x derivative of the normal diagonal diverges. Instead use Abel summation. For continuous longitudinal wavenumber $Q\ge2q$, set $\widehat\beta_i=1-\bar\sigma t_i/[D_i c_0(2q)^2]>0$. The unrestricted transverse form $D_iB_Q-\sigma t_i Q^2\int W^2$ is positive and at least $D_i\widehat\beta_i B_Q$. Differentiating its exact form in Q and using the three preceding norm bounds gives the relative derivative estimate $C_i/Q$, where
$$ C_i=\frac{4\nu/\sqrt{(1-\nu)c_0}+2+4/c_0+2(1-\widehat\beta_i)}{\widehat\beta_i}.$$
For example the cross term of $B_Q'$ has absolute value at most $4\nu B_Q/[Q\sqrt{(1-\nu)c_0}]$; the other terms give the stated constants. Differentiating the positive inverse form implies for its transverse point diagonal $r_i(Q,y)$ that $|r_i'|\le C_i r_i/Q$. It follows that
$$
|\partial_Q[Q^2r_i(Q,y)]|
\le \frac{2(2+C_i)}{D_i\widehat\beta_i c_0}
\frac{\max(1,1/(Qb))}{Q^2}.
$$
Hence the total variation on $[2q,\infty)$ is bounded by
$$ V_i=\frac{2(2+C_i)}{D_i\widehat\beta_i c_0}
\begin{cases}
1/(2q),&2qb\ge1,\\
1/[2b(2q)^2]+b/2,&2qb<1 .
\end{cases}$$
This also proves $Q^2r_i(Q,y)\to0$. On $x\in[x_a,L-x_a]$ with $0<x_a\le L/2$, partial geometric sums of $\exp(2iq_m x)$ have modulus at most $1/\sin(qx_a)$. Summation by parts now controls the whole second diagonal derivative series, uniformly on the compact interval; uniform convergence of the derivative series there justifies twice differentiating the normal diagonal (the first derivative series is absolutely convergent). The exceptional $m=1$ restricted thin kernel is bounded separately. The result is
$$
\boxed{
|R_{nn,xx}|\le R_{XX}(x_a)=\frac4L\sum_i
\left[\frac{q^2\gamma_1}{D_i\beta_i}+\frac{V_i}{\sin(qx_a)}\right].} \tag{D9}
$$
All constants D7–D9 have closed finite-sum/zeta expressions. No second derivative of membrane compliance is needed.

## 4. A global placement certificate, not a stationarity test

Define $A_b=a_b^2$, $B_b=d_b^2$. Assume $nA_b>s_h B_b$, D6, and fix $0<y_a<y_b$. Let $R_b$ be any proved upper bound for $R_{nn}(\bar\sigma,L/2,y_b)$. The stable complement inverse increases in $\sigma$, so the same bound holds at every target of the interval. The true candidate mid-edge stress has increment at least $n A_b/(1+nR_b)$ by D3–D4. On the other hand the admissible free-carrier trial gives the upper increment $n a(y)^2\sin^2(qx)+s_h d(y)^2\cos^2(qx)$ everywhere. Monotonicity of $\Phi,\bar\Phi$ in $|y|$ therefore excludes the whole exterior of
$$ [L/4,3L/4]\times\{|y|>y_a\} $$
if
$$
\frac{n A_b}{1+nR_b}>\max(n a(y_a)^2,s_h B_b),\qquad
\frac{n A_b}{1+nR_b}>\frac{n A_b+s_h B_b}{2}. \tag{D10}
$$
This step uses a trial valid for all sites, not an assumed location near the midpoint.

On the central half interval, $R_{nn}$ is even about $L/2$ and $R_{ns}$ odd. From D8–D9 and $\sin(q|x-L/2|)\ge(2\sqrt2/\pi)q|x-L/2|$ for $|x-L/2|\le L/4$,
$$
|R_{nn}(x,y)-R_{nn}(L/2,y)|\le C_R\cos^2(qx),\quad
|R_{ns}(x,y)|\le C_X|\cos(qx)|,$$
where $C_R=\pi^2 R_{XX}(L/4)/(16q^2)$ and $C_X=\pi R_X/(2\sqrt2 q)$. For $x\ne L/2$, D4 therefore gives
$$
c_\sigma(L/2,y)-c_\sigma(x,y)
\ge \cos^2(qx)\left\{
n a(y)^2\left[\frac1{1+nR_0}-nC_R\right]
-s_h[d(y)+nC_X a(y)]^2\right\}. \tag{D11}
$$
Here the normal difference follows from combining the two fractions with denominators $1+nR_{nn}$; the shear gain is bounded above by $s_h e_s^2$ since $T_s\ge0$. This handles all membrane compliances at once. A sufficient strict positive bracket on the localized transverse interval is
$$
\boxed{n a(y_a)^2[1/(1+nR_0)-nC_R]>s_h(d_b+n C_X a_b)^2.} \tag{D12}
$$
The right side is nonnegative, so this condition also ensures the coefficient of $a(y)^2$ is positive.

On the midline define $C_Y=R_y/[2\Phi(y_a)\Phi'(y_a)/J]$, finite and positive for $\nu>0$ and $y_a>0$. Convexity of $\Phi^2$ gives $|R_{nn}(L/2,y)-R_{nn}(L/2,y_b)|\le C_Y(A_b-a(y)^2)$ for $y_a\le y\le y_b$ (and reflect in y). Comparing the two normal fractions in D4 gives
$$
c_\sigma(L/2,y_b)-c_\sigma(L/2,y)\ge
n(A_b-a(y)^2)[1/(1+nR_0)-n A_b C_Y].$$
Thus the final sufficient condition is
$$\boxed{1/(1+nR_0)-n A_b C_Y>0.} \tag{D13}$$

**Global theorem.** If D6, D10, D12 and D13 hold, the only maximizing sites on the entire permitted rectangle are $(L/2,\pm y_b)$, for the *actual* unilateral normal–shear buckling problem. Proof: D10 removes the exterior. At the target stress of the mid-edge candidate the score of every other remaining site is strictly smaller by D11–D13; reflection in y identifies the two candidate scores. D3 implies strict instability at the target for every other site, and D6 certifies equality to the true unilateral branch there. This proves strict global optimality, rather than only negative local curvature. The theorem is a sufficient closed analytical test, not a necessary and sufficient list of all phase surfaces.

### Reference interval certificate

For D1–D2 use $\bar\sigma=.17$ MPa, $y_a=64$ mm, $h_x=h_y=2$ mm. A 45-digit outward interval calculation with an elementary unique root bracket for the free transverse shape and the analytic Green tail bound A17 gives
$$1.8891681269<R_{nn}(.17,500,70)<1.8980704414<2.$$
This is obtained by subtracting the simple negative first pole from the diagonal Green sum through 32 longitudinal harmonics (only the odd modes contribute) and adding the full analytical tail allowance .004451157084. No extrapolation of numerical residuals is used. Use $R_b=2$. D7–D9 give outward bounds $R_0<27.375817$, $R_y<.218634$, $R_{XX}(250)<.002592705$, $R_X<.028503376$, and hence $C_R<162.044001$, $C_X<10.077466$, $C_Y<438.475348$ (all in the consistent physical units of the equations). At $n=.001$ and $s_h/n=4000$, the following conservative lower margins, checked in interval arithmetic, are strictly positive:
* spectral margin of D6: .00372256845 MPa;
* end-weighted contact margin of D6: .00020022331;
* transverse and longitudinal localization margins D10 divided by n: .00041737401 and .67189313460;
* longitudinal comparison margin D12 divided by n: .36344515662;
* transverse comparison margin D13: .37585424373.

Each inequality is worst at the largest n and largest ratio (where a ratio enters), so the whole wedge D1 follows. The interval signs are checked by the standalone script [one_connector_optimum_interval.py](../verification/one_connector_optimum_interval.py); it uses mpmath.iv interval arithmetic including complex interval Gaussian elimination with pivots proved nonzero, exact elementary transverse integrals, a rigorous series enclosure of $\zeta(3)$, and the analytical Green tail. The midpoint optimum value at $n=.001$ is the unique first pole root of $1+nH_{nn}(\sigma,500,70)=0$. The same script checks strict signs at .166261421 and .166261422 MPa using 128 harmonics plus the analytical tail. This certifies the value to a bracket width $10^{-9}$ MPa. The full coupled field exists and satisfies the gap inequality by D6; its axial shear work is zero at the maximizing site because of parity, not because shear was deleted from the competitors. Physical transverse stiffness may be arbitrary under the primary support convention since it is condensed away exactly. Interval checks certify these specific inequalities under the continuum derivations, not independent physical validation or a new calibrated stiffness range.

## 5. General exact finite weak-stiffness phases and symmetry breaking

This section establishes exact persistence of coordinates for sufficiently small positive physical stiffness, not only convergence of maximizing sites as in S8. Write $n=\tau n_0$, $s_h=\tau s_0^{sh}$ with fixed positive coefficients, $\tau\downarrow0$, fixed unequal thickness contrast, and an admissible site rectangle with positive width and clearance. D6 holds uniformly for sufficiently small $\tau$. The exact leading score is
$$f(x,y)=n_0a(y)^2\sin^2(qx)+s_0^{sh}d(y)^2\cos^2(qx).$$
The first stress is $\sigma_0+\tau f+O(\tau^2)$ uniformly, by D3 and the positive inverse. All leading maxima occur at $y=\pm y_b$ because both work factors increase strictly outward. Define $A=n_0 a_b^2$, $B=s_0^{sh}d_b^2$. If $A>B$, the unique leading longitudinal maximum is at $L/2$; if $A<B$, it is at the two longitudinal clearance limits. For the strict inequalities these leading sets attract all finite-$\tau$ global maximizers, by the uniform expansion and compactness.

If $A>B$, restrict to a small fixed neighborhood of each leading maximum. On it $n_0a(y)^2-s_0^{sh}d(y)^2$ has a uniformly positive lower bound by continuity. D11 is applicable there (or use the same estimate with any compact near-midpoint x interval). Its bracket is $\tau[n_0a(y)^2-s_0^{sh}d(y)^2]+O(\tau^2)$ uniformly. The transverse fraction comparison of D13 is strictly positive for small $\tau$. Therefore for every sufficiently small positive $\tau$, the **exact** global optimum set is $(L/2,\pm y_b)$. This proof needs neither second derivative of the membrane compliance nor longitudinal reflection symmetry of the whole coupled problem; shear gain vanishes quadratically at mid-length.

If $A<B$, the exact optima for sufficiently small positive $\tau$ are among $(\epsilon_x,\pm y_b)$ and $(L-\epsilon_x,\pm y_b)$, with the selection between the two ends made by their exact membrane compliances. Proof: the stable matrix and b are C1 in site on the compact interior rectangle. For the point diagonal this follows from D7–D9 (or the first derivative absolutely summable series); mixed and shear observation derivatives follow by translating the footprint average in H2. For membrane observation $a_s(u)$ the site derivative is the footprint average of the weak first derivative, continuous in H1-dual norm by the L2 translation continuity of the normalized indicator; the membrane inverse is fixed and bounded on its quotient. Thus $M_x$ is C1. Differentiating D3 at fixed target,
$$\partial_j c_\sigma=2(\partial_j b)^T Zb-b^T Z(\partial_j\mathcal R)Zb.$$
Since $Z=\tau K_0+O(\tau^2)$ uniformly and $\partial_\sigma c_\sigma=O(\tau^2)$, the implicit first-root derivatives satisfy $\nabla\sigma=\tau\nabla f+O(\tau^2)$ uniformly. Near each of the four leading corners the derivatives toward the interior in x and away from the outer transverse edge have strictly negative signs: $\sin(2q\epsilon_x)>0$, $A<B$, and $\Phi'(y_b),\bar\Phi'(y_b)>0$. Therefore no maximizer in such a neighborhood can remain off the corresponding corner. This proves exact finite corner selection. The degenerate equality $A=B$ is not included in the theorem; the uniform second-order score is $-\tau^2 b^T K_0\mathcal R(\sigma_0,s)K_0 b$ after the first-order term and may discriminate positions there. No general optimizer of that second-order function is claimed.

### Which longitudinal end is better? A mechanical comparison independent of a membrane numerical solver

For the primary membrane support, exact elementary compliance bounds hold:
$$
\boxed{\frac{t_1^{-1}+t_2^{-1}}{E}\frac{x^2}{b L}
\le M_x(x,y)\le
\frac{t_1^{-1}+t_2^{-1}}{E}\frac{x-h_x/3}{2h_y}.} \tag{D14}
$$
For the lower bound use the Riesz variational characterization of the unit-thickness membrane compliance with $u=x$, $v=-\nu y$ (subtract its transverse mean if necessary); the energy is $E bL$ and average observation x. For the upper bound the membrane energy is at least $Et\int u_x^2$ by completing the normal strain square; axial restraint gives $u(X,Y)=\int_0^X u_x(z,Y)dz$. The footprint average is the integral against a weight in z equal to 1 up to $x-h_x$, decreasing linearly to zero at $x+h_x$, divided by $2h_y$ on the footprint's transverse interval. Its squared L2 norm is $(x-h_x/3)/(2h_y)$. Apply Cauchy–Schwarz and sum the two independent plate compliances. This proves D14 for every allowed y, with no assumed uniform transverse deformation in the actual membrane field.

For any mirrored x sites with the same transverse coordinate, the bending form, cone, normal spring and squared bending shear observation are reflection equivalent. Only effective axial stiffness $\kappa_x=s_h/(1+s_h M_x)$ can distinguish them. Therefore the site with smaller $M_x$ has no smaller true first stress at every stiffness, including hard normal and limiting physical shear. If a minimizing field at the stiffer effective site has nonzero bending shear observation, the comparison is strict by evaluating it at the less stiff site. At the weak fixed-contrast shear-controlled corner the observation is nonzero for sufficiently small $\tau$ by convergence to the simple free carrier with $\cos(q\epsilon_x)\ne0$.

For reference geometry the upper bound at $x=5$ is $8.125\,10^{-6}$ mm/N and the lower bound at $x=995$ is $4.950125\,10^{-5}$ mm/N. Hence the hinge-end corner is strictly better for the strict weak shear-dominated phase, and the **exact** optimum set for all sufficiently small positive $\tau$ along each such fixed ratio is $(5,\pm70)$ mm. The boundary ratio is $A=B$, i.e.
$$s_0^{sh}/n_0=4\Phi(y_b)^2/[t_1^2q^2\operatorname{sinc}^2(qh_x)\bar\Phi(y_b)^2]\simeq405288.475693.$$
For example a ratio $10^6$ is on the strict shear-controlled side. Unlike D1, a numerical positive endpoint of the weak interval for this large ratio is not certified here. The exact leading and finite-small coordinate statements are separate from any assertion at an arbitrary absolute stiffness.

## 6. Equal thickness: exact finite weak balancing and mirror selection

Use the exact common/relative split P7. Each sector now has a simple free first level $\sigma_0$ in its own space. The normal relative mode is contact-free uniformly for sufficiently small $n$ by the scalar end-weighted estimate (A8) with its sector rigidities; the common sector is unrestricted. In geometric-unit sector normalization let $N^2=2a(y)^2\sin^2(qx)$ and $S^2=2d(y)^2\cos^2(qx)$. The exact two sector first-root equations for small positive stiffness are
$$\sigma_r-\sigma_0=\frac{nN^2}{1+nR_r(\sigma_r,s)},\qquad
\sigma_c-\sigma_0=\frac{s_h S^2}{1+s_h[R_c(\sigma_c,s)+M_x(s)]}, \tag{D15}$$
where $R_r,R_c$ are the stable positive complement diagonal observation kernels of the respective scalar sectors. On the midline the common stress equals $\sigma_0$. Everywhere the first stress is exactly $\min(\sigma_r,\sigma_c)$. With $n=\tau n_0$, $s_h=\tau s_0^{sh}$ and the leading unconstrained balance
$$x_0=q^{-1}\arctan\sqrt{s_0^{sh}d_b^2/(n_0a_b^2)},$$
if $x_0<\epsilon_x$ strictly, all sufficiently small positive-$\tau$ maximizers are at the clearance corners and the common sector is the limiting one there. As in §5, compare membrane compliances to decide between ends (strict when the common observation is nonzero).

If $\epsilon_x<x_0<L/2$, the leading maximizing sites are the two reflected x balances at $y=\pm y_b$. Each persists as a unique local half-rectangle maximum at $y=\pm y_b$ for sufficiently small positive $\tau$, determined by the **exact intersection** $\sigma_r=\sigma_c$ in D15. Proof: in neighborhoods of the leading balance, the two root derivatives divided by $\tau$ converge uniformly to the derivatives of their leading work coefficients. In the left half the normal branch is strictly increasing and the common branch strictly decreasing, and the opposite holds after reflection. Both transverse derivatives are strictly positive toward the permitted outer edge. The leading branch signs on the two sides of the balance guarantee one unique intersection there, and the minimum of the two branches strictly increases then decreases. Compactness and uniform leading expansion exclude all distant sites. The two half-rectangle candidates can be compared by their intersection stress; this is an exact finite small-stiffness root characterization, not an elementary explicit finite-$\tau$ coordinate.

For additional precision use the left-half coordinate x in both reflected neighborhoods. Let $A(x)=n_0N^2(x,y_b)$, $B(x)=s_0^{sh}S^2(x,y_b)$, $m=A(x_0)=B(x_0)>0$, $A'>0>B'$ evaluated at $x_0$. Then
$$x(\tau)=x_0+\tau\frac{m[n_0R_r-s_0^{sh}(R_c+M_x)]}{A'-B'}+o(\tau),$$
$$\sigma_{\rm bal}(\tau)=\sigma_0+\tau m-
\tau^2m\frac{n_0(-B')R_r+s_0^{sh} A'(R_c+M_x)}{A'-B'}+o(\tau^2). \tag{D16}$$
All kernels in these coefficients are at $\sigma_0$ and the corresponding unperturbed site. This follows by expanding D15, solving the first-order displacement of the intersection, and substituting it back. Bending reflection gives identical $R_r,R_c$, so the half with smaller $M_x$ at the leading location has strictly larger balancing stress for sufficiently small $\tau$ if the two compliances are unequal. This proves a second-order symmetry selection absent from the leading P13. For the reference plan and footprint D14 guarantees smaller hinge-side compliance whenever $(x-h_x/3)/(2h_y)<(L-x)^2/(bL)$; its positive crossing is approximately 25.9664 mm. At equal thickness with ratio 1 the unclipped balance is about .5 mm, hence the exact weak optimum is $(5,\pm70)$ mm; ratio 1000 has $x_0\simeq15.7983$ mm and a unique preferred left balance determined by D15 (and the two y reflections). These are examples of finite-small regimes, not certified for arbitrary absolute stiffness. Equality at the clipping transition and tied compliance require higher-order tests.

## 7. Verification and unresolved scope

The new exact target comparison D3–D5, contact-free certificate D6, explicit summable Green derivative bounds D7–D9, global strict location certificate D10–D13, membrane bounds D14, and weak exact-coordinate/sector selection are directly concerned with placement, not additional hard-pin singularity analysis. The reference wedge D1–D2 is a concrete finite-stiffness global solution, with no unknown membrane function or contact topology needed. The mpmath interval script was executed locally in this turn and all assertions passed; an independent floating-point algebra check of 200 random positive Gram matrices also verified the D4 Schur formula and score derivative. The latter exploratory check is not a continuum proof or deposited as an independently executed repository test. The previous Stage 9 hard normal bounds are unchanged.

The general all-stiffness normal/shear optimizer (including hard normal, arbitrary active-contact regimes, and above-common-ceiling targets) is **not** solved in finite elementary form. The existing exact convergent two-sided design recovery of Stage 5 remains applicable, but neither it nor D5 can be reported as explicit coordinates for arbitrary inputs. Numerical reference wedge limits are conservative; no claim is made about the first actual transition beyond them. The user has not supplied a calibrated physical shear/normal stiffness pair, footprint or additional relative transverse restraint. The examples retain the prior research choices. No full global active-contact numerical solve, FEM, physical test or independent mathematical review was performed. This stage establishes precise locations in the stated finite region and the strict weak phases; subsequent work should prioritize enlarging this location-certified domain and resolving the remaining finite/hard phase diagram, rather than assuming that a local hard contact law determines the global site.


**Stage 13 update:** [Direct placement from weak to hard with shear](13_HARD_NORMAL_SHEAR_PLACEMENT.md) extends the exact mid-edge region with three interval-verified wedges, proves finite strict global midpoint exclusion at large physical shear and derives combined normal/shear pinned-gap polynomial bounds valid even at hard normal. For reference k_n>=100000 (including hard) and k_sx<=1000 N/mm, best stress is strictly between .489740 and .490104 MPa, with every optimal x in (457.59,542.41) mm. Exact hard coordinates and the general phase diagram are still unresolved.
