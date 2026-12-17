# Stage 81 — Exact directional price and a physical obstruction to universal certificates

[Free mode](01_ZERO_CONNECTORS.md) · [Independent flux](49_SPLIT_SITE_FORCE.md) · [Dichotomy](54_PIN_DICHOTOMY.md) · [Stress law](55_MOVING_HARD_COMPARISON.md) · [Polar split](80_POLAR_CERTIFICATES.md)

## 1. The certificate price on a hard direction

Keep the full contact cone $K$, point opening $a$, geometric work $G$, hard stress $H$, $Q=A_0-HG$ and Stage 80 coordinates $x,y$. The retained physical shear work is $k\ell_s^2$ with $k=k_{sX}/(1+M_x k_{sX})$ and hard limit $1/M_x$. The transverse translation is free. Let $\beta(u)$ be the infimum of $b\ge0$ in (80.1), with infinity for an empty set. When finite it is attained by weak compactness. For every normalized hard mode $V$ with $r=|x(V)|>0$,
$$
\boxed{\beta(x(V)/r)=F_N(V)/r.} \tag{81.1}
$$
Indeed $\|y(V)\|=r$. Testing (80.1) on $V$ forces equality in Cauchy–Schwarz and uniquely fixes $p=y(V)/r$. The inequality is then precisely $Q(V,W)+rb\,a(W)\ge0$ for every $W\in K$. This also proves the infinite case. If $r=0$, both coordinates vanish, $Q(V,\cdot)=0$ and the reaction is zero. Thus one infinite reaction rules out even **pointwise** finite prices in every direction taken together.

## 2. A family of coincident physical bolts with infinite price and nonzero shear

Fix any rectangle and admissible material with $t_1<t_2$. Start at zero shear and take pins $s_d=(d,0)$ approaching the middle of the simply supported end in centered transverse coordinates. Write $h(d)$ for the hard stress and $\lambda_0$ for the free first stress. Then
$$
h(d)>\lambda_0\quad(d>0\text{ interior}),\qquad h(d)\to\lambda_0 .
$$
The strict inequality follows by attainment and Stage 1 simplicity and positivity. For the upper limit take the free pair $(\phi,0)$, multiplying its first component by a smooth radial factor about the end midpoint. In fixed length units the factor is zero up to $2d$ and one beyond $\sqrt d$, varying by a fixed smooth transition in normalized log radius. Its first and second derivatives are bounded by $C/(r|\log d|)$ and $C/(r^2|\log d|)$. Since $\phi=O(r)$ and $\nabla\phi=O(1)$, the squared bending cost of the derivative terms is $O(1/|\log d|)$ by polar integration. The remaining error vanishes by shrinking support. This admissible pair proves the limit. Consequently every normalized hard mode converges strongly to the same normalized free pair as $d\downarrow0$, by compactness, convergence of bending norms and the sign of the gap.

We verify that a positive-area patch can observe nonzero shear at the selected pin. For the zero-shear hard fields let $v=(D_1w_1+D_2w_2)/D_C$, $D_C=D_1+D_2$. Reversible common tests yield locally
$$
D_C\Delta^2v=-h(d)(t_1 w_{1,XX}+t_2 w_{2,XX}).
$$
This holds across the flat end after odd reflection of both fields and the source. Indeed zero trace gives an $H^2$ odd extension. Testing the extended bending form against a compact smooth function reduces to testing on the original half with its odd difference, which has zero trace and is a permissible common variation. The full-space compact-test bending form is the distributional bilaplacian. The right side is uniformly bounded in $L^2$ on a fixed neighborhood avoiding the corners. Interior biharmonic estimates give uniform local $W^{4,2}$ bounds there. Compact embedding and the strong limit imply
$$
v_X(s_d)\to (D_1/D_C)\phi_X(0,0)>0.
$$
For each fixed interior pin the hard gap is differentiable at the pin with zero gradient. Indeed Stage 54 gives the degree $3/2$ ball bound, so the gap is $O(|z-s_d|^{3/2})$, uniformly over the compact hard family at fixed $d$. For a circular patch of radius $\epsilon$ about the pin the average of $g_X$ is therefore $O(\sqrt\epsilon)$ by the boundary integral divided by area. The average of $v_X$ tends uniformly to its point value. Since
$$
2\ell_s=(t_1+t_2)\overline{v_X}
+(t_1D_2-t_2D_1)\overline{g_X}/D_C ,
$$
for every sufficiently small fixed $d$ a sufficiently small fixed interior patch gives $\ell_s>0$ on every hard mode. The same estimate works for homothetic rectangular patches.

The function $h$ is locally Lipschitz on the open interval by the Stage 49 inner transports in either direction. On every sufficiently short interval $(0,d_0)$ it is nonconstant by the strict inequality and limit above. On a closed subinterval with different endpoint values absolute continuity therefore gives a differentiability point $d$ with $h'(d)\ne0$. At this point all hard modes have the same nonzero longitudinal normal flux component $h'(d)$ by the two directional formulas of Stage 49. Choose the patch just constructed and freeze it.

Now turn on sufficiently small **strictly positive** physical axial shear stiffness. As $k\downarrow0$, hard stresses converge by a zero-shear hard trial and monotonicity. Every sequence of hard modes has a strongly convergent subsequence to a zero-shear hard mode by coercivity and convergence of norms. The fixed-cutoff normal flux is continuous under this convergence and the fixed patch average is continuous too. Thus all hard modes still have nonzero normal flux and $F_X=k\ell_s>0$. By Stage 54 their supporting normal forces are infinite. By Stage 55, for all sufficiently large finite $n$, actual normalized winners have nonzero axial force and positive $n a$, with
$$
H-\lambda_n\sim \sqrt{2\pi D_r/3}\,P_*\,n^{-1/2}.
$$
Hence $n(H-\lambda_n)$ diverges. This construction uses the original continuous obstacle, both physical shear rows before release, and coincident centers. It is an existence proof, not a numerically located design. It disproves universal finite (80.1) certificates and a universal **finite** inverse coefficient. It says nothing against uniqueness of a finite inverse coefficient restricted to zero flux, or about a subleading term after a nonzero square-root term.

## 3. Pointwise existence at every index away from feasible neutral modes

Suppose no nonzero $Z\in K\cap\ker a$ lies in the bilateral kernel of $Q$. This includes every nonpole. Then at any negative index, **every direction admits a finite certificate if and only if all hard reactions are finite**. The implication from certificates follows from Section 1. Conversely suppose $\beta(u)=\infty$. Stage 80 Section 4 supplies $W_j\in K$ with $u\cdot x_j=1$, $\|y_j\|<1$, $a_j\to0$.

If the bending norms diverge along a subsequence, normalize by them. The positive spectral part tends strongly to zero by the spectral gap above $H$. The negative and neutral spaces are finite dimensional, so a further subsequence converges strongly to a nonzero hard-feasible field. Hard stability forces its negative coordinate to vanish too, contradicting the hypothesis. Thus the original sequence is bounded. Pass weakly to a hard-feasible $V$. Then
$$
1=u\cdot x(V)\le|x(V)|\le\|y(V)\|\le1.
$$
Hence $V$ is a hard critical field with $x(V)=u$, contradicting (81.1) after normalization. In fact at a direction not attained by any nonneutral hard mode the same compactness argument, now using violations of $\|y_j\|\ge1+1/j$ with $a_j\le1/j$ and $u\cdot x_j=1$, gives a strict certificate. There is some $\epsilon>0$ such that $\|y\|\ge1+\epsilon$ on that slice for $a\le\epsilon$. For larger opening use $b=1/\epsilon$. By homogeneity and Stage 80 separation this gives $\|p\|\le1/(1+\epsilon)$.

Pointwise finiteness alone gives no uniform control near an attained direction. The angular upper bound required in Stage 80 Section 3 and the possible escape along feasible neutral modes remain separate questions.
