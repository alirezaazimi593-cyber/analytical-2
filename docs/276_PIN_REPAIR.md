# 276 — Sharp cost of correcting a tilt at the interior pin

[Gap](275_GAP_CONSTRUCTION.md) · [First limit](277_FIRST_COUNTEREXAMPLE.md)

Use $\alpha=1$, $m=t^2/L_t$, $C=4\pi D$ and $t\to0$, $t\ne0$. For any feasible field with $q/m\to A_0\in[0,\infty)$,

$$
\liminf Q_g[h]/m\ \ge\
 C\left(1-\sqrt{2FA_0/C}\right)_+^2 . \tag{276.1}
$$

## Lower estimate

For the difference $\ell_r h=h(\pm r,0)-h(0)$ the squared dual norm for $D\int|\Delta h|^2$ on the clamped space is

$$
r^2\log(1/r)/C+O(r^2).
$$

To see this take the difference of the two translated fundamental solutions $|p|^2\log|p|/(8\pi D)$ centered at the evaluation points, multiplied by one fixed smooth interior cutoff equal to one around both. Its bilaplacian times D is the desired difference of masses plus a smooth error of size $O(r)$ on a fixed annulus. The clamped correction has $H^2$ norm $O(r)$ by coercivity and local $C^1$ norm $O(r)$ near the points by interior estimates. Evaluating the difference on this corrected representer gives the formula.

On clamped fields integration by parts identifies the bending form with the Laplacian form. The geometric subtraction is a compact perturbation. Indeed normalized representers converge weakly to zero by testing on smooth functions and density. In the bending metric the inverse for the new form is identity plus a compact operator by coercivity and compact slope embedding. Thus the leading dual norm squared is unchanged.

Test at $x=-\operatorname{sign}(t)r$, $y=0$, $r=\lambda |t|/L_t$ for fixed $\lambda>0$. Nonnegativity forces

$$
\ell_r h\ge m(\lambda-F\lambda^2/(2C)-A_0+o(1)).
$$

Duality followed by maximizing $(1-F\lambda/(2C)-A_0/\lambda)_+$ proves (276.1), including $A_0=0$ by taking $\lambda\downarrow0$ after the limit.

## Recovery

For any $s\in[0,1]$ use a fixed small pin disk of radius R and put

$$
h=-(1-s)t x\eta(|p|)+q\psi,\qquad
q=\frac{Cs^2}{2F}m .
$$

Here $\psi$ is a smooth nonnegative interior bump equal to one on the disk, supported away from the top. Take $\eta=1$ through radius $|t|$, zero from R outwards, decreasing linearly in log radius between them with smooth joins. Precisely, integrate a nonnegative density in log radius equal to one except in unit end intervals where it tapers smoothly to zero, normalize to mass one and use its remaining mass. On the core the positive regular quadratic part of the gap and completion of the square in $F L_t |p|^2/(2C)+st x+q$ ensure feasibility for $z\ge0$. On $|t|\le |p|\le R$ the singular term alone dominates $|t||p|$ for sufficiently small t by monotonicity of $r\log(1/r)$ there. Use [275](275_GAP_CONSTRUCTION.md) for the exterior with $z=W_*(t)$.

In polar coordinates $\Delta(x\eta)=\cos\theta\,(\eta_{\ell\ell}+2\eta_\ell)/|p|$ with $\ell=\log |p|$. Squaring and integrating gives $4\pi/L_t+O(L_t^{-2})$ for the Laplacian norm squared, with the joins contributing only to the error. The squared slope norm is $O(L_t^{-2}+t^2)$ by radial integration. The bump changes the energy by $o(m)$ by Cauchy–Schwarz. Consequently

$$
Q_g[h]=C(1-s)^2m+o(m).
$$

This attains the lower bound up to $A_0=C/(2F)$. For larger fixed $A_0$ increase the bump with $s=1$.
