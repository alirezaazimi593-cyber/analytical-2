# 231 — Identifying the physical branch and its inverse coefficient

[Moving chart](229_CONTACT_COORDINATES.md) · [Inversion](230_CURVE_INVERSION.md) · [Growth transfer](163_EXTERIOR_GROWTH.md)

## 1. The branch really is the signed-disk minimizer

Let W be the branch of Stage 230. Because the residual annihilates all tests with zero gap trace on the moved curves and zero pin opening, it has only a curve reaction and a pin multiplier. More explicitly, integrate by parts in each tube. The physical g has matching second derivatives by construction. The common equation has both natural jump conditions because its value and derivative tests are unrestricted. The only remaining curve term is the jump of the third normal derivative of the gap times $D_r$, in the convention of Stage 229 (lower trace and tangential terms cancel). Off the curves use the equation on tests vanishing at the pin. A smooth unit lift there supplies the remaining scalar. A partition of unity then gives on **all** supported tests
$$
 L_{x,W}(Z)=\int_{\Gamma_x}\rho_x g_Z\,ds-b_x a(Z).
$$
The pressure per unit arclength pulled back to the reference curves tends uniformly to $\rho$ by the piecewise Sobolev norms, (229.2) and the analytic change of surface measure. Hence it remains strictly positive. The trace equality and local gap sign follow from $g_y=\kappa r$.

Uniform convergence of displacements preserves the positive gap on compact regions away from the curves, signed disk and supported ends. To preserve the end margin we need first derivatives. The full variational equation just obtained has, on the right of the pure bending equations, bounded $L^2$ volume loads from G and B, the axial patch edge measures from shear, the point reaction and the uniformly bounded curve measures. As $x\to x_0$ these converge in their respective strong volume and weak measure senses, with bounded total variation. For the longitudinal sine block j the unit bending norm bounds the transverse coefficient in supremum norm by $Cj^{-3/2}$, and both spatial derivatives of the block by $Cj^{-1/2}$, by the one-dimensional interpolation in [Stage 194](194_ALGEBRAIC_OBSTRUCTION.md). Consequently the loads have block dual norms at most $Cj^{-3/2}$, and the response has summable first derivative bound $Cj^{-2}$. For fixed j the block converges in $C^1$ by strong bending convergence and one-dimensional embedding. Thus the gap converges globally in $C^1$. The end traces are zero and the base gap dominates distance to the ends there. This proves exterior nonnegativity up to the ends and corners. The patch edges need not satisfy any special relation to the end traces.

The positive curve reaction therefore gives the variational inequality for every exterior competitor with zero pin value. Coercivity yields uniqueness. Thus W is the actual $V(x)$ of Stage 161, including cases in which its contact curves move. The signed disk is only an auxiliary removal of the obstacle. The actual finite-stiffness problem keeps contact everywhere.

## 2. Which quantities are analytic?

The scalar value $e(x)=Q[V(x)]+|BV(x)-x|^2$ is analytic by integrating in the fixed chart. In a smaller disk about the pin the chart is identity, so $V(x)$ there is analytic as an $H^2$-valued map. A compactly supported unit gap lift in that disk evaluates $b_x$ analytically. The gap satisfies $D_r\Delta^2g=-b_x\delta_0+q_x$ with $q_x$ analytic into local $L^2$ by the fixed-coordinate equation. Subtract the signed fundamental solution as in (161.1). The interior $H^4$ estimate, applied to the analytic series of the regular remainder and its right side on a smaller disk, makes its center gradient $T(x)$ analytic. This proves analyticity of the required observations. We do not claim real analyticity of a translating interface as a map into high Sobolev norms in the original coordinates.

## 3. Positive reactions and mode selection

At **every positive-reaction mode** meeting Stage 229's geometric assumptions the local crossing limsup of Stage 120 equals its hard force. No test on the kernel of the unaugmented second variation is needed. Indeed on a small closed source box the analytic observations are restricted analytic and hence definable in the polynomially bounded real field of restricted analytic functions. The argument of Stage 163 now applies. Equivalently, its key step uses
$$
 [-e]_+\le C\,|T|^2/\log(1/|T|)
$$
from Stage 161 and zero negative part at zero tilt. On each sufficiently small positive level of $|T|$ the maximum of $[-e]_+/|T|^2$ on the closed box is subanalytic and tends to zero. It is bounded by a positive power of the level by one-variable preparation. Thus it is little-oh of the reciprocal logarithm. For every fixed $f>F_N(U)$ the strictly positive second cost in (161.2) excludes $j_f<0$ locally. The lower bound is the hard force at the central source.

For zero reaction and positive definite curvature the same conclusion holds with the extra sign condition of Stage 163 or the tests of [Stage 232](232_ZERO_SIGN.md). At a fixed plate if every hard mode passes one of these local crossing tests, Stage 120 and the lower trial of Stage 50 give
$$
 \boxed{n(H-\lambda_n)\longrightarrow F_*^2,\qquad
 n g_{W_n}(s)\longrightarrow F_*}
$$
for all normalized winners by Stage 130. The axial force tends along any mode subsequence to $k\ell_s(U)$ and the single transverse force is zero. The physical site and footprint stay fixed throughout this test.

For simultaneous normal and shear stiffening the proof also gives the mode-local upper crossing required by Stage 226 at the shear-hard endpoint. The coefficient for fixed normal multiplier $\gamma>0$ is then the maximum of $F_N(U)^2/\gamma+J_D(U)$ **at the same mode**. It is not necessary to assume equal forces at tied modes.

This theorem does not address contact curves intersecting the shear edges, area contact, endpoints of pressure arcs, or a loss of positive pressure or quadratic opening. Those cases retain the variational field and inverse-interval formulas.
