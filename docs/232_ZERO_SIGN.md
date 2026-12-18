# 232 — Removing a sign check by reducing the stationary source set

[Curve branch](231_CURVE_INVERSE.md) · [Signed projection estimate](163_EXTERIOR_GROWTH.md) · [Quantitative obstruction](233_LOG_RESONANCE.md)

Consider a zero-reaction mode of Stage 229 with positive definite pin curvature. More generally use Stage 163's zero-reaction assumptions whenever $e,T,b$ are real analytic near $x_0=BU$. These functions are the signed exterior energy, tilt vector and signed pin coefficient of Stage 161. They are analytic in the **finite** source coordinates, as established for the regular curves in Stage 231. Write $t=|T|$, $d=|x-x_0|$. Then (163.2) gives
$$
 [-e]_+\le C\left(t^2/\log(1/t)+\exp(-c/d)\right) .
$$
Use zero at a vanishing argument. The following tests require neither a formula for the contact pressure at finite stiffness nor a positive lower bound on the signed coefficient.

## 1. Stationarity at zero height and tilt

For each fixed $N>0$,
$$
 e(x)\ge -\epsilon t^2
 \quad\text{when }d\text{ is sufficiently small and }t\ge d^N
$$
for every fixed $\epsilon>0$. Along any nonconstant real analytic arc through the base the tilt either vanishes identically or has finite order. At identically zero tilt the negative part must vanish along a sufficiently small arc by analyticity. In particular $e\ge0$ locally on $t=0$ by the real analytic curve selection lemma. Also $e(x_0)=0$, $\nabla e(x_0)=0$, and $\nabla^2e(x_0)\succeq0$ by applying the estimate on lines.

**Every nearby source with $e=T=0$ is stationary for e.** Otherwise the semianalytic set $e=T=0,\ |\nabla e|>0$ admits an analytic arc $x(s)$ tending to $x_0$ as $s\downarrow0$. Let $p$ be the finite order of the gradient on the arc. Move to $x(s)-s^m\nabla e(x(s))$ with positive integer m. Bounded second derivatives give negative energy of magnitude at least $c_1s^{m+2p}$, whereas the tilt is $O(s^{m+p})$ by Lipschitz continuity. The exponential term is smaller than every power of s since the distance is $O(s)$. This contradicts the estimate. Thus in (163.0) it suffices to inspect the **stationary** zero-tilt locus. In particular negative signed multipliers on other nonstationary sources do not obstruct this test.

## 2. A one-dimensional reduced nullspace suffices

Use the affine slice $\langle x,x_0\rangle=|x_0|^2$ to remove positive scaling. The source is nonzero by Stage 119 and $e,T,b$ are homogeneous of degrees two, one and one. On the slice suppose the kernel dimension of the Hessian of e at the base is at most one. Then the local crossing limsup equals zero **without** (163.0).

If the stationary point is isolated, Section 1 ensures (163.0) on shrinking the neighborhood. Otherwise the dimension must be one. Write the slice in coordinates $(s,z)$ along the Hessian kernel and its orthogonal complement. By the analytic implicit function theorem $\nabla_z e=0$ gives a unique analytic graph $z=z(s)$ near zero, with strictly positive z Hessian. Every accumulating stationary point lies on this graph. The derivative of the analytic function $e(s,z(s))$ therefore has accumulating zeros and vanishes identically. Its value is zero at the origin. Strict convexity in z now gives $e\ge0$ throughout a neighborhood. This also covers an empty z block. By the exterior variational inequality, for each fixed $f>0$ near the base,
$$
 j_f(x)\ge e(x)+\inf_{W\in K}
 \{A[W-V(x)]+2(f-b_x)a(W)\}\ge e(x)
$$
since $b_x\to0$. The local threshold is zero by Stage 120. The same proof works at any nullity if the stationary set fills the graph over the Hessian kernel or if e is locally nonnegative. No assumption that a null vector changes the gap slope is needed.

## 3. Computing the reduced Hessian

Let $Z_\xi$ solve $(\mathcal J Z_\xi)(Y)=\xi\cdot BY$ on X with $\mathcal J$ of (230.2). The physical derivative of the branch is $Z_\xi$ by the differentiated equation. The envelope identity $\nabla e=2(x-BV(x))$ follows by testing the two minima against one another, using continuity of the unique projection. Hence
$$
 \nabla^2 e(x_0)\xi=2(\xi-BZ_\xi).
$$
Restrict the resulting finite symmetric form to the scaling slice. The Riesz columns use the coercive **augmented** curve form. For its kernel on the full source space $\xi=BZ_\xi$, so $Z_\xi$ annihilates the polarized unaugmented form J of Stage 165. Conversely any such null vector gives a kernel direction by applying B, and zero image forces zero field by coercivity. The scaling vector corresponds to U. Thus the reduced dimension test removes the need for the slope injection in (165.1) when there is only one additional null direction.

The argument does not delete higher-dimensional stationary sets on which the reduced energy can take both signs. Stages 233–235 narrow that remaining possibility.
