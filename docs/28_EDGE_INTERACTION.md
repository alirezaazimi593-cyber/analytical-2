# Stage 28 — Two interacting edge fields, fixed springs and contact exclusion

[Previous width theorem](27_GENERAL_PROJECTION_AND_WIDTH.md) · [General mechanics](26_GENERAL_ONE_BOLT.md)

## 1. Scope and notation

Use the full rectangular family and support assumptions of Stage 26. The thin plate is first, after relabelling and reversing the displacement sign if needed. Let $q=\pi/L$, $\xi=qX$, $r=q(Y+b/2)$ and $B=qb$. Thus $0<\xi<\pi$ and $0<r<B$. Write $(x,y)$ for the **dimensionless** bolt coordinates in this note. Let $K,H$ be the dimensionless axial and transverse footprint half-sizes. Keep the point normal spring $n$, the two physical shear springs and unilateral opening $g=w_1-w_2\ge0$. The free relative transverse translation cancels the sole transverse average. Axial slip includes the relative membrane displacement and the averaged bending term $\overline{t_1 w_{1,X}+t_2 w_{2,X}}/2$. Taking zero axial membrane displacement in a trial gives an upper work with the physical stiffness $k_{sX}$. Where stated one may sharpen it using $k=(1/k_{sX}+M_x)^{-1}$.

Use dimensionless stress $\lambda=\sigma t_1/(D_1 q^2)$ and $\rho=t_2/t_1\ge1$. Let $h=1-\nu$ and let $t$ denote the **edge spectral parameter**, not a thickness. Put

$$a=\sqrt{1-t},\qquad c=\sqrt{1+t},\qquad R=(t-h)/(t+h),\qquad cR^2=a.$$

The unique $h<t<1$ is the algebraic half-line root from Stage 27. Define $w(r)=e^{-ar}+R e^{-cr}$, $w_L=w(r)$, $w_R=w(B-r)$, $X_0=e^{-aB}$, $Z_0=e^{-cB}$, $\Delta=X_0-Z_0$.

## 2. Exact finite-width interaction

For the unscaled thin displacement $\sin\xi\, f(r)$ define the transverse target form at $\lambda=t^2$,

$$
Q(f,p)=\int_0^B[f''p''-\nu(f''p+fp'')+2h f'p'+(1-t^2)fp]\,dr.
$$

The physical target work on this harmonic is $D_1 Lq^3 Q(f,f)/2$. The following identity is exact for every $B>0$:

$$
\boxed{Q(w_L,w_L)=Q(w_R,w_R)=-2ah\Delta^2,\qquad
Q(w_L,w_R)=-4at\Delta.}\tag{V1}
$$

To verify it, integrate twice using the half-line equation. The boundary expression is $[(w''-\nu w)p'+((2-\nu)w'-w''')p]_0^B$. Both coefficients vanish at zero. At $B$ they equal $-(t-h)\Delta$ and $-a(t+h)\Delta$. Substitution of the two test fields and $cR^2=a$ gives V1. This interaction includes the exponentially small diagonal term.

**Explicit trial for every permitted location.** Take
$f=e^{-a(B-y)}w_L+e^{-ay}w_R$ on the thin plate, leaving the other plate still. The trial opens strictly throughout the interior. Define $\operatorname{sinhc}(z)=\sinh(z)/z$, $\operatorname{sinc}(z)=\sin(z)/z$ and

$$
P_0=D_1 Lq^3/2,\quad
N=\frac{n(1+R)^2}{P_0},\quad
S=\frac{k_{sX}t_1^2q^2}{4P_0}\operatorname{sinc}^2(K)
[\operatorname{sinhc}(aH)+R\operatorname{sinhc}(cH)]^2.
$$

At the pin $f(y)\le2X_0(1+R)$. Its transverse average is bounded by $2X_0[\operatorname{sinhc}(aH)+R\operatorname{sinhc}(cH)]$. The longitudinal slope average adds the factor $q\cos x\operatorname{sinc}(K)$. The cross term in V1 is $-8atX_0\Delta$ and both diagonal contributions are negative. Thus the **actual trial target work divided by** $P_0$ is bounded above by

$$
4X_0^2\big[N\sin^2 x+S\cos^2 x-2at(1-e^{-(c-a)B})\big].\tag{V2}
$$

For a site test one may substitute the condensed $k$ for $k_{sX}$, including hard physical shear. V2 does not impose a hard normal tie.

In particular, at positive finite fixed springs with $J=\max(N,S)<2at$,

$$
\boxed{B>\frac{-\log(1-J/(2at))}{c-a}
\quad\Longrightarrow\quad
\lambda_*<t^2.}\tag{V3}
$$

The threshold is uniform over the placement rectangle. Strictness of the maximum follows by attainment. Width must also accommodate the footprint. This is a sufficient family, not a phase boundary. For arbitrary finite springs V2 still excludes all sites at which its bracket is nonpositive from attaining $t^2$, since the dropped diagonal terms are strictly negative.

## 3. Fixed positive stiffness obstruction

Fix $L,E,\nu,t_i$, positive physical springs obeying V3's stiffness inequality, footprint and clearances, and vary only $b$. There is an open set of such positive pairs. With $\eta(B/2)$ from Stage 27,

$$0<t^2-\lambda_*(B)\le t^2-\eta(B/2)^2=O(e^{-aB}).\tag{V4}$$

This also holds for the stress at any admissible site path. If a nonzero polynomial in $B,\lambda_*$ vanished on the tail, shift by $t^2$, remove all factors of the second variable and use strict positivity in V4. The remaining nonzero polynomial constant term would tend to zero because every other term decays exponentially times a polynomial. This is impossible. The product of finitely many polynomial relations handles finite algebraic case splits. Thus **width alone** is already a non-algebraic variable in the fixed positive spring family. No vanishing-stiffness limit is needed. This result is about stress, not about algebraicity of the coordinates. It does not rule out general transcendental expressions.

## 4. Sharper uniform upper bound, including both hard limits

Let $d=B/2-H$ and suppose $d>1$. Take the more distant transverse free edge as origin. Use $w(r)$ unchanged to $d-1$, multiply by $1-3v^2+2v^3$ for $v=r-d+1$ from 0 to 1, and set it to zero from $d$ onward. Denote the result by $f_d$. It is a nonnegative admissible gap on the thin plate with zero normal and shear observations. Define

$$
U=\frac{\int_0^d[(f_d'')^2-2\nu f_d f_d''+2h(f_d')^2+f_d^2]\,dr}
{\int_0^d f_d^2\,dr}.
$$

This is elementary by the endpoint recurrence of U7 with dimensionless exponents. The changed integrals relative to the half-line lie beyond $d-1$ and are bounded by a constant times $e^{-2a(d-1)}$. The denominator stays bounded below for large $B$. Therefore for fixed footprint and fixed other geometric and material data,

$$
\eta(B/2)^2\le\lambda(s)\le U,\qquad
\boxed{\sup_{s,n,k_{sX},k_{sY}}|\lambda(s)-t^2|=O(e^{-aB}).}\tag{V5}
$$

The supremum covers finite and hard limits. This improves the exponent of the cutoff argument in U7. It gives the same order of control on the total spread between the best and worst sites. It does not imply equality of the sites at finite width.

## 5. A region where every critical mode must open one edge

Here $\rho>1$. Use dimensionless scalar bending energy $E_0$ and geometric form $G_0=\int w_\xi^2$ on the scaled rectangle. Normalize $G_0[w_1]+\rho G_0[w_2]=1$. For each critical field there is a choice of left or right **transverse** edge. For any fixed $0<\theta<1/2$ and $0<\varepsilon<\pi/2$, for all sufficiently large $B$ the entire strip

$$
\boxed{\varepsilon\le\xi\le\pi-\varepsilon,\qquad
0\le r_{\rm edge}\le\theta B}
\tag{V6}
$$

has strictly positive gap. The conclusion is uniform over sites and stiffnesses for fixed plate data, thickness contrast and patch dimensions. The selected edge can depend on the field. In particular a hard pin in one of these strips forces the opposite strip to open. This is not a statement that the rest of the plate is in contact.

**Proof and finite sufficient test.** Let $f$ be the first longitudinal sine coefficient of $w_1$ with the usual $2/\pi$ normalization. Interpolate its transverse endpoint values by $v=A_Lw_L+A_Rw_R$:

$$
\begin{pmatrix}1+R&w(B)\\w(B)&1+R\end{pmatrix}
\binom{A_L}{A_R}=\binom{f(0)}{f(B)}.
$$

Write $w_1=\sin\xi\,v+z$. The first coefficient $p=f-v$ of $z$ vanishes at both transverse endpoints, so integration by parts gives its bending integral $\int[(p'')^2+2(p')^2+p^2]$. Higher longitudinal harmonics have quotient at least $4(1-\nu^2)>1$. Consequently $E_0[z]\ge G_0[z]$. For plate 2 use $E_0[w_2]\ge\eta(B/2)^2G_0[w_2]$. Take

$$
\gamma=\min\{1-t^2,\ 1-t^2/(\rho^2\eta(B/2)^2)\},\qquad
Z^2=E_0[z]+\rho^3 E_0[w_2].
$$

Require $\gamma>0$, automatic eventually. For $B\ge1$, the one-dimensional endpoint estimate $|u(r)|^2\le2\int(u^2+(u')^2)$ follows by averaging on a unit interval containing $r$. Since $E_0[w_1]\le U$ and the scalar bending energy dominates $h$ times the squared Hessian norm, the two interpolation coefficients are bounded in magnitude by

$$M=\frac{2\sqrt{U/(\pi h)}}{1+R-w(B)}.$$

Indeed the first sine contribution controls $\int(f^2+2(f')^2+(f'')^2)$ with factor $\pi h/2$. Likewise $|p'(0)|,|p'(B)|\le 2Z/\sqrt{\pi h}$. Using V1, the diagonal and off-diagonal terms of $(\pi/2)Q(v,v)$ are bounded below in total by $-C_0$, with

$$
C_0=\frac{\pi}{2}M^2(4ah\Delta^2+8at\Delta),\qquad
C_1=\frac{4\pi M(t-h)\Delta}{\sqrt{\pi h}}.
$$

In the cross term $\pi Q(v,p)$ only the two boundary moments contribute since $p$ has zero trace. Its absolute value is at most $C_1 Z$. Drop the nonnegative bolt work and compare the total target work at $t^2$ with $U-t^2$. This gives $\gamma Z^2\le |U-t^2|+C_0+C_1 Z$, hence

$$
Z\le Z_0^*=\frac{C_1+\sqrt{C_1^2+4\gamma(|U-t^2|+C_0)}}{2\gamma}
=O(e^{-aB/2}).\tag{V7}
$$

For either residual field $z,w_2$ the tensor product of the preceding unit-interval trace inequalities gives $\|u\|_\infty\le 2\sqrt{3 E_0[u]/h}$. Indeed $\int(u^2+u_\xi^2+u_r^2+u_{\xi r}^2)$ is bounded by $3E_0[u]/h$ by the longitudinal sine expansion. Thus $|g-\sin\xi\,v|\le C_2 Z_0^*$ with $C_2=2\sqrt{3/h}(1+\rho^{-3/2})$.

Set $D=\sqrt{\pi/2}(1+R)/\sqrt{2a}$. Each edge basis field has geometric norm at most $D$. The residual geometric norm of the pair is at most $Z$ by the preceding estimates. The triangle inequality implies

$$
\max(|A_L|,|A_R|)\ge m=(1-Z_0^*)/(2D).
$$

For $m>0$ choose the larger absolute coefficient. It must be positive if $(1+R)m>M w(B)+C_2 Z_0^*$, by nonnegativity at the chosen edge at midlength. On the whole strip V6 the following sufficient test then proves strict separation:

$$
\sin(\varepsilon)m e^{-a\theta B}>
M(1+R)e^{-a(1-\theta)B}+C_2 Z_0^*.\tag{V8}
$$

All the strict inequalities hold eventually since $\gamma$ stays positive, $M$ stays bounded, $m$ tends to a positive constant and $\theta<1/2$. For a fully elementary conservative version, replace $\eta(B/2)$ in $\gamma$ by any certified positive lower bound, for example $\sqrt{1-\nu^2}$ if the resulting $\gamma$ is positive. The asymptotic proof uses the actual convergence of $\eta$.

## 6. Reproduction and limits

Run **python verification/edge28.py** with SciPy and the existing projection27 module. Independent numerical integration of 48 matrix entries gave a maximum absolute discrepancy below $1.3\cdot10^{-14}$. All 600 finite-spring trial comparisons passed. A separate V8 check passed for $\nu=.3,\rho=2,B=90/a,H=.2,\theta=1/4,\varepsilon=\pi/6$, evaluating the altered energy on the terminal unit interval to avoid cancellation. These are floating-point diagnostics. The proofs use the symbolic identities. The strip estimate requires unequal thickness; a pure common critical field at equal thickness would violate it. No explicit full free boundary, unique optimal site or finite general transcendental solution is claimed.
