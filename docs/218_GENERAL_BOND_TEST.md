# 218 — Exact bond and count tests on arbitrary supported overlaps

[Model and Gram construction](210_GENERAL_DOMAIN.md) · [Rectangular estimates](212_SHRINKING_PATCHES.md) · [Distribution theorem](219_GENERAL_DENSITY.md)

## 1. A common observation space

The use of a fixed observation space for changing energy spaces is motivated by [Post and Simmer on quasi-unitary equivalence](https://arxiv.org/abs/2503.22611). We give a direct support-function proof for nonlinear cone responses. No linear resolvent theorem is assumed for the unilateral problem.

Use Stage 210 including its compact layout and support hypotheses, with a positive-G perfectly bonded field. The bounded open overlap O need not have a regular boundary. Use $A$ for the coercive elastic work on individual gauges and $J$ for the compact slope operator, $G=\|JW\|^2$. Restore and eliminate the relative transverse constant once in each design. Let $B_P$ be its resulting finite total work and $K_P$ its cone including hard rows. Use $B_b=A$ and $K_b$ the bonded subspace, with transverse slip constant before restoring translation. Impose the same supports in all comparisons. The following compact convex sets all lie in a single compact set:
$$
 Y_P=J\{W\in K_P:B_P[W]\le1\},\qquad
 Y_b\subseteq Y_P\subseteq Y_0=J\{A\le1\}.
$$
Here $Y_0$ is deliberately bilateral. Weak compactness and compactness of J prove the assertion. Write $R_b=1/\sqrt{\lambda_b}$ for the radius about zero of $Y_b$ (largest norm), and $h_P(f)=\max_{y\in Y_P}(f,y)$. Every support is obtained from the nonnegative Gram minimization (210.1) with a **fixed** right side $L(W)=(f,JW)$, square root and increasing constraint list. Design-dependent translations need no common field gauge beyond the two fixed means.

Take a nested finite net $F_m$ on the unit sphere of the first m observation coordinates with mesh at most $1/m$ there, retaining earlier points. Such nets can be formed by rounding and normalizing a rational grid. Let $\Pi_m$ be the coordinate projection,
$$
 R_0=\|J\|_A,\quad d_m=\|(I-\Pi_m)J\|_A,\quad
 E_m=d_m+R_0/m .
$$
Compactness gives $d_m\downarrow0$. It can be evaluated independently of bolts by taking the increasing supremum over finite elastic trial spans in Stage 210, using the full G Gram matrix minus the m observation products. Equivalently use an elastic singular basis with $d_m$ the next singular value.

## 2. Necessary and sufficient conditions without nonvanishing assumptions

For any design, any contact set and any mix of hard and finite rows define
$$
 T_m(P)=\max_{f\in F_m} h_P(f),\qquad
 D_m(P)=\max_{f\in F_m}(h_P(f)-h_b(f)).
$$
Then, uniformly in positions, number, footprints and hardware,
$$
 T_m(P)\le 1/\sqrt{\lambda(P)}\le T_m(P)+E_m,\qquad
 D_m(P)\le d_H(Y_P,Y_b)\le D_m(P)+2E_m. \tag{218.1}
$$
The first assertion follows by projecting each slope and approximating its unit direction. For the second, the Hausdorff distance of nested compact convex sets equals the supremum of their support differences on the unit ball. Indeed project an exterior point onto the smaller convex set and use the unit normal from the projection. The reverse follows by Cauchy–Schwarz. Projection of any test vector costs at most $2d_m$ in the difference. Homogeneity and nonnegativity allow normalization, and the two Lipschitz costs are at most $2R_0/m$.

For any sequence of nonempty design families $\mathcal P_j$ (all allowed counts, an installation path or prescribed arrays), the exact stress-equivalence criterion is
$$
 \boxed{\sup_{P\in\mathcal P_j}\lambda(P)\to\lambda_b
 \quad\Longleftrightarrow\quad
 \forall m:\ \limsup_j\inf_{P\in\mathcal P_j}T_m(P)\le R_b.} \tag{218.2}
$$
The same proof gives convergence of the least attainable Hausdorff distance to zero iff each $\limsup_j\inf_P D_m(P)=0$. Necessity follows from the lower bounds. For sufficiency take limsup in the upper bounds first, then let m grow. The design may vary with m. A **single** design at each level must serve every direction in that level. Taking a separate best placement for each force would invalidate the test. These formulas use only convex loaded responses, no unknown buckling modes and no assumption that each component of a bonded reaction is active.

For a fixed count k put $t_{km}=\inf_{\mathcal P_k}T_m$ with empty infimum infinite. Then
$$
 V_k\ge\tau\quad\Longleftrightarrow\quad
 \forall m,\quad t_{km}\le1/\sqrt\tau .
$$
A value $t_{km}+E_m\le1/\sqrt\tau$ proves success, while $t_{km}>1/\sqrt\tau$ proves failure. Use the first successful k within the packing cap. For the basic Euclidean rules a bounded enclosing box enlarged by half the pitch gives the disk area cap, regardless of holes. For compact design families with fixed hardware the support functions are continuous by the weak-limit and strong recovery arguments in Stage 210, rescaling to the energy ball (the zero vector needs no correction). A dense family of admissible layouts thus evaluates the infimum. Equality uses the ordered limits. The net error controls observation truncation only. Gram entries and infinite contact lists still have their own limits.

## 3. Stronger field compatibility and its exact test

Define the compact operator
$$
 LW=(g,S_X,S_Y-\operatorname{avg}_O S_Y)
 \quad\text{in }L^2(O)^3
$$
on the individual gauges, where S denotes the full slip field. This tests compatibility modulo the free constant. For prescribed arrays all sequences of admissible fields of bounded total work have bonded weak cluster points exactly when $\sup_{K_P,B_P\le1}\|LW\|\to0$. Necessity follows by weak compactness and compactness of L on a contradicting sequence. Sufficiency follows by scaling and weak closure. Replace J by L in the finite net construction with target radius zero for the exact test, including optimized design families. This criterion implies stress equivalence by compactness and the bonded upper trial. Stress equivalence alone can retain nonbonded tied winners, as in the equal-sheet sector problem.

## 4. Why an unconditional scalar necessity statement would fail

The stress test checks the largest accessible slope norm. A missing channel can affect other responses without changing this norm. [Stage 220](220_COMPONENT_TESTS.md) supplies a connected example and local tests for when each stiffness must diverge.
