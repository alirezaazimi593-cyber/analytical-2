# Stage 163 — Excluding exceptional inverse behavior by exterior growth

[Signed projection](161_SIGNED_TILT.md) · [Crossing](162_EXTERIOR_ENVELOPE.md) · [Zero-force curvature](139_ZERO_FORCE_CURVATURE.md)

Use the same physical problem and zero maximal hard flux. Call $U$ eligible here if either $F_N(U)>0$ or $F_N(U)=0$ and the matrix in (139.2) is positive definite. In both cases a sufficiently small punctured disk is open, so Stage 161 Section 1 applies, including (161.1). In the latter case $b_{BU}=0$ and $H_{BU}$ in (161.1) is positive definite. At zero reaction $b_x$ may have either sign on nearby tilted sources.

**Theorem.** At any eligible mode, if the two exterior scalar functions
$$
x\mapsto e(x),\qquad x\mapsto |T(x)|
$$
are locally definable together in a polynomially bounded o-minimal expansion of the real field near $BU$, impose at zero reaction the additional local condition
$$
t(x)=0,\quad e(x)=0\quad\Longrightarrow\quad b_x\ge0. \tag{163.0}
$$
This holds, for instance, if all such sources nearby are on the positive scaling ray through $BU$. At positive reaction no additional condition is needed. Then
$$
\boxed{\limsup_{x\to BU}b(x)=F_N(U).} \tag{163.1}
$$
Consequently if all modes satisfy the hypotheses, $c(n)\to F_*^2$ and all normalized $N_n\to F_*$. The effective axial stiffness may be zero, finite or hard. Along any converging sequence of physical winners the shear tends to $(k\ell_s(U),0)$, with $F_N(U)=F_*$ by the local threshold inequality of Stage 120 for $F_*>0$ and automatically for $F_*=0$.

The definability hypothesis concerns the projection **after** removing contact in a fixed disk, where the pin tilt is a regular observation. It does not require definability of the full contact solution or the complete stiffness curve. In particular it includes exterior germs that are real analytic, or have finitely many analytic formulas on semianalytic pieces extending to the base point. It is not proved automatic for arbitrary plate contact. The calculation below uses the power growth dichotomy described in [Miller, Extending Tamm's theorem](https://www.numdam.org/article/AIF_1994__44_5_1367_0.pdf). The role of polynomial boundedness is essential to this argument.

## 1. A uniform exterior estimate at zero reaction

Write $d=|x-BU|$ and $m=t^2/\log(1/t)$, extended by zero at $t=0$. For some constants $K,c>0$ and all sufficiently close sources,
$$
[-e(x)]_+\le K(m+\exp(-c/d)). \tag{163.2}
$$
At $d=0$ use zero. For positive reaction this follows from (161.2) without the exponential. For zero reaction the regular part after tilt in (161.1) is bounded below by $\kappa r^2$ with fixed $\kappa>0$ on a small disk. The negative log coefficient is bounded by $K_0 d$, taking $K_0>0$ even if it vanishes. Thus for $r\ge\rho=\exp(-\kappa/(2K_0d))$ the gap after tilt is at least $\kappa r^2/2$ there. Add the compact relative lift of
$$
K_0 d\,r^2\log(1/r)\,\chi(z/\rho),
$$
where $\chi$ is a nonnegative smooth cutoff equal to one through unit radius and zero beyond radius two. This term is pinned, lies in $H^2$ and has squared norm $O(\rho^2)$ by radial integration and $d\log(1/\rho)=O(1)$. It restores the same quadratic lower bound throughout the small disk.

For $t>0$ also subtract the tilt with the Stage 161 cutoff, now using inner radius $K_1t$ where $K_1>2/\kappa$. The remaining tilt is zero inside that radius and dominated by the quadratic outside. For $t=0$ omit it. The two compact changes have zero first variation in the pinned exterior problem and combined squared norm $O(m+\rho^2)$. Annuli away from zero keep positive gap. The resulting hard trial has nonnegative $I_x$, proving (163.2).

For fixed $f>0$, on every zero-reaction sequence with $t>0$ one has
$$
\liminf_{x\to BU,\ t>0}\frac{j_f(x)-e(x)}{Cm}\ge1. \tag{163.3}
$$
For a subsequence with bounded ratio, the exterior inequality gives $A[h]=O(m)$ and $a(h)=O(m)$ for the difference of loaded and exterior minimizers since $f-b_x\to f>0$. Use the affine extraction of Stage 161 on scale $t/\log(1/t)$. The quadratic term now vanishes on every fixed scaled disk since $b_x\to0$. Hence $a_*+(u_0+v)\cdot z\ge0$ on the whole plane, forcing $v=-u_0$. The angular energy bound gives (163.3). No lower bound on $t$ relative to the exponential scale is needed. At $t=0$ one always has $j_f\ge e$ locally.

## 2. Eliminate both losses using power growth

First $e\ge0$ on $t=0$ in a neighborhood of $BU$. Otherwise the maximum of $[-e]_+$ on $t=0$, $|x-BU|\le d$ is a positive definable function for every sufficiently small $d>0$ and is bounded by $K\exp(-c/d)$. Its reciprocal at $d=1/y$ contradicts polynomial boundedness. The exponential in (163.2) is only a comparison function and need not be definable.

Next
$$
[-e(x)]_+=o(t^2)\quad(x\to BU,\ t>0).
$$
Otherwise a fixed $\epsilon>0$ gives a definable set $-e\ge\epsilon t^2$, $t>0$ accumulating at $BU$. Maximize $t$ in the closed ball of radius $d$ subject to the weak inequality, allowing zero. Its maximum is positive for each small $d$ and by (163.2) its square is at most $2K\exp(-c/d)/\epsilon$ since $K/\log(1/t)\to0$ uniformly. This again contradicts polynomial boundedness.

For the stronger bound needed here one must also handle extremely small tilts relative to $d$. Take the definable set of pairs
$$
\mathcal D=\{(t(x),[-e(x)]_+/t(x)^2):0<|x-BU|<d_0,\ t(x)>0\}.
$$
A bound merely in powers of $d$ does not suffice. Instead fix a small **closed** ball centered at $BU$ on which the preceding zero-tilt sign conclusion holds. At any zero-tilt point $x'$ therein with $e(x')=0$ we need the vanishing ratio as $x\to x'$, too. At positive reaction this is uniform by the pinned trial of Stage 161. At zero reaction, if $b_{x'}\ge0$ the same proof as (163.2) applies with $d=|x-x'|$ since the regular quadratic bound persists and $[-b_x]_+\le K_0|x-x'|$. The preceding maximum argument then applies at $x'$.

Condition (163.0) ensures that these cases exhaust the zero-tilt zero-energy points. Where $e(x')>0$ continuity suffices. Thus compactness gives $[-e]_+/t^2\to0$ as $t\downarrow0$ throughout this ball. For a fixed small positive tilt $\tau$, take the maximum of this ratio over $t=\tau$ in the ball, with zero for empty fibers. It is definable, tends to zero and therefore is $O(\tau^\eta)$ for some $\eta>0$ by the one-variable growth dichotomy. In particular
$$
[-e(x)]_+=O(t^{2+\eta})=o(m).
$$
Apply (161.2) for positive reactions and (163.3) for zero reactions. Each fixed $f>F_N(U)$ gives $j_f(x)\ge0$ locally, including $t=0$. This proves (163.1).

The extra sign issue is specific to accumulation at *other* zero-tilt sources. A negative $b_{x'}$ produces a negative logarithmic core even at zero tilt. An estimate centered only at $BU$ does not give a uniform power of $t$ in that situation. Neither (163.0) nor definability is inferred from smoothness alone.

## 3. A specialization with no definability check

Suppose near $BU$ all signed projections minimize on the **same closed linear space** (for instance the exterior active equalities are fixed and imposing only these equalities gives the same minimizers). Then $V$ is linear there, $e$ quadratic and $T$ linear by (161.1). At $BU$ one has $e=0$ and $\nabla e=2(BU-BV(BU))=0$. By (163.2), on every straight ray $[-e]_+=o(d^2)$ since $t=O(d)$, even if the tilt vanishes. A quadratic with these properties is nonnegative in the neighborhood. Thus $j_f\ge e\ge0$ for all fixed $f>F_N(U)$ near $BU$ by the exterior inequality, without (163.0). The same proof works with any finite collection of linear projection formulas on closed polyhedral cones, since near $BU$ only cones containing it matter and every segment to it lies in the corresponding cone. In this case the inverse conclusion follows even with changes between those faces. No assumption of a finite-dimensional plate space is made.
