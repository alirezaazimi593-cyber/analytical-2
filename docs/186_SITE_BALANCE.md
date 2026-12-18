# 186 — A position balance at touching pitch constraints and tied modes

[Global construction](184_ORDERED_PLACEMENT.md) · [Finite stiffness screening](185_PLACEMENT_CONFLICT.md)

Use the basic box and Euclidean spacing rules of Stage 184 and fixed **finite** spring stiffnesses, possibly zero. This local test supplements the global construction, which also allows hard rows. It applies to an independent count and to the simultaneous prefix objective (184.1).

## 1. Every allowed first-order direction is an actual straight move

At a feasible ordered array $P$ of $n$ sites let $D$ consist of velocities $v$ satisfying the inward coordinate inequalities on each touched box face and
$$
(s_i-s_j)\cdot(v_i-v_j)\ge0\quad\text{when }|s_i-s_j|=p.
$$
The exact squared distance along $P+t v$ has nonnegative quadratic coefficient. Hence every $v\in D$ is feasible for all sufficiently small positive $t$, including simultaneous equalities. Conversely every limiting feasible velocity satisfies these inequalities by differentiation. No strict inward direction is required. For a finite union of polyhedral additional constraints apply the test separately on each incident piece.

## 2. A derivative that needs no point slope of the gap

Use physical coordinates. Choose smooth disjoint interior cutoffs equal to one near each center and put $\xi=\sum_j v_j\chi_j$, $T_t=I+t\xi$. For a prefix one can omit unused centers. Transport the bending fields by $w_i^t=w_i\circ T_t^{-1}$ and leave membrane fields fixed. This is a bijection preserving the unilateral cone, supports and the normal readings at the moving bolts. All derivatives below are at zero. Put $J=D\xi$, $H_i=D^2w_i$, $d_i=\nabla w_i$ as columns,
$$
d'_i=-J^T d_i,\qquad H'_i=-J^T H_i-H_i J-\sum_a (d_i)_a D^2\xi_a .
$$
These are material derivatives evaluated at $T_t$. Write $B(H,K)=(1-\nu)H:K+\nu\,\mathrm{tr}(H)\mathrm{tr}(K)$. For a normalized active field the work derivatives are
$$
A_b'=\sum_i D_i\int_\Omega[2B(H_i,H'_i)+B(H_i,H_i)\operatorname{div}\xi],
\quad
G'=\sum_i t_i\int_\Omega[2(d_i)_X(d'_i)_X+(d_i)_X^2\operatorname{div}\xi].
$$
For the rigidly translated footprint $A_j$ the slip derivative in fixed integration coordinates is
$$
S'_j=\fint_{A_j}\left[
D(\mathbf u_1-\mathbf u_2)v_j+
\tfrac12\sum_i t_i\{H_i(v_j-\xi)-J^T d_i\}\right].
$$
Indeed $T_t^{-1}(z+t v_j)=z+t(v_j-\xi(z))+O(t^2)$ and the gradient transforms by the inverse transpose. Footprints may overlap. The cutoffs need only separate the centers. The formula follows for Sobolev fields by smooth approximation since the first difference quotients of translated or smoothly transported $H^1$ functions into local $L^2$ are uniformly bounded by the $H^1$ norm (integrate the derivatives along the paths and use bounded Jacobians).

Define the vector $c(W)$ by its linear action
$$
c(W)\cdot v=A_b'+2\sum_j F_j\cdot S'_j-\lambda G',\qquad
F_j=(k_{jX}\bar S_{jX},k_{jY}\bar S_{jY}).
$$
Membrane energy is unchanged. Normal stiffness enters through the actual winning fields and stress. Its explicit spring derivative vanishes because the change of coordinates carries each point. No derivative of a point evaluation of $\nabla g$ is taken.

For the independent stress the right derivative is $\min_W c(W)\cdot v$ over all normalized winners. The upper estimate follows by transporting any winner and dividing by transported geometric work. For the reverse, pull moving normalized winners back to the original cone. Bounded work and Korn coercivity in fixed gauges give weak compactness. Fix the free relative translation by its minimizing weighted mean if any transverse weight is positive and otherwise set it to zero. Compact geometric work and convergent readings give a limiting winner by the upper trial and lower semicontinuity. Equality of the limiting quadratic elastic energies gives strong convergence. The transported difference quotients above converge along such strongly convergent sequences by their uniform bounds. Subtract the original quotient on the pulled-back trial to obtain the reverse estimate. This also gives compactness of the active derivative vectors.

## 3. A finite balance and a constructive improvement

For the prefix objective keep only counts attaining the worst ratio at the candidate. Use their active vectors divided by $\Lambda_k$, padded by zeros at unused centers. For an independent count use the unscaled vectors. Call the resulting compact set $C$. The right derivative of the objective is $\min_{c\in C}c\cdot v$ by the finite minimum rule. At a local maximizer,
$$
\boxed{\exists\,m\le2n+1,\quad \theta_i\ge0,\quad\sum_i\theta_i=1,\quad
\sum_{i=1}^m\theta_i c_i\in D^\circ,\quad c_i\in C,}
$$
where $D^\circ=\{q:q\cdot v\le0\ \forall v\in D\}$. In particular the average vanishes at an interior optimum. At a boundary it is a nonnegative combination of the **outward** face normals and the negatives of the active pitch gradients by the finite linear inequality alternative.

To prove and use the test, take a closest pair $c_0,q_0$ between the compact convex hull of $C$ and the closed cone $D^\circ$. If disjoint, the projection inequalities give $v=c_0-q_0\in D$, $q_0\cdot v=0$ and $\min_C c\cdot v\ge |v|^2>0$. Thus a short straight move strictly improves every controlling mode in the derivative test. Otherwise Carathéodory's theorem gives the displayed finite balance. Satisfaction is necessary only. Use Stage 184 for global comparisons.
