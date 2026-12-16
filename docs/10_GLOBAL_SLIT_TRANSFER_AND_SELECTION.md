# Stage 10 — Sharp conditional global slit transfer, explicit cell bounds and optimal-site saturation selection

Continuation of Stages 1–9. Retain the normal-only model of two fully coincident isotropic Kirchhoff–Love rectangles, unequal thickness, common prescribed axial stress, simply supported transverse ends, free longitudinal edges, frictionless unilateral contact and one interior point connector. The proofs below use the one-negative-mode interval at the hard stress, the exact reduced operator L1, and the fixed positive first-carrier normalization of F15. No second connector or change of contact law is introduced. The fixed-shear extension is not asserted here. The principal result is a **conditional but two-sided transfer**: the sole local asymptotic hypothesis is strong annular convergence to the Stage 9 slit. Neither existence of that blow-up at every infinite-force site nor exact global placement coordinates is proved.

## 1. Exact radial cell maximizer

Use the normalization of S13–S19, with unit slit $G(r,\theta)=r^{3/2}\sin^3(\theta/2)$ on $0\le\theta\le2\pi$, periodically continued. Let
$$
\mathscr J(w)=3\int_0^\infty(1-w(re_1))r^{-3/2}\,dr-\int_{\mathbb R^2}(\Delta w)^2,\qquad
\mathcal C_\infty=\sup_w\mathscr J(w).
$$
The initial class is compactly supported $H^2$ functions with $w(0)=1$ and $G+w\ge0$. This is exactly the increasing disk limit in S16. On the contact ray $w\ge0$; for radial w this is equivalent to nonnegativity everywhere.

The radial subproblem has the exact unique maximizer
$$
\boxed{w_{\rm rad}(r)=
\begin{cases}
1+15u^2-6u^2\log u-16u^{3/2},&u=r/R_0\le1,\\
0,&r>R_0,
\end{cases}
\quad R_0=(12\pi)^{2/3}.} \tag{T1}
$$
At zero use the continuous value 1. Its derivative in u is $24\sqrt u[\sqrt u(1-\frac12\log u)-1]\le0$, since with $v=\sqrt u$ the function $v(1-\log v)$ increases to 1. Hence the profile is nonnegative. Its first two derivatives and value vanish at the outer radius, and its Hessian is square integrable at zero. On $0<r<R_0$ it satisfies
$$\Delta^2w_{\rm rad}=-3/(4\pi r^{5/2}).$$
This follows from $\Delta^2 r^{3/2}=9r^{-5/2}/16$ and $16/R_0^{3/2}=4/(3\pi)$. At the outer circle $\Delta w$ is continuous and its radial derivative jumps from $-6/R_0^3$ to zero, giving a positive boundary measure. For a radial compactly supported variation v with $v(0)=0$, integration by parts gives
$$
\int\Delta w_{\rm rad}\Delta v
=-\frac32\int_0^{R_0}v(r)r^{-3/2}\,dr
+\frac{12\pi}{R_0^2}v(R_0).
$$
First verify on smooth radial v vanishing at zero (there is no inner boundary term), then by density in the point-zero H2 subspace using the point evaluation and the Hölder embedding with exponent greater than 1/2. For any competing radial admissible field $w_{\rm rad}+v$, one has $v(r)\ge0$ for $r\ge R_0$. The exact objective difference is therefore
$$
\mathscr J(w_{\rm rad}+v)-\mathscr J(w_{\rm rad})
=-3\int_{R_0}^\infty v(r)r^{-3/2}dr
-\frac{24\pi}{R_0^2}v(R_0)-\|\Delta v\|_2^2\le0.
$$
Equality implies v=0. This proves optimality over every compactly supported radial trial, not only a polynomial family. Direct integration, with $f(u)=w_{\rm rad}(R_0u)$, gives
$$
\int_0^1(1-f)u^{-3/2}du+2=16/3,\quad
2\pi\int_0^1(f''+f'/u)^2u\,du=48\pi .
$$
Consequently
$$
\boxed{\mathcal C_{\rm rad}=16/\sqrt{R_0}-48\pi/R_0^2=2(18/\pi)^{1/3}.} \tag{T2}
$$
It strictly improves the quartic radial trial S17. The radial solution is **not** optimal among general 2D fields: add a small nonnegative smooth bump supported strictly within $0<r<R_0$, away from the contact ray. It preserves feasibility and leaves the ray integral unchanged. Its first variation in $\mathscr J$ is $-2\int\Delta w_{\rm rad}\Delta v>0$ by the strictly negative interior biharmonic source. The quadratic cost of the bump is of second order. Hence $\mathcal C_\infty>\mathcal C_{\rm rad}$.

## 2. Explicit two-dimensional dual upper bound

For any $R>0$ define the compact distribution
$$
L_R(w)=3\int_0^R[w(0)-w(re_1)]r^{-3/2}dr+
6R^{-1/2}[w(Re_1)-w(0)].
$$
It annihilates affine functions. On the admissible class, the ray integral beyond R is at most $6/\sqrt R$ after the factor 3, and $w(Re_1)\ge0$, $w(0)=1$. Therefore
$$
\mathscr J(w)\le 12/\sqrt R+L_R(w)-\|\Delta w\|_2^2.
$$
The homogeneous bending dual norm at R=1 is explicit. For a smooth test, twice integrate its restriction to the ray:
$$L_1(w)=\int_0^1 K(t)w_{xx}(t,0)dt,\qquad K(t)=12(\sqrt t-t),$$
with K extended by zero. The first moment cancels exactly. With Fourier transform $\widehat f(\xi)=\int e^{-i\xi x}f(x)dx$, the squared dual norm in the norm $\|\Delta w\|_2$ is
$$
N=(2\pi)^{-2}\int_{\mathbb R^2}
\frac{\xi_x^4|\widehat K(\xi_x)|^2}{(\xi_x^2+\xi_y^2)^2}\,d\xi
=\frac1{8\pi}\iint_{\mathbb R^2}\frac{(K(x)-K(y))^2}{(x-y)^2}\,dx\,dy .
$$
The second equality uses $\int (a^2+\xi_y^2)^{-2}d\xi_y=\pi/(2|a|^3)$ and the real-line Fourier identity for the difference seminorm. Its integrals are finite, including near the square-root endpoint. In the interior square the integrand after dividing by 144 is $[1/(\sqrt x+\sqrt y)-1]^2$. The two needed integrals are $I_1=8(1-\log2)/3$ and $I_2=4\log2-2$ for the first and second powers of $1/(\sqrt x+\sqrt y)$, obtained by setting $y=xt$ on the lower triangle. The two exterior contributions are $2(O_1+O_2)$, with
$$O_1=\int_0^1(1-\sqrt x)^2dx=1/6,\quad
O_2=\int_0^1\frac{x(1-\sqrt x)}{1+\sqrt x}dx=17/6-4\log2.$$
This yields
$$N=\frac{6(4\log2-1)}{\pi}.$$
By scaling, $\|L_R\|_*^2=RN$; thus completing the scalar square gives $\mathscr J(w)\le12/\sqrt R+RN/4$. Its minimizing R is $(24/N)^{2/3}$. Combining with T2,
$$
\boxed{2(18/\pi)^{1/3}<\mathcal C_\infty\le9[(8\log2-2)/\pi]^{1/3}.} \tag{T3}
$$
Numerically the two constants are 3.578800915758598 and 9.369977421450216. This is a rigorous closed interval with strict lower endpoint, not the exact unrestricted 2D constant. The upper bound does not assume radiality, nonnegativity of w off the ray, a finite contact radius or regularity of an unknown cell optimizer. All estimates extend from smooth tests by the H2 norm and local point/trace continuity.

## 3. Completion of the cell class

Let $\mathcal W$ consist of locally H2 fields on the entire plane with $D^2w\in L^2$, $w(0)=1$, $G+w\ge0$. Define the ray integral in $\mathscr J$ by its positive and negative parts; near zero it is absolutely convergent by local Hölder regularity (exponent greater than 1/2), and at infinity its positive part is integrable because $w\ge0$ on the ray. A divergent negative part gives $\mathscr J=-\infty$. Then
$$
\boxed{\sup_{w\in\mathcal W}\mathscr J(w)=\mathcal C_\infty.} \tag{T4}
$$
Proof. A cutoff construction at infinity is needed because finite Hessian energy does not imply global H2 or exclude affine growth. Put $t=\log r$. For a fixed sufficiently large reference circle where the traces are finite, the angular L2 function $\nabla w(e^t\theta)$ has square-integrable t derivative on the exterior cylinder: $\partial_t\nabla w=e^t D^2w\,\theta$, and the squared norm integrates to at most the exterior Hessian energy. The fundamental theorem and Cauchy–Schwarz, splitting at any fixed large t, give
$$\|\nabla w(e^t\theta)\|_{L^2_\theta}=o(\sqrt t).$$
Indeed the initial constant divided by $\sqrt t$ vanishes and the tail derivative norm can be made arbitrarily small. Radial integration of $w$ gives
$$ e^{-t}\|w(e^t\theta)\|_{L^2_\theta}=o(\sqrt t),$$
using the preceding bound under the exponential convolution $\int^t e^{u-t}\|\nabla w(e^u\theta)\|du$. These statements use the locally absolutely continuous angular-L2 representatives, or equivalently hold in the integral estimates below.

Choose smooth radial cutoffs $\chi_T=1$ for $r\le e^T$, zero for $r\ge e^{2T}$, between zero and one, with derivative bounds $C/(rT)$ and $C/(r^2T)$. The squared L2 norms of $\nabla\chi_T\nabla w$ and $D^2\chi_T\,w$ are bounded by constants times $T^{-2}\int_T^{2T}o(t)dt=o(1)$. The remaining Hessian error tends to zero by its square integrability. Hence $D^2(\chi_Tw)\to D^2w$ strongly. In particular the global identity $\|\Delta w\|_2=\|D^2w\|_2$ follows from the compact-support identities. Feasibility is preserved because $G+\chi_T w=(1-\chi_T)G+\chi_T(G+w)\ge0$, and the pin value is unchanged. If the ray integral is finite, it converges under these cutoffs by integrability at infinity of $w(re_1)r^{-3/2}$ and because the cutoffs equal one near zero. Fields of objective minus infinity are irrelevant to the supremum. This proves T4.

The completed class also attains its maximum: a maximizing sequence has bounded global Hessian norm by the dual estimate in §2 (extended by the cutoff just proved). On every fixed ball, the second-order Poincare inequality gives approximation by an affine function with H2 error bounded by the Hessian norm. The pin value bounds its constant term, and the lower obstacle bound at two pairs of opposite points bounds its two slopes in both directions. Thus the sequence is locally H2 bounded, and weak local H2 / strong local C0 compactness gives a feasible limit. The ray term near zero is uniformly integrable by the local Hölder bound of exponent greater than 1/2; elsewhere use local uniform convergence and Fatou on the nonnegative ray values beyond 1. Together with lower semicontinuity of the energy, this gives upper semicontinuity of the objective and attainment. This argument does not assert a compactly supported optimizer, a finite contact radius or uniqueness in the completion (the Hessian seminorm annihilates affine functions).

## 4. Two-sided transfer to the full rectangular hard critical gap

Let $H$ be the normal-only hard first stress in the one-negative-mode interval, with normalized hard critical gap $g_H$ satisfying $\langle g_H,e\rangle=1$ and $g_H(s)=0$. The free carrier e, the reduced form $S_H$, and its coercive restriction to $e^\perp$ are as in F15. Assume the actual hard field has a nonzero strong slit blow-up in the sense of S20, i.e. after a fixed rotation,
$$ R^{-3/2}g_H(s+Rz)\longrightarrow A G(z)
\quad\text{strongly in }H^2(\{1/2<|z|<1\}),\quad R\downarrow0,\quad A>0. \tag{T5}$$
This is a hypothesis about the actual global solution, with convergence as R tends to zero, not just along an unspecified sequence. It is the **only new local asymptotic hypothesis** of the transfer. It implies strong H2 convergence on every fixed rescaled ball: decompose the ball into dyadic annuli, use the convergence on each rescaled annulus and the uniform small-scale H2 bound from T5. The squared derivative norms of order m on annulus j carry the summable factors $2^{-j(5-2m)}$ for $m=0,1,2$. Dominated summation proves strong convergence on the full ball, including zero. Fixed larger balls follow by scaling. In particular the convergence is locally uniform by the two-dimensional H2 embedding.

Define the fixed-hard-target energy deficit
$$
\ell(a)=V(0)-V(a),\quad V(a)=\min_{g\ge0,\ \langle g,e\rangle=1,\ g(s)=a}S_H[g-e].
$$
By F15 and $S_H[g_H]=0$ this is exactly $-\min S_H[g]$ on the indicated section (since $S_H[g]=S_0(H)+S_H[g-e]$). Then the sharp transfer theorem is
$$
\boxed{\ell(a)\sim D_r A^{4/3}\mathcal C_\infty\,a^{2/3}\qquad(a\downarrow0).} \tag{T6}
$$
The proof below controls the full field and the nonlocal operator, including all contact outside the rescaled neighborhood. No separate pressure-tail asymptotic or prescribed global contact shape is assumed.

### 4.1 Recovery (lower estimate of the deficit)

For any compactly supported admissible cell field w, choose a smooth nonnegative compact bump $\zeta$ equal to 1 on a neighborhood of its support, including zero. For fixed $\varepsilon>0$ put $b_a=a/(1+\varepsilon)$ and $r_a=(b_a/A)^{2/3}$. The trial
$$g_H(z)+b_a(w+\varepsilon\zeta)((z-s)/r_a)$$
is nonnegative for sufficiently small a: inside the support of w use the local uniform convergence of $g_H(s+r_a z)/b_a$ to G and the added positive margin; outside it the added field is nonnegative. Its pin opening is exactly a. To restore carrier normalization, subtract a multiple of a fixed smooth bump supported in a region of strictly positive $g_H$ away from s, with nonzero carrier integral. The multiple is $O(b_a r_a^2)$ by compact support and bounded e; either sign preserves positivity for small a. This correction has negligible H2 norm and energy at the scale $b_a^2/r_a^2$ (even its cross term with the bounded hard field is $O(b_a r_a^2)$).

For the scaled compact perturbation h, the principal term is exactly $D_r\int(\Delta h)^2$ and its cross term with $g_H$ is $D_r\int\Delta g_H\Delta h$; the determinant term of the bending form cancels for compact interior perturbations by the null-Lagrangian identity. The lower-order cross term is $\int f_H h$ by L2, with $f_H\in L^2$ from L2; its magnitude is $O(b_a r_a)$, which is little-oh of $b_a^2/r_a^2$ because $r_a^3/b_a=b_a/A^2\to0$. The lower-order quadratic terms are also negligible: the geometric work is $O(b_a^2)$ and the bounded L2 operator work is $O(b_a^2r_a^2)$. By T5 the rescaled principal cross term converges to the distributional pairing of $\Delta^2G$ from S15. Thus the normalized deficit of this trial at scale $D_r b_a^2/r_a^2$ tends to
$$-2\langle\Delta^2G,w+\varepsilon\zeta\rangle-\|\Delta(w+\varepsilon\zeta)\|_2^2.$$
Let $\varepsilon\downarrow0$ (the ratio of the energy scales based on b and a tends to one); then take the supremum over compact cell trials. This proves $\liminf \ell(a)/(D_r A^{4/3}a^{2/3})\ge\mathcal C_\infty$.

### 4.2 A priori scale estimate (no pressure-tail assumption)

Let $g_a$ be the unique normalized minimizer defining V(a), set $h_a=g_a-g_H\perp e$, and let $\mathcal T=S_Hg_H$ denote the hard residual. At the fixed stress H,
$$\ell(a)=-2\mathcal T(h_a)-S_H[h_a].$$
For any smooth $0\le\chi\le1$ supported strictly inside the plate and equal to one near s,
$$\mathcal T((1-\chi)h_a)\ge0. \tag{T7}$$
Indeed $(1-\chi)g_a$ is nonnegative and vanishes at s, so the hard first-variation inequality applies. Both $(1-\chi)g_H$ and $\chi g_H$ are nonnegative hard tests; their residual works sum to $\mathcal T(g_H)=0$ and hence both are zero. Subtraction proves T7, including for contact at the outer boundary. This is the essential far-field sign estimate and does not require the pressure to have finite mass at s.

Set now $r=(a/A)^{2/3}$, $w_a(z)=h_a(s+rz)/a$ on the rescaled plate, and $X_a=\|h_a\|_{H^2(\Omega)}/(a/r)$. On every fixed rescaled ball the Hessian norm of $w_a$ is bounded by $X_a$. By $w_a(0)=1$ and $w_a\ge-g_H(s+rz)/a$, the affine estimate used in §3 gives $\|w_a\|_{H^2(B_2)}\le C(1+X_a)$; the obstacle bound there is uniform by T5. For a cutoff equal to one on $B_r(s)$ and supported in $B_{2r}(s)$, L2 and the strong rescaled bounds on $g_H$ therefore give
$$
|\mathcal T(\chi h_a)|\le C(a/r)^2(1+X_a).
$$
In this inequality the L2 forcing has the bound $C a r(1+X_a)=o((a/r)^2)(1+X_a)$. The positive complement satisfies $S_H[h_a]\ge c\|h_a\|_{H^2}^2$. Since $\ell(a)\ge0$ for sufficiently small a (for example by convex interpolation with e, or the recovery estimate), T7 implies $cX_a^2\le C(1+X_a)$. Therefore
$$\boxed{\|g_a-g_H\|_{H^2}=O(a/r)=O(a^{1/3}).} \tag{T8}$$
This bound is on the actual global minimizing perturbation, not a local ansatz.

### 4.3 Compactness and sharp upper estimate of the deficit

Take any sequence $a\downarrow0$ realizing the limsup. By T8 and the affine argument on every fixed ball, a subsequence of $w_a$ converges weakly locally H2 and strongly locally C0 to a field w in $\mathcal W$: it has $w(0)=1$, $G+w\ge0$, and globally square-integrable Hessian by exhaustion of balls. For fixed rescaled radius B choose a smooth radial cutoff $\chi_B$ equal to one on $B_B$, zero outside $B_{2B}$, obtained by dilation of a fixed nonincreasing radial profile. Applying T7 at the physical radius rB and using T5 yields
$$
\limsup\frac{-2\mathcal T(h_a)}{D_r(a/r)^2}
\le -2\langle\Delta^2G,\chi_B w\rangle
=3\int_0^\infty[1-\chi_B(re_1)w(re_1)]r^{-3/2}dr .
$$
Here r in the final integral is a dummy cell radius. The convergence of the cross pairing uses strong H2 of the rescaled hard field and weak H2 of the compactly cut perturbation. The locally L2 lower-order term is little-oh by the same scaling as above.

For the global quadratic cost the required sharp inequality is
$$
\liminf\frac{S_H[h_a]}{D_r(a/r)^2}\ge \int_{\mathbb R^2}(\Delta w)^2. \tag{T9}
$$
It is important not to simply discard the negative geometric work. To prove T9, put $z_a=h_a/(a/r)$, bounded in the original H2 energy space, and pass to a weak limit $z_*$ in $e^\perp$. By bilinearity and weak convergence,
$$S_H[z_a]=S_H[z_*]+S_H[z_a-z_*]+o(1).$$
The first term is nonnegative by complement coercivity. The lower-order part of $S_H-D_r B$ is compact in H2 by L1 and Rellich compactness (it consists of a first-derivative form and a bounded L2 operator). It tends to zero on $z_a-z_*$. The bending density $B$ is nonnegative pointwise for the isotropic Poisson range. For any fixed B, its integral over $B_{rB}(s)$ gives a lower bound on the full bending work of $z_a-z_*$. The local bending norm of the fixed $z_*$ tends to zero by absolute continuity of the integral. Rescaling and weak lower semicontinuity then bound the liminf below by the bending integral of w over $B_B$. Let B tend to infinity. The identity between the entire-plane bending, Hessian and squared-Laplacian energies for w follows from the compact cutoff approximation of §3 and the null-Lagrangian identity. This proves T9 without assuming absence of a global smooth perturbation at the same scale.

Finally let B tend to infinity in the ray term. On the ray $w\ge0$, so beyond radius 1 monotone convergence of $\chi_B w$ applies. Near zero the cutoff eventually equals one and the integral is finite by Hölder regularity. If the negative tail were infinite the limsup would be minus infinity, contradicting the recovery lower bound. Therefore the resulting upper estimate is
$$\limsup\frac{\ell(a)}{D_r(a/r)^2}\le \mathscr J(w)\le\mathcal C_\infty,$$
where the final inequality uses T4. This completes the two-sided proof of T6.

In particular the exact exponent and coefficient of the energy deficit are transferred with no additional assumed pressure-mass rate, independent contact-tail hypothesis or independently imposed local-cell energy equivalence. The existence of the strong blow-up T5 itself is still a separate and unsolved global regularity problem.

## 5. Exact global stress and reaction law conditional on T5

Put $c=D_rA^{4/3}\mathcal C_\infty$. Equations F18 and T6 now give the full rectangular critical-stress law, not just the principal local disk energy:
$$
\boxed{
H-\sigma(k,s)\sim
\frac{2D_r^{3/2}A^2\mathcal C_\infty^{3/2}}{3\sqrt3\,\mathcal G_H}\,k^{-1/2}.} \tag{T10}
$$
The fixed-hard-target minimizing opening is $\tilde a_k\sim(c/(3k))^{3/4}$ by the scalar rescaling argument in F21. The opening at the actual moving critical stress has the same leading coefficient. Indeed the variational comparison estimate of Stage 7 §4, with the two minimizers at the fixed and moving targets, gives
$$\sqrt k\,|a_k-\tilde a_k|\le C|H-\sigma(k,s)|=O(k^{-1/2}).$$
The error is $O(k^{-1})=o(k^{-3/4})$. Hence for the actual critical field,
$$
\boxed{a_k\sim(c/(3k))^{3/4},\qquad F_k=ka_k\sim(c/3)^{3/4}k^{1/4}.} \tag{T11}
$$
By S20, the slit amplitude can be eliminated in favor of the location gradient. In the same hypotheses,
$$
\boxed{\lim_{k\to\infty}\sqrt{k}\,[H-\sigma(k,s)]
=\frac{8\mathcal C_\infty^{3/2}}{27\pi\sqrt3}\sqrt{D_r}\,|\nabla_s H(s)|.} \tag{T12}
$$
The multiplier of $\sqrt{D_r}|\nabla H|$ lies strictly above 0.368656616184729 and at most 1.561793242295090 from T3 (rounded displays of the exact bounds). This links rate, site sensitivity and local contact in a single dimensionally consistent law. A nonzero slit T5 is impossible at a stationary interior hard optimum by S20. It remains possible that other, not-yet-classified nonhomogeneous infinite-force blow-ups occur at stationary sites. T10–T12 are not universal unconditional assertions of the $1/\sqrt k$ law.

## 6. Exact optimal-value inverse-stiffness coefficient and site selection

There is a separate result which does not require any slit blow-up classification. Take a compact permitted site set P of strictly interior points, with the normal-only model. Define
$$H_*=\max_{s\in P}H(s),\quad M=\{s\in P:H(s)=H_*\},\quad
\sigma_*(k)=\max_{s\in P}\sigma(k,s).$$
Assume all points of M have hard stress in the one-negative-mode interval. This holds, in particular, if the whole range of hard stress on P is in that interval. There is no assumption of uniqueness of the optimizer or finite force at every site. Let
$$C(s)=F_*(s)^2/\mathcal G_H(s)\in(0,\infty],$$
with normalized hard field as above and with $F_*=\infty$ for the infinite-reaction class. Then
$$
\boxed{\lim_{k\to\infty} k[H_*-\sigma_*(k)]=\min_{s\in M} C(s)} \tag{T13}
$$
in the extended real sense. If the minimum is finite, it is attained; every cluster point of finite-k maximizing sites belongs to its minimizing subset of M. Moreover along such maximizing sites $s_k$, $k[H_*-H(s_k)]\to0$. If all hard maximizing sites have infinite force then the left side tends to infinity. This selection result improves Stage 6 §6: no uniform pointwise asymptotic expansion near M is needed.

Proof. On a neighborhood of M the unique normalized hard gaps depend strongly continuously in H2 on s by the site compactness/transport argument in S9. The reconstructed geometric work is continuous and strictly positive, and $\mathcal T_s=S_{H(s)}g_s$ is continuous in the energy dual. The exact supporting-force characterization of F19 and Theorem L gives
$$F_*(s)=\sup_{v\ge0,\ v(s)>0}\frac{-\mathcal T_s(v)}{v(s)}. \tag{T14}$$
Tests belong to the energy space; those vanishing at s already satisfy the hard residual inequality. Positivity of the supremum follows by testing e. Because any fixed v with positive value at s has positive value at nearby sites, the right side is lower semicontinuous, even if infinite. Therefore C is lower semicontinuous on M and attains its extended-real minimum on this compact set.

For any $s_k\to s_*\in M$, choose a fixed nonnegative normalized test v with $b_*=v(s_*)>0$ and $\mathcal T_{s_*}(v)<0$. Write $b_k=v(s_k)$, $t_k=\mathcal T_{s_k}(v)$; both converge. The admissible gap trial
$$g=(1-\varepsilon_k)g_{s_k}+\varepsilon_k v,\qquad
\varepsilon_k=-t_k/(k b_k^2)>0$$
is normalized, nonnegative, and has finite spring work $k\varepsilon_k^2b_k^2$. At target $H(s_k)$ its reduced form plus spring equals
$$2\varepsilon_k t_k+\varepsilon_k^2 S_{H(s_k)}[v-g_{s_k}]+k\varepsilon_k^2b_k^2
=-t_k^2/(k b_k^2)+O(k^{-2}).$$
The corresponding original two-field trial is reconstructed at this target by the exact common minimizer. Its geometric work tends to $\mathcal G_H(s_*)$. Its Rayleigh quotient thus gives
$$\liminf k[H(s_k)-\sigma(k,s_k)]\ge
\frac{[-\mathcal T_{s_*}(v)/v(s_*)]^2}{\mathcal G_H(s_*)}.$$
Taking the supremum over v (with negative residual) gives the lower bound C(s_*), including infinity. This is a sequential lower estimate, not a uniform expansion.

By Stage 6, every cluster point of maximizing sites $s_k$ is in M. Since $H_*-H(s_k)\ge0$, the preceding estimate gives a liminf at least $\min_M C$. If the minimum is finite, choose its attaining hard optimum and apply the fixed-site F19 asymptotic there: its finite-k value is a lower bound on $\sigma_*(k)$, giving the matching limsup. If the minimum is infinite the liminf already proves T13. The same sequential estimate excludes cluster points with C above the finite minimum. Finally if the minimum is finite, subtract the local deficit from the total deficit: the sequential lower bound on every cluster point and nonnegativity of $k[H_*-H(s_k)]$ force the latter term to vanish. This proves the result.

Consequently when at least one hard maximizing site has finite force, the exact optimized stress law is inverse-k with coefficient selected by the minimum reaction-price ratio, even if some other optimal sites have infinite force. If the hard optimum is attained exclusively at infinite-reaction sites, the slower-than-inverse law holds globally. T13 does not determine which alternative holds for the reference rectangle, and no unique optimal coordinates or exact finite-stiffness phase diagram is inferred.

## 7. Verification, scope, remaining problems

The symbolic and numerical identity script [cell_transfer_checks.py](../verification/cell_transfer_checks.py) was executed locally in this turn (SymPy/SciPy): it checks T1 boundary derivatives, both exact radial integrals, T2, the interior/exterior dual seminorm integrals, T3 and the numerical multipliers in T12. It does not compute a global contact eigenfield or independently validate the continuum proofs. No new reference placement search or directed-rounded calculation was performed; the Stage 9 numerical bounds remain unchanged. The strict radial/nonradial separation means that the radial constant must not be substituted for the exact unrestricted constant.

Closed results of this stage: exact radial cell optimizer/value; explicit analytic upper and strict lower bounds for the unrestricted constant; completion and attainment of the cell; two-sided transfer to the full rectangular critical stress and actual force under the strong slit hypothesis; optimized inverse-stiffness coefficient and selection without a uniform expansion. Still open: existence and classification of actual hard blow-ups at arbitrary sites (T5), evaluation of the exact unrestricted 2D cell coefficient in elementary terms, identification of hard optimal coordinates and the force class of all reference hard optimizers, full finite normal/shear phase surfaces, independent mathematical review and physical validation. These notes do not claim full completion of the general one-connector problem.


**Stage 11 update:** [Exact unrestricted slit cell and release length](11_EXACT_SLIT_CELL_AND_RELEASE.md) resolves the previously open unrestricted cell coefficient by an elementary analytic nonradial solution and global variational certificate: C_infty=9pi/2^(5/3). The same stage proves uniqueness, a finite disk correction rate and conditional strong global field/pressure/contact-set convergence under T5, giving explicit gradient multiplier sqrt(2pi/3) and release length sqrt(6pi D_r/k). The existence of T5 at all actual infinite-force pins, exact global optimizer coordinates and full coupled finite-stiffness classification remain open.
