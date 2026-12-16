# Stage 8 — Restrictions on singular hard contact and five-harmonic hard-site bounds

Continuation of Stages 1–7. Two fully coincident isotropic Kirchhoff–Love plates, unequal thickness, common prescribed axial prestress, simple transverse supports, free longitudinal edges, frictionless unilateral contact and one strictly interior normal point connector. No additional connector, prescribed contact shape, finite element discretization or postbuckling amplitude is introduced. The main hard-contact statements concern the normal-only problem below the full normal compatibility ceiling. The radial and pressure arguments are local and also apply to the fixed-shear residual of Stage 7 wherever its additional forcing is locally L2 and the hypotheses of that stage hold. The hard-site comparison and trial bounds below are normal-only.

## 1. Exact radial equation even when the punctured contact mass is infinite

Let $s$ be the hard pin, translated to the origin, $H$ its first stress, and $g=g_H\ge0$, $g(0)=0$. Use the reduced operator (L1), with $S_Hg=D_r\Delta^2g+f$, $f\in L^2$ locally. The punctured residual is a nonnegative measure $\mu$ on the punctured interior, supported on the zero set. Choose a disk of radius $R$ strictly inside the plate. Solve $\Delta^2 h=-f/D_r$ on that disk, for example by a clamped weak solution, and work on a smaller interior disk so $h\in W^{4,2}_{loc}\subset C^{2,\gamma}_{loc}$ for every $0<\gamma<1$. Reduce R if needed. Write $v=g-h$. Then $\Delta^2v=\mu/D_r$ away from the pin, without assuming that $\mu$ has finite mass at the pin.

For $r=Re^{-T}$ define the angular mean
$$U(T)=\frac1{2\pi}\int_0^{2\pi}\Delta v(r,\theta)\,d\theta,$$
initially a.e. in radius. Define $M(T)=\mu(\{Re^{-T}<|z|<R\})$; the outer radius can be chosen with no circle mass, and changing it changes the additive flux constant only. If necessary use one-sided conventions at a circle carrying mass. Testing the distributional equation with radial functions yields
$$
\boxed{U''=\frac{1}{2\pi D_r}(\log(R/|\cdot|))_\#\mu,\qquad
U'(T)=c+\frac{M(T)}{2\pi D_r}\quad\text{a.e.}} \tag{R1}
$$
Here the pushforward is restricted to the disk and to finite positive T; c is a finite constant depending on the outer radius and the solution. Indeed in radial coordinates $\Delta(\operatorname{avg}\Delta v)=r^{-1}(r(\operatorname{avg}\Delta v)')'$, and the substitution $T=\log(R/r)$ reverses the radial flux. This also proves that U has a locally convex representative. If the finite-force class of Theorem L holds, then $U'(T)=F_*/(2\pi D_r)$ in the contact-free punctured neighborhood.

Let $\bar g(r)$ be the circular mean of g. The radial Laplacian equation for $\bar v$ gives
$$r\bar v'(r)=\int_0^r t\,\operatorname{avg}\Delta v(t)\,dt.$$
There is no added constant: $\Delta v\in L^2$ and the integral divided by r tends to zero by Cauchy–Schwarz; a nonzero integration constant would give an inadmissible logarithmic singularity in the continuous field v. Integrate a second time, use $g(0)=0$ and the Taylor expansion of h, to obtain the exact integral representation
$$
\boxed{\frac{\bar g(Re^{-T})}{R^2e^{-2T}}
=\int_0^\infty u e^{-2u}U(T+u)\,du+
\frac{\Delta h(0)}4+O(e^{-\gamma T}).} \tag{R2}
$$
The integral converges by the L2 bound on $\Delta v$ (Cauchy–Schwarz with the radial measure). This identity retains the actual contact pressure, not its replacement by a single point force.

In particular, in the finite-force case it recovers the radial coefficient $F_*/(8\pi D_r)$ in (L3), since $\int_0^\infty u e^{-2u}du=1/4$. If the mass is infinite, $M(T)\to\infty$ and (R1) gives $U'(T)\to\infty$, $U(T)/T\to\infty$, and U is eventually positive and nondecreasing. Hence (R2) proves the necessary condition
$$
\boxed{\lim_{r\downarrow0}\frac{\bar g(r)}{r^2\log(R/r)}=+\infty.} \tag{R3}
$$
This is a circular-mean statement, not an assertion of angular-uniform positivity.

There is also a restriction in the other direction. Since $v\in H^2$, Jensen's inequality gives $\int_0^\infty e^{-2T}|U(T)|^2dT<\infty$. For the infinite class the eventual positivity and monotonicity of U imply $e^{-T}U(T)\to0$ (integrate over $[T,T+1]$); convexity gives $0<U'_+(T)\le U(T+1)-U(T)$ for sufficiently large T. Consequently
$$
\boxed{e^{-T}M(T)\longrightarrow0,\qquad
r\,\mu(\{r<|z|<R\})\longrightarrow0.} \tag{R4}
$$
In the finite-mass case (R4) is automatic. Thus an infinite punctured mass cannot grow at rate $1/r$ or faster. The lower-order L2 forcing has been removed by h, not neglected.

## 2. Exclusion of slowly growing infinite pressure: an angular theorem

The radial mean alone cannot exclude contact along selected directions. The following theorem controls those directions.

**Theorem R (slow-growth exclusion).** Suppose an infinite punctured pressure at an interior hard pin has cumulative mass M as above and
$$
\frac{M(T+1)}{M(T)}\longrightarrow1,\qquad T\to\infty. \tag{R5}
$$
Then the nonnegative hard-gap/contact equations are contradictory. In particular the infinite-force class of Stage 7 cannot have cumulative mass asymptotic to $C[\log(R/r)]^p$ with $C>0,p>0$, or any other unbounded cumulative law satisfying (R5). If a nonisolated pin exists, it necessarily satisfies
$$
\boxed{\limsup_{T\to\infty}M(T+1)/M(T)>1, \qquad M(T)=o(e^T).} \tag{R6}
$$
This does not establish a universal power exponent or imply a positive lower exponential growth rate. Intermittent faster growth is not excluded.

**Proof.** Let $\widetilde\mu$ be a nonnegative compact radial cutoff of $\mu$ equal to it near the pin. The cumulative mass of this measure differs from M by a finite constant at large T. From (R5), for every $\varepsilon>0$ there is $C_\varepsilon$ with $M(T+j)\le C_\varepsilon e^{\varepsilon j} M(T)$ for $T$ sufficiently large and integers $j\ge0$. In particular all weighted moments $\int |z|(1+|\log |z||)^m d\widetilde\mu(z)$ are finite for fixed nonnegative integer m, by partitioning into logarithmic annuli and choosing $\varepsilon<1$. This does not require finite unweighted mass.

Use $\Gamma_R(z)=|z|^2\log(|z|/R)/(8\pi)$, and define the renormalized potential
$$
P(z)=D_r^{-1}\int[\Gamma_R(z-\xi)-\Gamma_R(z)]\,d\widetilde\mu(\xi).
$$
It is locally H2 and C1, including at the pin. To verify H2 convergence on any fixed bounded interior disk, use the estimate $\|\Gamma_R(\cdot-\xi)-\Gamma_R\|_{H^2}\le C|\xi|(1+|\log |\xi||)$ for small $|\xi|$: split the integral of squared second derivatives into the disk of radius $2|\xi|$ and its complement, using the locally integrable squared logarithm on the first and the $O(|\xi|/|z|)$ Hessian difference on the second. Lower derivatives are easier. The explicit first derivative has a uniform translation modulus $C|\xi|(1+|\log |\xi||)$ on compact sets, proving C1 convergence as well. The moment estimates give absolute convergence in these spaces. Distributionally $\Delta^2P=D_r^{-1}\int(\delta_\xi-\delta_0)d\widetilde\mu(\xi)$, the subtraction being understood on smooth tests; the integral is well-defined by the weighted first moment. Near the pin, $g-P$ therefore has biharmonic source equal to the L2 term plus a distribution supported at the pin. Both g and P are H2, and the point-supported H-minus-two structure argument of Stage 7 shows that this distribution is a scalar delta, not a derivative of a delta. Thus locally
$$g=P+c_*\Gamma_R+h_*,$$
where $h_*\in C^{2,\gamma}$ and $c_*$ is a finite real coefficient (not the total hard force when the mass is infinite). The C1 regularity just proved implies $\nabla g(0)=0$ since the gap is nonnegative with value zero.

At $|z|=r$, subtract the constant and affine Taylor terms of each integrand and use $\nabla g(0)=0$; these terms cancel in the total angular variation. The radial $\Gamma_R(z)$ has no angular oscillation. For $t=|\xi|>2r$ the Hessian of $|z|^2\log(|z|/R)$ at $-\xi$ is $(2\log(t/R)+1)I+2\xi\xi^T/t^2$. Its isotropic part contributes no angular variation; the anisotropic part and the Taylor error $O(r^3/t)$ bound the angular difference from the circular mean by $Cr^2$ per unit mass. For $t\le2r$ scale $z=r\omega,\ \xi=r\eta$. The $\log r$ terms cancel *exactly* in
$$\Gamma_R(z-\xi)-\Gamma_R(z)-\Gamma_R(-\xi)-\nabla\Gamma_R(-\xi)\cdot z,$$
since $|z-\xi|^2-|z|^2-|\xi|^2+2z\cdot\xi=0$. The residual angular difference is bounded by $Cr^2|\eta|(1+|\log|\eta||)$, using bounded first derivatives of $|w|^2\log |w|$ on $|w|\le3$. It follows that
$$
\sup_\theta|g(r,\theta)-\bar g(r)|
\le C r^2\left[1+M(T+1)+
\int_{0<|\xi|\le2r}\frac{|\xi|}{r}
(1+|\log(|\xi|/r)|)\,d\widetilde\mu(\xi)\right]
\le C' r^2 M(T). \tag{R7}
$$
The last estimate uses the annuli $re^{-(j+1)}<t\le re^{-j}$: their mass is bounded by $C_\varepsilon e^{\varepsilon(j+1)}M(T)$ and the weight by $C(1+j)e^{-j}$, a summable product. The annulus $r<t\le2r$ is handled by $M(T+1)$.

For every fixed positive integer N, (R5) gives $M(T-N)/M(T)\to1$. Integrate (R1) over $[T-N,T]$; since U is eventually positive,
$$\liminf_{T\to\infty}U(T)/M(T)\ge N/(2\pi D_r).$$
As N is arbitrary, the ratio tends to infinity. Equation (R2) gives $\bar g(r)/r^2\ge U(T)/4+O(1)$, so (R7) implies $g(r,\theta)>0$ for every direction and all sufficiently small positive r. The pressure vanishes in that punctured disk by complementarity, contradicting infinite mass. This proves Theorem R. The final necessary condition (R6) uses monotonicity of M and (R4).

### Explicit logarithmic power diagnostic

If formally $M(T)\sim C T^p$, $p>0$, (R1) yields $U(T)\sim C T^{p+1}/[2\pi D_r(p+1)]$. Equation (R2), with dominated convergence using the polynomial growth, yields
$$
\bar g(r)\sim \frac{C}{8\pi D_r(p+1)}r^2[\log(R/r)]^{p+1}.
$$
The estimate (R7) is $O(r^2[\log(R/r)]^p)$, so the leading positive term is uniform in angle. This explicitly explains the contradiction for logarithmic powers. These are diagnostic asymptotics of a hypothesized pressure, not a new physical gap class. For an actually isolated pin the finite-force $r^2\log(R/r)$ law and $1/k_n$ saturation of Stage 7 remain valid.

## 3. A strict comparison between hard sites from a single exact critical field

For normal-only unequal thickness, let $H(s)$ be the hard first stress at an admissible pin s. Let $g_s$ be any hard critical gap at that stress. If $t\ne s$ is a second admissible site with $g_s(t)=0$, then
$$
\boxed{H(t)<H(s).} \tag{R8}
$$
This is not a two-connector problem: t and s are alternative positions of the same connector. It holds without uniqueness or the one-negative-mode assumption, as long as the previously proved strict bounds $\sigma_0<H(s)<s_C$ hold.

Proof: the critical field at s is admissible for the hard problem at t, so $H(t)\le H(s)$. If equal, the same gap is critical at both sites at the same reduced stress H. Its residual $\mathcal T=S_Hg_s$ is nonnegative on each of the cones of nonnegative tests vanishing at s or at t, by the hard first variation. For any nonnegative energy test v choose a smooth $0\le\chi\le1$ equal to zero near s and one near t. Then $\chi v$ vanishes at s and $(1-\chi)v$ vanishes at t, so $\mathcal T(v)\ge0$. But for the positive first free carrier e one has $\mathcal T(e)=S_0(H)\langle g_s,e\rangle<0$ below the common ceiling and above the thin free stress. This contradiction proves strictness.

Thus every other zero-gap site of a hard critical field is strictly inferior to the pin that produced that field. In particular a hard maximizer cannot belong to the zero set of a different hard critical field (except its own pin); any two distinct maximizing sites have strictly positive gap at the other site in every critical field. This yields a new exact exclusion criterion from one solved field. It does not assert that the pin cannot be a limit of strictly inferior zero sites, or that the hard maximizer is unique. With moving shear footprints the reduced operator changes, so the same comparison cannot be used without further analysis.

## 4. Five-harmonic admissible relative field and exact common-field elimination

Return to normal-only. Use the exact free transverse profile $\Phi(y)$ and $q=\pi/L$, set $c=\cos(qx_0)$ and $z=c^2$. Define
$$
h(x,y)=\Phi(y)\sin(qx)[\cos(qx)-c]^2
\left[1-\frac{(\cos(qx)-c)^2}{4}\right].
$$
It is nonnegative everywhere, since $|\cos(qx)-c|\le2$, and satisfies both end traces and $h(x_0,y_0)=0$ at every transverse position. It is a single explicit admissible hard *gap*, not an assumed actual gap. Expanding in the first five sine harmonics gives $h=\Phi\sum_{m=1}^5 a_m\sin(mqx)$ with
$$
\begin{split}
a_1&=7/32+5z/8-z^2/4,\\
a_2&=c(-3/4+z/2),\\
a_3&=13/64-3z/8,\qquad a_4=c/8,\qquad a_5=-1/64.
\end{split} \tag{R9}
$$
The coefficients follow by repeated multiplication by $\cos(qx)$, using $\cos u\sin(mu)=[\sin((m+1)u)+\sin((m-1)u)]/2$. In contrast to the two-field trial of Stage 7, allow the common field in the same five-harmonic transverse-profile trial space to adjust independently in each harmonic. This is exact minimization in the trial space, not the full domain solution.

Let $\tau_m$ be the explicit first-plate trial stress of $\Phi\sin(mqx)$ as defined in Stage 7 §6, $\rho=t_2/t_1>1$. The second-plate trial stress is $\rho^2\tau_m$. With $J=t_1G[\phi]$ and after dividing by J, the two plate free quadratic coefficients in harmonic m are $m^2(\tau_m-\sigma)$ and $m^2\rho(\rho^2\tau_m-\sigma)$. For $\sigma<s_C$ their sum is positive by the full compatibility minimum. At the prescribed gap coefficient $a_m$, exact minimization over the two plate coefficients gives the reduced value
$$
s_m(\sigma)a_m^2,\qquad
s_m(\sigma)=m^2\frac{(\tau_m-\sigma)\rho(\rho^2\tau_m-\sigma)}
{(\tau_m-\sigma)+\rho(\rho^2\tau_m-\sigma)}. \tag{R10}
$$
The two reconstructed coefficients are respectively the second free coefficient divided by the sum, and the negative of the first divided by the sum, times $a_m$. They have exactly gap h. Orthogonality in x applies to all work terms. All transverse integrals defining $\tau_m$ are elementary hyperbolic products as in Stage 7. The exact trial is independent of the contact topology; normal spring work vanishes for any k because h is zero at the pin.

Consequently the sign test for the entire admissible transverse interval is
$$
\boxed{
\begin{aligned}
p_\sigma(z)={}&s_1(7/32+5z/8-z^2/4)^2
+s_2z(-3/4+z/2)^2\\
&+s_3(13/64-3z/8)^2+s_4z/64+s_5/4096<0
\quad\Longrightarrow\quad H(x_0,y_0)<\sigma .
\end{aligned}} \tag{R11}
$$
Equality gives $H\le\sigma$. This is an elementary quartic polynomial in z at fixed target. The boundaries of the excluded intervals are quartic roots (or roots of lower degree in degeneracies); no contact-domain approximation enters this implication. The same exclusion holds for finite normal stiffness at a competing finite-k target, but not automatically for added shear.

For each z the trial stress $U_5(z)$ is the unique root of $p_\sigma(z)=0$ between $\sigma_0$ and $s_C$. Indeed each coefficient strictly decreases in stress by the envelope identity at fixed harmonic gap, $p_{\sigma_0}>0$ because higher modes are present, and $p_\sigma\to-\infty$ as $\sigma\uparrow s_C$ because $s_1\to-\infty$ and $a_1>0$ for $0\le z\le1$. Its root is a Rayleigh upper bound for the true hard stress. The trial is not claimed to be optimal within all admissible fields. Taking the minimum of this upper bound and all previous admissible bounds is allowed.

For completeness, the same exact common-field elimination on Stage 7's three-harmonic gap gives the quadratic test $s_1(z+1/4)^2+s_2z+s_3/16<0$. It improves the older two-field three-harmonic trial. The five-harmonic trial further improves the important central region, though it need not dominate at every site.

### Reference geometry and global value bound

Use the previous $1000\times150$ mm geometry, $t_1=1,t_2=2$ mm, $E=200000$ MPa, $\nu=.3$, with 5 mm clearance. Stage 7's central hard bilateral lower diagnostic exceeds $.489740$ MPa (with analytical longitudinal tail margin; arithmetic not interval-rounded). Evaluating (R11) at this target gives the approximate polynomial coefficients in increasing powers:
$$[.04325628,-2.43617855,-1.39384647,2.51282997,-.46316528].$$
Its four numerical roots are approximately $-.72294549,.01758446672,1.63359910,4.49710382$. Only one lies in $[0,1]$; the polynomial is negative for $z>.01758446672$ up to 1. The corresponding reference longitudinal interval is approximately
$$
\boxed{457.6653648\le x_0\le542.3346352\quad{\rm mm}.} \tag{R12}
$$
This is an evaluated exclusion, not an outward-rounded numerical certificate. A convenient robust algebraic check avoids needing accurate quartic roots: on $[.0176,1]$ the five Bernstein coefficients of $p_{.489740}(.0176+(1-.0176)v)$ are approximately $[-.00003856754,-.60984296,-1.42264691,-1.85056076,-1.73710404]$, all strictly negative. Exact negativity of these coefficients suffices for the slightly more conservative interval $[457.64656,542.35344]$ mm. Bernstein coefficients are obtained from power coefficients $b_j$ of a degree-n polynomial by $B_i=\sum_{j=0}^i b_j\binom ij/\binom nj$. Nonnegativity of the Bernstein basis proves the sign test on $[0,1]$. The numerical coefficient evaluations have not been interval-enclosed.

At the slightly larger trial target $.490285$ MPa the Bernstein coefficients on the entire z interval $[0,1]$ are approximately
$$[-.00004201902,-.67084300,-1.61604224,-2.13715195,-2.05517411].$$
Their negativity is the analytic sign criterion for a *global* upper bound, not just an inference from sampling the central site. Hence the new evaluated optimum bracket is
$$
\boxed{.489740\ \lesssim H_{\rm best}\ \lesssim .490285\ {\rm MPa},} \tag{R13}
$$
where the notation emphasizes ordinary floating-point evaluations of the exact inequalities. The bracket width is $.000545$ MPa, about $.111284$ percent of the lower value. The central five-harmonic trial root is $.490284528892$ MPa. A table of approximate trial roots:

| x0 (mm) | five-harmonic upper trial MPa |
|---:|---:|
| 5 | .479608022115 |
| 250 | .473643709589 |
| 400 | .486988016116 |
| 450 | .489518419993 |
| 455 | .489667518877 |
| 458 | .489748760795 |
| 460 | .489799556902 |
| 500 | .490284528892 |

The previous trial is tighter at some remote sites, so use both. The new numerical remaining length is about 84.67 mm, compared with 142.43 mm at Stage 7. All transverse coordinates remain candidates; no exact transverse optimum, unique maximizing site or actual hard contact field is inferred from these bounds.

## 5. Status

This stage gives an exact radial pressure-to-gap transform including the hypothetical infinite-force class; angular exclusion of slowly growing infinite mass; a strict alternative-hard-site comparison theorem; and explicit quartic hard design exclusion with a tighter global value bracket. It does not prove universal pin isolation. Any remaining nonisolated pin would require more rapid growth at some logarithmic scales than allowed by (R5), but still obey (R4); whether that is compatible with the full contact problem is unresolved. The local radial law does not specify the global free boundary. Full finite-stiffness normal/shear phase surfaces, exact optimal coordinates, a rigorously enclosed numerical root or optimum, and independent physical validation remain open. All prior convergent two-sided solution mechanisms remain available. No claim of a finite elementary solution for every geometry is made.

Verification: equivalent numerical code executed during this turn checked 20 radial integral identities (integer powers of T) and 100 deterministic-seed randomized five-harmonic expansion and quartic identities. The free transverse integrals, quartic roots, Bernstein sign coefficients and trial roots were evaluated locally in ordinary floating point. The reference lower comparison uses the previously obtained Stage 7 Green tail margin; no new independent whole-domain contact solution or interval arithmetic was run. See [radial_and_site_checks.py](../verification/radial_and_site_checks.py).


**Stage 9 update:** [Singular contact and site sensitivity](09_SINGULAR_CONTACT_AND_SITE_SENSITIVITY.md) establishes actual existence of infinite hard reactions in the global plate family (when interior sites can approach a supported end), rather than treating the infinite-force class as purely hypothetical. It also classifies homogeneous subquadratic local solutions and proves the local slit-cell saturation law; transfer of that cell to the full rectangular problem remains open.
