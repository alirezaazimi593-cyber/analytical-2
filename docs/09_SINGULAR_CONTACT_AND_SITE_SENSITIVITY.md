# Stage 9 — Existence of infinite hard reactions, homogeneous slit solution and location sensitivity

Continuation of Stages 1–8, 2026-12-16. The full normal-only two-plate model, unequal thickness, prescribed common prestress, simply supported transverse ends, free longitudinal edges, frictionless unilateral contact and one interior normal point connector are retained. The principal local model in §§3–4 is explicitly distinguished from the global rectangular eigenproblem. No claim of literature priority is made. In particular the ordinary biharmonic obstacle regularity theory (Caffarelli–Friedman, 1979, https://archive.numdam.org/item/ASNSP_1979_4_6_1_151_0/) does not directly remove the extra hard point constraint considered here.

## 1. Exact site derivative, including active contact

Use the physical bending-diagonal variables
$$v=(D_1w_1+D_2w_2)/D_C,\quad g=w_1-w_2,\quad
w_1=v+\alpha g,\quad w_2=v-\beta g,$$
with $D_C=D_1+D_2$, $\alpha=D_2/D_C$, $\beta=D_1/D_C$, and $D_r=D_1D_2/D_C$. The bending work is $D_C B[v]+D_r B[g]$, and geometric work is
$$\mathcal G[v,g]=\int_\Omega\{T v_x^2+2j v_xg_x+t_r g_x^2\},\quad
T=t_1+t_2,\ j=t_1\alpha-t_2\beta,\ t_r=t_1\alpha^2+t_2\beta^2.$$
The normal connector contributes $k g(s)^2$, or imposes $g(s)=0$ in the hard case. Denote its first stress by $\lambda(s)$ at the chosen fixed finite positive k or at the hard endpoint. Restrict attention to the open set of sites where $\sigma_0<\lambda(s)<\min(s_C,\sigma_{\rm next})$, so that precisely one negative reduced free carrier exists and the normalized critical gap is unique by Stages 3 and 6. The common-field minimizer is unique as well. All formulas are independent of the chosen positive amplitude normalization.

**Theorem S (site differentiability).** The first stress is continuously differentiable with respect to the two interior site coordinates in this open set, even with active unilateral contact. Let $V$ be any smooth vector field compactly supported in the interior with $V(s)=d$, and transport the gap only by $g_\epsilon=g\circ(\mathrm{Id}+\epsilon V)^{-1}$, keeping v fixed. Then
$$
\boxed{
\nabla_s\lambda(s)\cdot d
=\frac{\mathcal J_V(g)-\lambda(s)\dot{\mathcal G}_V(v,g)}
{\mathcal G[v,g]},} \tag{S9}
$$
$$
\mathcal J_V(g)=D_r\int_\Omega
[(\Delta g)^2\operatorname{div} V-4\Delta g\sum_{i,j}g_{,ij}V_{j,i}
-2\Delta g\,\nabla g\cdot\Delta V],
\quad
\dot{\mathcal G}_V=-2\int_\Omega(jv_x+t_rg_x)\partial_x(V\cdot\nabla g).
$$
The derivative is independent of the choice of V with prescribed value at s. There is no differentiation of the contact set or pressure.

Proof. For small site displacement use the diffeomorphism $z\mapsto z+\chi(z)d$ with smooth compactly supported $\chi$ equal to 1 near the original site; this maps the original site exactly to the displaced site. Transport of g maps the two admissible cones bijectively, preserves its sign, and preserves the spring observation (or the pin equality). The essential boundary traces are unchanged. Leave v untransported; this gives a bijection of the full pairs. On the fixed cone the pulled-back bending and geometric quadratic forms are differentiable in relative form norm: the bending terms follow by change of variables and the first and second derivatives of the smooth diffeomorphism; the mixed geometric term can equivalently be written after change of variables with $v_x$ composed with that diffeomorphism. For a fixed v in H2 its first derivative in L2 is well-defined, and the derivative is uniform along strongly converging H2 pairs. It is not necessary to claim differentiability of the H2 pullback of an individual H2 field. More explicitly, the difference quotients of the geometric mixed term are uniformly bounded by $C\|v\|_{H^2}\|g\|_{H^2}$ using the fundamental theorem along the diffeomorphism, and converge on smooth pairs; density then gives the derivative along strongly converging pairs.

Normalize by geometric work 1. As the sites tend to the original site, the minimizing pairs are uniformly H2 bounded by the bending work. Compactness gives strong H1 and uniform gap convergence, so any weak limit is admissible at the limiting site (including a hard pin) and remains normalized. Site continuity was proved in Stages 3 and 5. The limit is therefore critical, and the equality of the limiting bending energies (subtract the convergent finite spring energy if present) yields strong H2 convergence. The unique carrier-normalized minimizer determines the same geometric-unit pair, because every nonzero cone gap has strictly positive first carrier and a zero gap is strictly stable below $s_C$. Thus all these pairs converge, not merely subsequences. Compare the Rayleigh quotient of the fixed minimizer transported forward with the quotient of the new minimizer transported back. The differentiable-form estimates and strong convergence sandwich the difference quotient between the same first variation, proving (S9). The same argument for arbitrary displacement direction gives differentiability, not just a one-sided bound. Choose the same two cutoff vector fields equal to the coordinate directions near all sites in a small neighborhood: their formulas depend continuously on the strongly converging pairs. This proves continuous differentiability.

For the bending formula use the identity $B[g]=\int(\Delta g)^2-2(1-\nu)\det D^2g$. The integral of the determinant difference for a compactly supported H2 perturbation vanishes, by the divergence identity or integration by parts and density. Hence only the Laplacian squared contributes to the derivative. The material derivative of its transformed Laplacian is $-2\sum g_{,ij}V_{j,i}-\nabla g\cdot\Delta V$; differentiation of the Jacobian gives the first term. The geometric variation follows by the H1 derivative of the transported gap, $-V\cdot\nabla g$. This proves the explicit formula.

### Finite normal stiffness: exact location equation

At a finite positive k the gap at the pin is positive by (A3), so it is positive in a neighborhood. The local equation has only the negative point source $-F\delta_s$, $F=kg(s)>0$, plus the L2 term of (L2). Thus, for $z$ near zero,
$$
g(s+z)=g(s)+b\cdot z+\frac{F}{8\pi D_r}|z|^2\log(R_0/|z|)+h_2(z),\qquad b=\nabla g(s),
$$
where $h_2\in C^{2,\gamma}$ has zero affine part. Choose $V=\chi(|z|/R)d$, with $\chi$ smooth, 1 near zero, 0 outside the unit disk. The geometric variation tends to zero as $R\downarrow0$: the terms involving $D^2g$ are bounded by local L2 products; those involving DV are bounded by $C R^{-1}\|\nabla g\|_{L^p(B_R)}\|\nabla(v,g)\|_{L^p(B_R)}|B_R|^{1-2/p}=O(R^{1-4/p})$ for any $p>4$. The first two bending integrals are $O(R\log^2 R)$ from the local expansion. In the last one only the affine gradient b contributes a nonzero limit. Since $\Delta(|z|^2\log(R_0/|z|))=4\log(R_0/|z|)-4$ and $\int\log(R_0/|z|)\Delta\chi(|z|/R)=-2\pi$, the exact result is
$$
\boxed{\nabla_s\sigma(k,s)=\frac{2k g_k(s)\nabla g_k(s)}{\mathcal G_k}.} \tag{S10}
$$
In particular a stationary interior location at finite normal stiffness has $\nabla g_k(s)=0$ (not necessarily a maximum). This remains true with active contact elsewhere. At the boundary of an allowed site rectangle the one-sided derivative inequalities replace zero gradient. The result is for normal stiffness alone; a moving shear footprint changes the operator and requires additional terms.

### Hard normal stiffness: finite reaction implies stationary location

At a finite-force hard pin, Theorem L gives (L4) and in particular $b=0$. The same cutoff computation now has every bending term tending to zero: the last term is $O(R\log^2 R)$ because $\nabla g=O(R|\log R|)$ on the annulus. Thus
$$
\boxed{F_*<\infty\quad\Longrightarrow\quad\nabla_s H(s)=0.} \tag{S11}
$$
This implication is stronger than saying that a finite-force hard gap has a spatial minimum at the pin. It concerns the derivative of the fully minimized critical stress under relocation of the entire hard constraint, including contact relaxation. Its converse is not established. On any connected open region of finite-force hard pins in the stated spectral interval, H is constant.

## 2. Infinite hard reaction actually occurs in the global plate family

**Theorem E (existence).** For any of the unequal-thickness geometries under consideration with a simple positive free first carrier and a gap to the second free stress, allowing all strictly interior pin sites (no uniform positive clearance prescribed), there is a nonempty open subset of sites with infinite variational hard force. These sites may be chosen in the one-negative-mode interval, near a supported end. Thus finite reaction and the inverse-k saturation law cannot hold universally for this family of rectangular plates. This is a global existence result, not merely a local candidate singularity.

Proof. Fix any transverse coordinate $y_0$ strictly between the free edges. We first prove
$$\lim_{x\downarrow0}H(x,y_0)=\sigma_0. \tag{S12}$$
The lower bound follows from the free thin-plate minimum. For the upper bound take its smooth positive first shape $\phi$ on the thin plate, with the thick plate zero. At the supported boundary point $z_0=(0,y_0)$, $\phi(z_0)=0$, and $|\phi(z)|\le C|z-z_0|$, $|\nabla\phi|\le C$. Multiply $\phi$ by a smooth nonnegative logarithmic radial cutoff $\chi_\epsilon$ centered at $z_0$, equal to zero for $r\le\epsilon$, to one for $r\ge R$ with R fixed small, and having derivative bounds $C/[r\log(R/\epsilon)]$, $C/[r^2\log(R/\epsilon)]$ on the transition annulus. Such a cutoff is a smooth monotone function of the scaled logarithmic radius, constant at its endpoints. It preserves nonnegativity and the end trace. The two H2 product-error terms $\nabla\chi_\epsilon\nabla\phi$ and $\phi D^2\chi_\epsilon$ have squared L2 bound $C/\log(R/\epsilon)$ by polar integration over the half disk. The other errors tend to zero by dominated convergence, since the cutoff tends to one away from the center. Thus $\chi_\epsilon\phi\to\phi$ strongly in H2 on the plate. Choosing $\epsilon=2x$ makes this a valid hard-pin trial at $(x,y_0)$, and its quotient tends to $\sigma_0$. This proves (S12). No assumption about the actual shape of the contact set was used.

For every strictly interior site $H>\sigma_0$ by the earlier strict hard gain theorem. By (S12), choose a small longitudinal interval $(0,x_1]$ on which $H<\min(s_C,\sigma_{\rm next})$. It lies within the open spectral range of Theorem S. Choose $x_a\in(0,x_1)$ with $H(x_a,y_0)<H(x_1,y_0)$. The ordinary mean value theorem gives a point strictly between them with $\partial_x H>0$. The gradient is continuous there, so the set of sites with nonzero gradient contains a nonempty interior open neighborhood. By (S11), at every such site the variational hard force is infinite. By Theorems L and F20 the zero set accumulates at its pin, the punctured contact mass is infinite, and $k[H-\sigma(k,s)]\to\infty$. This proves the claim.

For a prescribed compact clearance rectangle, the witness from this proof need not be inside the permitted region. More generally if two sites in a connected open subregion of the permitted rectangle with the one-negative-mode property have different H values, there is a nonstationary, hence infinite-force, site in that subregion. Thus universal finite reaction is disproved for the plate family, not for every individual restricted design region. No numerical localization of the actual infinite-force subset in the reference clearance rectangle is certified here.

## 3. Exact homogeneous classification of the singular principal local problem

Consider the scale-invariant two-dimensional principal problem with zero lower-order forcing:
$$g\in H^2_{\rm loc}(\mathbb R^2),\quad g\ge0,\quad g(0)=0,\quad
\Delta^2g\text{ is a nonnegative measure on }\mathbb R^2\setminus\{0\}
\text{ supported on }\{g=0\}.$$
Assume a nonzero homogeneous field $g(r,\theta)=r^\kappa f(\theta)$ with $1<\kappa<2$. This assumption is about a candidate local profile, not a theorem that every actual hard-gap blow-up exists or is homogeneous. Within this class there is a complete closed-form classification:
$$
\boxed{\kappa=3/2,\qquad g(r,\theta)=A r^{3/2}\sin^3((\theta-\theta_0)/2),\quad
\theta_0\le\theta\le\theta_0+2\pi,\quad A>0.} \tag{S13}
$$
The periodic continuation is understood; equivalently use the nonnegative absolute value of the cubed sine on all angles. The zero set away from the origin is one ray.

Proof. The polar operator is
$$\Delta^2g=r^{\kappa-4}(\partial_\theta^2+(\kappa-2)^2)(\partial_\theta^2+\kappa^2)f.$$
The angular source is a finite positive measure on the circle, obtained by testing away from zero with a smooth radial factor. Consequently $f\in C^2$ (the third distributional derivative is locally a function of bounded variation, since the lower-order terms are integrable). On each positive arc the ordinary fourth-order equation has the elementary solution with sine/cosine frequencies $\kappa$ and $\gamma=2-\kappa$. At an endpoint of a positive arc $f=f'=0$, by nonnegativity and differentiability.

Write $\lambda=\kappa-1\in(0,1)$ and let the arc have length $\omega$. The determinant of the two endpoint clamping conditions on
$$A_0(\cos\kappa\theta-\cos\gamma\theta)+
B_0(\sin\kappa\theta-(\kappa/\gamma)\sin\gamma\theta)$$
is $4[\sin^2(\lambda\omega)-\lambda^2\sin^2\omega]/\gamma$. Thus every positive arc has length greater than $\pi$: for $0<\omega\le\pi$, strict concavity of sine on $[0,\pi]$ gives $\sin(\lambda\omega)>\lambda\sin\omega$. The positive set cannot be the whole circle, since the periodic homogeneous ODE has no nonzero periodic solution for these noninteger frequencies. There is therefore exactly one positive arc. If its complement has nonzero length, continuity of $f''$ at its two endpoints gives $f=f'=f''=0$ there. Starting at zero with these three conditions, the remaining nonzero solution has derivative proportional to $\cos\kappa\theta-\cos\gamma\theta=-2\sin\theta\sin\lambda\theta$. Vanishing of this derivative and its derivative at the other endpoint forces both $\sin\omega=0$ and $\sin\lambda\omega=0$ (if either sine vanishes, the other must vanish by the corresponding nonzero cosine). This is impossible for $\pi<\omega<2\pi$. Hence the positive arc has length exactly $2\pi$. The determinant then gives $\sin(2\pi\lambda)=0$, or $\lambda=1/2$. The clamped endpoint basis reduces to
$$A_0(\cos(3\theta/2)-\cos(\theta/2))
+B_0(\sin(3\theta/2)-3\sin(\theta/2)).$$
Equality of $f''$ across the ray forces $A_0=0$. The second term is $-4B_0\sin^3(\theta/2)$; positivity fixes its sign, proving (S13).

Set the ray along the positive horizontal axis, and use $G=r^{3/2}\sin^3(\theta/2)$ with $A=1$. The angular third derivative has jump $3/2$ across the ray. Thus for amplitude A and relative bending rigidity $D_r$ the punctured reaction is exactly
$$
\boxed{d\mu=(3D_r A/2)\,r^{-3/2}\,dr\quad\text{on the contact ray}.} \tag{S14}
$$
Its cumulative mass on $(r,R)$ is $3D_r A(r^{-1/2}-R^{-1/2})$, infinite at the origin. It satisfies all restrictions R3–R6: growth in logarithmic radius is $e^{T/2}$, and the gap mean is proportional to $r^{3/2}$. The Hessian is $O(r^{-1/2})$ and its squared area integral is finite near the pin. This is not merely a formal solution away from zero.

The complete distribution, including its renormalized point part, is explicitly
$$
\boxed{\langle\Delta^2G,\psi\rangle
=\frac32\int_0^\infty[\psi(re_1)-\psi(0)]\,r^{-3/2}\,dr.} \tag{S15}
$$
The integral converges on smooth compact tests and extends to H2 tests of compact support using a local Hölder exponent greater than 1/2. It has the same degree of homogeneity $-5/2$ as $\Delta^2G$ and agrees on all punctured tests by (S14). Their difference is supported at the origin; point-supported distributions are linear combinations of delta derivatives, whose homogeneous degrees are the integers $-2,-3,\ldots$, none equal to $-5/2$. The difference is therefore zero. Formula S15 is a finite-part distribution, not the subtraction of two finite measures. In particular there is no finite hard force that makes it a positive measure at the origin.

For any disk $B_R$ prescribe the value and normal derivative of $AG$ on its boundary (the actual traces, not those of the rectangular plate). In the local principal energy $D_r\int(\Delta u)^2$, among $u=AG+v$ with $v\in H^2_0(B_R)$, $u\ge0$ and $u(0)=0$, the unique minimizer is $AG$. Indeed the cross term against v is (S15), with $v(0)=0$ and $v\ge0$ along the ray because $AG=0$ there. It is nonnegative, and $\int(\Delta v)^2>0$ for nonzero clamped v. This establishes a genuine constrained variational example of the infinite-force local class. The bending form with Poisson coefficient gives the same energy difference for clamped perturbations by the null-Lagrangian identity. The nonlocal lower-order operator and global plate end conditions have not been included in this local example.

## 4. Exact small-opening asymptotic for the homogeneous local cell

Keep the disk and its boundary traces of §3, with $u(0)=a>0$ replacing the pin equality. Let $V_R(a)$ be the minimum of $D_r\int_{B_R}(\Delta u)^2$ under that constraint and $u\ge0$, and define $L_R(a)=V_R(0)-V_R(a)$. Feasible sets are closed convex and nonempty (add a nonnegative smooth bump of prescribed central value); minimizers exist uniquely. Put $r_a=(a/A)^{2/3}$ and $u(z)=AG(z)+a\,w(z/r_a)$. Then exactly
$$
L_R(a)=D_r A^{4/3}a^{2/3}\mathcal C(R/r_a), \tag{S16}
$$
where, extending w by zero outside its disk,
$$
\mathcal C(B)=\sup_{\substack{w\in H^2_0(B_B),\ w(0)=1\\G+w\ge0}}
\left[3\int_0^\infty(1-w(re_1))r^{-3/2}dr-\int_{\mathbb R^2}(\Delta w)^2\right].
$$
Here $B_B$ is the disk of radius B; the inequality outside it is automatic. This follows by homogeneity and (S15), including the factor two in the energy cross term. No contact radius is prescribed.

The increasing-domain limit $\mathcal C_\infty=\lim_{B\to\infty}\mathcal C(B)$ is finite and strictly positive. Finiteness: for B at least 1 put $X=\|D^2w\|_2=\|\Delta w\|_2$ (zero extension and Fourier identity). On the unit disk choose an affine function $p$ with $\|w-p\|_{H^2(B_1)}\le C X$ by the second-order Poincare inequality. Sobolev embedding bounds the difference in C0. Since $w(0)=1$ and $w\ge-G$, evaluating at fixed opposite points on the two axes of radius 1/2 bounds the constant and both affine slopes by $C(1+X)$. Thus $\|w\|_{H^2(B_1)}\le C(1+X)$. Embedding into $C^{0,\eta}$ for $1/2<\eta<1$ bounds the absolute integral of $(w(re_1)-1)r^{-3/2}$ on $(0,1)$ by $C(1+X)$. On $(1,\infty)$ use $w\ge0$ on the ray to bound the energy-gain integral above by 2. The objective is at most $C(1+X)-X^2$, a uniform finite upper bound.

Strict positivity and an elementary explicit lower bound follow from the radial test $w(z)=(1-|z|^2/R_*^2)_+^2$ with radius $R_*$, which is H2, clamped at its support boundary, nonnegative, and has value 1 at zero. Direct integration gives
$$
\int(\Delta w)^2=\frac{64\pi}{3R_*^2},\quad
\int_0^\infty(1-w(re_1))r^{-3/2}dr=\frac{64}{21\sqrt{R_*}}.
$$
Optimizing the resulting $64/(7\sqrt{R_*})-64\pi/(3R_*^2)$ gives $R_*=(28\pi/3)^{2/3}$ and
$$
\boxed{\mathcal C_\infty\ge\frac{48}{7}\left(\frac{3}{28\pi}\right)^{1/3}>0.} \tag{S17}
$$
This is a lower bound, not the exact numerical value of the two-dimensional constant. No rotational symmetry of its optimizer is assumed. The monotone limit is independent of the disk radius in physical variables. Thus
$$
\boxed{L_R(a)\sim c\,a^{2/3},\qquad c=D_r A^{4/3}\mathcal C_\infty.} \tag{S18}
$$
Replacing the hard opening condition by spring work $k a^2$ now gives the sharp local minimum-energy deficit and actual minimizing opening:
$$
\boxed{
V_R(0)-\min_{a\ge0}(V_R(a)+ka^2)
\sim\frac{2c^{3/2}}{3\sqrt3}\,k^{-1/2},\quad
a_k\sim(c/(3k))^{3/4},\quad F_k=ka_k\sim(c/3)^{3/4}k^{1/4}.} \tag{S19}
$$
Proof: the deficit L is bounded above by $V_R(0)$, so a maximizer of $L_R(a)-ka^2$ tends to zero as $k\to\infty$. The asymptotic S18 sandwiches that objective between $(1\pm\varepsilon)c a^{2/3}-ka^2$ for sufficiently small a. Scaling by $(c/(3k))^{3/4}$ gives a unique limiting maximizing scaled opening 1 and the displayed maximum. Existence and uniqueness of the penalized field follow by strict convexity. This is an exact leading law of the local homogeneous principal model. To infer the corresponding stress asymptotic in the full rectangular problem via F18, one needs the actual hard field to have this local blow-up and to prove that the normalized global energy deficit is asymptotic to the local cell energy (including control of nonlocal work, contact tails, and localization errors). Neither that transfer nor existence/uniqueness of blow-ups for all global sites is asserted here.

## 5. Nonzero configurational force of the 3/2 slit

There is an additional exact link between the local field and the global site derivative. Suppose a true hard critical gap of the rectangular model in the range of Theorem S has, at an interior pin, the strong annular blow-up
$$R^{-3/2}g_H(s+Rz)\longrightarrow A G(z)
\quad\text{in }H^2(\{1/2<|z|<1\}),\qquad A>0,$$
after rotation of the contact ray to direction e. This is an explicit sufficient convergence hypothesis; it is not deduced merely from infinite reaction. Using the vector field $V_R(z)=\chi(|z-s|/R)d$ with derivative support in that annulus, the geometric variation tends to zero as in §1. The principal bending derivative is scale invariant at degree 3/2; the strong annular convergence gives its limit. For the unit ray $e=e_1$ and $d=e_1$, write $f=\sin^3(\theta/2)$, $\kappa=3/2$, $L_f=\kappa^2 f+f''=(3/2)\sin(\theta/2)$ and $X_f=\kappa f\cos\theta-f'\sin\theta=-(3/2)\sin^3(\theta/2)$. Then
$$
\begin{aligned}
\mathcal J_{V_R}(AG)
&=D_r A^2\int_0^{2\pi}(L_f^2\cos\theta-2L_f X_f)d\theta
 \int_0^\infty \chi'(r)dr\\
&\quad-2D_r A^2\int_0^{2\pi}L_f X_f\,d\theta\int_0^\infty(r\chi''+\chi')dr\\
&=-9\pi D_r A^2/4 .
\end{aligned}
$$
The radial integrals are respectively -1 and 0. The angular integral with transverse d vanishes by reflection about the ray. Therefore the exact consequence for a global hard pin with this blow-up is
$$
\boxed{\nabla_s H(s)=-\frac{9\pi D_r A^2}{4\mathcal G_H}\,e.} \tag{S20}
$$
The gradient points away from the contact ray. This agrees with the strict alternative-site comparison of R8. Such a nonzero slit blow-up is incompatible with a stationary interior hard optimizer. It may occur at nonoptimal sites (Theorem E proves existence of infinite-force sites, but not their precise blow-up) or possibly at a constrained boundary optimizer. If all nonisolated hard pins could be shown to have this strong homogeneous subquadratic blow-up, then every interior hard maximizer in the stated spectral interval would have finite force. That additional regularity theorem remains open. Equations S11 and S20 should not be turned into an unconditional equivalence between zero gradient and finite force.

## 6. Nineteen-harmonic positive trial and tighter reference design bounds

The Stage 8 trial can be improved without assuming the actual mode. Put $c_x=\cos(qx_0)$, $X=\cos(qx)-c_x$, $u=X^2/4\in[0,1]$. Use the admissible hard gap
$$
h=\Phi(y)\sin(qx)\,X^2 P(u),\qquad
P(u)=\sum_{i=0}^8 b_i\binom8i u^i(1-u)^{8-i},
$$
with fixed nonnegative rational coefficients
$$
(b_0,\ldots,b_8)=(1000,336,1051,0,0,2850,0,0,654)/1000. \tag{S21}
$$
These coefficients were selected numerically to improve the central trial, then fixed as exact rationals; their optimality is not asserted. Nonnegativity of every Bernstein basis function proves global admissibility, including the pin and end constraints, independent of the contact topology. This degree-18 polynomial in X expands into at most 19 longitudinal sine harmonics. If $X^2P(X^2/4)=\sum_j p_j X^j$, the exact coefficients are
$$
a_m(c_x)=\sum_j p_j\sum_{\substack{0\le k\le j,\ 0\le l\le \lfloor k/2\rfloor\\m=k+1-2l}}
\binom jk(-c_x)^{j-k}\frac{\binom kl-\binom k{l-1}}{2^k},
$$
with binomial coefficient for negative lower index zero. The formula is the finite sine expansion of $\sin x\cos^k x$ and the binomial shift. Each squared coefficient is a polynomial in $z=c_x^2$ by parity. Use the exact common-field elimination R10 separately for these harmonics, with the same transverse profile. The polynomial
$$p^{(19)}_\sigma(z)=\sum_{m=1}^{19}s_m(\sigma)a_m(\sqrt z)^2 \tag{S22}$$
has degree at most 18 in z. Its strict negative sign proves $H(x_0,y_0)<\sigma$ throughout the transverse interval at that x. It is an exact finite polynomial criterion, not an approximation to the true contact boundary. The sine coefficients are computed with exact rational arithmetic in the deposited check. The $s_m$ are evaluated from elementary hyperbolic integrals and the free spectral root.

For the same reference geometry (L=1000 mm, b=150 mm, t1=1 mm, t2=2 mm, E=200000 MPa, nu=.3) the earlier five-harmonic test excludes $z\ge .0176$ at target .489740 MPa, and its central lower comparison is unchanged. On $[.012,.0176]$ the 19-harmonic polynomial at that target has all Bernstein coefficients negative: the largest is approximately $-0.00047576515936$, the smallest $-0.00901716725514$. Combined with Stage 8 this implies the conservative evaluated exclusion $z\ge .012$, leaving
$$465.0607815\lesssim x_0\lesssim534.9392185\ \mathrm{mm}.$$
The numerical root in the central interval is $.01168987109624$, corresponding to $x_0=465.5170208$ mm (the root-based narrower interval is not independently sign-certified). At target .490104 MPa on $[0,.0176]$ all Bernstein coefficients of the 19-harmonic polynomial are also negative; their maximum is approximately $-2.1372377362\,10^{-5}$. Outside that central z interval the older trial already excludes the lower target .489740, so the combined global upper diagnostic is .490104 MPa. The central 19-harmonic root is .490103601443 MPa. Thus
$$
\boxed{.489740\ \lesssim H_{\rm best}\ \lesssim .490104\ {\rm MPa},} \tag{S23}
$$
with relative evaluated bracket width .0743252 percent. The surviving conservative length is 69.8784 mm versus 84.67 mm in the previous root-based diagnostic. The exact polynomial sign implications are proved; the numerical values still use ordinary floating point for the transverse integrals, spectral root and Bernstein evaluations, not outward-rounded certificates. No claim about the optimal transverse coordinate or the actual contact field follows.

## 7. Verification and remaining scope

The new analytical results are the all-finite-normal site equation S10, hard site differentiability and stationary implication S11, a global existence proof of infinite hard reactions S12, complete homogeneous subquadratic local classification S13–S15, exact local cell energy exponent and scalar penalty law S16–S19, and the conditional global configurational force S20. The infinite-force class is no longer hypothetical throughout the global plate family, although its location for an arbitrary fixed positive clearance and its local profile at the actual rectangular solution are not generally classified.

The local exponent 3/2 is the unique homogeneous principal solution within the explicitly stated range (1,2); this does not exclude nonhomogeneous behavior, logarithmic corrections or other blow-up regimes. The 1/sqrt(k) law is proved for the local disk cell, not transferred to the full rectangular eigenproblem. The exact universal cell coefficient is defined by a convergent variational limit and has the explicit lower bound S17; it has not been reduced to an elementary number. Exact hard optimizing coordinates, full active-contact topology, the finite normal/shear global phase diagram, and certified numerical/physical validation remain unresolved. The design and local existence theorems do not assume a second connector.

Executed locally: symbolic angular expressions and integral giving -9pi/4, direct elementary cutoff coefficient calculation, and an independent 19-harmonic script using exact rational sine-coefficient algebra plus 100 seeded random expansion/energy comparisons. Reference polynomial and Bernstein values were calculated in ordinary floating point. No full continuum contact numerical solve, independent experimental verification, or directed rounding was performed. See [singular_site_checks.py](../verification/singular_site_checks.py).


**Stage 10 update:** [Global slit transfer and optimal-site selection](10_GLOBAL_SLIT_TRANSFER_AND_SELECTION.md) proves the two-sided transfer of the local slit cell to the actual rectangular normalized energy deficit and stress, conditional on the strong annular blow-up S20; no separate pressure-tail hypothesis is needed. It also computes the exact radial cell value and explicit unrestricted bounds, and proves the optimized inverse-k coefficient selection even when hard optimizers are nonunique. Universal existence of the required blow-up and exact unrestricted cell coefficient and optimal coordinates remain open.
