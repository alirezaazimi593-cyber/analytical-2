# Stage 177 — Why a static stiffness threshold can miss the buckling threshold

[Static series stiffness](172_SHEET_STIFFNESS.md) · [Exact structural target](175_UPGRADE_OR_ADD.md) · [Hard-normal asymptotics](55_MOVING_HARD_COMPARISON.md) · [Physical occurrence](123_PRESSURE_AND_PLACEMENT.md)

## 1. Same site, same shear, two measurements

Hold the geometry, site and physical shear stiffnesses fixed and increase only the physical normal stiffness $n$. Let $K=K_{p,N}(k_X)$ from (172.4), $H$ be the hard-normal critical stress with that same shear, $\lambda_0$ the zero-normal critical stress and $D_r$ the relative bending rigidity. Write
$$
e(n)=1-K_{\rm measured,N}(n)/K=\frac{K}{K+n},
\qquad d(n)=\frac{H-\lambda_n}{H}.
$$
One is a static opening-test stiffness shortfall. The other is a critical-stress shortfall. Both are dimensionless and use the very same physical spring. For $0<\epsilon<1$ put
$$
n_{\rm stat}(\epsilon)=K(1-\epsilon)/\epsilon,\qquad
n_{\rm buck}(\epsilon)=\inf\{n\ge0:d(n)\le\epsilon\}.
$$
The second is given exactly by (175.1) with the normal reading alone. If both criteria are required, take the larger of the two. If the performance denominator is $H-\lambda_0>0$ instead, replace the denominator $H$ in the stress error and the coefficients below by $H-\lambda_0$.

## 2. A realizable square-root separation

Let $P_*$ be the largest magnitude of the hard independent normal translation flux among the normalized winners (the footprint is held fixed). In the branch $P_*>0$ put $A=\sqrt{2\pi D_r/3}\,P_*$. Stage 55 gives $H-\lambda_n\sim A/\sqrt n$. Consequently
$$
\boxed{
d(n)\sim\frac{A}{H\sqrt K}\sqrt{e(n)},\quad
n_{\rm buck}(\epsilon)\sim\frac{A^2}{H^2\epsilon^2},\quad
\frac{n_{\rm buck}(\epsilon)}{n_{\rm stat}(\epsilon)}
\sim\frac{A^2}{H^2K\epsilon}.} \tag{177.1}
$$
To invert rigorously, bracket the decreasing deficit for all large $n$ between $(1\pm\eta)A/\sqrt n$. Square the corresponding inverse thresholds and send $\eta\downarrow0$. The positive asymptotic excludes a finite plateau. The first relation follows by substituting $n=K(1-e)/e$.

In particular no **fixed multiple** of the static requirement guarantees the same vanishing stress tolerance even at one such site. Stage 123 Section 3 supplies existence in the actual unequal-plate model, including positive axial shear, using variation of the independent hard stress with site. The result uses that earlier asymptotic theorem; it is not inferred from a fit. It makes no assertion that every bolt site belongs to this branch.

## 3. Inverse scale, exact plateau, and exceptional limits

Whenever $n(H-\lambda_n)\to C\in(0,\infty)$, the same bracketing with power one gives
$$
d(n)\sim\frac C{HK}e(n),\qquad
n_{\rm buck}(\epsilon)\sim\frac C{H\epsilon},\qquad
n_{\rm buck}/n_{\rm stat}\to C/(HK).
$$
This includes the cases established in Stages 163–165 with $C=F_*^2>0$. If the scaled deficit tends to zero the ratio tends to zero, even without exact finite saturation. A finite plateau is instead decided by (175.1) at $\tau=H$.

Without assuming any limit let $C_-,C_+$ be the extended lower and upper endpoints of $n(H-\lambda_n)$ from Stage 160. Then
$$
\boxed{
\liminf_{\epsilon\downarrow0}\frac{n_{\rm buck}(\epsilon)}{n_{\rm stat}(\epsilon)}
=\frac{C_-}{HK},\qquad
\limsup_{\epsilon\downarrow0}\frac{n_{\rm buck}(\epsilon)}{n_{\rm stat}(\epsilon)}
=\frac{C_+}{HK}.} \tag{177.2}
$$
Indeed a finite plateau gives zero on both sides. Otherwise monotone concavity of $\lambda_n$ implies strict increase: equality at two distinct points would imply a plateau thereafter. By continuity $d(n)$ therefore runs through every sufficiently small positive tolerance exactly once. At $\epsilon=d(n)$ the ratio is $n(H-\lambda_n)/(HK(1-d(n)))$. This proves the claim including infinite endpoints. It transfers the unresolved zero-flux issue to a measurable design comparison without assuming the endpoints coincide.

## 4. Axial shear alone

Fix normal stiffness, possibly hard. Write $\lambda_\infty^X$ for the hard axial stress, $M=M_x$ and $F^*=\max|\ell_s(W)|/M$ over its $G$-unit winners. At fixed bending the loss in work on using finite $k_X$ is exactly $F_\infty(W)^2/(k_X+1/M)$ by (90.1). Testing a hard winner that maximizes this quantity and taking convergent subsequences of the finite winners gives
$$
k_X(\lambda_\infty^X-\lambda_{k_X}^X)\to(F^*)^2.
$$
Compactness follows as in Stage 90 with fixed normal constraints. If $F^*>0$ the critical-stress requirement is asymptotic to $(F^*)^2/(\lambda_\infty^X\epsilon)$; otherwise it is $o(1/\epsilon)$. For the static comparison use the signed $K_{p,X}^{\sigma}(n)$ in (172.5), or their maximum if both signs must meet the same relative tolerance. For simultaneous commands and simultaneous structural upgrades use Stages 173 and 175, respectively. Separate one-axis limits cannot be added at a mode switch.
