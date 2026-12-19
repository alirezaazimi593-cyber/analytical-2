# 264 — Exact radial endpoints and where a failure of the force law must concentrate

[Force comparison](240_ALL_RATIO_TEST.md) · [Junctions](259_JUNCTION_COST.md) · [Kernel test](263_NULL_DIRECTIONS.md) · [Second coefficient](265_SECOND_TEST.md)

## 1. A fixed direction gives its own admissible endpoint

Use the supported plate space and full array readings of Stage 236 at one fixed position, with compact G and coercive $A+|R|^2$. Restrict permanently hard rows in the linear field space and omit them from R. Use compliances $\beta_j/t$ with all remaining $\beta_j>0$. Put
$$
 b(W)=\left(\sum_j(R_j W)^2/\beta_j\right)^{1/2},\qquad Q=A-HG
$$
for the fully hard stress H. Both signs of shear are retained. For each normalized hard mode U use directions
$$
 \|Z\|_X=1,\quad G(U,Z)=0,\qquad
 \tau(Z)=\inf_{x\in O:g_Z(x)<0}\frac{g_U(x)}{-g_Z(x)} .
$$
Use infinity on an empty set. These are pointwise tests on the physical overlap O. If contact is imposed on the closure the same convention applies by continuity. The full admissible ray is exactly $0\le s\le\tau$ for $W=U+sZ$, because the gap is linear. Skip zero lengths. Every normalized feasible field near U is a positive multiple of such a W or is U itself, by dividing by $G(U,W)>0$ before taking its difference from U. The normalizing denominator is $1+s^2 G[Z]$.

Write $u=-Q(U,Z)$, $q=Q[Z]$, $a=b(Z)$, and $s_\delta=\min(\tau,\delta)$. Define
$$
 P_U=\lim_{\delta\downarrow0}\sup_{\tau>0,\ a>0}
 \frac{[u+s_\delta[-q]_+/2]_+}{a}
$$
with empty nonnegative suprema zero. No finite force or contact classification is needed. The following formula reduces the location of each adverse field on a ray to **one endpoint** or the infinitesimal end:
$$
 \boxed{\limsup_{t\to\infty}t(H-\lambda_t)=\sup_{U\in E}P_U^2.}
 \tag{264.1}
$$
Indeed the normalized work deficit before the penalty is $(2su-s^2q)/(1+s^2G[Z])$. Square its positive part and divide by four times the normalized squared reading $s^2a^2/(1+s^2G[Z])$. The result is
$$
 \frac{[u-sq/2]_+^2}{a^2(1+s^2G[Z])}.
$$
The denominator factor lies between one and $1+C\delta^2$ for $s\le\delta$, and the numerator before this factor is maximized at the stated end. At $a=0$ hard nonnegativity excludes positive deficit. Completing the square in t bounds every scaled penalized deficit above by this peak. Global winners tend to the compact hard set, so extraction at a single limiting U gives the upper bound. Conversely any sequence of positive peaks bounded below away from zero with $s\to0$ has maximizing stiffness $t=(u-sq/2)/(s a^2)\to\infty$ since a is bounded. Testing that field at this stiffness proves equality, including infinite peaks.

## 2. Restricting the search to the nullspace

Now assume the Stage 259 contact class at U, with the finite support r. Put $F_U=(\sum_j\beta_j r_j^2)^{1/2}$. The linear contribution satisfies $u=r\cdot RZ-\Lambda(Z)\le F_U a$ along every positive-length ray. Conversely the supremum of $[u]_+/a$ equals $F_U$. Use the Stage 236 signed membrane lifts and disjoint nonnegative bumps with target readings $\beta r$, correct G-orthogonality by subtracting a multiple of U, then normalize the direction. The subtraction preserves feasibility for sufficiently small s and changes neither readings nor $Q(U,Z)$. The limiting pressure work vanishes on the shrinking bumps. If $F_U=0$ the equality follows immediately.

Suppose $P_U>F_U$. Choose $\epsilon>0$ and directions with $\delta\to0$ exceeding $F_U+\epsilon$. They have $q<0$. Put $s=s_\delta$. Then
$$
 Q[Z]+2\Lambda(Z)/s\le -2\epsilon\,a/s,\qquad a\le C s .
$$
The second bound uses $\Lambda(Z)\ge0$. Every such sequence has a subsequence satisfying
$$
 \boxed{\ Z\to N\text{ strongly in X},\quad
 \|N\|=1,\quad N\in\ker\mathcal J,\quad
 a=o(s),\quad 2\Lambda(Z)/s\to B[N].\ } \tag{264.2}
$$
In fact take a weak limit N. The Stage 259 lower proof on $U+sZ$ applies directly without normalization since $G(U,Z)=0$, $RZ\to0$ and the pressure and nonpenetration estimates use the unnormalized fields. Therefore the liminf of the left side is at least $\mathcal J[N]\ge0$. This forces $a/s\to0$ and equality in the two lower bounds. In particular $A[Z-N]\to0$ by compact G and weak polarization. Coercivity with R then gives strong convergence. Thus a gap in the predicted peak must have readings vanishing faster than the **square** of the field distance, and pay exactly the limiting line cost.

Equivalently, unless the kernel is zero, one may restrict the supremum defining $P_U$ to directions near its unit sphere and with small relative readings **using separate nested tolerances**. More precisely, for each fixed $\eta>0$ impose distance at most $\eta$ and $a/s_\delta\le\eta$, take the limit in $\delta$ first, then $\eta\downarrow0$, and maximize the result with $F_U$. This equality follows by (264.2) on every strict excess level. No relation between the two rates is required.

## 3. When the true endpoint suffices

To test whether one can discard artificial truncations, consider an excess sequence with $\tau$ bounded below by a positive constant. Then the strong limit N above satisfies $U+s_0N\in K$ for some fixed $s_0>0$, so $Q[N]\ge0$ by hard nonnegativity and $Q(U,N)=0$. Thus $B[N]=0$. But on these rays $[-q]_+/(2a)\ge\epsilon/s_\delta\to\infty$ since $u/a\le F_U$. Replacing $s_\delta$ by $\sqrt{s_\delta}$ is admissible eventually and sends the score to infinity. Thus:

* At a finite peak $P_U>F_U$ every strict excess sequence has $\tau\to0$. One may replace the truncated search by the true endpoint with $0<\tau\le\delta$, maximizing the result with $F_U$. Indeed scores increase along negative-q rays and the new length still tends to zero.
* Even for an infinite peak the same replacement works if $B[N]>0$ for every unit kernel vector, since a fixed positive feasible length would force $B[N]=0$. Otherwise keep the truncated formula, which is always exact.

The infimum defining a positive $\tau$ can be approached at old contact. A distinct new zero need not appear exactly at that length.
