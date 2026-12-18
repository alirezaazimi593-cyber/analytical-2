# 225 — Finite hard-stress sensitivity tests at arbitrary spectral index

[Physical shear](224_FIXED_SITE_SHEAR.md) · [Pinned spectral coordinates](119_HARD_ENVELOPE.md) · [Hard repair](118_LOG_REPAIR.md)

## 1. A finite list at the unmodified physical data

Keep the physical problem and all zero maximal hard flux hypotheses of Stage 224. No real spring is added. Take the m rows B of Stage 119, so on the signed pinned space
$$
 Q[Z]+|BZ|^2\ge c\|Z\|_{H^2}^2.
$$
Here m counts every bilateral eigenvalue up to and including H with multiplicity. Define the list of $m(m+1)/2$ linear readings
$$
 L_i=B_i,\qquad L_{ij}=B_i+B_j\quad(i<j).
$$
For each list entry L compute auxiliary hard stresses
$$
 H_L(t)=\min_{W\in K_0,\ G[W]=1}\{A_b[W]+k\ell(W)^2+tL(W)^2\}.
$$
Their finite-rank terms are bounded by a constant times G. Both signs of small t are therefore well defined. They are supporting calculations at the physical model, with no continuation of a real negative spring. All quantities can be evaluated by dense signed trial spans for the spectral coordinates and dense hard-cone trials for the auxiliary stresses. Moment limits defining B precede the auxiliary minima.

**Sufficiency.** If for every entry, with $h=2^{-j}$ in fixed units,
$$
 2H-H_L(h)-H_L(-h)=o(j4^{-j}), \tag{225.1}
$$
the inverse and force limits (224.3) hold at the given data. No scalar shear observability, regular hard gap expansion, nonzero reaction, or geometry of the exterior contact set is required.

Indeed all hard winners have identical $L(U)^2$ for each row by Stage 224. If slow growth were possible, the same sequence and weak limit Z in Stage 224 would satisfy $L(U)L(Z)=0$ for every entry. Put $u=BU$, $v=BZ$. Polarization gives $uv^T+vu^T=0$. Since $u\ne0$ by coercivity and $Q[U]=0$, this forces $v=0$ (multiply by u and then take a scalar product with u). Coercivity and $Q[Z]\le0$ now contradict $Z\ne0$. Thus (118.2) holds. In particular a failure of the predicted inverse law forces some member of a finite list to have nonvanishing normalized dyadic curvature limsup. This is a necessary diagnostic of failure, not a converse about the inverse coefficient.

## 2. Exact relation to the slow-growth mechanism

At a single hard mode up to sign, (225.1) is equivalent to (118.2). More generally the equivalence holds when **all** hard winners have the same squared readings. The previous direction gives sufficiency for growth. Conversely assume (118.2) and write $b_L$ for the common square. For the normalized minimizer W at t the error in the supporting line is
$$
 0\le H+t b_L-H_L(t)
 \le C|t|d-Q[W],\qquad d=\operatorname{dist}(W,E).
$$
This uses the uniform boundedness and local Lipschitz continuity of the squared reading. Compactness gives $d\to0$ as $t\to0$. If $d\le |t|$ the bound is $O(t^2)$. Otherwise for any fixed M, eventually
$$
 Q[W]\ge M d^2/\log(1/d)\ge M d^2/\log(1/|t|).
$$
Maximizing the resulting scalar quadratic gives error at most $C^2t^2\log(1/|t|)/(4M)$. Let M grow. Applying this to both signs proves (225.1).

In fact identical probe squares imply that the vectors BU agree up to sign. Two winners with the same BU coincide by uniqueness of the pinned projection. Opposite images can occur at different oriented fields. A corner caused by a genuine tie with distinct squared readings is not evidence of an anomalous soft limit.

## 3. Removing the artificial corner at ties

If the hard set E is finite, choose for each U a closed bending ball about U excluding all other winners and restrict each auxiliary minimization to that ball. The weakly closed ball retains attainment. For small t each minimizing sequence as t tends to zero converges strongly to U by uniqueness in the ball and convergence of elastic energies. Test (225.1) separately on every branch. It is now equivalent to (118.2) without any common-square requirement across different winners. For necessity apply Section 2 within each ball, where the nearest winner is eventually U. For sufficiency extract a slow sequence converging to a single U and apply the supporting inequalities in that ball. No basis of contact multipliers is needed.

For arbitrary compact E a uniform version avoids choosing branch radii. On the normalized hard section use the cells
$$
 \mathcal V_U=\{W:\ \|W-U\|\le\|W-V\|\ \text{for every }V\in E\},
$$
where the norm is a fixed Hilbert bending norm. These are intersections with weakly closed half spaces after squaring. Each contains just its own hard winner. For each L take the supremum over U of the centered second difference in the respective cells before applying (225.1). This **uniform test is equivalent to (118.2)**. Indeed as $t\to0$ cell minimizers approach E uniformly by the global energy bound and compactness. Their distance to the assigned U is exactly d, and all estimates of Section 2 are uniform. Conversely use the cell of a nearest $U_j$ for each slow trial in Stage 224. The supporting slope in that cell is $L(U_j)^2$. Uniform little-oh permits the same tilted comparison. Passing to the limit gives the identical polarization contradiction. This version retains a continuum of cells when E is infinite.

## 4. Why finitely many probes help

For one nonzero spectral coordinate the list has one entry. For large index its size depends only on the finite signed spectrum below the hard target. If it is already known that all winners in a chosen cell obey $|B_iU|\ge c_0>0$ at some i, it suffices to use m readings $B_i$ and $B_i+\delta B_j$ for $j\ne i$, choosing $\delta>0$ so small that $|\delta B_j U|\le c_0/2$ uniformly. Their values at U are nonzero, so the same first-variation argument kills every component of BZ. The full polarization list works without choosing an anchor. None of these growth tests is necessary for the inverse law itself: the inverse can be regular even at a logarithmically flat hard minimum.

## 5. A matrix second-order criterion

For related matrix second-order limits see [He, Kan and Song](https://arxiv.org/abs/2412.09898). We derive our own implication since no orthogonal invariance in observation coordinates is assumed. For symmetric T set
$$
 F(T)=-\min_{K_0,\ G=1}\{A_b+k\ell^2+(BW)^TT(BW)\}.
$$
This is convex and locally Lipschitz. Given a subgradient Y at zero define the second quotients
$$
 E_h(V)=2[F(hV)-F(0)-h\langle Y,V\rangle]/h^2.
$$
If these convex quotients epi-converge to a function finite on the entire symmetric matrix space as $h\downarrow0$, then every test (225.1) passes. Only bounded recovery at the vertices of one finite cross-polytope is needed. Choose it with all signed rank-one directions of the probe list in its interior. For each vertex choose converging recovery points with bounded quotients. Their convex hull still contains the finite list for small h by strict interior inclusion and uniform convergence of the support functions. Convexity bounds each tested quotient by the largest recovery value. Opposite directions cancel the linear parts, giving $O(h^2)$ and hence (225.1).

There is an unconditional generic growth statement for the auxiliary matrix family. On a small open ball of T, signed pinned coercivity persists with the same B after replacing Q by the perturbed form minus its own hard stress times G, by norm continuity. On lines parallel to each rank-one probe direction the concave hard value meets the little-oh bound outside a one-dimensional null set by Stage 224. The dyadic conditions are Borel. Fubini and finite union over directions give (118.2) with the perturbed energy at almost every T by Section 1's tangent argument. This generic growth statement supplies no inference at T zero.
