# Stage 142 — Classification of rank-one cells with weak first-order pressure decay

[Positive curvature construction](135_POSITIVE_CURVATURE_CELL.md) · [Second moment obstruction](138_SINGULAR_CURVATURE.md) · [Localized identities](141_LOCAL_VIRIAL.md) · [Application](143_NEUTRAL_TAIL_TEST.md)

## Theorem

Take $A=\operatorname{diag}(\kappa,0)$ in principal axes, $\kappa>0$. Among the unit-opening balanced cells of Stages 132–133 satisfying $T(R)=O(R^{-1})$ there are **exactly two**. They are reflections of one another in $x=0$. Each is even in $y$ and has barycenter $(d_x,0)$ with $d_x\ne0$. One obtains either by taking the positive-curvature unit-opening solutions with $A_\epsilon=\operatorname{diag}(\kappa,\epsilon)$ and barycenter direction $\pm e_x$, then sending $\epsilon\downarrow0$. The fields converge locally in $C^1$ and $H^2$, the pressures converge weakly and all absolute moments of order $0<p<2$ converge. The second moment is infinite in the limit.

In particular within rank one, finite first moment, the stated tail bound, and finiteness of every positive moment below two are equivalent. The two solutions do not exhaust the unrestricted rank-one problem, as shown by Stage 141.

## 1. Reflection follows from the borderline tail bound

Use $P,b$ from Stage 141. For $|z|=r$, $s=|w|\le r$ one has

$$
8\pi P(z,w)=-2z\cdot w\log(r/s)+O(s^2(1+\log(r/s))).
$$

Scale to $r=1$, expand the translated kernel at $z$ for $s<1/2$, and use continuity for the remaining ratios. For $s>r$ use (141.1). If $T(t)\le C/t$ for all $t>0$, integration of the two errors gives $O(r)$ uniformly in direction. Indeed the inner shells at $2^{-j}r$ cost at most $Cr(1+j)2^{-j}$ and the outer shells at $2^jr$ satisfy the same bound. Thus

$$
u(z)=\kappa x^2+z\cdot v(r)+O(r),\qquad
v(r)=b-\frac1{4\pi}\int_{s\le r} w\log(r/s)\,d\nu(w)
$$

for $r\ge1$. Evaluation on both flat rays gives $|v_y(r)|\le C$ by nonnegativity. Hence $D=u(x,y)-u(x,-y)$ has at most linear growth. Denote the reflected pressure by $\nu'$. Complementarity gives the signed measure inequality $D\Delta^2D=D(\nu-\nu')\le0$.

Here is the borderline energy argument in detail. For any smooth compactly supported $0\le\eta\le1$, test by $\eta^4D$. This is legitimate by local $H^2$ density and uniform approximation on compact sets. Write

$$
I=\int\eta^4|\Delta D|^2,\quad J=\int\eta^2|\nabla\eta|^2|\nabla D|^2,\quad
K=\int D^2(|\nabla\eta|^4+\eta^2|\nabla^2\eta|^2).
$$

The product rule and Cauchy–Schwarz give $I\le C\sqrt I(\sqrt J+\sqrt K)$. Integration by parts in $J$ puts one derivative on $\eta^2|\nabla\eta|^2$ or on $\nabla D$, giving $J\le\sqrt{IK}+C\sqrt{JK}$. Absorption gives $I\le CK$. Choose a smooth cutoff in $\log |z|/\log R$ equal to one through $R$ and zero beyond $R^2$. Its first two derivatives are bounded by $C/(r\log R)$ and $C/(r^2\log R)$ on the annulus. Linear growth yields $K=O(1/\log R)$. Therefore $D$ is entire harmonic and affine by the interior derivative estimates. Oddness leaves only $D=cy$. At zero the gradient formula (141.2) has vanishing cross term since $\sqrt R T(R)\to0$ and $A$ has zero $y$ row. Thus $b_y=0$ and $c=0$. This proves reflection symmetry of both the field and its pressure.

## 2. A uniform improvement to almost second-order decay

The following argument works also for the approximating symmetric unit cells with $0<\epsilon\le1$. The bounds are uniform for fixed $\kappa$. First $|b|\le C_\kappa$ by evaluating the compensated representation at both signs of each coordinate vector, using nonnegativity, (141.1) and the uniform power tail (133.1). On bounded source sets $P$ is bounded. The same power tail bounds the second logarithmic moment $\int(\log^+ s)^2\,d\nu$ uniformly.

For rank one with the hypothesized tail, the cross term in the second equation of (141.2) is bounded by Section 2 of Stage 141. The first equation bounds $d_{R,x}$ and symmetry gives $d_{R,y}=0$. Therefore $\int x^2\,d\nu<\infty$. For the positive approximants, $b=-2A_\epsilon d$ and the exact virial law give $\kappa\int x^2\,d\nu\le1+|d_x|^2/(8\pi)$ uniformly. No uniform bound on the weak first-order tail of those approximants is assumed.

Write $w=(\xi,\zeta)$, $a=r^2$, $c=s^2$, $h(t)=t\log t$. The tangent inequality for $h$ at $a+c$ yields

$$
16\pi P(z,w)\ge B(a,c)-2(z\cdot w)\log(1+a/c),\qquad
B=a\log(1+c/a)+c\log(1+a/c).
$$

Indeed the translated argument is $a+c-2z\cdot w$ and the affine subtraction contributes $2(z\cdot w)(1+\log c)$. After integration the $y\zeta$ term cancels by symmetry. For large $s$ its absolute integrability follows from $\log(1+a/c)\le a/c$. The remaining integral of $|\xi|\log(1+r^2/s^2)$ is bounded by $C(1+\log r)$ for $r\ge2$, using the bounded transverse second moment in $x$ and $s|\log s|$ bounded for $s\le1$. At a pressure point of radius $r\ge2$ this gives

$$
1+\kappa x^2+\frac1{16\pi}\int B\,d\nu\le C|x|(1+\log r).
$$

Completing the square and using $B\ge(\log2)\min(a,c)$ gives

$$
|x|\le C(1+\log r),\qquad \int\min(r^2,s^2)\,d\nu(w)\le C(1+\log r)^2.
$$

For arbitrary large $R$ take the smallest support radius $r\ge R$ if it exists. The closed support attains that radius and the entire mass beyond $R$ is at radii at least $r$. Monotonicity of $(1+\log r)^2/r^2$ proves

$$
T(R)\le C(1+\log R)^2/R^2. \tag{142.1}
$$

The constant is uniform for the approximants. Layer-cake integration gives every claimed subsecond moment and uniform integrability at each such order.

## 3. Existence by singular continuation

Take the Stage 135 positive cells with direction $+e_x$. Their uniqueness at fixed direction forces symmetry in $y$. Section 2 gives tightness, bounded slopes and uniform integrability of the first logarithmic moment. Extract a convergent subsequence of slopes and weakly convergent probabilities. The representation with $P$ passes locally in $C^1$ and $H^2$ by continuity of translations on bounded sets and the distant-source bound $C_K(1+\log s)$ on each fixed compact disk $K$ for these norms (Taylor expansion at $-w$). Local uniform convergence passes complementarity against compact tests. The limit has opening one, is nonnegative, satisfies the distributional equation and has the prescribed far matrix by Stage 133 or the compensated formula. Bound (142.1) passes to the limit on open exterior sets. The limiting mean is $(d_x,0)$ with $d_x\ge0$, and $b=-2Ad$ by Stage 141. Stage 136 excludes zero slope, so $d_x>0$. Reflection gives the opposite sign. Stage 138 excludes finite second moment.

## 4. Uniqueness using a compensated Gaussian energy distance

We use the higher-order energy-distance approach of [Guella (2023)](https://doi.org/10.1007/s10959-022-01167-z), here deriving the compensation needed when individual second moments diverge. No finite-second-moment theorem is applied to these measures.

Compare cells with equal $A$ and equal barycenter, allowing different positive openings. Put $\sigma=\nu_1-\nu_2$, of zero mass and zero first moments. Both probabilities have a moment of order $1+\delta$ for some $0<\delta<1$. Subtract their field representations. The affine difference integrates to zero against $\sigma$, and $P$ is integrable on the product by (141.1) and the inner expansion of Section 1. Complementarity implies

$$
0\ge\int(u_1-u_2)\,d\sigma=\iint P(z,w)\,d\sigma(z)d\sigma(w).
$$

For $t>0$ use the integrand

$$
J_t=e^{-t|z-w|^2}-e^{-tr^2}-e^{-ts^2}+1-2t(z\cdot w)e^{-t}.
$$

The scalar identity $\int_0^\infty(e^{-ta}-1+ta e^{-t})dt/t^2=a\log a-a$ follows by differentiation and the value at zero. Thus $\int J_t\,dt/t^2$ differs from $16\pi P$ by $-2(z\cdot w)\log s^2$, which integrates to zero. To check absolute Fubini on $0<t\le1$, express the first four terms as the double integral of the mixed derivative of $e^{-t|z-w|^2}$ along the two segments from zero. That derivative at the pair of origins is $2tI$, and its variation is bounded by $Ct\min(1,\sqrt t(r+s))$ by Gaussian scaling. Hence

$$
|J_t|\le C rs\, [t^{1+\delta/2}(r+s)^\delta+t^2].
$$

For $t\ge1$ use $4+2trs e^{-t}$. The remaining log correction is integrable by the moment hypothesis. Zero mass and mean now give

$$
16\pi\iint P\,d\sigma d\sigma
=\int_0^\infty\iint e^{-t|z-w|^2}\,d\sigma(z)d\sigma(w)\,\frac{dt}{t^2}\ge0.
$$

For each $t$ the inner integral is a positive Gaussian weighted integral of $|\widehat\sigma|^2$ by Fourier inversion. Equality forces $\sigma=0$ by continuity and Fourier uniqueness. The field difference is then affine, and vanishes together with its gradient at a common pressure point, so it is zero.

Finally scale one solution by $u_L(z)=L^2u(z/L)$ to match the other barycenter on the same ray. The matrix stays fixed and the opening scales by $L^2$. Uniqueness at fixed mean makes the openings equal, forcing $L=1$ for two initially normalized solutions. This proves the theorem and removes subsequence dependence in Section 3. The construction requires no prescribed shape of the contact set.

## 5. Characterization by symmetry alone and a logarithmic improvement

In fact **every** cell even in $y$ belongs to the two-solution class, without an initial tail hypothesis beyond Stage 133. To remove the initial $x$-moment bound in Section 2, begin with $|\xi|\le C(1+s)^\beta$ on the support for $\beta=1$. Let $\alpha$ be the uniform exponent of (133.1), choose $0<d<\alpha$ with $1/d$ nonintegral, and use $\int(1+s)^d\,d\nu<\infty$. For $r\ge2$,

$$
\int |\xi|\log(1+r^2/s^2)\,d\nu \le
\begin{cases}
C r^{\beta-d} & \beta>d,\\
C(1+\log r)&0\le\beta<d .
\end{cases}
$$

In the first case use boundedness of $t^{\beta-d}\log(1+t^{-2})$ on $t>0$ with $t=s/r$, recalling that the support stays away from zero. In the second case integrate the assumed growth directly. Evenness gives $b_y=0$. The tangent bound, with $B$ discarded, thus improves the support exponent from $\beta$ to $\beta-d$ whenever $\beta>d$, by dividing the contact inequality by $|x|$ (a contact with $x=0$ is impossible). After finitely many iterations the second case gives $|x|\le C(1+\log r)$. This proves finite $x$ second moment by (133.1), so Section 2 applies.

Consequently the theorem also holds under $T(R)=O(\sqrt{\log R}/R)$ at infinity. In Section 1 the two dyadic error sums now cost $O(r\sqrt{\log r})$ for $r\ge 2$, since the extra factor in shell $j$ is at most $C\sqrt{1+\log r+j}$. Thus $D=O(r\sqrt{\log r})$. Use a smooth cutoff equal to one for $\log\log r\le L$ and zero for $\log\log r\ge2L$, constant near the origin, with transition in $(\log\log r)/L$. The derivative bounds on the transition are $C/(L r\log r)$ and $C/(L r^2\log r)$. Hence $K\le C L^{-2}\int dr/(r\log r)=O(1/L)$ there. Harmonicity and subquadratic growth again make $D$ affine, and (141.2) again gives $b_y=0$. Symmetry now suffices by the preceding bootstrap.
