# Stage 64 — Removing nested series by simultaneous finite witnesses

[Finite envelopes](63_FINITE_ENVELOPES.md) · [Earlier order formulas](61_ORDER_FORMULAS.md) · [Checks](../verification/single63_65.py)

## 1. One index, including at ties

Each sequence below uses only finite data at the same integer $j$. For any convergent output $a_j$ the associated series is
$$
a_1+\sum_{j=1}^\infty(a_{j+1}-a_j).
$$
There is **no infinite evaluation inside a summand**. This telescope is not asserted absolutely convergent for the selected coordinates. The substantive issue is to construct $a_j$ without a convergence-rate assumption on any inner answer. Taking equal truncations in Stage 61 would not justify that step.

Use Stage 63 with the physical shear rows, arbitrary rectangular dimensions and fixed normal and shear flags. The two stress endpoints $l_j,u_j$ already give single-index evaluations. For the global optimum use the maximum of $l_j$ on the level-$j$ dyadic site grid as $\Lambda_j^-$. Keep the best earlier lower value as well. This increases to the optimum by site continuity and density. An upper value is the maximum of $u_j$ on the same grid plus $D_s h+\beta h^2$ for grid covering radius $h$, with the slope and curvature constants of (37.3). Keep the smallest earlier upper value. These converge by uniform convergence and both bounds are available before knowing a winning site.

## 2. A closed graph with finite certificates of exclusion

For simultaneous selection use a compact box $X=S\times[0,U]\times[-1,1]^d$ of site $s$, stress $\tau$, and direction $\theta$. In support evaluations project the cube continuously to the unit ball. Write the following inequalities for every integer $a\ge1$:
$$
l_a(s)\le\tau\le u_a(s),\qquad \tau\ge\Lambda_a^-,\qquad
\|\theta\|\le1,\qquad F_a^+(s,\tau,\theta)\ge1 . \tag{64.1}
$$
The intersection $Z$ is exactly the compact graph of all optimal sites, their stress and every oriented critical mode coordinate. Indeed the first inequalities force the actual optimum, and the last two then force unit norm and active support. Conversely every winning triple satisfies them all. For a prescribed site take $S$ a singleton. For the graph over *all* sites omit the global lower bound.

Write each condition as $f_a\le0$, grouping the finite family at a given level by maximum. For each closed dyadic subbox $B$ of $X$ of depth at most $j$ subdivide it to depth $j$ relative to $X$. On each such subcell $Q$ use ordinary interval extensions of the explicit finite expressions for $a\le j$ to get lower endpoints $L_a(Q)$. All denominators have known positive lower bounds from the formulas (including the update bounds in Stage 63). Clip lower endpoints of nonnegative radicands to zero, and protect positive denominators by their known lower bounds. Fixed material and grid constants can be evaluated before subdividing. These natural extensions enclose the true range and for every **fixed** $a$ their widths go uniformly to zero as the mesh shrinks, by induction over the finite continuous operations. No bound uniform in $a$ is needed.

Define
$$
b_j(B)=\min_{Q\subset B,\ {\rm depth}(Q)=j}
\max_{a\le j}[L_a(Q)]_+,\qquad
w_j(B)=[1-j b_j(B)]_+ .
$$
A box meeting $Z$ has $w_j=1$ at every available level. For any **fixed** losing box, compactness gives a finite subcover by strict violations $f_a>0$. Their finite maximum has positive minimum there, so all sufficiently fine cells in the box have a uniformly positive violation. Thus $w_j=0$ eventually. The same proof applies to any compact set disjoint from $Z$ using cells that meet the set, by a small neighborhood and continuity. This proves eventual exclusion without testing a real number for equality to zero.

For a Lipschitz observation $b$ of the graph coordinates (including any coordinate or distance to a query in a coordinate projection) take the minimum over depth-$j$ cells of
$$
b(\operatorname{center} Q)+M(1-w_j(Q)),
$$
where $M$ exceeds the oscillation of $b$. This tends to $\min_Z b$. A cell meeting a minimizer bounds the upper limit. For the lower limit, any converging sequence of centers off $Z$ eventually pays the full penalty. In particular this recovers distance to **all** maximizing sites without averaging their positions.

## 3. Selecting one genuine pair and one compatible mode

Fix a child order at every dyadic split. Order the depth-$j$ cells $Q_i$ by their paths in this tree (descendants of a given box stay consecutive). Put
$$
m_0=0,\quad m_i=\max(m_{i-1},w_j(Q_i)),\qquad
x_j=\sum_i(m_i-m_{i-1})\,\operatorname{center}(Q_i).
$$
The weights are nonnegative and total one because a winning cell has weight one. No mass goes to a cell of zero weight or to any cell after the first weight-one cell. In particular **every** positively weighted cell has a finite violation below $1/j$ in the lower-endpoint test. For a whole block of descendants the transmitted mass is the increase of the running maximum across that block. This avoids assigning a residual fraction arbitrarily inside a losing parent.

At any fixed depth, eventually all mass follows the first box meeting $Z$ in the prescribed order: earlier losing boxes eventually have zero weight on every descendant, and the winning box has a weight-one descendant. Thus $x_j$ tends to the unique point of a nested sequence of closed boxes of vanishing diameter meeting $Z$. There is no mixing of incompatible ties in the limit. The limit depends on the fixed child order. It need not be the lexicographically smallest point in physical coordinates. This does not contradict Stage 61's discontinuity obstruction since the convergence need not be uniform.

## 4. Recovering a field at the same index

Let $s_j,\theta_j$ be the site and projected direction from the preceding selection, or take an exact prescribed realized pair $(s,\theta)$. Normalize the desired field by $CV=\theta$. Use the first $j$ polynomial trials at $s_j$, including zero, and write
$$
d_i=A[Y_i]-l_j(s_j)G[Y_i]+\|CY_i-\theta_j\|^2,\quad d_*=\min_{i\le j}d_i,\quad
\omega_i=\frac{[d_*+1/j-d_i]_+}{\sum_{k\le j}[d_*+1/j-d_k]_+}.
$$
The denominator is at least $1/j$. Set $V_j=\sum\omega_iY_i$. The minimum tends to zero: any fixed trial approximating the limiting critical field is available eventually and varies continuously with the site. Every trial of positive weight has $d_i\le d_*+1/j$. Such trials are uniformly bounded in energy since $A-l_jG\ge A/2-U\|CY_i\|^2$. Every subsequential weak limit is a critical field at the limiting site with the specified cell coordinate, by compactness, lower semicontinuity and the vanishing defect. Equality of energy norms gives strong convergence. Uniqueness with the given coordinate follows from (AA2). This argument applies to *any* choices of positive-weight indices, hence to their convex average. It proves strong field recovery along the same single sequence, including for the selected moving labels. Normalize by $\sqrt{\max(G[V_j],1/4)}$ for geometric-unit outputs since $G[V]\ge1$.

The limiting normal opening, finite normal force and axial force (58.1) follow by continuous evaluation. So does the interior pressure on each fixed polynomial test with a $C^2$ zero extension away from a hard point. At hard normal the full residual omitting the pin reaction is recovered on any such fixed test. Evaluation on exact zero sets or discontinuous pressure probes needs more care.

## 5. Per-mode boundary and measure at supplied realized coordinates

For fixed $s,\theta$ as above use
$$
\epsilon_j=\sqrt{\frac{(U+2)(d_*+1/j)}{1-Ue}} .
\sqrt{\frac{(U+2)(d_*+1/j)}{1-Ue}} .
$$
By (AA3), $\sqrt{A[V_j-V]}\le\epsilon_j\to0$. Unlike the moving-label proof, this is a certified radius at the actual requested coordinate. Let $g_j$ be the polynomial gap of $V_j$, $B_{\max}$ a uniform upper bound for $B_z$ in Stage 33 by replacing $x,L-x$ by $L$ and $y,b-y$ by $b$ in its nonnegative factors. Put $e_j=\sqrt{B_{\max}}\epsilon_j$. Then $|g_j-g|\le e_j$ everywhere.

On each closed depth-$j$ plate cell $Q$ with center $q$ and diameter $h$, let $r_Q$ be the oscillation bound for $g$ between $q$ and that cell. One explicit choice is
$$
r_Q=\sqrt{2U}\left[\sum_i
\left(\frac{L h^2}{bD_i(1-\nu^2)}
+\frac{2(b+L)h}{2D_i(1-\nu)}\right)\right]^{1/2}.
$$
Indeed $A[V]\le2U$ by $\|CV\|=1$ and (AA1). In (A31.1) $H_X$ is 1-Lipschitz in $X$, the squared changes of the centered step kernels $K_X,J_Y$ are bounded by the coordinate change (for $J_Y$ the difference is a raw indicator), and their squared norms are bounded by $L,b$. Apply the product difference inequality and Cauchy–Schwarz. With $D$ strictly larger than the plate diameter define
$$
c_j(x)=\min_Q\{|x-q|+j[g_j(q)-e_j-r_Q]_+\},\quad
o_j(x)=\min_Q\{|x-q|+D[1-j[g_j(q)-e_j]_+]_+\}.
$$
Then $c_j$ tends to the distance to contact and $o_j$ to the distance to the closure of positive gap (cap $D$ if empty). For the first, any cell containing contact pays no penalty, and a limit center of bounded penalized cost must have zero gap. For the second, a certified positive center is genuinely open, and every fixed open point is eventually approximated by centers paying zero penalty. If all centers fail to certify openness, the extra cost is $D$. For any $x$ one of the two limiting distances is zero. In the closed convex plate the distance to the relative contact boundary is their **sum**: a segment to the opposite set crosses the boundary, and boundary points belong to both closures. Contact is nonempty because of the end traces. If the plate is entirely in contact use the cap. No second minimization over the recovered boundary defect is needed.

For (61.5) take the first $j$ polynomial masks $\psi_i$ including the desired weight. For each use the approximate residual $R_j(\psi_i)$ from (58.3) at $V_j,l_j$, with $F_X$ from (58.1). Let $E_{ij}$ be an upper error obtained by replacing each linear evaluation error by its work norm bound times $\epsilon_j$. Explicitly a valid allowance is
$$
E_{ij}=\epsilon_j\left[\sqrt{D_1B[\psi_i]}+
U\sqrt{C_G\,t_1 G_0[\psi_i]}+\sqrt{m_1[(X/s_X,0)]}\,\frac{t_1|\overline{\psi_{i,X}}|}{2}
+\sqrt n|\psi_i(s)|\right]
+(u_j-l_j)\sqrt{2U C_G\,t_1G_0[\psi_i]} .
$$
Here $G_0[\psi]$ is the squared longitudinal derivative norm and $C_G=K L^2/[9(1-\nu^2)]$ bounds $G/A$. Drop the last spring term at hard normal. The bound follows from bilinear Cauchy–Schwarz, (58.1), $G[V]\le2U C_G$, and the stress bracket. Each fixed test error vanishes. Therefore
$$
\max_{i\le j}[R_j(\psi_i)-E_{ij}]_+\ \longrightarrow\ \mu(\eta{\bf1}_A).
$$
Every term is a true lower bound and each fixed mask is eventually recovered. The same construction followed by subtraction of the single test $R(\eta)$ gives the hard force of Stage 61. These results use $CV=\theta$ normalization, with conversion by the recovered geometric norm as needed.

For a moving selector without a certified coordinate error, the fixed-label radius cannot simply be reused. The graph, selected field and continuous probes have the single-index construction above. The discontinuous boundary and pressure-mass queries in this section are for supplied realized coordinates. A single formula for their composition with an arbitrary discontinuous selector is not asserted.

## 6. Joint recovery of all contact points before any tie is selected

There is a useful way to retain the correlation between contact, mode and site without inserting the output of one infinite selection into another. Enlarge $X$ by the plate point $z\in P$. To (64.1) append, for each fixed polynomial trial $i$ and stress level $a$,
$$
|g_{Y_i(s)}(z)|\le
\sqrt{B_z\,\frac{U\|\theta-CY_i(s)\|^2+2(A[Y_i(s)]-l_a(s)G[Y_i(s)])}{1-Ue}} . \tag{64.2}
$$
At level $j$ include only $i,a\le j$. All radicands are nonnegative by the stress bound. For a winning triple with $CV=\theta$, (AA3)–(AA4) give (64.2) at every contact point. Conversely approximate $V$ strongly by the dense trials at its site and take arbitrarily accurate finite lower stresses. If all inequalities hold, their right sides along these approximations tend to zero, so $g_V(z)=0$. This characterizes exactly the compact set of **all** winning site, stress, mode and contact-point tuples. It is nonempty since the ends are in contact. The weights of Sections 2–3 now give a single-index distance to any coordinate projection of this set, or one consistent tuple. In particular the distance to the union of contact sets over all winning modes is obtained without solving for the modes first. Projecting out the direction changes the question when modes tie.

The same technique treats closed thresholds on continuous observations of normalized fields. For example $g_V(z)\ge c$ uses $c-g_{Y_i}(z)$ in place of the absolute value in (64.2). For a bounded linear probe with a known continuous norm bound replace $\sqrt{B_z}$ by that bound and use the corresponding trial evaluation. If emptiness is possible use a distance cap $D$ larger than the query-space diameter, take $M>D$ in the penalty and clip the output above by $D$. A finite subcover of strict violations then gives the cap eventually for an empty set. Strict positivity, exact mass of an open set and the boundary of each fiber are not closed-graph constraints in general.
