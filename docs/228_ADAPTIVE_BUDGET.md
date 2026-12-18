# 228 — Exact adaptive budgets and when optimization commutes with stiffening

[Finite mode certificate](175_UPGRADE_OR_ADD.md) · [Fixed-ratio peaks](227_INVERSE_ALLOCATION.md)

## 1. Model and exact cost to target

At one fixed layout take m independent purchases. Each $b_i(W)\ge0$ is a physical squared reading per unit cost or a positive semidefinite package per unit cost. Use the full fields before restoring the optimal common transverse shift, which is allowed as a variable in each trial. All fields have $G=1$ and satisfy unilateral contact and the fixed hard constraints. A includes all fixed work. Let H be the fully constrained stress with all purchased readings set to zero. The supported hypotheses of Stage 210 and a fully bonded trial are assumed. Define
$$
 V(t)=\max_{x_i\ge0,\ \sum x_i=1}\min_W
 \{A[W]+t\sum_i x_i b_i(W)\}.
$$
The expenditure fractions x can change with t. A mixture M consists of at most m normalized feasible fields with nonnegative weights summing to one. Use $\langle\cdot\rangle_M$ for their weighted average and put $a_M=\langle A\rangle_M,\ d_M=\max_i\langle b_i\rangle_M$. Then
$$
 \boxed{V(t)=\inf_M(a_M+t d_M),\qquad
 t_{\mathrm{req}}(\tau)=\sup_M\frac{[\tau-a_M]_+}{d_M}\quad(\tau\le H).} \tag{228.1}
$$
Use $0/0=0$. A mixture with zero denominator has all its positively weighted trials fully constrained. Targets above H are impossible. At finite cost the required purchase vectors are precisely the simplex fractions satisfying $t\sum x_i b_i(W)\ge\tau-A[W]$ on every trial. A countable dense sequence of fields suffices by continuity, with the translation retained. For a complete set of optimal purchases take $\tau=V(t)$.

The first identity is the finite mode argument of Stage 175. In detail, averaging bounds V from above. At an optimal allocation the compact set of active cost vectors has a convex combination lying in the normal cone of the simplex for maximization. Otherwise strict separation gives a feasible improving direction by the active derivative formula. Indeed all minimizing fields with fixed positive total budget can be chosen with bounded translation on the whole simplex by the weighted-mean rule, or by the fixed hard anchor. At zero total transverse funding include all representatives within the common bound so that an entering weight can select its optimal representative. Near a fixed optimum compactness follows by energy bounds, compact slopes and readings and equality of limiting work. This gives the active derivative as the minimum pairing with the direction. The convex combination attains equality since its largest coordinate equals its pairing with the chosen fractions. Project onto the sum-zero hyperplane: Carathéodory there needs at most m points, and adding a constant vector does not change the normal-cone test. The case $t=0$ follows directly. The second identity follows by intersecting all target inequalities. This proof allows arbitrary supported domains under the stated compactness assumptions.

## 2. No inverse-limit conjecture required for the optimized endpoints

Let $u_M=H-a_M$, and for $u_M,d_M>0$ put
$$
 p_M=u_M^2/(4d_M),\qquad s_M=u_M/(2d_M).
$$
The exact upper endpoint is
$$
 \boxed{C_+^{\mathrm{opt}}=\lim_{L\to\infty}
 \sup_{s_M>L} p_M .} \tag{228.2}
$$
Take zero for empty suprema. For the lower endpoint take the supremum of all positive levels z such that the following union covers a final ray:
$$
 \bigcup_{p_M>z}
 s_M\left(1-\sqrt{1-z/p_M},\ 1+\sqrt{1-z/p_M}\right).
 \tag{228.3}
$$
These formulas use only mixture data independent of the total budget, with no shear elimination. Indeed $t(H-V(t))=\sup_M(tu_M-t^2d_M)$ and every positive score is a parabola $p_M(1-(t/s_M-1)^2)$ with $s_M>t/2$. The fully constrained trial supplies zero. Evaluate each peak at its own center for the reverse upper bound. For the lower bound use strict superlevels and take the supremum. The optimized deficit is continuous at positive t by concavity of V from (228.1), so all intermediate extended cluster values occur. The tests apply to simultaneous allocation across individual normal and shear rows, including tied modes, singular peaks and infinite endpoints. They do not assert that every peak family covers all sufficiently late scales.

## 3. Cost of committing to fixed proportions

For a strictly positive fraction vector x put $c_x(t)=t(H-\lambda(tx))$ and denote its two endpoints by $C_\pm(x)$. Then
$$
 \boxed{ C_-^{\mathrm{opt}}=\inf_{x>0,\ \sum x_i=1} C_-(x),
 \qquad C_+^{\mathrm{opt}}\le\inf_{x>0,\ \sum x_i=1} C_+(x).} \tag{228.4}
$$
The upper comparisons follow immediately from allowing an adaptive allocation. To prove the reverse lower comparison when the optimized lower endpoint is finite, take a realizing sequence and extract a limiting fraction vector $x_*$ from optimal allocations $x_j$. For $\epsilon>0$ choose
$$
 y=(x_*+\epsilon\mathbf1/m)/(1+\epsilon).
$$
Eventually $(1+\epsilon)y\ge x_j$ componentwise. By monotonicity $c_y((1+\epsilon)t_j)\le(1+\epsilon)t_j(H-V(t_j))$. Letting $\epsilon$ tend to zero proves the identity even when the limiting fractions have zero components. Infinite lower endpoint is immediate. If every strictly positive fixed composition has a unique extended coefficient, (228.4) squeezes both optimized endpoints to their common infimum. In this regime varying the proportions cannot improve the leading inverse coefficient beyond the best fixed-proportion infimum.

## 4. A closed optimal limit for independent shear rows

For fixed normal restraints and m independent shear purchases, let $c_i>0$ be the cost per unit stiffness of row i and take physical stiffness $t x_i/c_i$. Use all hypotheses of Stage 226. For each strictly positive x, (226.2) gives a unique coefficient $\max_E\sum_i c_i f_i(U)^2/x_i$. Thus Section 3 and (227.3) imply
$$
 \boxed{\lim_{t\to\infty}t(H-V(t))
 =\max_{\pi}\left(\sum_i\sqrt{c_i\langle f_i^2\rangle_\pi}\right)^2.}
$$
One may take mixtures of at most $m+1$ fully hard winners by affine dependence. With all coordinates active somewhere, one asymptotically optimal set of expenditure fractions is proportional to $\sqrt{c_i\langle f_i^2\rangle_\pi}$ at a maximizing mixture. For unused components the fixed-positive infimum is approached by small reserves. To realize the value along all large t one can use a diagonal schedule of diminishing reserves, choosing each subsequent budget cutoff after the fixed-proportion error is within the current tolerance. Identical reasoning includes one normal package when the mode-local normal coefficients of Stage 226 are established for every fixed positive composition. The moment vectors then include the corresponding normal coefficients. A modal force square must not be substituted for an unproved normal coefficient at an exceptional pin.
