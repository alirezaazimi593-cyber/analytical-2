# 213 — The least count and a sharp feasibility test for changing detailing rules

[Counting](168_MINIMUM_COUNT.md) · [Packing switches](209_PACKING_SWITCH.md) · [Capacity obstruction](212_SHRINKING_PATCHES.md)

## 1. Exact first success at fixed inputs

Use dimensionless stress throughout. For each admissible count k write $V_k$ for its best stress and put $V_k=-\infty$ if impossible. Set $M_0=-\infty$, $M_k=\max(M_{k-1},V_k)$. For $\tau=(1-\epsilon)\Lambda_B$, $0\le\epsilon<1$, the **complete** first-success intervals are
$$
 N_{\min}=k\quad\Longleftrightarrow\quad M_{k-1}<\tau\le V_k .
$$
Stop at the geometric cap or a smaller imposed budget. If the running maximum there is below target return infinity. This uses only positive counts. Use [Stage 210](210_GENERAL_DOMAIN.md) for general outlines and Stage 168 for rectangular two-sided brackets. It covers nonmonotone counts. At fixed positive pitch there is no infinite sequence on a bounded plate. Stage 167 excludes zero shortfall at every finite count in its model.

For the bounds of Stage 209, for any feasible k through n the following is a finite sufficient certificate after supplying the two reference stresses
$$
 \boxed{\Lambda_T+(k-1)U<\tau\le\Lambda_T+k\alpha l^2
 \quad\Longrightarrow\quad N_{\min}=k .} \tag{213.1}
$$
Here $\Lambda_T$ is the free thin-sheet stress. For one bolt drop the left inequality. Every smaller count fails by its upper bound, and every layout of count k succeeds by its lower bound. The certified interval has length $k\alpha l^2-(k-1)U$, positive for every k through n under (209.1). Clip to the target range. For bracketed inputs use the upper free stress and lower target on the left and the lower free stress and upper target on the right. Exact equality may require the ordered limits. If the largest feasible count times U plus the free stress is below target, none succeeds. Formula (209.2) by itself selects the best count under a cap.

## 2. New necessary finite tests near perfect bonding

Set $\delta=\epsilon\Lambda_B>0$. For identical finite positive hardware any successful k must satisfy
$$
 k\ge\max_{i=X,Y}
 \frac{[b_i^2/\delta-Q_i(\psi_i)]_+}
 {\beta_i\|\psi_i\|_\infty^2},\qquad
 k\ge\frac{[b^2/\delta-Q]_+}{\alpha\|\psi\|_\infty^2}
 \quad(r_1\ne r_2).
$$
Use the separate bumps of (212.5) and (212.7), take ceilings, and maximize over bumps if desired. Zero or hard weights are handled in the original undivided inequalities. Also discard each k violating (212.6) at $R=\rho/\sqrt k>a_k$. These tests hold without a cell partition and account for overlap of the cutoff disks. For fixed positive stiffnesses the shear test alone forces at least order $1/\epsilon$ sites as the tolerance decreases, if success remains possible. There is no matching upper rate asserted here.

## 3. An if and only if test with a count cap, edge setbacks and pitch

Use the unequal rectangular model of Stage 212. Index proposed hardware families by j, suppressing j below. Let n be the maximum allowed positive count, p the required Euclidean center pitch, e the largest of the four center setbacks, and a the enclosing radius of the translated footprints of area at least $c a^2$. Assume $a\to0$, with interior patches and only the basic placement constraints. Overlapping patches are permitted. All bolts in a design have the same data. Put
$$
 K=\min(n,p^{-2}),\qquad \kappa=\min(\alpha,\beta_X,\beta_Y).
$$
In these normalized units constant factors depending on B do not affect divergence. The **best stress through the cap** converges to the perfectly bonded stress exactly when
$$
 \boxed{e\to0,\quad K\to\infty,\quad K\kappa\to\infty,\quad
 \log^+(1/a)=o(K).} \tag{213.2}
$$
This result does not require a partition or density assumption on the optimizing sites.

**Necessity.** If a setback stays positive along a subsequence, fix a smaller open strip inside it along one fixed edge. For sufficiently small a all footprints miss the strip. Stage 167 gives a shear bump there with nonzero cross term and zero bolt cost, a fixed stress loss. The disk packing bound gives $k\le C_B(1+K)$ for any feasible count. Bounded k cannot approach the target by (212.6) as a shrinks. Apply (212.5) and (212.7) to optimal arrays, which now have $k\to\infty$. Their three totals must diverge. Finally (212.6) requires $\log^+(1/(a\sqrt k))=o(k)$, hence $\log^+(1/a)=o(K)$.

**Sufficiency.** Inset both pairs of edges by $e+2a$. Partition the resulting rectangle into $m\times m$ equal rectangles, $m=\lfloor c_B\sqrt K\rfloor$ with $0<c_B<\min(1,B)/4$. Eventually the inset dimensions are at least half the original ones. The centers satisfy the setbacks and pitch, the footprints lie inside, and $m^2\le n$. Each total diverges. Write $h=1/m$. The gap samples converge to zero in area norm on the inset by the proof of Stage 212. For $a\le h$ use (212.4) on the inset with extensions from the original fixed plate and the constant subtracted on that plate. The logarithmic coefficient vanishes by (213.2).

For $a>h$ compare each footprint mean to the mean on a disk of radius $C_B' a$ containing the cell and footprint, on an extension of the mean-subtracted slip. The cell integral of the squared field difference from this disk mean is at most the full disk integral. To avoid a large overlap factor, use instead the following direct averaging argument. For $x$ in a cell, its squared difference from the footprint average is bounded by
$$
 \frac1{c a^2}\int_{|z|\le C_B''a}|S(x)-S(x+z)|^2\,dz
$$
by Jensen and the area bound, componentwise on the extension. Integrating over all cells and using $\|S(\cdot+z)-S\|_2\le |z|\|\nabla S\|_2$ for that extension costs $O(a^2)$ times bounded work. Thus both sampled and true slips tend to zero on the inset. Its area stays bounded below, controlling the free relative constant. Every compact interior subset is eventually covered. Compactness now forces the bonded constraints throughout the open plate, proving sufficiency.

If disjoint footprints are required and their areas are comparable to $a^2$, replace K by $\min(n,p^{-2},a^{-2})$. The area bound proves necessity and choosing $c_B$ smaller ensures spacing greater than $2a$ in the construction. Additional excluded zones require fresh tests. The equal-thickness case retains the shear and geometry necessities, with the gap criterion of Stage 212 for the specified dense families.

The threshold is asymptotic in the detailing sequence. It does not permit adding infinitely many fixed-diameter fasteners in a fixed plate. The fixed-input decision remains Section 1.
