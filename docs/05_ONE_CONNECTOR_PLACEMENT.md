# Stage 5 — General one-connector placement: scaling, thickness degeneracy and certified design recovery

Continuation of Stages 1–4 (2026-12-16). The full plan domains coincide. The plates are isotropic Kirchhoff–Love, with common prescribed uniform axial stress, simple transverse supports and free longitudinal edges. Normal contact is frictionless and unilateral. The screw is strictly interior, with point normal observation and a rectangular positive-area shear footprint. Use the primary in-plane restraint of Stage 4: both axial displacements vanish on the hinged end, independent transverse translations are free, and remaining incremental membrane tractions are natural. Axial shear stiffness is physical $k_s=k_{sx}$; transverse shear condenses to zero. These assumptions are part of the theorem, not universal consequences of the words hinge and roller.

## 1. Exact dimensionless reduction

Let $t=t_1\le t_2$, $\rho=t_2/t$, $D=Et^3/[12(1-\nu^2)]$, and scale both plan coordinates by $L$. Scale the displacement amplitudes by any common length $W_0$. The normal and axial-shear connector work scale differently: opening scales by $W_0$ and interface slope-slip by $t W_0/L$. Thus use
$$
\lambda=\sigma tL^2/D,\quad
\alpha=b/L,\quad
K_n=k_n L^2/D,\quad K_s=k_s t^2/D. \tag{P1}
$$
The remaining dimensionless inputs are $\rho,\nu$, the two clearances divided by $L$, and the two footprint half-dimensions divided by $L$ (and support type). The axial membrane compliance is $M_x=m_x/(Et)$ with dimensionless $m_x$ depending on these shape/footprint/support parameters including $\rho$. The effective scaled shear stiffness is
$$
K_s^{eff}=K_s/[1+K_s m_x/(12(1-\nu^2))]. \tag{P2}
$$
Proof: scale the bending, geometric and membrane forms and the observations of Stage 4, or rescale its exact condensation formula. There is no additional independent length scale in this idealized KL model after these transformations. The KL applicability restriction on slenderness is separate. A physical ratio $k_s/k_n$ by itself is not an invariant design parameter: $K_s/K_n=(t/L)^2 k_s/k_n$.

## 2. Exact finite-stiffness two-carrier upper bound

Use the exact first free shape $\phi(x,y)=\sin(qx)\Phi(y)$ with edge amplitude 1, $q=\pi/L$, and $J_i=t_i\int\phi_x^2=t_i J_1/t_1$. Write $\sigma_i^0$ for the first free stresses. The two geometric-norm-unit carriers $(\phi/\sqrt{J_1},0)$ and $(0,\phi/\sqrt{J_2})$ span a two-dimensional trial subspace. Every real vector of coefficients can be oriented by a common sign so that its gap is nonnegative, because $\phi>0$ and the gap is a constant multiple of $\phi$. Therefore the lower eigenvalue of the entire two-carrier matrix is an admissible Rayleigh upper bound, not merely a bilateral trial.

The normal and axial shear observation directions in this coefficient plane are orthogonal:
$$
v_n=(1/\sqrt{J_1},-1/\sqrt{J_2}),\quad
v_s=(t_1/(2\sqrt{J_1}),t_2/(2\sqrt{J_2})),\quad v_n\cdot v_s=0. \tag{P3}
$$
In the orthonormal basis parallel to $v_n,v_s$, the matrix is
$$
\begin{pmatrix}
P+k_n\phi(s)^2\|v_n\|^2 & c\\
c & Q+\kappa_x\overline{\phi_x}(s)^2\|v_s\|^2
\end{pmatrix}, \tag{P4}
$$
where $T=t_1+t_2$,
$$P=(t_2\sigma_1^0+t_1\sigma_2^0)/T,\quad
Q=(t_1\sigma_1^0+t_2\sigma_2^0)/T,\quad
c=\sqrt{t_1t_2}(\sigma_1^0-\sigma_2^0)/T.$$
The signs of the off-diagonal correspond to choosing $v_n$ as written. $Q$ is the normal full-compatibility ceiling. For every site and finite stiffness,
$$
\sigma_{\rm ns}\le U_2=\tfrac12(P'+Q')-\sqrt{(P'-Q')^2/4+c^2}, \tag{P5}
$$
with $P',Q'$ the two diagonals of (P4). In particular, this formula is not in general the true critical stress: all stable-complement shape corrections and contact may matter.

A further explicitly optimizable upper bound replaces $\kappa_x$ by $k_s\ge\kappa_x$ in (P4). Set $u=\sin^2(qx)$, $u_{\min}=\sin^2(q\epsilon_x)$ and at fixed transverse level
$$
A=k_n\Phi(y)^2\|v_n\|^2,\quad
B=k_s q^2\operatorname{sinc}^2(qh_x)\bar\Phi(y)^2\|v_s\|^2.
$$
The diagonals become $P+A u$ and $Q+B(1-u)$. For $A,B>0$ an exact maximizing $u$ is
$$
u_U=\operatorname{clip}_{[u_{\min},1]}
\frac{B+Q-P+(A-B)|c|/\sqrt{AB}}{A+B}. \tag{P6}
$$
When $c=0$ it is the clipped intersection of the two affine functions; when one coefficient vanishes the appropriate extreme maximizes the nondecreasing remaining diagonal (ties possible). This follows by differentiating the concave lower eigenvalue. Both work coefficients increase towards the permitted transverse extremes, so evaluating (P6) at $y=\pm y_b$ bounds the global best stress. Any trial upper bound below a certified competing-site lower bound excludes that site. This result is an upper-bound design screen, not a claim that its maximizing site is the continuum optimizer. For actual physical shear, $\kappa_x$ is site-dependent and need not have longitudinal reflection symmetry because the in-plane hinge and roller differ.

## 3. Exact equal-thickness theorem for arbitrary stiffness

Let $t_1=t_2=t$. Put $v=(w_1+w_2)/2$ and $g=w_1-w_2\ge0$. The elastic and geometric forms split:
$$
B_{\rm tot}=2D B[v]+(D/2)B[g],\qquad
G_{\rm tot}=2t G[v]+(t/2)G[g].
$$
The axial shear observation is $t\overline{v_x}$, and normal observation is $g(s)$. The exact first stress is therefore
$$
\boxed{\sigma_{\rm ns}=\min\{\sigma_c(\kappa_x,s),\sigma_r(k_n,s)\}}, \tag{P7}
$$
where
$$
\sigma_c=\inf_{v\ne0}\frac{2D B[v]+\kappa_x t^2(\overline{v_x})^2}{2t G[v]},\qquad
\sigma_r=\inf_{g\ge0,g\ne0}\frac{(D/2)B[g]+k_n g(s)^2}{(t/2)G[g]}.
$$
The independent cones include zero. A weighted average of the two quotients is bounded below by their minimum, and setting either variable to zero attains that minimum. If tied, all compatible combinations of the two sector critical fields are critical. This is a full decoupling including unilateral contact.

For positive $k_n$ and $\kappa_x$ the free stress is strictly increased iff $\overline{\phi_x}(s)\ne0$: the normal spring removes the positive first relative carrier and the shear spring removes the common carrier iff that average is nonzero. The proof uses compactness, the simple first scalar free eigenspace, and nonnegative connector work. If $k_n=0$ or $k_s=0$, one sector is untouched, and there is no gain at any site. For the translated symmetric rectangular footprint, $\overline{\phi_x}=q\cos(qx)\operatorname{sinc}(qh_x)\bar\Phi(y)$. Since the footprint is inside the plate, this vanishes exactly at $x=L/2$. Consequently when both stiffnesses are positive, **no midpoint site is globally optimal**, for any finite positive stiffnesses, provided an off-midpoint site is allowed. The conclusion also holds for hard normal stiffness and positive physical axial shear, including its infinite-stiffness limit (which still has finite effective stiffness under S2).

This implies a finite-stiffness near-equality exclusion: for any fixed positive $k_n,k_s$ and admissible off-midpoint site, there exists a neighborhood $\rho\in[1,1+\delta_*)$ in which every mid-length site is strictly inferior to that off-midpoint site. The mid-length stress tends uniformly to the free stress: the odd-sector condition S5 holds near equality, so its shear effect is zero, and the normal-only upper bound $Q$ tends to $\sigma_0$. The off-midpoint stress is continuous in thickness by coercivity and the fixed-form Rayleigh comparison, including the continuous condensed membrane compliance. Its strictly positive equal-thickness gain persists. No universal value of $\delta_*$ is claimed.

### Equal-thickness exact inverse target criterion

For a target above the first scalar free stress and strictly below the second scalar free stress, the common sector has one negative direction. Define the resolvent of the common form $2D B-2\sigma tG$ and the functional $L_c(v)=t\overline{v_x}$. Then
$$H_c=L_c(2\mathcal L(\sigma))^{-1}L_c^*.$$
The common sector is nonnegative iff $H_c<0$ and $\kappa_x\ge-1/H_c$; if $H_c\ge0$ no finite stiffness suffices. This follows by eliminating the positive complement or the rank-one inertia identity. The physical shear price is
$$
k_s^{req}=\frac{-1/H_c}{1+M_x/H_c}
\quad\text{when }0<-1/H_c<1/M_x. \tag{P8}
$$
If the required effective stiffness equals $1/M_x$, it requires infinite physical stiffness; above it the target is unattainable in that sector. At a free pole use the original sector quadratic form, not an inverse at the pole. Above the second free level a rank-one common spring cannot make the unrestricted common form positive; equality at the second level requires a separate test. The relative sector's exact inverse is the cone cost in Stage 3, using $(D/2)B-(\sigma t/2)G$ in place of the reduced gap form. In the one-negative-mode range its projection formula applies directly. The target is feasible exactly where **both** sector thresholds are satisfied. This supplies an exact finite-stiffness design test for every site at equal thickness; it does not eliminate the remaining relative obstacle or membrane compliance into finite elementary functions.

## 4. The thickness-degeneracy transition: closed form

The fixed-contrast weak-stiffness law (S8) is not uniform as $\rho\to1$. Resolve the double limit with
$$
k_n=\tau n,\qquad k_s=\tau s_h,\qquad
t_2/t=1+\tau d_t,\quad \tau\downarrow0, \tag{P9}
$$
where $n,s_h\ge0$, $d_t\ge0$ are fixed. Let $\sigma_0$ be the free first stress at thickness $t$, $J=J_1$, and define the positive work coefficients (for $n,s_h>0$)
$$
a_y=\frac{n\Phi(y)^2}{J},\quad
b_y=\frac{s_h(tq/2)^2\operatorname{sinc}^2(qh_x)\bar\Phi(y)^2}{J},\quad
d=\sigma_0 d_t .
$$
Uniformly on the compact permitted site rectangle, the first true unilateral stress is
$$
\sigma_{\rm ns}=\sigma_0+\tau f(u;a_y,b_y,d)+O(\tau^2), \tag{P10}
$$
$$
\boxed{f=d+a_yu+b_y(1-u)-\sqrt{d^2+[b_y(1-u)-a_yu]^2}}. \tag{P11}
$$
Proof: at $\tau=0$ the two free carriers are degenerate and isolated. In geometric-normalized coordinates the first-order matrix on their span is
$$
\begin{pmatrix}
a_yu+b_y(1-u)&b_y(1-u)-a_yu\\
b_y(1-u)-a_yu&2d+a_yu+b_y(1-u)
\end{pmatrix}.
$$
The diagonal splitting comes from $\sigma_2^0=\sigma_0(1+\tau d_t)^2$; $\kappa_x=\tau s_h+O(\tau^2)$ uniformly for the bounded footprint compliance. The perturbation of the remaining positive complementary block is form bounded uniformly, with a fixed spectral gap at $\tau=0$. Completing the square bounds its coupling to the carrier coefficients by an $O(\tau^2)$ carrier form. This gives the bilateral first-eigenvalue expansion, uniformly in site, by min-max (or the Schur complement of the coercive stable block). The carrier eigenvector itself, oriented to have nonnegative constant gap multiple, is an admissible unilateral trial with the same first-order quotient and uniform $O(\tau^2)$ error. Sandwiching yields (P10) without assuming inactive contact. This proves the formula even at the degeneracy $d=0$.

For nonzero positive work coefficients the leading maximum occurs at $y=\pm y_b$: moving outward increases both coefficients in the PSD matrix order, with strict improvement whenever both observations have nonzero work or the remaining one acts nontrivially on the lowest carrier. At $d=0$ the maximal gain is positive and occurs at $u<1$; both directions then have positive work. For $d>0$ the $u=1$ single-work matrix also strictly improves outward because the unequal free diagonal prevents the lowest vector from being normal-invisible. Degenerate zero-gain cases need not select a site.

With $a=a_{y_b},b=b_{y_b}>0$, differentiation of the concave function (P11) gives the closed-form optimizer
$$
\boxed{
u_*=\operatorname{clip}_{[u_{\min},1]}
\left[\frac{b-(b-a)d/(2\sqrt{ab})}{a+b}\right],\qquad
x_*=\frac{L}{\pi}\arcsin\sqrt{u_*}
\quad\text{or }L-x_* .
} \tag{P12}
$$
For $d>0$ the derivative is $a-b+(a+b)z/\sqrt{d^2+z^2}$, $z=b-(a+b)u$; its unique interior zero is $z=(b-a)d/(2\sqrt{ab})$. At $d=0$ the function is $2\min(au,b(1-u))$ and the clipped intersection gives the same answer. If $a=b$, the interior optimum is $u=1/2$ for all $d$, subject to clearance. If one coefficient is zero and $d>0$, maximize the surviving work (mid-length for normal, nearest end for shear); at $d=0$ the gain is zero for every site when one coefficient is absent.

The exact leading phases are: mid-length if the unprojected bracket in (P12) is at least 1, interior balancing if it lies strictly between $u_{\min}$ and 1, and nearest end if it is at most $u_{\min}$. For $a>b$ the mid-length boundary is $d=2a\sqrt{ab}/(a-b)$; for $b>a$ the near-end boundary is $d=2\sqrt{ab}[b-(a+b)u_{\min}]/(b-a)$ if positive. The clipping formula covers all clearance cases including unusually large clearance. In the formal large-$d$ limit it recovers the fixed-contrast first-order comparison of normal versus shear; the expansion itself is for fixed scaled $d_t$, not uniform as $d_t\to\infty$.

At exactly equal thickness $d=0$, an interior optimum satisfies
$$
\tan^2(qx_*)=b/a,\qquad
f_{\max}=2ab/(a+b). \tag{P13}
$$
If the balance lies outside the permitted interval use the clipped value in (P12). This is fundamentally different from choosing the maximum free opening or slope alone. For the limiting phase law the two x reflections are equivalent, but they need not remain exactly equivalent at finite stiffness because membrane compliance depends on the hinge/roller convention. The uniform expansion proves that every cluster point of true optimizing sites as $\tau\to0$ maximizes (P11); it does not prove exact finite-$\tau$ coordinates, even when the leading optimum is isolated.

## 5. A different near-equality regime: fixed normal stiffness, including hard

Set $k_s=0$, $t_2=t(1+\delta)$, $\delta\downarrow0$, while $k_n=k$ stays in $[k_{\min},\infty]$ for any fixed $k_{\min}>0$. In particular the hard endpoint is included. Write $\sigma_C=\sigma_0(1+\delta+\delta^2)$ and $e=\phi/\|\phi\|_{L^2}$. At equal thickness define the positive-complement contact price
$$
C_0(k,s)=\min_{\substack{g=e+h\ge0,\ h\perp e\\h\in V}}\left\{
\tfrac12\sum_{\alpha\ne0}(D\mu_\alpha-\sigma_0 t q_m^2)h_\alpha^2+k g(s)^2\right\}. \tag{P14}
$$
Use $g(s)=0$ instead of the spring term for $k=\infty$. The minimum is attained, positive, and finite: the positive complement is coercive, the zero-work candidate $g=e$ fails the positive spring/hard condition, and smooth admissible normalized gaps vanishing near the pin exist. The complement minimizer is unique. Stage 3's projection formula computes it exactly with the equal-thickness positive kernel. The result is
$$
\boxed{\sigma_C-\sigma(k,s)=\frac{t q^2\sigma_0^2}{2C_0(k,s)}\delta^2+o(\delta^2)}. \tag{P15}
$$
The remainder is uniform in the compact interior site rectangle and $k\in[k_{\min},\infty]$.

Proof: at the trial stress $\sigma=\sigma_C-c\delta^2$ with fixed $c>0$, the first reduced coefficient is
$$
S_0=A_{1,0}-A_{1,0}^2/(A_{1,0}+A_{2,0}),\quad
A_{1,0}=tq^2(\sigma_0-\sigma),\quad
A_{1,0}+A_{2,0}=(2+\delta)tq^2c\delta^2.
$$
Hence $S_0\to-tq^2\sigma_0^2/(2c)$. All other reduced coefficients converge in relative form norm to $(D\mu_\alpha-\sigma_0t q_m^2)/2$; this follows by isolating the fixed spectral gap and using the uniform high-mode bending dominance. The normalized cone minimum of the complementary energy plus spring therefore lies between $(1-o(1))C_0$ and $(1+o(1))C_0$ uniformly, since the spring term is nonnegative and unchanged, or the hard constraint is unchanged. A uniform lower bound for $C_0$ follows by comparison to its unconstrained complement price at $k_{\min}$, $k_{\min}e(s)^2/(1+k_{\min}R_+(s,s))$, and compact interior positivity of $e$. A uniform upper bound follows by choosing one nonnegative normalized smooth gap supported in an end strip outside all permitted sites. Thus the positive root coefficient $c_*=tq^2\sigma_0^2/(2C_0)$ ranges in a compact positive interval. Applying the stress sign test at $c=(1\pm\varepsilon)c_*$ gives opposite signs uniformly for small $\delta$, and proves (P15) by squeezing. This argument uses the one-negative-mode interval near the isolated equal-thickness first level, which is automatic for sufficiently small contrast.

Hence for fixed positive normal stiffness the leading gain from contrast is independent of site, and site discrimination occurs at quadratic order. Asymptotically optimal sites maximize the exact positive obstacle price $C_0$, not the free opening alone. This is a distinct regime from (P9); the limits of vanishing spring and vanishing contrast cannot be interchanged without resolving the two-mode splitting. Formula (P15) does not furnish elementary maximizers of $C_0$ for arbitrary aspect ratio.

## 6. Explicit modulus for finite-stiffness global optimization

Here the aim is a two-sided global design recovery with a verifiable exclusion criterion, rather than a formal assertion of convergence of sampled maxima. Let $B$ be the geometric-free bending form of Stage 1 without $D$. Write $c_0=1-\nu^2$, $q_m=m\pi/L$, and expand using L2-normalized longitudinal sines. By the scaled trace inequality in Stage 3,
$$|W_m(y)|^2\le\gamma_m B_m[W_m],\qquad \gamma_m=\frac{2\max(1,1/(q_m b))}{c_0q_m^3}.$$
Use $|\sin a-\sin b|^2\le2|a-b|$ and the one-dimensional fundamental theorem for transverse differences, with $B_m\ge2(1-\nu)q_m^2\int|W_m'|^2$. Cauchy–Schwarz across modes gives
$$
|w(s)|\le\sqrt{C_0^p B[w]},\quad
|w(s)-w(s')|\le(\sqrt{C_x|x-x'|}+\sqrt{C_y|y-y'|})\sqrt{B[w]}, \tag{P16}
$$
where explicit sufficient constants are
$$
C_0^p=\frac4{Lc_0}[(L/\pi)^3\zeta(3)+(L/\pi)^4\zeta(4)/b],\quad
C_x=\frac8{Lc_0}[(L/\pi)^2\zeta(2)+(L/\pi)^3\zeta(3)/b],\quad
C_y=\frac{(L/\pi)^2\zeta(2)}{L(1-\nu)}.
$$
For fixed finite physical $k_n,k_s$, normalize $G_{\rm tot}=1$. A site-independent energy bound for minimizing fields is
$$ U=\sigma_0+[k_n+k_s t^2 q^2/4]/J_1.$$
Use the thin free carrier, zero membrane increments except the free transverse translation that removes transverse shear. Then all positive elastic and membrane works of any minimizer are individually bounded by $U$. Put $D_*^{-1}=D_1^{-1}+D_2^{-1}$. With the axial membrane convention of Stage 4, $m_i\ge Et_i\|u_{i,x}\|_2^2$ by completing the square in the normal strains and $u_i=0$ on the hinge. Thus the L2 norm of the axial interface slip is bounded by
$$Q_s=L\sqrt{U(t_1^{-1}+t_2^{-1})/E}+\tfrac12\sqrt{t_1+t_2}.$$
The footprint area is $A_f=4h_xh_y$ and its translated symmetric difference area is at most $\Delta_f=\min(2A_f,4h_y|x-x'|+4h_x|y-y'|)$. Its two normalized indicator functions differ in L2 norm by $\sqrt{\Delta_f}/A_f$. Test the minimizing field at one site at the other site, and then reverse roles. The exact modulus is
$$
\boxed{|\sigma_{\rm ns}(s)-\sigma_{\rm ns}(s')|\le
2 k_n U D_*^{-1}\sqrt{C_0^p}(\sqrt{C_x|\Delta x|}+\sqrt{C_y|\Delta y|})
+\frac{2 k_s Q_s^2\sqrt{\Delta_f}}{A_f^{3/2}}.} \tag{P17}
$$
No differentiability of active-contact pressure or of a moving point force is required. This is a sufficient, potentially very conservative modulus; it is for finite physical stiffness and the stated support/footprint convention. The hard limit instead uses the transport continuity in Stage 3 (and below).

## 7. Dense admissible hard trials: removing the one-sided convergence limitation

We construct convergent *upper* bounds as well as the dense-contact lower bounds. The essential boundary condition for bending is only the zero end trace, so polynomial trials need not satisfy natural moment/shear conditions.

**Lemma (positive gap approximation).** Nonnegative $H^2$ gaps with zero transverse-end trace can be approximated strongly in $H^2$ by
$$g=x(L-x)p(x,y),$$
with nonnegative polynomial $p$ on the rectangle, chosen as a Bernstein polynomial with nonnegative coefficients after affine mapping to the unit square. For an interior hard pin $s$ and $g(s)=0$, the corresponding dense class is
$$g=x(L-x)|z-s|^2p(x,y),\qquad z=(x,y). \tag{P18}$$

Proof of the unconstrained-pin case: slightly contract the y coordinate into its interval to allow smooth extension there without changing sign, with convergence in H2. In x extend oddly across the zero-trace ends and periodically with period $2L$; the extension is H2, since the first weak derivatives match across the reflecting edge. Smooth with a nonnegative separable mollifier whose x factor is even and decreases with absolute argument, of support less than $L/2$. Near an end the odd-image convolution is an integral against the difference of the kernels at $x-u$ and $x+u$, which is nonnegative for $x,u>0$; away from the end ordinary positive convolution suffices. The other end follows by reflection. Thus smooth approximations are nonnegative and have zero end trace. Divide the resulting smooth function by $x(L-x)$, extending smoothly at the ends by the vanishing trace. The quotient is nonnegative. Bernstein polynomial approximation converges in C2 for a smooth quotient, preserving nonnegativity; rational nonnegative coefficients can be substituted with arbitrarily small error.

For the pinned case one additional cutoff lemma is needed. In two dimensions, if $g\in H^2$ and $g(s)=0$, there are radial smooth cutoffs $0\le\chi_\varepsilon\le1$ vanishing near the pin and equal to 1 outside a fixed interior disk, such that $\chi_\varepsilon g\to g$ strongly in H2. To verify this, use a cutoff of the scaled logarithmic radius on $\varepsilon<r<R$ with $|\nabla\chi|\le C/(r\log(R/\varepsilon))$ and $|D^2\chi|\le C/(r^2\log(R/\varepsilon))$. The multiplication operators are uniformly bounded on the subspace $g(s)=0$. Indeed:
- For $f=\nabla g$, the radial fundamental theorem and Cauchy–Schwarz bound the angular L2 trace at radius $r$ by $C(1+\log(R/r))\|f\|_{H^1}^2$ (choose the outer reference radius in a fixed interior annulus using averaging). Integrating $dr/r$ and dividing by $\log^2(R/\varepsilon)$ controls the $\nabla\chi\,\nabla g$ term.
- A localized Fourier Cauchy–Schwarz estimate gives $|g(s+z)-g(s)|\le C r\sqrt{1+|\log r|}\|g\|_{H^2}$: split the integral of $|e^{i\xi\cdot z}-1|^2/(1+|\xi|^2)^2$ at $1/r$. Its bound is $O(r^2(1+|\log r|))$. Since $g(s)=0$, this controls $D^2\chi\,g$ in L2 by the same radial integral.
- The remaining product terms are bounded directly. For smooth functions vanishing at $s$, $|g|\le Cr$ and $|\nabla g|\le C$, so the two cutoff derivative terms tend to zero (squared bound $O(1/\log(R/\varepsilon))$); the terms multiplied by $1-\chi$ tend to zero by dominated convergence. Smooth functions vanishing at $s$ are dense in the point-zero subspace, by smooth H2 approximation and correction of the point value with a fixed smooth bump. Uniform boundedness extends the convergence to every such $g$.

Multiplying by the nonnegative cutoff preserves the cone and leaves a hole around the pin. Apply the preceding smoothing with sufficiently small coordinate contraction and mollifier support so a smaller hole remains. The smooth nonnegative function can now be divided by $x(L-x)|z-s|^2$, with zero quotient near the pin, and approximated by nonnegative Bernstein polynomials as before. This proves (P18). The logarithmic cutoff is an approximation argument in the energy space, not an assumed physical contact boundary or a claim of a logarithmic physical saturation law.

The second plate displacement can independently be approximated by $x(L-x)$ times signed polynomials (same odd smoothing without the sign condition); define the first as the second plus the gap. Axial membrane displacements are approximated by $x$ times polynomials and the transverse displacement by ordinary polynomials with a rigid-translation gauge. Density follows as in (S3). For positive finite shear stiffness, evaluating the original membrane energy of each such trial (and cancelling transverse average slip by a free translation) provides a valid upper bound, without even solving the membrane inverse. For hard *physical* axial shear, the exact constraint is zero axial interface slip; after approximation correct the averaged residual by adding a multiple of $x$ to one axial membrane field. Its averaged observation is the footprint center x, uniformly positive on the allowed rectangle, so the correction tends to zero in H1. This gives dense admissible trials also in that limit. Alternatively use the exact condensed effective shear stiffness, which remains finite.

## 8. Two-sided exact global classification by analytical-algebraic certificates

This section completes a general convergent classification mechanism, not a finite list of analytic phase surfaces. Let the stiffnesses be fixed, finite or hard in the sense defined above. Enumerate the polynomial trial families of §7 with rational coefficients (nonnegative Bernstein coefficients for the gap). In the hard normal case the factor $|z-s|^2$ is site dependent; every enumerated trial is admissible at every site, with membrane correction in the hard physical shear case if needed. Normalize by the nonzero geometric work. Let $U_j(s)$ be the minimum of the first j trial quotients, omitting identically zero bending fields. Each value is explicit in elementary polynomial integrals (or the exact compliance if condensed). The trial quotient is continuous in the site; the hard physical shear correction uses division by the positive center x. The geometric denominator for a nontrivial enumerated trial is positive for every site because of the end trace and nonzero gap or second field. Thus $U_j$ is continuous, decreases, and converges pointwise to the true first stress by §7.

For lower bounds use $L_j(s)$, the dense finite-contact relaxation with exact analytical kernel entries, described in Stages 3–4. Its finite face eigenproblem test handles any number of negative directions and free poles by inclusion in the finite nonpositive subspace. For hard physical shear one can use the condensed finite limiting effective stiffness and reconstruct the membrane field enforcing the constraint. It increases to the true stress. The earlier compactness argument with moving sites proves uniform convergence of $L_j$, including hard normal stiffness. For the combined hard-normal model the reverse continuity bound transports the bending field by an interior smooth diffeomorphism mapping the pin, preserving gap sign and the end traces, and the bounded footprint shear observations are continuous under H1 convergence and footprint translation. Membrane fields may be kept and corrected for hard physical shear as in §7. Finite stiffness continuity also follows explicitly from (P17). Thus Dini's theorem gives uniform convergence of $U_j$ on the compact site rectangle. The inequalities
$$L_j(s)\le\sigma_{\rm ns}(s)\le U_j(s)$$
hold for exact calculations. For a finite stiffness design grid with cells, use (P17) to add its explicit modulus to $U_j$ evaluated at the cell representative; for hard designs use the supremum of the first-j trial upper envelope on the cell, or individual trial quotients bounded there (continuous rational/polynomial expressions on a compact cell). Grid meshes tending to zero sufficiently fast recover uniform upper bounds, e.g. refine to bound the variation of the finitely many trial quotients by $1/j$. A lower bound on the best achievable stress is the largest $L_j$ evaluated at grid sites. Whenever a cell upper bound lies strictly below this best lower bound, the whole cell is excluded. Intersect the retained cell unions over stages to get nested outer sets of optimizers. Uniform convergence and continuity prove:
1. Global lower and upper optimum values converge to the same exact stress.
2. Every true maximizing site remains in all outer sets.
3. Every compact region disjoint from the optimizer set is excluded at some finite stage (strict value gap).
4. The intersection of the outer sets is exactly the true optimizer set, including ties.

This is a two-sided convergent analytical-algebraic recovery of the full optimizer set for every fixed geometry and stiffness, with finite strict-suboptimality certificates, rather than only a one-sided sampled Rayleigh relaxation. No finite stopping rule for exact ties, uniform convergence rate for active-contact relaxations, or finite elementary expression of general phase boundaries is proved. The kernel entries and finite arithmetic must be bounded rigorously to turn evaluated numerical certificates into interval certificates. This construction supplies the mathematical upper family and proof; a complete global contact/design solver with directed rounding has not been implemented.

## 9. Numerical checks of the new closed laws

Reference $L=1000,b=150,t=1$ mm, $E=200000$ MPa, $\nu=.3$, $\epsilon_x=\epsilon_y=5$ mm, footprint half-dimensions $h_x=h_y=2$ mm (chosen for this example, not physically calibrated). Executed [placement_checks.py](../verification/placement_checks.py):
$$\Phi(70)=.9989602370818705,\quad\bar\Phi(70)=.9989621993807484,$$
$$a/n=1.3626750289970615,\quad b/s_h=3.3622348295633076\,10^{-6},\quad R_{\rm tr}=405288.4756934268.$$
The scaled ratio $b/a=(s_h/n)/R_{\rm tr}$ for positive coefficients. The table gives the left-half leading optimizer $x_*/L$ from (P12), not a finite-stiffness active-contact solution:

| $b/a$ | $d/a=0$ | $d/a=1$ | $d/a=5$ |
|---:|---:|---:|---:|
| .01 | .031726 | .500000 | .500000 |
| .1 | .097491 | .500000 | .500000 |
| 1 | .250000 | .250000 | .250000 |
| 10 | .402509 | .344494 | .171138 |
| 100 | .468274 | .421962 | .331520 |

At equal thickness and physical ratio $s_h/n=1$ the leading balance would lie closer to the end than the allowed clearance, so $x_*/L=.005$. For fixed nonzero thickness contrast and the same ratio the weak-stiffness law instead selects mid-length. The change illustrates the singular nature of the equal-thickness limit; it does not say a particular finite-stiffness fabricated screw has this optimum. The script checked 300 deterministic-seed randomized matrix identities and maximizers against a dense 10001-point longitudinal grid, including the general two-carrier upper bound (P6). These are ordinary floating-point algebraic checks, not independent continuum or experimental validation. No new full active-contact numerical optimum was computed in this stage.

## 10. Status

Closed-form results: dimensionless invariants, finite-stiffness two-carrier upper screen, exact equal-thickness decoupling and midpoint exclusion, joint near-degenerate thickness/stiffness phase law, fixed-normal-stiffness quadratic contrast law (coefficient defined by an exact positive obstacle), explicit finite-stiffness site modulus. Exact convergent global design recovery now has both lower and admissible upper families even for hard normal pins. Remaining open: finite elementary coordinates/phase boundaries in the general finite-stiffness active-contact regime; explicit optimizer of the positive obstacle coefficient in (P15); quantitative convergence rates and interval implementation; contact onset geometry, hard saturation asymptotics and physical validation. Do not equate the convergent classification or a carrier trial with complete finite closed-form solution of the general obstacle problem.


**Stage 6 update:** [Finite phase criteria and hard saturation](06_FINITE_PHASE_AND_SATURATION.md) gives the exact coupled gap reduction below the common ceiling, target inverse shear and inactive-contact criteria, a local finite-stiffness midpoint curvature threshold, and a sharp conditional hard-saturation law. It does not yet establish a universal finite elementary global optimizer or hard contact-force regularity.


**Stage 12 update:** [Direct global normal–shear placement](12_DIRECT_ONE_CONNECTOR_OPTIMUM.md) proves exact finite-stiffness coordinates in a nonempty reference region, with both normal and axial shear work retained for competitors. The sufficient interval-certified wedge is 0<kn<=.001 N/mm and 0<=ksx<=4000 kn, with only (500,+/-70) mm maximizing. It also proves exact finite-small persistence of the strict weak phases and resolves hinge/roller selection by elementary membrane compliance comparisons. The general finite/hard active-contact optimizer is still open; the new certificate is not the entire phase diagram.
