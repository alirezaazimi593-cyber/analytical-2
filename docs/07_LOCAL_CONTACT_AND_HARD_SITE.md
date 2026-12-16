# Stage 7 — Local structure of a hard pin, reaction dichotomy and explicit hard-site exclusion

Continuation of Stages 1–6. Same fully coincident finite rectangular plates, isotropic Kirchhoff–Love theory, prescribed common axial stress, free longitudinal edges, simply supported transverse ends, frictionless unilateral contact, and one strictly interior pin. Unless explicitly indicated, this stage concerns normal stiffness alone and unequal thickness $t_1<t_2$. The saturation and uniqueness results below require the hard stress to lie in the one-negative-mode interval of Stage 6, as is the case for the reference geometry. The local distribution statements are not assumptions of a prescribed contact set. No second connector is introduced.

## 1. Exact local differential principal part of the reduced gap form

Use the joint spectral operators $\mathsf B e_\alpha=\mu_\alpha e_\alpha$ and $\mathsf Q e_\alpha=q_m^2 e_\alpha$, with the plate energy domain and boundary conditions of Stage 1. In the interior these act as $\Delta^2$ and $-\partial_{xx}$ respectively, in the weak sense. Put
$$D_C=D_1+D_2,\quad T=t_1+t_2,\quad
\beta=D_1/D_C,\quad \alpha=D_2/D_C,\quad
D_r=D_1D_2/D_C,\quad t_r=\alpha^2t_1+\beta^2t_2,\quad d=\beta T-t_1.$$
Then $A_C=D_C\mathsf B-\sigma T\mathsf Q$ is positive below the normal compatibility ceiling $s_C$. Exact polynomial division of the spectral coefficients in (O8) gives
$$
\boxed{S_\sigma=D_r\mathsf B-\sigma t_r\mathsf Q
-\sigma^2d^2\mathsf Q^2 A_C^{-1}.} \tag{L1}
$$
For example $A_1=\beta A_C+\sigma d\mathsf Q$, $A_2=\alpha A_C-\sigma d\mathsf Q$, and $S=A_1A_2/A_C$, proving the formula. The last multiplier $\mathsf Q^2A_C^{-1}$ is bounded on $L^2$: $\mu_\alpha\ge (1-\nu^2)q_m^4$ and $A_C\ge (1-\sigma/s_C)D_C\mathsf B$ for $0\le\sigma<s_C$. Consequently for every energy-space gap $g\in H^2$,
$$S_\sigma g=D_r\Delta^2g+f_\sigma,\qquad
f_\sigma=\sigma t_r g_{xx}-\sigma^2d^2\mathsf Q^2 A_C^{-1}g\in L^2(\Omega) \tag{L2}$$
as interior distributions. This identity rigorously separates the local biharmonic singularity from the nonlocal lower-order term; the latter is not discarded from the global problem.

## 2. Finite hard force if and only if the pin is an isolated zero

Let $H=\sigma_H(s)$, $g_H\ge0$, $g_H(s)=0$, and $\langle g_H,e\rangle_{L^2}=1$ as in (F15), where $e$ is the positive normalized first free carrier. In the one-negative-mode interval the hard normalized gap is unique. Define the unpinned residual functional $\mathcal T=S_Hg_H\in V^*$ on the plate energy space. Since $S_H[g_H]=0$, the first variation at the hard critical state gives
$$
\mathcal T(v)\ge0\quad(v\in V,\ v\ge0,\ v(s)=0),\qquad \mathcal T(g_H)=0.
$$
In particular on the punctured interior $\Omega\setminus\{s\}$ it is a locally finite nonnegative Radon measure $\mu$ supported on the zero-gap set (signed test variations are allowed on compact subsets of $\{g_H>0\}$). No finite mass in a neighborhood containing the pin is assumed.

**Theorem L.** The following are equivalent:
1. The right slope $\ell'_+(0)$ of the scalar deficit of Stage 6 is finite, or equivalently there exists a finite variational hard-pin reaction $F\ge0$ with $\mathcal T+F\delta_s$ nonnegative on the entire nonnegative energy cone.
2. $\mu(B_R(s)\setminus\{s\})<\infty$ for some interior disk.
3. $s$ is an isolated zero of the hard gap: $g_H(z)>0$ whenever $0<|z-s|<R_0$ for some $R_0>0$.

When these hold the minimal admissible force $F_*>0$ is uniquely the negative of the coefficient of $\delta_s$ in the residual. Its corresponding reaction $\mathcal T+F_*\delta_s$ has no atom at the pin. On a sufficiently small disk, $\mathcal T=-F_*\delta_s$ exactly.

**Proof of 1 implies 2.** A positive functional on the nonnegative energy cone is a positive distribution on interior tests, hence a locally finite measure. Its restriction away from the pin is $\mu$. At the pin remove its atom, if any. This preserves positivity on the full energy cone, not just compact tests: use a nonnegative smooth cutoff equal to 1 near the pin; the local measure pairing extends to compactly supported $H^2$ tests by smooth approximation and uniform convergence. The remaining part of a nonnegative test is again nonnegative. At the minimal force there is therefore no such atom. Testing $e$ gives $F_* e(s)\ge -S_0(H)>0$ because $\mathcal T(e)=S_0(H)$.

**Proof of 2 implies 1.** On an interior disk extend the finite punctured measure by zero at the pin. By the local embedding $H^2\hookrightarrow C^0$ it is locally in $H^{-2}$. The difference from $\mathcal T$ is supported at one point and belongs to $H^{-2}_{\rm loc}$ in dimension two. Such a distribution is a multiple of $\delta_s$ only: the structure theorem for point-supported distributions gives a finite linear combination of delta derivatives, and the local Fourier norm $\int_{\mathbb R^2}(1+|\xi|^2)^{-2}|P(\xi)|^2d\xi$ excludes every nonconstant polynomial $P$ (including degree one, with logarithmic divergence). Thus locally $\mathcal T=\mu-F_*\delta_s$ for a real $F_*$. A smooth cutoff around the pin and the first-variation inequality away from it show $\mathcal T+F_*\delta_s\ge0$ on the full energy cone. Testing $e$ again proves strict positivity of $F_*$. The normalized cone problem is convex in the complementary variables at the hard target, so this first-variation condition is also the supporting inequality $V(a)\ge V(0)-2F_*a$ of (F19). Any smaller force gives a negative atom and fails positivity, establishing minimality. No boundary contact regularity is needed for this cutoff argument.

**Proof of 2 implies 3 and local expansion.** Set the pin at the origin in local coordinates. The fundamental solution of $\Delta^2$ in two dimensions is
$$\Gamma_R(z)=\frac{|z|^2}{8\pi}\log(|z|/R),\qquad \Delta^2\Gamma_R=\delta_0.$$
The arbitrary length $R$ only changes a smooth quadratic polynomial. By (L2), localization inside the disk and convolution with this kernel give
$$
g_H(z)=-\frac{F_*}{D_r}\Gamma_R(z)+
\frac1{D_r}\int \Gamma_R(z-\xi)\,d\widetilde\mu(\xi)+h(z).
$$
Here $\widetilde\mu$ is a finite positive cutoff of $\mu$ with no atom at the origin. The remainder $h$ is locally $W^{4,2}$, hence $C^{2,\gamma}$ for every $0<\gamma<1$, by interior elliptic regularity for the $L^2$ right-hand side and the homogeneous remainder. The integral has continuous first derivatives since $\nabla\Gamma_R$ is continuous and bounded on bounded sets. Since $g_H$ is nonnegative and vanishes at the pin its first-order Taylor polynomial there is zero.

For $r=|z|\to0$, the Taylor remainder after subtracting the affine part of the integral is $o(r^2\log(R/r))$, uniformly in direction. To check this, split the measure into $|\xi|\le2r$ and $|\xi|>2r$. In the first part the remainder per unit mass is bounded by $C r^2(1+|\log r|)$ from the explicit kernel and its first derivative. In the second it is bounded by $C r^2(1+|\log|\xi||)$ by Taylor's formula. After division by $r^2\log(R/r)$ these bounds are uniform, and for each fixed $\xi\ne0$ the quotient tends to zero. Dominated convergence for the finite nonatomic-at-zero measure proves the assertion. Hence
$$
\boxed{g_H(s+z)=\frac{F_*}{8\pi D_r}\,r^2\log(R/r)+o(r^2\log(R/r)),} \tag{L3}
$$
uniformly in angle. The strictly positive coefficient makes the gap positive throughout a punctured disk. Then $\mu$ vanishes there by complementarity, and the local potential of the remaining sources is smooth. In fact (L2) now gives the sharper expansion
$$
g_H(s+z)=\frac{F_*}{8\pi D_r}r^2\log(R/r)+\tfrac12 z^TQ_H z+O(r^{2+\gamma}), \qquad 0<\gamma<1, \tag{L4}
$$
where $Q_H$ is the Hessian of the regular remainder at the pin, not a prescribed curvature. Finally 3 implies 2 because the punctured disk has no contact reaction. This completes the equivalence.

For the two individual fields in the normal-only model, the local equations similarly give the singular terms $+F_*r^2\log(R/r)/(8\pi D_1)$ in $w_1$, and $-F_*r^2\log(R/r)/(8\pi D_2)$ in $w_2$, plus regular $C^{2,\gamma}$ terms. Their common affine terms need not vanish; their difference does. The signs follow directly from the normal force convention in Stage 2. Thus the local gap coefficient is the sum of the two flexural compliances.

**Dichotomy.** If the pin is not isolated in the zero-gap set, the punctured contact pressure has infinite mass in *every* interior neighborhood of it, and no finite variational point force is possible. By (F20) the stress deficit then decays more slowly than $1/k_n$. If it is isolated, (F19) holds. This is a necessary-and-sufficient geometric characterization of the two possible saturation classes. It does not prove that the nonisolated class occurs in a given plate, or that it is impossible. A proof of isolation (or an actual nonisolated solution) for arbitrary geometry remains necessary for an unconditional exponent.

## 3. Pressure cannot be a positive point force at an ordinary interior contact point

This applies to finite normal springs at interior contact points other than the pin, and to the hard problem on the punctured interior. There the contact pressure $\mu$ is locally a finite positive measure, $S_\sigma g=\mu$, and (L2) holds. At a zero $z_0$ write the local potential representation as in §2, this time allowing an atom $\mu(\{z_0\})=m\ge0$. The same Taylor-remainder estimate for the remaining nonatomic-at-$z_0$ mass gives, if $m>0$,
$$
g(z_0+z)=-\frac{m}{8\pi D_r}r^2\log(R/r)+o(r^2\log(R/r)).
$$
The sign contradicts nonnegativity. Thus every ordinary interior contact point has zero pressure atom. In particular any isolated interior zero other than the hard pin has zero pressure on a neighborhood; it may be a zero-gap touch with no active reaction. A finite collection of interior point pressures cannot be an exact nonzero interior continuum contact measure. Finite sampled multipliers in (A13) are relaxation variables, not literal concentrated contact forces in the limiting model. No corresponding assertion is made for atoms on free edges, where the local boundary fundamental solution differs.

### Exact circular-mean formula and a logarithmic mass estimate

For $r>0$, $t=|\xi|>0$, direct integration of the logarithmic fundamental solution gives
$$
\frac1{2\pi}\int_0^{2\pi}|r(\cos\theta,\sin\theta)-\xi|^2
\log\frac{|r(\cos\theta,\sin\theta)-\xi|}{R}\,d\theta
=(r^2+t^2)\log\frac{\max(r,t)}{R}+\min(r,t)^2. \tag{L5}
$$
Proof for $r<t$: expand $\log|1-(r/t)e^{i\theta}|=-\sum_{n\ge1}(r/t)^n\cos(n\theta)/n$ and multiply by $r^2+t^2-2rt\cos\theta$. Only the first cosine survives averaging. Exchange $r,t$ for the other case; continuity gives equality at $r=t$.

At an ordinary interior zero $z_0$, choose the positive pressure cutoff inside a disk of radius $R$ around it and absorb all other contributions, including the $L^2$ term, into a local $C^{2,\gamma}$ remainder $h$. Subtract the value at the center and average the affine part. Write $t=|\xi-z_0|$. The exact circular mean of the gap divided by $r^2$ is
$$
\frac{\operatorname{avg}_{|z-z_0|=r}g(z)}{r^2}
=\frac{\Delta h(z_0)}4+o(1)
+\frac1{8\pi D_r}\int\left[\log\frac{\max(r,t)}R+B(r,t)\right]d\widetilde\mu(\xi), \tag{L6}
$$
where $B=1$ for $t\ge r$, and $B=(t/r)^2(1+\log(r/t))$ otherwise, with $B(r,0)=0$. In all cases $0\le B\le1$. Since the left side is nonnegative, monotone convergence of $\log(R/\max(r,t))$ proves
$$
\boxed{\int\log\frac R{|\xi-z_0|}\,d\widetilde\mu(\xi)
\le2\pi D_r\Delta h(z_0)+\widetilde\mu(\Omega)<\infty.} \tag{L7}
$$
This bound is for the specified localization and its regular remainder, not a uniform numerical bound on unknown pressures. It implies
$$
\mu(B_r(z_0))\log(R/r)\longrightarrow0
$$
as $r\downarrow0$ (the cutoff equals 1 near the center and the integral of the log weight on shrinking balls tends to zero). It also yields the finite limit of (L6) with integrand $\log(t/R)+1$ by dominated convergence, which is nonnegative. The result does not extend across an unproved infinite hard-pin mass. Classical background on biharmonic obstacle regularity: L. A. Caffarelli and A. Friedman, *The obstacle problem for the biharmonic operator*, Annali della Scuola Normale Superiore di Pisa 6 (1979), 151–184, [bibliographic record](https://www.numdam.org/item/?id=ASNSP_1979_4_6_1_151_0). The hard-pin equivalence here follows from the above derivation, not from an assumption of ordinary obstacle regularity at a constrained pin.

## 4. Exact stiffness derivative and actual moving-critical-force asymptotics

The Stage 6 transform initially describes the minimizing opening at the **fixed** hard target H. Here we transfer the result to the actual critical branch. In the one-negative-mode interval define
$$
f(k,\sigma)=\min_{\substack{g\ge0\\\langle g,e\rangle=1}}
[S_\sigma[g]+k g(s)^2].
$$
Its minimizer $g_{k,\sigma}$ is unique by strict convexity on the positive complement, and depends strongly continuously in $H^2$ on finite $(k,\sigma)$ in this interval (coercivity, weak compactness, uniqueness and convergence of energies). At the actual root $\sigma(k)$ write $g_k=g_{k,\sigma(k)}$, $a_k=g_k(s)>0$, $F_k=k a_k$, $\mathcal G_k=-S'_{\sigma(k)}[g_k]>0$. These are with the fixed carrier normalization, not a finite-amplitude load. The value derivative follows by comparing the two unique minimizers at nearby parameters, or the elementary envelope identity. In particular $f_k=a_k^2$ and $f_\sigma=-\mathcal G_k$ at the root. The implicit function theorem gives
$$
\boxed{\sigma'(k)=a_k^2/\mathcal G_k=F_k^2/(k^2\mathcal G_k)>0.} \tag{L8}
$$
The theorem holds along the part of the first branch in the stated spectral interval; it permits active contact and does not require differentiating a moving contact boundary. As $k\to\infty$, $\mathcal G_k\to\mathcal G_H$ by the strong convergence proof of (F18). Integrate (L8) to obtain the exact tail identity
$$
H-\sigma(k)=\int_k^\infty \frac{F_\xi^2}{\xi^2\mathcal G_\xi}\,d\xi. \tag{L9}
$$

If the finite-force class of Theorem L holds, then
$$
\boxed{F_k\longrightarrow F_*,\qquad
a_k\sim F_*/k,\qquad H-\sigma(k)\sim F_*^2/(\mathcal G_H k).} \tag{L10}
$$
Proof of the new force statement: let $\tilde g_k=g_{k,H}$ minimize at the fixed hard stress. Stage 6 proves $k\tilde g_k(s)\to F_*$ and $H-\sigma(k)=O(1/k)$. Compare the two normalized cone minimizers using their two variational inequalities. For $v=g_k-\tilde g_k\perp e$, uniform complement coercivity and the relative-form Lipschitz bound of $S_\sigma$ near H give
$$
c\|v\|_{H^2}^2+k|v(s)|^2
\le C|H-\sigma(k)|\|v\|_{H^2}.
$$
Thus $\sqrt{k}|v(s)|\le C'|H-\sigma(k)|$ and $k|v(s)|\to0$. This proves convergence of the actual critical force, and (L8) or (F19) proves the stress law. The finite spring pressure functionals $p_k=S_{\sigma(k)}g_k+F_k\delta_s$ converge in $V^*$ to $p_H=\mathcal T+F_*\delta_s$ by the strong field convergence. Locally they converge weakly as positive measures.

If the infinite-force class holds, then
$$
\boxed{F_k\to\infty,\qquad
p_k/F_k\rightharpoonup\delta_s\ \text{locally as measures},\qquad
k(H-\sigma(k))\to\infty.} \tag{L11}
$$
Indeed, any bounded subsequence of $F_k$ would have a finite limit and yield a positive residual $\mathcal T+F\delta_s$ on the full cone by strong field convergence and the finite-k variational inequality, contradicting Theorem L. Dividing the pressure identity by $F_k$, the bounded $S_{\sigma(k)}g_k$ tends to zero in $V^*$, which proves the distributional convergence. Positivity supplies local weak measure convergence by compact cutoff bounds. This means normalized contact pressure concentrates at the pin in this hypothetical class; it does not assert the actual unnormalized pressures tend to a finite delta. In particular (L10) and (L11) are mutually exclusive, and no third bounded-force/slower-than-inverse regime exists under the hypotheses.

## 5. Fixed physical axial shear: scope of the local theorem

The same local residual result extends to the Stage 4/6 primary shear model when the target is below $s_C$, the shear footprint contains an interior neighborhood of the pin, and physical axial shear is fixed (finite or hard with the stated membrane condensation). Write $\widetilde S_\sigma=S_\sigma+\widehat k_s\ell_\sigma^*\ell_\sigma$ from (F1). The adjoint of the averaged derivative is the distribution $d_f=-\partial_x(\mathbf1_{A_s}/|A_s|)\in H^{-1}$, supported on the footprint boundary. Since $\mathsf B A_C^{-1}=D_C^{-1}(I+\sigma T\mathsf Q A_C^{-1})$, the rank-one term in the residual is locally an $L^2$ term near the pin: the first part proportional to $d_f$ vanishes there, and $\mathsf Q A_C^{-1}d_f\in L^2$ by coercivity of $A_C$ on the plate energy space. The same local argument applies at other interior contact points not on the shear footprint boundary. No result on contact atoms at that boundary is asserted here.

In the one-negative-mode interval, adding the nonnegative shear term preserves strict convexity on $e^\perp$ and uniqueness of the normalized minimizers. Suppose the hard-normal stress is strictly above the zero-normal stress at the same fixed physical shear. Then a nonnegative unpinned hard residual would imply global minimality at the hard target on the normalized cone by convexity, contrary to that strict inequality. Hence the minimal finite pin force, if it exists, must again be strictly positive. The proof of Theorem L and (L3)–(L4) applies with this argument replacing the test $e$. The derivative and transfer proofs also apply with $S_\sigma$ replaced by $\widetilde S_\sigma$: the eliminated common and membrane blocks are positive, and the derivative of the minimized quadratic form at prescribed gap is minus the total bending-field geometric work by the envelope identity in the original fixed-prestate pencil. The form and its stress derivative are continuous on compact subintervals below $s_C$ by the exact inverse formulas. Thus (L8)–(L11) hold for that conditional fixed-shear class as well. This is not a general above-ceiling coupled theorem, nor does it prove strict hard-normal gain in every shear-controlled case. Equal thickness requires the separate common/relative sector split of (P7).

## 6. A three-harmonic admissible trial giving an explicit global longitudinal exclusion

Here return to normal-only unequal-thickness plates. This bound is independent of the actual topology of contact and valid for every finite or hard normal stiffness. Define $q=\pi/L$, $c=\cos(qx_0)$, $z=c^2$, and
$$
h(x,y)=\phi(x,y)[\cos(qx)-c]^2
=\Phi(y)[(z+1/4)\sin(qx)-c\sin(2qx)+\tfrac14\sin(3qx)].
$$
The equality is a trigonometric identity. The gap trial is exactly nonnegative, vanishes at the supported ends and at the pin for every $y_0$. These are admissible energy trials, not a three-mode approximation to the actual field. Use $(w_1,w_2)=(A\phi+B h,A\phi)$ with $A,B\ge0$. Let $J=t_1G[\phi]$ and define the first-plate trial stresses $\tau_m$ of the functions $\Phi(y)\sin(mqx)$:
$$
\tau_m=\frac{D_1}{t_1}\frac{(mq)^4 I_0+I_2+2(mq)^2[(1-\nu)I_1-\nu I_{02}]}{(mq)^2 I_0},\quad
I_0=\int\Phi^2,\ I_1=\int(\Phi')^2,\ I_2=\int(\Phi'')^2,\ I_{02}=\int\Phi\Phi'' .
$$
All integrals are over $[-b/2,b/2]$ and elementary from the hyperbolic free shape (products integrate by sum/difference cosh identities). $\tau_1=\sigma_0$ exactly. Put $a_1=z+1/4$, $a_2=-c$, $a_3=1/4$. Dividing the two-dimensional trial matrices by J gives
$$
M=\begin{pmatrix}T/t_1&a_1\\a_1&\sum_{m=1}^3 m^2a_m^2\end{pmatrix},
\quad K=\begin{pmatrix}s_C T/t_1&\sigma_0 a_1\\
\sigma_0 a_1&\sum_{m=1}^3 m^2\tau_m a_m^2\end{pmatrix}. \tag{L12}
$$
Orthogonality of longitudinal harmonics and the exact free-mode equation give the off-diagonal terms. The lowest eigenvalue $U(z)$ is strictly between $\sigma_0$ and $s_C$ (positive definite at $\sigma_0$, negative determinant at $s_C$). Its eigenvector can be taken with both coefficients positive because the off-diagonal of $K-U M$ is negative and the first diagonal is positive. Thus its actual trial is admissible and its pin work vanishes. This proves $\sigma(k,s)\le H(s)\le U(z)$ for every site and every normal stiffness.

At a fixed target $\sigma_0<\sigma<s_C$, the first diagonal of $K-\sigma M$ is positive. Its Schur complement yields an elementary *strict exclusion criterion*:
$$
\boxed{H(s)\le U(z)<\sigma\quad\text{if and only if for the trial }\
-A_\sigma(z+1/4)^2+B_\sigma z+C_\sigma<0,} \tag{L13}
$$
where the equivalence is between $U(z)<\sigma$ and the polynomial inequality (the actual H can be smaller independently), and
$$
A_\sigma=(\sigma-\sigma_0)+\frac{t_1(\sigma-\sigma_0)^2}{T(s_C-\sigma)},\quad
B_\sigma=4(\tau_2-\sigma),\quad
C_\sigma=9(\tau_3-\sigma)/16 .
$$
In particular the excluded intervals in $z\in[0,1]$ follow explicitly from the roots of $A_\sigma z^2+(A_\sigma/2-B_\sigma)z+A_\sigma/16-C_\sigma=0$. This is an analytic entire-width exclusion based on a finite elementary expression. It excludes sites whenever a competing site's rigorously lower-bounded first stress exceeds the target; it does not certify that the remaining sites are optimal. The criterion can also compare finite-k designs using a competing finite-k lower bound, since the pinned trial costs no spring work. It does not give an upper bound for added shear unless the shear work is included.

### Reference evaluation

Use $L=1000$ mm, $b=150$ mm, $t_1=1$ mm, $t_2=2$ mm, $E=200000$ MPa, $\nu=.3$, and target $\sigma=.489740$ MPa. The center hard *bilateral* stress is above this target from the diagonal Green sign: 4000-mode $H_d(\sigma)=-3.6590105238\,10^{-5}$ mm/N, versus analytic A17 remainder $2.7221861224\,10^{-7}$ mm/N. The sign is robust to that truncation bound; finite arithmetic is ordinary floating point, not directed rounding. The unilateral center is at least the bilateral center. The trial stresses are $.1649013075774,.6955878283101,1.5972497115626$ MPa, and $A_\sigma=7.4106444006146$, $B_\sigma=.8233913132406$, $C_\sigma=.6229742127540$ MPa. The positive root is approximately $.0492220$ and the negative root is outside the physical interval. Consequently the numerical evaluation of (L13) excludes all hard optimal sites with
$$
x_0<428.7871034\ {\rm mm}\quad\text{or}\quad x_0>571.2128966\ {\rm mm},
$$
at any permitted transverse coordinate. The exact implication uses the evaluated inequalities with exact kernel/integral values; these numerical endpoints are not outward-rounded certificates. In particular only about 14.24% of the entire longitudinal length survives this comparison, not necessarily a contiguous set of true optima.

| x0 (mm) | trial upper U (MPa) |
|---:|---:|
| 5 | .456127317084 |
| 250 | .474688060201 |
| 400 | .488433750497 |
| 425 | .489595670718 |
| 428 | .489710676497 |
| 429 | .489747870916 |
| 500 | .491022514435 |

The previous Stage 3 upper trial at x=250 was .486508624 MPa; this new one improves it. At mid-length the upper .491022514 is tighter than .493372628. It is still above the center bilateral lower value .489741012 and does not resolve the optimal transverse coordinate or the exact hard value. No full active-contact optimizer was computed.

## 7. Status and verification

New exact results: local differential principal part with bounded nonlocal remainder (L1); equivalence of finite force, locally finite punctured pressure and isolated pin zero; sharp angular-uniform logarithmic pin expansion and its two individual plate coefficients; absence of interior ordinary contact atoms and logarithmic pressure moment; differentiable first stress and exact transfer of finite/infinite force to the moving critical state; conditional fixed-shear extension; elementary three-harmonic global site exclusion. The local-force equivalence is conditional on a hard stress within the one-negative-mode interval (and strict hard gain for the shear extension). Neither universal isolation nor an example of infinite mass in this plate problem has been proved. The actual contact-onset maximizing point, hard optimum within the remaining site region, global finite-stiffness phase surfaces and any nonisolated pin exponent remain open. The earlier exact convergent two-sided method still applies. A conditional logarithmic spatial law is not an unconditional spatial law or a solution of every global contact topology.

Local calculations in this turn checked 25 circular-mean identities by quadrature and seven Schur-complement comparisons with independent generalized eigenvalues, and reproduced the center diagonal Green sign and truncation margin. See [local_contact_checks.py](../verification/local_contact_checks.py). These are floating-point checks of the explicit algebra and reference exclusion, not interval arithmetic, a numerical solution of the hard obstacle, a validation of universal pin isolation, or an experiment.


**Stage 8 update:** [Radial contact and site bounds](08_RADIAL_CONTACT_AND_SITE_BOUNDS.md) derives necessary radial and angular conditions for a hypothetical nonisolated hard pin, rules out slowly growing infinite pressure, proves a strict comparison between alternative hard sites, and improves the normal hard reference exclusion with an explicit quartic. Universal pin isolation and exact global optimizing coordinates remain open.
