# 217 — Inverse uniqueness at dense stationary pins and a geometric exclusion test

[Vanishing relative cost](216_ZERO_REACTION_TRANSPORT.md) · [Hard translation](158_LOG_DROP.md) · [Force selection](130_FORCE_ENVELOPE.md)

## 1. A family with the shear measurement held fixed

Fix arbitrary positive rectangular dimensions and thicknesses, the end supports of Stage 166, and a fixed positive-area rectangular shear patch strictly inside. Move the independent normal point s **inside that patch**, keeping the condensed axial coefficient and both shear measurements fixed. Write $H(s)$ for the hard stress and Z for the points where every normalized hard winner has zero material flux vector (the zero maximal flux branch). In particular a physical concentric bolt can be tested at the center of this family. An almost-everywhere conclusion for this slice does not imply one along a diagonal where the patch also moves.

The following argument is motivated by the second-order theory of semiconcave functions (see [Alexandrov's theorem and approximate differentiability, §3](https://www.math.univ-toulouse.fr/~jma/pdf/absolute_continuity.pdf)). We prove the needed estimate directly, including an explicit hole test that does not assume existence of a Hessian.

On a sufficiently small convex neighborhood compactly inside the patch there is a common $C>0$ such that
$$
 H(z)\le H(x)+P_x(U)\cdot(z-x)+C|z-x|^2
$$
for each hard winner U at x. Here $P_x(U)$ denotes the independent pin derivative of its normalized Rayleigh quotient. Indeed use a fixed local translation cutoff equal to one on the neighborhood, transporting both bending fields. The patch mean gradients are unchanged. The bending and geometric work integrals have uniformly bounded second derivatives on the normalized winners by the bonded upper bound and coercivity. The geometric denominator stays uniformly away from zero after shrinking the neighborhood. Testing the transported winner proves the inequality, with no assumption on smoothness of a selected mode. In particular $H(z)-C|z|^2$ is concave there: every point has an affine upper support attaining equality, and the function is the infimum of those supports. At any two points of Z,
$$
 |H(x)-H(z)|\le C|z-x|^2. \tag{217.1}
$$

## 2. A quantitative test by holes in the stationary set

For $s\in Z$ and small r let
$$
 \omega_s(r)=\sup_{x\in B_{2r}(s)}\operatorname{dist}(x,Z)/r .
$$
If $\omega_s(r)<\eta<1/8$, then
$$
 \boxed{\sup_{|y-s|\le r}|H(y)-H(s)|\le 40 C\eta r^2.} \tag{217.2}
$$
For any such y choose four stationary points within $\eta r$ of $y\pm 3\eta r e_i$, $i=1,2$. Their convex hull contains y: every unit linear functional takes both signs relative to y since $3/\sqrt2>1$. Each point z is within $4\eta r$ of y and lies inside $B_{2r}(s)$. Subdivide the segment from s to z into $\lceil 2/\eta\rceil$ pieces. Replace each internal node by a point of Z within $\eta r$. Each step is at most $3\eta r$, so (217.1) gives $|H(z)-H(s)|\le 27 C\eta r^2$. Use one of these upper supports to bound H(y) above and concavity of $H-C|\cdot|^2$ with the convex weights to bound it below. Each additional cost is at most $16 C\eta^2r^2$, proving the claim.

Consequently $\omega_s(r)\to0$ implies $\mathcal D_2=0$ at s. By Stage 216,
$$
 n(H(s)-\lambda_n(s))\longrightarrow F_*(s)^2,\qquad
 n g_{W_n}(s)\longrightarrow F_*(s)
$$
for every sequence of normalized winners, including ties and zero reactions. No regularity of the exterior contact set, definability or spectral simplicity is needed. Conversely failure of the predicted law requires holes of radius at least a fixed positive fraction of r in $B_{3r}(s)$ for arbitrarily small r. This is **upper porosity** at that point, not a dimension estimate on the exceptional set.

At every planar density point of Z the hole ratio tends to zero, since a ball of radius $\eta r/2$ missing Z would remove a fixed area fraction of $B_{3r}(s)$. Z is measurable: hard winners on a compact pin neighborhood have compact graph in the strong bending norm by the transport upper bound, weak compactness, compact normalization and equality of limiting work. Their material derivatives are continuous there by the fixed cutoff. The maximum norm of the derivative is upper semicontinuous, so its zero set is Borel. The density theorem now proves the predicted law at almost every point of Z with respect to planar area. If Z has zero area, the pointwise test still applies wherever its hole criterion holds.

## 3. Mode-independent tests at a specified point

A local minimum of the displaced hard stress in the patch has all material derivatives zero, since a differentiable upper trial touching at a minimum has zero gradient. It satisfies $\mathcal D_2=0$ directly. More generally a lower support $H(s+y)\ge H(s)-o(|y|^2)$ gives the same result even in an isolated stationary configuration. A finite quadratic lower support already gives bounded soft forces by Stage 216. These conclusions hold for axial stiffness zero, finite or hard.

One may also use a smaller set than Z in (217.2), provided each of its points admits **one** stationary hard winner and s itself is on the zero maximal flux branch. Only one upper support is used at each auxiliary point. The theorem does not infer density from stationarity at a single prescribed center. At exceptional centers the inverse-cluster construction of Stage 211 still applies.
