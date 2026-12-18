# Stage 182 — Optimal weak investment over an arbitrary number of admissible sites

[Weak-array theorem](180_COOPERATION.md) · [Finite investment](175_UPGRADE_OR_ADD.md)

## 1. What is optimized

Start with the unconnected plates. Specify a compact feasible collection of candidate site and package types (a finite catalogue is allowed). Per unit budget at a site the three dimensionless stiffness weights are $(a_i,c_i,b_i)$ for normal, axial shear and transverse shear, with any positive price conversion already included. For total small budget $t$, assign shares $p_i\ge0$, $\sum p_i=1$, giving stiffnesses $tp_i(a_i,c_i,b_i)$. Weights are bounded and continuous within each type. Sites satisfy the edge and spacing rules of Stage 168. A subset of a feasible layout is feasible. The positive separation gives a finite packing cap. A zero share removes a site. The theorem concerns divisible stiffness investment without fixed installation fees, not an integer count of identical catalogue bolts.

## 2. Unequal plates — at most two funded sites suffice to first order

Let $V_0$ be the normalized free winner and let the readings be those of Stage 180. Put
$$
A_i=a_i g_i(V_0)^2+c_i l_i(V_0)^2,\qquad
h_i(z)=A_i+b_i(u_i(V_0)+z)^2 .
$$
For a fixed site list the best linear coefficient is
$$
\boxed{\max_{p}\min_z\sum_i p_i h_i(z)=\min_z\max_i h_i(z).} \tag{182.1}
$$
The right side is achieved on the interval between the extreme $-u_i$ or anywhere if all transverse weights vanish. At a minimizer $z_*$ the active derivatives bracket zero. If an active derivative vanishes, that site alone suffices. Otherwise choose two active sites with $h_i'<0<h_j'$ and use
$$
p_i=\frac{h_j'(z_*)}{h_j'(z_*)-h_i'(z_*)},\qquad p_j=1-p_i.
$$
The weighted convex quadratic now has minimum at $z_*$ with the envelope value. This proves equality since the other direction follows by testing $z_*$. In particular the active pair is drawn from the same feasible list.

This gives a scalar rule for the whole design family. For two sites with positive $b_i,b_j$ put $\delta=|u_i-u_j|$, $M=\max(A_i,A_j)$. The optimum $R_{ij}$ is the least $R\ge M$ such that
$$
\boxed{\sqrt{(R-A_i)/b_i}+\sqrt{(R-A_j)/b_j}\ge\delta.} \tag{182.2}
$$
Indeed the two sublevel intervals must intersect. Test $R=M$ first, then solve a strictly increasing scalar equality if necessary. For zero transverse weight the corresponding interval is unrestricted once its floor is met, so $R_{ij}=M$. For equal $A_i=A_j=A$ the result is $A+\delta^2/(1/\sqrt{b_i}+1/\sqrt{b_j})^2$. The optimal first-order coefficient for **all** feasible counts is exactly
$$
R_*=\max\{\max_i A_i,\ \max_{i,j\ \mathrm{compatible}} R_{ij}\},
\qquad
\Lambda_{\mathrm{opt}}(t)=\Lambda_0+tR_*+o(t). \tag{182.3}
$$
Maxima include continuous locations. One need never relax spacing between the selected two. A site pair cannot be selected from incompatible layouts by taking two independent maxima. The proof applies (182.1) to any feasible list and uses subset feasibility in both directions. The remainder is uniform by Stage 180 and the finite count cap. The scalar scores are continuous even as a transverse weight vanishes by boundedness of the optimal shift. The upper bound of two is attained when two sites with identical best floor have distinct readings and positive transverse weights. Such an example uses transverse-only packages at opposite sides as in Stage 176, and the strict advantage persists for sufficiently small positive normal and axial weights by continuity.

## 3. Equal plates — at most three funded sites suffice to first order

Use the equal-sheet notation in Stage 180. For a fixed feasible list put
$$
n_i=4a_i\Phi(s_i)^2,\qquad
h_i(z)=c_i p_{iX}^2+b_i(q_i+z)^2,
$$
where $p_{iX}=\frac{1}{|A_i|}\int_{A_i}\Phi_{,\xi}/2$, $q_i=\frac{1}{|A_i|}\int_{A_i}\Phi_{,\eta}/2$. Write $p_i$ for budget shares only. The coefficient equals
$$
R(p)=\min\{\sum p_i n_i,\ \min_z\sum p_i h_i(z)\}.
$$
Take a maximizing $p^*$ and a minimizing $z_*$ for its second entry, also possible when that entry is constant. Restrict the simplex to $\sum p_i h_i'(z_*)=0$. This restriction retains $p^*$ and makes $z_*$ minimizing for every retained mixture. Now maximize $r$ subject to
$$
\sum p_i=1,\qquad \sum p_i h_i'(z_*)=0,\qquad
r\le\sum p_i n_i,\qquad r\le\sum p_i h_i(z_*),\qquad p_i\ge0 .
$$
An optimum at an extreme point exists since the upper optimal face is compact. With $k$ positive weights the $k+1$ variables including $r$ are subject to at most four independent active equalities besides omitted zero coordinates. Thus $k\le3$. No knowledge of $z_*$ is required to use the theorem: it suffices to maximize $R(p)$ over all feasible singles, pairs and triples. Three can be necessary in the allowed class of package types. Suppose a feasible triple contains two different transverse readings $q_i\ne q_j$ (for example opposite nonzero offsets with a third site sufficiently far away). Offer a pure normal type and a pure transverse type, each with positive weight in its one row. Any two sites either miss normal or have at most one transverse reading after including a normal type, giving zero in one sector. Fund a normal type at the third interior site and transverse types at the first two, with all shares positive. The first sector is positive by positivity of $\Phi$ and the second by the strict variance. This gives a strict gap over the best pair. Giving both types small positive weights in all missing rows preserves the gap by uniform continuity on the compact feasible families. This demonstrates sharpness for a catalogue with a single type choice at each site. It does not assert necessity for every plate or a single fixed type.

## 4. Evaluation and range

For fixed sites the coefficient uses only the free mode, obtainable from the scalar transcendental equation of Stage 1, polynomial operations and square roots. For a compact semialgebraic placement family, maxima of the continuous scores can also be evaluated by subdividing enclosing coordinate boxes, selecting one point per nonempty feasible intersection using the polynomial spacing tests, and taking limits of finite maxima. Compactness and uniform continuity suffice even for isolated packing configurations. Include the simplex in these boxes where needed. For a more general specified compact catalogue the same statement uses finite nets of that catalogue.

The sparse counts apply to the coefficient of the first power of budget. They give no universal bound on the number of bolts needed at finite stiffness, for a bond tolerance, for fixed per-site caps, or under a requirement to install a prescribed count. At finite budget use the actual work and count tests, with the interaction sign reversal of Stage 180 as a warning against extrapolation.
