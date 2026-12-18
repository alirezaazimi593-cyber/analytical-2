# 211 — A complete stiffness tradeoff and an inverse-limit test

[General domains](210_GENERAL_DOMAIN.md) · [Single ray](175_UPGRADE_OR_ADD.md) · [Hard profile](159_HARD_PROFILE.md)

## All channels together

Work at a fixed layout on the normalized feasible section $G=1$ with background A (including fixed finite and hard rows). Use physical fields before minimizing the relative translation. Let $b_i$ denote squared readings or positive semidefinite packages of readings per unit increment. Fix a nonempty list of m controls. Define H by imposing every package as a hard zero, with a positive-G bonded trial available. Let $\lambda(x)$ be the minimum of $A+x\cdot b$ for $x\ge0$. For $r\ge0$ set
$$
 D(r)=\sup\{H-A(W): b_i(W)\le r_i\}.
$$
A hard winner shows $D\ge0$, $D(0)=0$. Let F be the upper closed concave nondecreasing envelope of D, meaning the **least** such majorant. Equivalently close the convex hull of the hypograph in the orthant. Then
$$
 H-\lambda(x)=\sup_{r\ge0}(F(r)-x\cdot r),\qquad
 F(r)=\inf_{x\ge0}(H-\lambda(x)+x\cdot r). \tag{211.1}
$$
The first equality follows by using actual readings, then linearity under convex combinations and closure. For the second separate a point above the closed hypograph. The coefficient of the height is positive because the hypograph extends down and contains $(r,0)$ at the same r. The other coefficients are nonpositive by upward freedom in r. Normalizing gives the asserted affine majorants. This also proves existence of the envelope. Use nonnegative rational x in the infimum by finite-weight continuity, including at zero by testing a fixed near-minimizer and lower semicontinuity. Thus [Stage 210](210_GENERAL_DOMAIN.md) evaluates F without a constrained contact solve at every r.

For tolerance $\delta\ge0$ the entire useful design region meeting $H-\delta$ is
$$
 \boxed{\{x\ge0:x\cdot r\ge F(r)-\delta\ \text{for all }r\ge0\}.}
$$
Positive rational vectors suffice by approaching any r from above and monotonicity. Given all other components, the least component i is the positive part of the supremum of $(F(r)-\delta-\sum_{j\ne i}x_j r_j)/r_i$ over these rational vectors. Unbounded supremum excludes any finite choice. Exact hard feasibility is tested separately with that row hard. Intersect the half spaces for a fixed site to obtain every normal–shear tradeoff. For freely chosen placements take the union over admissible sites using the **same target stress** (replace $H-\delta$ by that target for each layout, discarding smaller ceilings). The union need not be convex. A rational grid on a bounded stiffness box alone can miss isolated feasible points, so retain the closed half spaces.

## A force-based test on rays

For one package $b=\|D_0^{1/2}TW\|^2$ put $e(t)=H-\lambda(t)$. Then $e(t)\downarrow0$ by the hard limit. A finite plateau occurs exactly when $F'_+(0)<\infty$, with entrance at that derivative since $F(0)=0$ by (211.1) and $F(r)/r$ decreases. At a positive t the minimum and maximum b among winners are $\lambda'_+(t)$ and $\lambda'_-(t)$ respectively by testing adjacent winners and compactness. Thus a plateau beginning at positive t has **all** winners hard there exactly when $\lambda'_-(t)=0$. This resolves the tie test without assuming a simple mode. Inside the plateau every winner has zero designated readings.

For $0<p<1$ and $0<c<\infty$ there is a two-way law
$$
 F(r)\sim c r^p\quad(r\downarrow0)
 \iff e(t)\sim K t^{-a},\quad
 a=\frac p{1-p},\quad K=(1-p)c^{1/(1-p)}p^{p/(1-p)}. \tag{211.2}
$$
In the forward direction bracket by $(c\pm\epsilon)r^p$ near zero. Bounded F excludes distant r at large t. Maximizing the two power expressions gives (211.2). Conversely bracket e at large t by $(K\pm\epsilon)t^{-a}$. Bounded t is excluded for sufficiently small positive r by monotonicity and strict positivity of e. Minimizing $K t^{-a}+tr$ gives $(1+a)K^{1/(1+a)}a^{-a/(1+a)}r^{a/(1+a)}$. Pass to the limit in the brackets. This proof needs no differentiability of the eigenfield.

On this branch the least intensity for deficit $\delta$ is asymptotic to $(K/\delta)^{1/a}$. Every winning reading satisfies $b\sim aKt^{-a-1}$ uniformly over ties. Indeed bound its supporting slope by the two secants at $(1\pm h)t$, let t tend to infinity and then $h\downarrow0$. Consequently the force vector $f=tD_0TW$ satisfies $f^TD_0^{-1}f\sim aKt^{1-a}$ for positive definite $D_0$. This distinguishes vanishing, finite and divergent force scales.

## Exact inverse coefficient even when a unique limit is in doubt

For every model above let $z_j=j e(j)$ in fixed units. Its extended cluster set and that of $te(t)$ are both
$$
 \boxed{[\lim_{m\to\infty}\inf_{j\ge m}z_j,
          \lim_{m\to\infty}\sup_{j\ge m}z_j].}
$$
Indeed $z_{j+1}j/(j+1)\le te(t)\le(1+1/j)z_j$ for $j\le t\le j+1$, and continuity gives all intermediate limits. The following independent test uses the **work envelope near zero**. A finite inverse coefficient C exists exactly when
$$
 \lim_{r\downarrow0}F(r)/\sqrt r=2\sqrt C.
$$
Positive C follows from (211.2). For zero use the same upper brackets with arbitrarily small constants and nonnegativity in either direction. The infinite case follows by arbitrary lower brackets, excluding bounded t as above. A finite upper inverse coefficient is equivalent to $F(r)=O(\sqrt r)$, by the same upper brackets. Equivalently all normalized trials obey $[H-A]_+\le M\sqrt b$ for some finite M (extend the bound away from zero using bounded deficit, then use concavity of the square root). At a winner this bounds $t\sqrt b$ by M. Conversely a uniform bound M on that force norm for all large t bounds both slopes by $M^2/t^2$, hence $e(t)\le M^2/t$ by integration. This is a necessary and sufficient force-boundedness test. It does not establish that every zero-flux plate has a unique inverse limit.

## Physical transverse stiffness

Vary one transverse weight s. With other finite transverse weights of sum B positive, their weighted mean reading v and new reading u, the minimized work equals their previous variance plus
$$
 g(s)(u-v)^2,\qquad g(s)=sB/(s+B).
$$
Complete the square in the common shift. If the required effective coefficient is $0<g_*<B$, use $s=Bg_* /(B-g_*)$. Equality to B requires the hard limit, larger values are impossible. For B zero the isolated row is released. With a hard anchor the shift is already fixed and the increment is linear in s. This distinction applies also to the [matrix formula](195_DETERMINANT_SECTIONS.md).
