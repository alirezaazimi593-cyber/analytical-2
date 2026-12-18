# 221 — Which part of a partial overlap should receive the normal stiffness?

[Limit and construction](219_GENERAL_DENSITY.md) · [Finite allocation](175_UPGRADE_OR_ADD.md)

## 1. An exact dual criterion

Use Stage 219 with $0<b<\infty$. Write $\mathcal M$ for its admissible measures, $\mathcal S$ for the shear-compatible normalized fields and H for the bonded stress. For continuous nonnegative f define the available weighted coverage
$$
 L(f)=\max_{\mu\in\mathcal M}\int f\,d\mu .
$$
The following formula removes the design measure from the outer optimization:
$$
 \boxed{R_b=\inf_{\substack{q\ge1,\ W_i\in\mathcal S\\
 p_i\ge0,\ \sum p_i=1}}
 \left(\sum_{i=1}^q p_i A[W_i]+
 b L\left(\sum_{i=1}^q p_i g_{W_i}^2\right)\right).} \tag{221.1}
$$
Here $R_b$ denotes the limiting stress in (219.1), not the radius in Stage 218. Finite mixtures suffice for the infimum. The fields in one mixture represent competing modes and do not describe a physical superposition.

Indeed any such expression bounds the maximum of the minimum from above by averaging. For $z>R_b$ the open sets of measures strictly defeated at z by a single trial cover the compact design set. Finitely many suffice. Map the measures to the corresponding vector of trial costs. This compact convex image is disjoint from the closed orthant $[z,\infty)^q$. Strict separation gives a nonnegative normal vector (the orthant is upward closed), normalized to sum one. Its weighted trial maximum is below z. Let z decrease to $R_b$. This proves (221.1) without assuming differentiability of the critical stress.

Thus the least normalized normal scale for the bonded limit is also
$$
 \boxed{b_*=\sup_{q,p,W}
 \frac{[H-\sum_i p_i A[W_i]]_+}
 {L(\sum_i p_i g_{W_i}^2)}.} \tag{221.2}
$$
Use the zero-denominator conventions of Stage 219. The same formula with target $\tau\le H$ replacing H gives the least scale for that target in this limit. For $b=\infty$ use the full-bond construction of Stage 219. The finite-scale identity follows because every mixture must meet the target and (221.1) makes these inequalities sufficient. Positive deficits persist under approximation, so one may use a countable dense normalized family and rational weights in (221.2).

## 2. Evaluating L and choosing the sites

For $D=\infty$, $L(f)=M\max_{\bar O} f$ and an optimal design places its mass on the maximizing set, with mass optional when $f=0$ everywhere. For $D<\infty$ put $c=\sigma D$ and $m=\min(M,c|O|)$. Then
$$
 L(f)=\min_{t\ge0}\left(mt+c\int_O(f-t)_+\,dx\right).
$$
Every design obeys this upper bound by splitting at t. Select a quantile with $c|\{f>t\}|\le m\le c|\{f\ge t\}|$ on O. Fill the strict upper region at density c, take the residual permitted mass on the level set and leave the lower region empty. This achieves equality. In the zero-price case $t=0$ unused mass may remain on the zero set or be omitted. A plateau in f can support many designs. These rules apply to the squared gaps of the certifying mixture, which depend on the design.

## 3. A necessary and sufficient test using only active modes

Fix a proposed $\mu_*$ and let $\mathcal F$ consist of squared gaps of **all** minimizing fields there. This set is compact in $C(\bar O)$ by energy control, compact embedding, the normalization and lower semicontinuity. Its closed convex hull is compact too: approximate $\mathcal F$ by a finite net, then approximate its convex hull by the compact convex hull of the net to prove total boundedness. The design is optimal exactly when
$$
 \exists f\in\overline{\operatorname{conv}}\mathcal F:
 \qquad \int f\,d\mu_*=L(f). \tag{221.3}
$$
For sufficiency test competing measures by finite mixtures of the active fields and take the uniform limit. For necessity the right derivative along the segment to $\mu$ is
$b\min_{f\in\mathcal F}\int f\,d(\mu-\mu_*)$.
The upper bound uses active trials. For the reverse, moving minimizers are bounded, their gaps converge uniformly on subsequences, and every limit is active by continuity of the minimum. Testing the original measure with these minimizers proves the reverse bound. At an optimum the derivative is nonpositive for every competitor. For any $\epsilon>0$ the sets where one active f pairs below $\epsilon$ cover $\mathcal M$. The finite-subcover separation argument of Section 1 supplies a convex combination with maximum pairing below $\epsilon$. Compactness of the closed convex hull and bounded design mass give (221.3) on passing to zero.

For a unique squared gap, the quantile rule on that gap alone is therefore exact. For ties an arbitrary chosen eigenmode can give the wrong placement. This resolves the feedback between force-compatible deformation and where to use the normal budget, including partial overlaps with no distinguished longitudinal rows.

## 4. A quantitative error in the limiting placement problem

Use the metric of transport of equal masses on the compact closure of O. For each $0<\theta<1$ take $C_\theta$ such that
$$
 \|g_W\|_\infty+[g_W]_{C^{0,\theta}}\le C_\theta\sqrt{A[W]}.
$$
This follows from extension and planar Sobolev embedding under Stage 210's assumptions. Write $V_b(\mu)$ for the inner minimum of (219.1). For two allowed measures of common mass m and any coupling $\pi$ with those marginals,
$$
 |V_b(\mu)-V_b(\nu)|\le
 2 b C_\theta^2 H \int |x-y|^\theta \,d\pi(x,y)
 \le 2 b C_\theta^2 H m^{1-\theta}
 \left(\int |x-y|\,d\pi(x,y)\right)^\theta .
$$
Indeed a minimizer for either measure has elastic work at most H by the bonded trial. Test it on the other side and use the difference of squares, then reverse. The last inequality is Jensen for normalized mass, with zero mass trivial. Taking the infimum gives the first Wasserstein transport cost to power $\theta$ with the displayed mass factor. This use of transport compares layouts. It requires no displacement convexity of the buckling functional.

In particular moving each piece's mass by at most d in the limiting approximation of Stage 219 loses at most $2b C_\theta^2 H m d^\theta$ in optimal stress. At finite D redistribute within each cell. At infinite D push to a nearest point of a finite d-net. One may use $m\le\min(M,\sigma D |O|)$ with infinite bounds omitted. This is a spatial error estimate in the continuum design problem. The field trial limit and the discrete-to-continuum limit have distinct errors.
