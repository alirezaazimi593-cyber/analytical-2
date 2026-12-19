# 244 — When coordinates persist at finite stiffness

[Joint transport](241_UNIFORM_TRANSPORT.md) · [Weak limit](185_PLACEMENT_CONFLICT.md) · [Explicit applications](245_TWO_SITE_SWITCH.md)

## 1. Persistence up to a partially or fully rigid limit

Take a fixed compact admissible position class X in Stage 241. Let hardware converge to $k_0$ in the extended cube. Suppose that at this limit the optimum set consists of finitely many labeled arrays $P^a$. At each take the compact set of unit directions
$$
 D_a=\{\lim (Q_i-P^a)/|Q_i-P^a|:\ Q_i\in X,\ 0<|Q_i-P^a|\to0\}.
$$
Use the Euclidean vector norm. Suppose for each nonempty $D_a$ and every normalized limit winner W there,
$$
 c_{P^a}(W)v<0\qquad (v\in D_a).
 \tag{244.1}
$$
This all-mode condition is stronger than negativity of the minimum directional derivative. For all hardware sufficiently near $k_0$ **every optimum is exactly one of the old arrays**. Retain the best among their current stresses. To prove this, any sequence of new optimum positions has a subsequence converging to some $P^a$ by joint continuity. If distinct, normalize its displacement and extract $v\in D_a$. Transport a winner at $P^a$ with the new hardware to the new optimum. The uniform trial expansion of Stage 241 bounds the stress difference divided by displacement above by $c_{P^a}(W)v+o(1)$ in the limit, after extracting a winner W. This contradicts optimality. Isolated feasible points need no derivative. In particular with one limiting optimum up to permutations of identical bolts its coordinates are fixed in a whole neighborhood, even if some stiffnesses approach infinity independently.

## 2. A different estimate at the unconnected end

All positions tie at zero stiffness, so Section 1 cannot decide the first layout. We prove a derivative estimate to pass from the leading placement score to **exact finite-stiffness positions**. Work in fixed gauges after minimizing the free relative transverse constant. Let the spring work be $t b_P$ with fixed finite nonnegative weights. In particular its transverse term before multiplying by t is
$$
 \min_z\sum_i b_i(u_i+z)^2
 =\sum_i b_i u_i^2-\frac{(\sum_i b_i u_i)^2}{\sum_i b_i}
$$
with zero for zero total weight. Here $u_i$ are full patch means before the shift. Assume the first **bilateral** free eigenvalue $\alpha$ is simple, the normalized mode V is feasible, its opposite is infeasible, and its gap is strictly positive on a neighborhood of the allowed centers. Assume V is smooth there with zero membrane components. These properties hold for unequal sheets in Stage 189. More generally the proof works on Stage 210 domains under these properties and fixed positive cutoffs inside that neighborhood. Put $m(P)=b_P[V]$.

For normalized winners W with minimizing shift removed, uniformly in P,
$$
 \|W-V\|_0=O(t),\quad
 \lambda=\alpha+t m(P)+O(t^2),\qquad
 D_v^+\lambda=t\,\nabla m(P)\cdot v+O(t^2)|v| .
 \tag{244.2}
$$
Use a slightly enlarged layout set with reduced positive clearance and pitch for unconstrained short moves. For the first estimate write $W=aV+h$, $G(V,h)=0$. Compactness and the sign fix $a\to1$ uniformly. The spectral gap gives $Q[h]\ge c\|h\|_0^2$ for $Q=A-\alpha G$. Testing V gives $Q[h]\le t(b_P[V]-b_P[W])\le Ct\|W-V\|_0$. Since $1-a=O(\|h\|_0^2)$ this proves the first two claims.

For the third claim use the material change of bending variables only, as in Stage 186. For $|v|=1$ let $H=-\xi\cdot\nabla V$ on the bending components and zero on membranes. The support of $\xi$ is chosen inside the strict-gap neighborhood. Both signs of H are permissible small variations at W by the uniform gap convergence there. With $\delta=\lambda-\alpha$ the stationarity condition gives
$$
 Q(W,H)=\delta G(W,H)-t b_P(W,H).
$$
A prime denotes the derivative of a transported form, including moving sites in the spring form. Then $Q'(V,V)=0$, $Q'(V,Y)=Q(H,Y)$ and $G'[V]=2G(V,H)$. For the middle identity subtract the fixed first argument V before dividing by the step. The term $Q(V,D_T Y)$ is identically zero by the bilateral eigen-equation, $D_T Y\to Y$, and V is differentiable under this compact transport. Moreover $b'_P[V]=\nabla m(P)\cdot v+2 b_P(V,H)$. All differentiated bilinear forms are bounded uniformly by the material formulas of Stage 186, after minimizing the shift. Thus each active derivative satisfies
$$
 \begin{aligned}
 Q'[W]-\delta G'[W]+t b'_P[W]
 &=2Q(H,W-V)-2\delta G(V,H)\\
 &\quad+t\nabla m(P)\cdot v+2t b_P(V,H)+O(t^2)\\
 &=t\nabla m(P)\cdot v+O(t^2).
 \end{aligned}
$$
This proves (244.2) by the minimum rule, without differentiating a moving contact boundary. It holds uniformly for bounded nonnegative weights by the variance formula and bounded patch readings. In particular no simple finite-t winner is required.

## 3. Exact persistence of a leading corner

Suppose m has finitely many global maximizers and $\nabla m(P^a)\cdot v<0$ on each nonempty $D_a$. All sufficiently small positive t have their exact maximizers among these points. Indeed uniform convergence of the rescaled gain localizes all winners near the leading maximizers. By compactness the strict inequality gives a negative bound along the entire short segment from each such point to a nearby distinct feasible endpoint in its displacement direction. These segments need not respect the original pitch during the comparison, only the relaxed interior margins. Equation (244.2) gives the same strict sign for the true stress derivative for small t. The stress on the segment is Lipschitz by Stage 241, so integration gives strict loss. This proves persistence. A mere value error $O(t^2)$ could not by itself prove it.

More generally if the leading optimizer set is not discrete but the leading loss controls distance to it to a power q with constant c, then every maximizing position is within $(2Kt/c)^{1/q}$ of that set for a uniform value remainder $Kt^2$. No fixed coordinate is inferred from this weaker estimate.
