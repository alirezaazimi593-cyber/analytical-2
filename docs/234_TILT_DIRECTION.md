# 234 — Excess at zero reaction can only tilt along the least-curved directions

[Logarithmic matching and notation](233_LOG_RESONANCE.md) · [Hard-mode consequences](231_CURVE_INVERSE.md)

## 1. Directional result

Under the assumptions and along any negative sequence of Stage 233,
$$
 \boxed{\frac{T^T(H_x-kI)T}{|T|^2}\longrightarrow0.} \tag{234.1}
$$
In particular at unequal principal curvatures the tilt approaches the line of the smaller curvature, with either orientation. No axis is predetermined by the rectangular plate. If every nearby source with $e<0$, $u>0$ and nonzero T has its tilt uniformly separated from that line, the local crossing limsup is zero. This rules out excess even for some higher-dimensional singular source sets. We prove the result by testing different cutoff lengths in the two eigendirections.

## 2. Selecting a second scale with an accurate energy bound

Suppose the larger eigenvalue exceeds k by at least a fixed $\delta>0$ and the squared fraction of tilt in its direction is at least $\sigma>0$ on a subsequence. This follows after extraction if (234.1) fails, since the matrices are bounded. On the compact ball use
$$
 v=u/(2k),\quad w=-e/t^2,\qquad
 Q=\frac{1}{1+[1-w/v]_+/v}.
$$
Here Q is a scalar selection variable. Restrict to $v,t>0$ with $e\le0$ and the same two closed spectral restrictions. All conditions are subanalytic, since the eigenspace projections are algebraic at separated eigenvalues. For each $(v,t)$ let $q(v,t)$ be the supremum of Q, zero on empty fibers. It is bounded and definable. For each v small the limit $q_0(v)$ at $t\downarrow0$ exists by one-variable monotonicity. There is a positive definable threshold $\tau(v)$ below which $|q(v,t)-q_0(v)|\le v$: take half the supremum of the permissible thresholds capped by one. Polynomial boundedness gives $\tau(v)\ge c v^N$ for some N.

Stage 233 gives $v\sim C/L$ and $w/v\ge1-O(\log L/L)$. Thus along the offending sequence $q_0(v)\ge c'/(1+|\log v|)$. A bounded nonnegative one-variable subanalytic function tending to zero is bounded above by a positive power near zero. Hence $q_0(v)$ has a strictly positive limit. This argument gains one logarithm over the direct estimate. For **any** fixed $a>0$ we can now choose sources at
$$
 L_0=C/v,\qquad R=\exp(-L_0),\qquad t=R L_0^a,\qquad
 w\ge v(1-Kv)
$$
with the same spectral restrictions and fixed K. The new t lies below $\tau(v)$ for all small v. The selections need not depend smoothly on v. Restrictions to a small compact ball ensure positive uniform lower and upper bounds on k and uniform local remainders.

## 3. Construct a better hard repair

Write $z=(z_1,z_2)$ in principal coordinates, second axis stiffer. By (161.1) the quadratic part after the tilt is bounded below by
$$
 k\frac{\log(r/R)}{L_0}r^2+\delta z_2^2-O(r^{2+\alpha}),\qquad r=|z|.
$$
First add a pinned radial gap correction equal to $k r^2\log(4R/r)/L_0$ through $2R$, multiplied by a nonnegative smooth cutoff vanishing from $3R$ onwards. Its bending norm is $O(R/L_0)$ by scaling. The corrected expression on a fixed small disk is at least
$$
 c r^2/L_0+\delta z_2^2 .
$$
Indeed up to $2R$ the logarithms add to $\log4$. From $2R$ to $\sqrt R$ the uncorrected log is at least $\log2$ and the remainder is exponentially small relative to $r^2$. From $\sqrt R$ onwards the log ratio is at least one half, allowing the fixed disk to be chosen small.

For each tilt component subtract $T_j z_j$ times a smooth logarithmic cutoff with fixed outer radius in that disk. Take distinct inner radii
$$
 r_1=K_1 t,\qquad r_2=t L_0^{-\beta},
 \qquad 0<\beta<1/2,\qquad 0<a<\sigma\beta .
$$
For a cutoff of log length l use the derivative window of Stage 161, so the residual fraction is zero inside the inner radius and bounded by $C_1\log(r/r_j)/L_0$ outside it up to the outer radius. The first residual is bounded by $C_2 r^2/(K_1 L_0)$ by maximizing $\log x/x$ for $x\ge1$. Choose $K_1$ large. The second is at most $C_3 L_0^{\beta-1}r|z_2|$, hence at most $\delta z_2^2/2+O(L_0^{2\beta-2})r^2$ by Young's inequality. Both fit the preceding margin. Beyond the cutoff radius the positive gap persists through the boundary of the signed disk by continuity, reducing the source ball at the outset. All changes have zero pin value and compact support inside the signed disk, and the lifted field is now a hard trial.

## 4. Contradiction at the logarithmic correction

For a first-harmonic cutoff of log length l the relative bending work is $C T_j^2(1/l+O(l^{-2}))$. To see the constant, a compact gap has integrated Hessian square equal to integrated Laplacian square. In log radius s,
$\Delta(z_j\eta)=r^{-1}(z_j/r)(\eta''+2\eta')$.
Angular integration gives $\pi$ and the mixed derivative term integrates to zero. The window derivative has squared integral $1/l+O(l^{-2})$ and its derivative costs $O(l^{-2})$. The two directions and the radial correction are orthogonal in bending on the disk. Their combined $H^1$ norm is $O(t/L_0)$ by radial integration, so the remaining quadratic terms contribute $O(t^2/L_0^2)$. There is no linear correction by exterior stationarity on pinned interior tests. The two lengths are $L_0-a\log L_0+O(1)$ and $L_0+(\beta-a)\log L_0+O(1)$. The total cost is therefore at most
$$
 \frac{Ct^2}{L_0}\left[1+
 (a-\sigma\beta)\frac{\log L_0}{L_0}+O(1/L_0)\right].
$$
This is strictly smaller than $-e=w t^2\ge(Ct^2/L_0)(1-O(1/L_0))$ eventually, contradicting hard nonnegativity. This proves (234.1). The argument neither supposes that the reference pressure curves are symmetry axes nor requires a simple physical eigenvalue.

When the two curvatures coincide, or the tilt follows the least-curved line, the strict improvement by two lengths is unavailable. The obstruction is necessary, not an existence assertion for such an excess sequence.

See [Stage 235](235_CORE_WINDOW.md) for the remaining range of scales.
