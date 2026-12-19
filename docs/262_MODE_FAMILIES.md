# 262 — Extra zero directions that are actual motions of hard modes

[Moving lower bound](261_MOVING_PRESSURE.md) · [Single-mode expansion](256_SECOND_COEFFICIENT.md) · [Transverse null directions](263_NULL_DIRECTIONS.md)

## 1. A condition on the whole hard set

Use a fixed array at reference stress H. Let the normalized rigid winner set E be a compact embedded finite-dimensional $C^1$ manifold without boundary in X, or a finite disjoint union of such components, including isolated points. The ambient metric for nearest modes is the Hilbert X metric. For each U use the normalized linear space Y and weighted form $\mathcal J_U$ of Stages 259–260. Assume:

1. Each U has the indicated finite contact representation, with the arc intersections of Stage 261 Section 4, and $r:E\to\mathbb R^m$ continuous.
2. Every null vector in $Y_B(U)$ is tangent to E at U.
3. For layout motion use Stage 250's twice differentiable transport with a uniform second-order remainder on E. At fixed centers no layout differentiability is needed.

For the third condition the local elliptic proof of Stage 250 gives uniformity under its footprint separation assumptions. On compact interior sets the local pressure masses are uniformly bounded by cutoff tests and compactness with bounded reactions. The local regularity estimates are then uniform. Extract strong convergence in slightly lower Sobolev norms retaining the trace margin above $1/2$ for the derivatives of the slip, using compact embedding on smaller sets. Hence the second derivatives of the translated means have a uniform modulus there. All other terms have uniform material expansions.

In fact the tangent space is contained in the nullspace. A differentiable path of normalized rigid winners has $RZ=0$, $G(U,Z)=0$, and applying (261.2) with constant base U and zero left side shows $g_Z=0$ on the pressure support and $\mathcal J_U[Z]=0$. Thus condition 2 is the equality of these two spaces. This is the normal nondegeneracy condition often called the Morse–Bott condition, stated here directly for the contact form. It allows arbitrarily many extra null directions due to families of tied modes.

## 2. Uniform quadratic control of distance to E

For $W\in K$, $G[W]=1$ near E and **any** nearest mode V,
$$
 Q[W]+2r(V)\cdot RW\ge c\,\mathrm{dist}(W,E)^2-C|RW|^2
 \tag{262.1}
$$
for uniform $c>0,C<\infty$. Suppose it fails in the small-reading regime of Stage 237. With $h_i=\|W_i-U_i\|>0$, nearest $U_i\to U$ and unit $Z_i=(W_i-U_i)/h_i$ we would have $RZ_i\to0$ and scaled limsup at most zero. A weak limit Z is X-orthogonal to $T_U E$: differentiate the squared distance at $U_i$ along the manifold and pass to the limit using continuous tangent frames. By Stage 261 the limit belongs to $Y_B(U)$ and $\mathcal J_U[Z]\le0$. Hence Z is tangent and orthogonal, so zero. But $Q[Z_i]$ is bounded below away from zero by compact G and coercivity with R, and the scaled pressure term is nonnegative. This contradicts the assumed loss. Away from the small-reading regime the boundedness of Q on unit directions gives (262.1) exactly as in Stage 237.

Consequently the uniform all-compliance estimate (238.1), its force tracking result, its finite saturation test and the independent purchase coefficient of Stage 238 hold here. There is no requirement that the contact curves stay fixed along the manifold, or that individual hard winners be isolated.

## 3. Second coefficient at fixed displacement direction

Set compliance $\eta=h\beta$, $h\downarrow0$, with nonnegative fixed weights, and move by $hv$ with fixed v. Take only positions with the required clearances. Put
$$
 J_U=\sum_j\beta_j r_j(U)^2,\quad L_U(v)=c_U v-J_U,\qquad
 L_*=\min_{U\in E}L_U(v),\qquad E_*=\{U:L_U(v)=L_*\}.
$$
For each $U\in E_*$ let $z_U=(\beta_j r_j(U))_j$, and use $Y_{z_U}$ of Stage 256 with finite B. Define
$$
 T_U(v)=\tfrac12Q''_{vv}[U]-L_U(v)G'_v[U]+
 \inf_{Z\in Y_{z_U}}\{\mathcal J_U[Z]+2Q'_v(U,Z)\}.
$$
Then the **actual global stress** satisfies
$$
 \boxed{\lambda(hv,h\beta)=H+hL_*+h^2\min_{U\in E_*}T_U(v)+o(h^2).} \tag{262.2}
$$
This is for a fixed direction and fixed compliance ratios. Uniform selection at transitions where v itself changes is not implied. We give the proof because the kernel cannot simply be inverted.

For a fixed $U\in E_*$ use an affine lift of $z_U$ supported away from pressure for positive normal entries. All attached normal targets are zero by Stage 258. Stage 259 supplies recovery of every finite-cost affine direction. The numerator and denominator expansion of Stage 256 gives the upper estimate with any such Z, hence with the infimum. In particular there is an $O(h^2)$ upper remainder using a fixed lift.

Conversely pull back a global winner W, normalize on the original G section and choose a nearest mode V. Then $a=\|W-V\|\to0$ by compactness. Subtract $h L_V(v)G_{hv}[W]$ from the numerator relative to H. Uniform material bounds and (262.1), followed by completing squares, bound the result below by
$$
 c a^2-O(h a+h^2)+
 \tfrac12\sum_{\beta_j>0}\frac{((RW)_j-h\beta_jr_j(V))^2}{h\beta_j}.
$$
Here $Q_{hv}[V]=h c_Vv+O(h^2)$ uniformly and $G_{hv}[W]=1+O(h)$. The upper trial and $L_V(v)\ge L_*$ imply $a=O(h)$, $L_V(v)-L_*=O(h)$ and $RW/h-z_V\to0$. Extract $V\to U\in E_*$ and $(W-V)/h\rightharpoonup Z$. In the second-order expansion the reference quadratic and pressure terms are bounded below by $\mathcal J_U[Z]$ by (261.2), with $Z\in Y_{z_U}$. The mixed term converges to $2Q'_v(U,Z)$, and the denominator and second transport terms give those displayed in T. The remaining completed square and $(L_V-L_*)/h$ are nonnegative. This proves the lower estimate. It is finite from below by the preceding uniform quadratic bound, so no $T_U(v)$ on $E_*$ can be minus infinity. Extraction along a minimizing subsequence proves attainment of the outer minimum without assuming continuity of the contact sets.

## 4. A linear solve despite the kernel

Choose any finite-cost affine lift L for U. Finiteness of $T_U(v)$ forces
$$
 \mathcal J_U(L,N)+Q'_v(U,N)=0\qquad (N\in T_U E).
$$
Otherwise varying $L+sN$ over real s makes the objective unbounded below, since the quadratic coefficient is zero. On the X-orthogonal complement of this tangent space in $Y_B(U)$ the coercivity of Stage 260 applies. Solve for Y there from
$$
 \mathcal J_U(Y,Z)=-\mathcal J_U(L,Z)-Q'_v(U,Z).
$$
The minimizing directions are $L+Y+T_U E$, with the same objective value. The solution with a chosen orthogonality convention is unique. At $v=0$, (262.2) says to select the modes with largest weighted squared reaction first and then take the smallest relaxed second coefficient on that subset. No individual reaction may be maximized separately across modes.
