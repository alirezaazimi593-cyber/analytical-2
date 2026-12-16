# Stage 27 — General critical fields and the limits of algebraic closure

[Stage 26](26_GENERAL_ONE_BOLT.md) · [Stage 24](24_ONE_BOLT_SERIES.md) · [Lévy equation](01_ZERO_CONNECTORS.md)

## 1. Statement and scope

Consider the whole Stage 26 family, with arbitrary positive dimensions, thicknesses, $E>0$, $0<\nu<1/2$, and interior sites on a compact clearance rectangle. The plates coincide in plan, have simply supported transverse ends and free longitudinal edges, and carry the same prescribed stress. The conclusions include equal thickness, arbitrary multiplicity of free modes, and finite or hard connectors. The shear patch is an interior rectangle of positive area. No assumption of bilateral opening or a prescribed contact boundary is used.

Three results are obtained here.

1. All critical rays, including ties and free poles, follow from one projection formula with a finite-dimensional direction parameter. Bounds on the error give pointwise certificates of separation.
2. There is no universal finite piecewise **algebraic** formula for the optimal stress as a function of the input parameters, even if both normal and axial shear stiffnesses are required to be strictly positive. This covers finite arithmetic, radicals, algebraic root selections and finite algebraic comparisons. It does **not** exclude transcendental functions or special functions.
3. An explicit width-dependent trial applies to every location and both hard limits. Its large-width limit is determined by the free edge.

The projection and limit formulas do not constitute a finite closed evaluation of the general contact boundary or maximizing coordinates.

## 2. A single formula at any spectral index

Use full bending fields $W=(w_1,w_2)$, opening $g=w_1-w_2$, and geometric work $G[W]=\sum_i t_i\int w_{i,X}^2$. The full connector work before membrane condensation is

$$
n g(s)^2+\sum_{j=X,Y}k_{sj}
\left(\overline{u_{1j}-u_{2j}}+\tfrac12\overline{t_1 w_{1,j}+t_2 w_{2,j}}\right)^2.
$$

Under the Stage 4 restraints the independent transverse translation cancels the sole transverse average. Write $l(W)=\overline{t_1w_{1,X}+t_2w_{2,X}}/2$, $k=(M_x+1/k_{sX})^{-1}$, with zero at zero axial stiffness and $1/M_x$ at hard shear. The axial force is $kl(W)$ in the positive slip convention. At finite normal stiffness the restoring magnitude is $ng(s)$. For hard normal impose $g(s)=0$ on the linear space and omit that penalty. A finite hard normal reaction is not assumed.

Let $\lambda_j^0$ be the two-plate free stresses, repeated by multiplicity, and $a_j=G(W,e_j)$ in their geometric orthonormal basis. At a proposed stress $\sigma$ set $I=\{j:\lambda_j^0\le\sigma\}$. This set is finite by compactness. If empty, strict stability follows immediately. Otherwise choose any auxiliary stress $\delta>0$ and put

$$
JW=(\sqrt{\sigma-\lambda_j^0+\delta}\ a_j)_{j\in I},
\quad A[W]=\delta\sum_{j\in I}a_j^2+
\sum_{j\notin I}(\lambda_j^0-\sigma)a_j^2+n g(s)^2+k l(W)^2 .
$$

Here the free coefficients are taken before applying any hard restriction. The form $A$ is coercive on the resulting space since the retained low eigenspace is finite and the higher weights divided by free stresses are bounded away from zero. The exact target work is $Q=A-\|JW\|^2$. Including the equal modes in $I$ removes any inverse at a free pole.

Let $K$ be the closed cone $g\ge0$ in this space. For each Euclidean unit direction $\theta$ in dimension $|I|$ define

$$r_\theta=A^{-1}J^*\theta,\qquad
p_\theta=\Pi_K^A r_\theta,\qquad
f(\theta)=\|p_\theta\|_A,\qquad H=\max_\theta f(\theta).$$

Then

$$\boxed{\operatorname{sign}(\lambda(s)-\sigma)=\operatorname{sign}(1-H).}\tag{U1}$$

More explicitly, $H<1$ means strict stability, $H=1$ means equality, and $H>1$ means instability. At equality the **entire** set of nonzero critical fields is

$$\boxed{\{\,t p_\theta:t>0,\ f(\theta)=1\,\}.}\tag{U2}$$

**Proof.** Cone projection gives $A(r_\theta-p_\theta,p_\theta)=0$ and $A(r_\theta-p_\theta,W)\le0$ on $K$. Therefore the support of the feasible unit ball in direction $J^*\theta$ equals $f(\theta)$, attained at $p_\theta/f(\theta)$ for positive support. Taking the maximum over the sphere yields the supremum of $\|JW\|$ on that ball. Strict stability follows for $H<1$ since $A$ controls $G$. For $H=1$, every maximizing projection has unit norm and $Jp_\theta=\theta$ by equality in Cauchy–Schwarz. Conversely normalize any null field by $A[W]=1$ and choose $\theta=JW$. Equality in the projection bound forces $W=p_\theta$. This proves both directions and uniqueness of the direction associated with each normalized ray. No uniqueness of a maximizing direction is assumed. The dimension-one case has just the two signs; the formula also covers higher-dimensional ties.

## 3. Finite tests, explicit errors and the contact set

At fixed $\theta$, let $L$ be a list of gap evaluations and $K_j$ the relaxation imposing just these inequalities. Write $F=LA^{-1}L^*$, $v=Lr_\theta$. For a binding index set $B$ use

$$q_B=-F_{BB}^{-1}v_B,\qquad q_{B^c}=0,\qquad
q\ge0,\quad v+Fq\ge0.$$

Select any passing face with independent rows, allowing the empty face. A redundant normal can be removed using a conic representation in the span of the active rows. The explicit relaxed projection and its upper score are

$$p_j=r_\theta+A^{-1}L^*q,\qquad
U_j^2=\|r_\theta\|_A^2-q^TFq.$$

These identities follow by stationarity and complementarity. A hard pin already in the space contributes no inequality row. The finite formulas still require the appropriate Riesz kernel entries.

For **any** admissible trial $Y\in K$, the following is a two-sided certificate:

$$
\boxed{2\theta^TJY-A[Y]\le f(\theta)^2\le U_j^2,\qquad
\|Y-p_\theta\|_A^2\le U_j^2-2\theta^TJY+A[Y]=:\epsilon^2.}\tag{U3}
$$

Indeed $p_\theta$ maximizes $2\theta^TJW-A[W]$ on the cone, and the difference from a trial is at least the squared distance by the projection inequality. Relaxation increases the maximum. Scaling a nonzero feasible trial by $\max(0,\theta^TJY)/A[Y]$ gives its best lower score. The relaxed field itself satisfies $\|p_j-p_\theta\|_A^2\le U_j^2-f(\theta)^2$ by applying the same inequality on the larger cone.

Let $L_z$ evaluate the gap at a point $z$. Its boundedness follows from the two-dimensional $H^2$ embedding. At a critical direction,

$$
g_Y(z)>\epsilon\sqrt{L_z A^{-1}L_z^*}\quad\Longrightarrow\quad g_{p_\theta}(z)>0.\tag{U4}
$$

This proves opening, not contact when the inequality fails. With nested dense tests $U_j\downarrow f$ by weak compactness and point continuity. The trials of Stage 5 §7, with arbitrary positive rescaling and the moving hard-pin factor when needed, are dense in the cone. Taking a running best lower score makes $\epsilon\to0$. For any such sequence of trials and bounds, the exact contact set is the intersection over levels of the sets where the left side in U4 is at most the right side. This follows pointwise from U3 and continuity of evaluation. Its relative boundary inside the plate is the interior free boundary. Infinite intersections are essential to this construction.

For a finite Euclidean $\rho$-net of directions, a uniform angular error bound follows from nonexpansiveness:

$$
\max_{\theta_i}\sqrt{\max(0,2\theta_i^TJY_i-A[Y_i])}
\ \le H\le\max_{\theta_i}U_j(\theta_i)+
\rho\sqrt{\max_{i\in I}(\sigma-\lambda_i^0+\delta)/\delta}.\tag{U5}
$$

The multiplier bounds the norm of $J$ from the $A$ space. To construct nets, round each coordinate of a unit vector to the nearest multiple of $1/m$ and normalize the nonzero result. For $m>\sqrt{|I|}$ the resulting net has radius at most $\sqrt{|I|}/m$ by the triangle inequality. The relaxed upper scores and running lower scores converge uniformly on the fixed sphere by compactness and monotonicity of continuous functions. Together U1–U5 extend field recovery beyond the one-negative-mode limit of Stage 24 §5. For site selection use the box and tie formulas R1–R4, whose validity does not require that limit.

## 4. A non-algebraicity theorem for the actual optimum

Hold $L,E,\nu,t_1<t_2$ fixed. Let $q=\pi/L$, $z=qb/2$ and $h=1-\nu$. The first free stress of the thinner plate is $\sigma_0=(D_1/t_1)q^2\eta(z)^2$ by Stage 1. Define

$$
a(t)=\sqrt{1-t},\quad b_+(t)=\sqrt{1+t},\quad
P(t)=\left(\frac{t-h}{t+h}\right)^2,\quad S(t)=a(t)/b_+(t).
$$

The secular equation is $P(\eta)=S(\eta)\tanh(za(\eta))/\tanh(zb_+(\eta))$. Let $\eta_\infty$ be the unique root of $P(t)=S(t)$ on $(h,1)$, by strict opposite monotonicity. It is algebraic in $\nu$, selected by this interval after squaring. For finite width $\eta<\eta_\infty$. Write $a_\infty=a(\eta_\infty)$ and $F=P-S$. Then

$$
\boxed{\eta_\infty-\eta(z)\sim
\frac{2S(\eta_\infty)}{F'(\eta_\infty)}
e^{-2za_\infty}.}\tag{U6}
$$

**Proof.** On $[\sqrt{1-\nu^2},\eta_\infty]$ the hyperbolic ratio differs from one by $O(e^{-2za_\infty})$ uniformly, since $a\ge a_\infty>0$. The positive minimum of $F'$ there gives the same order for the root difference. Hence $z(a(\eta)-a_\infty)\to0$. Expansion of the two hyperbolic tangents and the mean value theorem give U6, with a nonzero coefficient.

An elementary polynomial argument now suffices. If a nonzero polynomial in $z,\sigma_0$ vanished on the entire large-width tail, shift its second variable by the limiting stress $\sigma_\infty=(D_1/t_1)q^2\eta_\infty^2$. Divide out the maximal power of $\sigma_0-\sigma_\infty$, which never vanishes at finite width. The remaining constant coefficient is a nonzero polynomial in $z$. Every other term tends to zero by U6, impossible for that polynomial. This proof allows arbitrary real constant coefficients.

**Transfer to strictly positive normal and shear stiffness.** Choose $n=\tau n_0$, $k_{sX}=\tau k_0$ with both coefficients strictly positive and with positive transverse shear as well. Choose fixed clearances and footprint valid for all sufficiently large widths. For each fixed width, at every site the free thin field oriented to open the gap gives

$$
0\le\lambda(s;\tau)-\sigma_0
\le \tau\left[n_0\phi(s)^2/t_1+
k_0 t_1(\overline{\phi_X})^2/4\right],
$$

where $G[\phi]=1$ for the scalar carrier. This follows by using zero axial membrane correction and cancelling the transverse average. The bracket is bounded uniformly in site for each width. Consequently the optimum $\Lambda(z,\tau)$ tends to $\sigma_0(z)$ as $\tau\downarrow0$.

Any finite algebraic expression or finite algebraic case split for this two-parameter optimum would imply a nonzero polynomial relation in $(z,\tau,\Lambda)$, taking a product over the finitely many branches if needed. Equivalently apply the claimed algebraic operations directly to this restricted family. Divide out the maximal common power of $\tau$ and take $\tau\downarrow0$. This gives a **nonzero** polynomial relation in $(z,\sigma_0(z))$, contradicting U6. The argument also applies at a prescribed fixed admissible site. Thus a universal algebraic stress expression cannot be obtained by a more elaborate elimination of the bolt variables. This does not prove that every broader meaning of closed form is impossible, or that optimal coordinates alone are non-algebraic.

## 5. Width limit independent of connector stiffness

Fix the transverse footprint half-width $h_y$ and let $d=b/2-h_y>0$. At each site select the more distant free edge. A strip of depth $d$ from it has interior disjoint from the footprint. Let $r$ be distance from that edge. Use

$$
W(r)=e^{-qa_\infty r}+
\frac{\eta_\infty-h}{\eta_\infty+h} e^{-q b_+(\eta_\infty)r},
\qquad f(r)=W(r)\chi(r/d).
$$

Take $\chi=1$ up to $1/2$, $\chi=0$ from 1 onward, and $\chi=1-3v^2+2v^3$ with $v=2r/d-1$ between. The function and its slope match, so the trial belongs to $H^2$. Orient $\sin(qX)f(r)$ on the thin plate to open the gap and leave the other plate still. At the pin and throughout the patch the opening and both averaged slopes vanish. Zero membrane fields thus satisfy even all hard constraints. A finite elementary upper bound is

$$
\Lambda\le\frac{D_1}{t_1}
\frac{\int_0^d[(f'')^2-2\nu q^2 f f''+2(1-\nu)q^2(f')^2+q^4 f^2]\,dr}
{q^2\int_0^d f^2\,dr}.\tag{U7}
$$

Every piece is a finite polynomial times an exponential. For evaluation use $I_0=(e^{-pA}-e^{-pB})/p$ and $I_j=(A^je^{-pA}-B^je^{-pB}+jI_{j-1})/p$ on $[A,B]$ for $p>0$. The uncut profile satisfies the free moment and shear conditions at $r=0$ by $P=S$, and the scalar plate equation at $\sigma_\infty$. Integration by parts therefore gives the half-line quotient $\sigma_\infty$. For large $d$ the cutoff and its first two derivatives are uniformly bounded. All changed energy terms lie beyond $d/2$ and their integrals are $O(e^{-qa_\infty d})$. The denominator tends to a positive constant. Combining U6, U7 and the free lower bound gives

$$\boxed{\lambda(s)\longrightarrow\sigma_\infty,\qquad
\Lambda\longrightarrow\sigma_\infty\quad (b\to\infty)}$$

uniformly over permitted sites and both stiffnesses, including hard ties. This is a width limit at fixed length, material, thicknesses and footprint, not an exact finite-width optimum. The same trial and lower bound apply at equal thickness.

## 6. Checks and open scope

Run **python verification/projection27.py** with assertions enabled. It tests 243 small rational projection problems with normal penalties, hard pins and a coupled shear term. It also checks a tied-direction example and numerical ratios for U6 at three Poisson ratios. These diagnostics are independent of any claimed optimum coordinates. The general pressure support, finite-width maximizing positions and a finite expression in an enlarged class of transcendental functions have not been evaluated by these checks.
