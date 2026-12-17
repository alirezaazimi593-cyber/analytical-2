# Stage 111 — A two-sided certified interval for the release coefficient

[Ray relaxation](77_RAY_RELAXATION.md) · [Circle dual](98_CIRCLE_PROBE_DISK.md) · [Lower witness](110_EXTERIOR_POLYNOMIAL.md) · [Outward arithmetic](../verification/disk111.py)

## 1. Ten-pair upper witness

Use the full Stage 98 certificate with heights $h_i=2i/75$, $i=1,\ldots,10$, abscissae $x_i=\sqrt{1-h_i^2}$ and amplitudes
$$
(t_1,\ldots,t_{10})=10^{-3}(124,126,131,138,147,162,187,213,408,344).
$$
All amplitudes are nonnegative. The interval check below verifies the budget $2\sum_i x_i t_i<m$ for the positive ray atom of Stage 77. With $e=(1,0)$ and
$$
\Lambda=\sum_i t_i(\delta_{(x_i,h_i)}+\delta_{(x_i,-h_i)}
-2x_i\delta_e-2(1-x_i)\delta_0)
$$
the finite upper bound is
$$
C_{\rm disk}\le C_{\rm ray}+4\sum_i t_i U_{\rm ray}(x_i,h_i)
+\sum_{p,q}\Lambda_p\Lambda_q\Gamma(p-q).
$$
The last sum is over the finite support of $\Lambda$, $\Gamma(z)=|z|^2\log|z|/(8\pi)$ with value zero at zero. There is no prescribed active set here. Each observation is necessary for feasibility and the dual uses a nonnegative combination.

## 2. Real evaluation and directed rounding

For the Stage 77 shifted slit field $U_D(X,Y)$ with $Y>0$ put
$$
a=\sqrt{(\sqrt{(D-X)^2+Y^2}+D-X)/2},\qquad b=Y/(2a).
$$
In the analytic primitive $\sqrt{D-X-iY}=a-ib$, the complex logarithm has real multiplier because $z^2/2-iYz=|z|^2/2$. Consequently
$$
U_D=(D/4-5X/8)a+Yb/8+
\frac{3(X^2+Y^2)}{32\sqrt D}
\log\frac{(\sqrt D+a)^2+b^2}{(\sqrt D-a)^2+b^2}.
$$
This avoids a complex logarithm branch in the certificate. Combine the two fields with the actual coefficients of (77.2).

The linked script uses integer intervals in units $10^{-40}$. Products, positive reciprocals and square roots round outward by integer divisions and integer square roots. The logarithm is evaluated at each endpoint by powers of two and the positive odd series in $(x-1)/(x+1)$ for reduced $1\le x\le2$. The tail after 48 terms is bounded by $2(1/3)^{97}/(97(1-1/9))<10^{-40}$. The 32-term alternating arctangent at $1/5$ or $1/239$ also has error below one unit. The script brackets the root of (77.1) by 78 sign-certified bisections, checks budget slack and bounds the entire upper expression strictly between $0.788735528674$ and $0.788735528675$.

## 3. Physical consequence

Together with Stage 110 this gives
$$
\boxed{0.782994211125<C_{\rm disk}<0.788735528675 .}
$$
The interval width is below $0.74\%$ of its lower endpoint. This concerns the universal cell factor, not the total stress error. In Stage 71 the limiting coefficient of the physical signed-disk loss per radius lies between these endpoints multiplied by $4P_* /(9\pi)$, strictly when $P_*>0$ and exactly zero otherwise. The same interval applies to the limiting slopes of Stage 109 with this multiplier. $P_*$ is the independent normal flux of the hard modes with actual condensed axial shear and released transverse translation. The constants do not supply that input or replace the separate finite-normal stiffness law.
