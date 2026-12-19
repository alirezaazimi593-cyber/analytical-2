# 249 — A second-order contact calculation on supported overlaps

[Unilateral array](210_GENERAL_DOMAIN.md) · [Least reactions](236_ARRAY_REACTIONS.md) · [Earlier lower estimate](164_PRESSURE_CURVATURE.md) · [Stress expansion](251_LOCAL_EXPANSION.md)

## 1. Data and scope

Take the general two-plate supported space X of Stage 241, with compact geometric work G, elastic work A, gap cone K, and independent membrane lifts for both shear components. At a fixed admissible array P let $R=(a,L)$ read all normal gaps and patch slips. Assume $A+|R|^2$ coercive after removal of common rigid motions. Write $G[U]=1$, $RU=0$ for a fully rigid winner, $H=A[U]$ for the hard stress and $Q=A-HG$. We use quadratic forms with their symmetric polarizations and no factor one half.

This note derives the second-order obstacle cost, using the weak lower bound and strong recovery approach of twice epi-differentiability. Related methods appear in [shape optimization for Signorini contact](https://arxiv.org/abs/2410.12315) and [second-order conditions in spaces of measures](https://arxiv.org/abs/2403.12001). The assertions below are proved for the fourth-order gap with point pins and finite shear patches. No result for a second-order Signorini problem is transferred as a plate theorem.

Assume the following local contact data at U. These hypotheses concern contact and regularity, not a rectangular outline or identical materials.

* There is a finite reaction vector $r=(F,f)$, $F_i\ge0$, such that
$$
 \Lambda(W)=Q(U,W)+r\cdot RW
 =\int_D g_W\,d\mu+\int_\Gamma \rho g_W\,ds .
$$
Here D is a finite union of disjoint compact closures of smooth interior contact regions, $\mu$ a finite positive measure with support D. The set $\Gamma$ consists of disjoint smooth closed interior curves with continuous strictly positive line density $\rho$. These sets and the finite pins are mutually separated. Either collection may be empty. There is no residual atom at a pin after the displayed reaction is added. Reversible membrane variations and shrinking positive pin tests identify r as in Stage 236.
* The gap vanishes on D and the pins. In signed normal coordinates $(s,y)$ of each curve it is $\kappa(s)y^2/2+o(y^2)$ uniformly, with continuous $\kappa>0$. Outside these sets and the curves the gap is positive in the overlap. No lower bound on the order of opening at the isolated pins or at the boundary of D is imposed.
* For simplicity assume a strictly positive gap on the overlap closure outside any fixed neighborhoods of these contacts. The boundary alternative in Section 4 permits supported zeros instead. All corrections compactly supported in the interior overlap are permitted, with shear corrected by membrane lifts.

Define the closed linear space and the pressure cost
$$
 Y=\{Z:RZ=0,\ G(U,Z)=0,\ g_Z|_{D\cup\Gamma}=0\},\qquad
 B[Z]=\int_\Gamma\frac{\rho}{\kappa}|\partial_\nu g_Z|^2\,ds .
$$
The trace is bounded in this space. There is no line integral on the boundary of D because $H^2$ fields vanishing on D already have zero gradient trace there.

## 2. Lower bound

Let $h_i\downarrow0$, $W_i=U+h_i Z_i\in K$, $G[W_i]=1$, $Z_i\rightharpoonup Z$ in X and $RZ_i\to0$. Then
$$
 \liminf_i 2\Lambda(W_i)/h_i^2\ \ge\
 \begin{cases} B[Z], & Z\in Y,\\+\infty,& Z\notin Y.\end{cases}
 \tag{249.1}
$$
Indeed on every zero the gap of $Z_i$ is nonnegative. On a subsequence of bounded cost the integral of that gap tends to zero, and uniform convergence by compact embedding and full pressure support forces zero traces. Normalization gives $G(U,Z)=0$. For any smooth bounded scalar w on the curve, test nonpenetration at $y=h_i w(s)$. In $L^1(ds)$,
$$
 g_{Z_i}(s,h_iw)=g_{Z_i}(s,0)+h_iw\,\partial_\nu g_{Z_i}(s,0)+O(h_i^{3/2}).
$$
This follows by integrating the second derivative on the normal segments and applying Cauchy–Schwarz. Multiply the resulting inequality by $2\rho/h_i^2$ in the original gap, integrate and take the weak trace limit. The result is at least $\int\rho(-2w\partial_\nu g_Z-\kappa w^2)$. Smooth approximation to $-\partial_\nu g_Z/\kappa$ gives (249.1). Area pressure work is nonnegative.

## 3. Recovery with specified normal and shear readings

For each $Z\in Y$ and vector z with nonnegative normal entries there exist normalized admissible fields for **every** small h satisfying
$$
 W_h=U+h Z+o(h)\ \text{in X},\quad
 RW_h=h^2(z+o(1)),\quad
 2\Lambda(W_h)/h^2\to B[Z].
 \tag{249.2}
$$
Zero components in z can be held exactly zero. The same holds with rigid readings throughout by taking $z=0$.

First approximate the gap of Z in $H^2$ by profiles vanishing near D and the pins and smooth near the curves with zero trace there. Only small interior neighborhoods need changing.

1. Near D the gap is zero on the interior, hence both its value and first traces vanish at the smooth boundary. After localizing by cutoffs it can be approximated outside D by smooth functions supported away from D. In flattened boundary coordinates extend by zero, translate a small distance outward and mollify with radius smaller than the translation. A partition of unity gives strong convergence.
2. Near each pin first smooth the profile and subtract the center value times a fixed smooth unit bump, using point continuity. For a fixed smooth profile vanishing at zero remove a disk of radius $\epsilon^2$ by a radial cutoff joined to one at $\epsilon$, with derivatives of orders one and two bounded by $C/(r^j|\log\epsilon|)$ for order j. The profile is $O(r)$ and its first derivatives bounded. The extra squared bending cost tends to zero by $\int_{\epsilon^2}^{\epsilon}dr/(r|\log\epsilon|^2)=1/|\log\epsilon|$. Smooth the joins in log radius.
3. Near each curve smooth on the whole tube and correct the small value trace in $H^{3/2}$ by a bounded extension to $H^2$ which takes smooth traces to smooth functions. In periodic arclength coordinates extend a Fourier coefficient of index n by multiplying by a fixed smooth cutoff of $(1+|n|)y$ equal to one at zero. Integrating derivatives through order two gives the bound by the sum of $(1+|n|)^3$ times squared coefficients. Localize inside the tube.

Lift these local changes on one sheet. Restore the shear readings by the bounded membrane inverse. Denote the approximants by $Z_j$. They need not be exactly G-orthogonal, since $G(U,Z_j)\to0$ and the final normalization takes care of this. For fixed j choose a smooth function $b_j$ strictly above $(\partial_\nu g_{Z_j})^2/(2\kappa)$ on each curve with uniform excess at most $1/j$. Add to $U+h Z_j$ a gap $h^2 b_j$ extended with a nonnegative smooth tubular cutoff equal to one near the curve. For small h feasibility follows by completing the square in y. More explicitly the leading polynomial $\kappa y^2/2+h y\partial_\nu g_{Z_j}+h^2 b_j$ dominates $c_j(y^2+h^2)$, absorbing $o(y^2)+O_j(hy^2)$ on a small tube. The cost on the curve is exactly $2\int\rho b_j$ in scaled units.

Add nonnegative compact bumps of heights $h^2 z_i$ at the pins inside their disjoint neighborhoods. These do no pressure work. Use the membrane right inverse to set the required shear readings, which changes neither contact nor pressure work. Outside the corrected neighborhoods feasibility follows from the reference margin for fixed j. Normalize by $\sqrt{G}$ and let j increase sufficiently slowly as h decreases. The normalization tends to one and its first-order correction tends to zero after division by h. This proves (249.2), including preservation of hard zero readings. The argument does not require the contact set of $W_h$ to coincide with the old set.

## 4. Supported boundary alternative

It suffices that, away from the listed contacts, the starting variations admit a strongly dense approximation whose gaps are bounded below by $-C_j g_U$. The local constructions above are interior, so preserve that exterior bound. For instance on the original supported rectangles with a gap bounded below near the ends by a positive constant times distance to the ends, and positive margins elsewhere off the contacts, smooth supported variations suffice. Density follows by odd reflection of zero-trace bending fields across the two ends, extension across the free sides and smoothing preserving the odd symmetries. To keep the trace restrictions on the contact sets, join the smooth exterior approximation back to the original variation with a cutoff equal to one around all interior contacts before applying Section 3. Restore the shear by membranes. This alternative does not cover an arbitrary additional unloaded zero set at the boundary.

## 5. A check on stability

Apply hard nonnegativity to the recovery with $z=0$. Polarization yields
$$
 \mathcal J[Z]=Q[Z]+B[Z]\ge0\qquad(Z\in Y).
$$
If the only zero on Y is zero, $\mathcal J$ is coercive there. Otherwise take a unit sequence of vanishing work. Weak lower semicontinuity of A and B and compact G force the weak limit to vanish under the no-kernel hypothesis. Then $A+|R|^2$ coercivity gives a contradiction. This is a linear spectral test after the contact data are known. Nonnegativity alone does not exclude null directions.
