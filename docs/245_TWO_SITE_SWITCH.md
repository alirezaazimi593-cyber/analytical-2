# 245 — An exact one-row to two-row transition at positive stiffness

[Derivative estimate](244_PERSISTENT_SITES.md) · [Free shape and scalings](189_WEAK_PHASES.md) · [General row tests](243_ROW_AND_SYMMETRY.md)

The general overlap results need no rectangular symmetry. This section gives a family of the original physical plates where the coordinates on one side and a unique switch on a whole prescribed weight interval can be proved. The conclusion concerns **finite** springs. The analytical parameter used for the proof is a small positive overall scale t.

## 1. Data and switching level

Use unequal thicknesses and dimensionless variables of Stage 189. Use y measured from the transverse midline. Define
$$
 A(y)=a\Phi(y)^2,\quad C(y)=c(r_m\pi H_x P(y)/2)^2,\quad
 D_0(y)=r_m H_x D(y)/2,\quad s(x)=\sin(\pi x),
$$
$$
 h(x,y)=C(y)+(A(y)-C(y))s(x)^2,\qquad u(x,y)=D_0(y)s(x).
$$
Here $P(y)$ is the patch mean of the free transverse profile and $D(y)$ its averaged derivative. By [Stage 1](01_ZERO_CONNECTORS.md) the profile is a positive combination of two hyperbolic cosines. Thus A and C increase strictly with positive y, with positive derivatives, and $D_0$ is odd with positive derivative. Use identical stiffnesses $t(a,c,b)$ ordered as normal, axial and transverse, $a,c>0$ and $0\le b\le B$. The leading gain of a pair Q is
$$
 m_b(Q)=h_1+h_2+b d(Q),\qquad d(Q)=(u_1-u_2)^2/2 .
$$
The difference, including its factor one half, is essential because the relative transverse translation is shared.

Allow centers in $[l,1-l]\times[y_0,y_1]$ with $0<l<1/2$, $0<y_0<y_1$ and both center and footprint margins strictly interior. Such a restriction can be imposed by unequal edge clearances. Take $0<p<1-2l$ and no extra exclusions. Assume
$$
 g_*=\min_{[y_0,y_1]}(C-A)>0,\quad s_0=s(l),\quad D_i^*=D_0(y_i).
$$
Let $P_*=\{(l,y_1),(1-l,y_1)\}$ and $H_0=h(l,y_1)$. Write $L(Q)=2H_0-h_1-h_2$. Define
$$
 b_{\mathrm{test}}=\frac{2[H_0-h(l,y_0)]}{s_0^2(D_1^*-D_0^*)^2},\qquad
 b_{\mathrm{row}}=\frac{2g_*(1+s_0)}{(D_1^*)^2(1-s_0)} .
$$
Choose $b_{\mathrm{test}}<B<b_{\mathrm{row}}$. These are nonempty conditions. First fix the positive transverse band and c large enough compared with a. As l tends to $1/2$ the test bound stays finite and the row bound diverges. Choose l then a positive pitch below the available length. Footprints can be chosen small at the outset and their overlap is permitted by this model.

The leading transition is
$$
 \boxed{b_*=\min_{Q:\ d(Q)>0}\frac{L(Q)}{d(Q)}
       \ \in (0,b_{\mathrm{test}}].} \tag{245.1}
$$
This uses only the explicit free shape. The minimum may equivalently be obtained by (242.2) on compact sets $d\ge1/j$ followed by $j\to\infty$.

## 2. Why a competing optimum must leave the row

The only feasible zero of L up to labels is $P_*$. At its two corners all inward coordinate derivatives of the loss are strictly positive. Thus L dominates distance to the labeled copies near them, whereas d vanishes quadratically there. The quotient tends to infinity on approach through $d>0$. Away from these copies a bounded quotient forces d away from zero by compactness. This proves attainment and positivity in (245.1). The pair $\{(l,y_0),(1-l,y_1)\}$ gives the test upper bound.

For any pair at common y put $s_i=s(x_i)$. Then
$$
 L\ge g_*\sum_i(s_i^2-s_0^2),\qquad d\le (D_1^*)^2|s_1-s_2|^2/2 .
$$
To compare the two bounds take $s_{\max}\ge s_{\min}\ge s_0$. In fact $s_{\max}^2-s_0^2\ge(s_{\max}-s_{\min})(s_{\max}+s_0)$, and
$$
 \frac{s_{\max}+s_0}{s_{\max}-s_{\min}}\ge\frac{1+s_0}{1-s_0}
$$
when the denominator is positive. Consequently $L\ge b_{\mathrm{row}}d$. Thus every competing leading optimum through B is off the row. At $b_*$ there are both types and for $b>b_*$ only two-row optima remain.

## 3. One exact switch for every sufficiently small positive t

The physical stress of Q is denoted $\lambda_t(Q,b)$. Uniformly for $0\le b\le B$, (244.2) gives the leading value and derivative estimates. The negative inward derivatives of $m_b$ at $P_*$ are independent of b since $\nabla d=0$ there. The segment argument of Stage 244 gives a fixed relative neighborhood N of the labeled copies (including them) where all distinct points have strictly lower physical stress than $P_*$ for all small t, uniformly in b. Take N open with closure small enough to omit a minimizing competitor of (245.1).

On the compact complement K of N put $l_0=\min_K L>0$. Every point there with $d<l_0/(2B)$ loses by a uniform leading margin for the whole interval. Restrict to $K'=K\cap\{d\ge l_0/(2B)\}$ and define
$$
 F_t(b)=\max_{Q\in K'}[\lambda_t(Q,b)-\lambda_t(P_*,b)]/t.
$$
The candidate at $b_*$ belongs to this set. Every one-row configuration in K loses uniformly on $[0,B]$ because its leading loss is at least $(1-B/b_{\mathrm{row}})l_0$.

For $b_2>b_1$ test each endpoint with a winner of the other endpoint. At fixed Q the stress difference divided by $t(b_2-b_1)$ lies between the two corresponding transverse variances. By the uniform $O(t)$ field bound these are $d(Q)+O(t)$, including at $b=0$ by first minimizing the free translation. At $P_*$ they are $O(t^2)$. Thus $F_t$ is continuous and increases with slope bounded below in the secant sense by $l_0/(4B)$ for small t. It differs uniformly from $\max_{K'}(bd-L)$ by $O(t)$, is negative at zero and positive at B. There is a **unique** root
$$
 \boxed{b_t=\inf\{b\in[0,B]:F_t(b)\ge0\}=b_*+O(t).}
$$
For an analytical evaluation replace the maximum in $F_t$ by (242.1)'s Laplace principle and take the nested root brackets by monotonicity. No physical load discretization is involved.

* For $0\le b<b_t$ the exact optimal coordinates are $P_*$ up to labels.
* At $b_t$ the same pair and at least one pair with distinct ordinates tie.
* For $b_t<b\le B$ every optimum has two distinct ordinates. Their full coordinates are given by (242.1)–(242.2) on $K'$.

This is a jump. On K the compact one-row subset has a uniform strict loss, so the competing optimizers have ordinate separation bounded below by a positive constant for all sufficiently small t. This also follows by contradiction and uniform convergence of the rescaled gain. The theorem does not predict monotonicity at transverse weights outside the stated interval.
