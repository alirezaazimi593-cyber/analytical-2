# 260 — What an attached pin can change in the stress and budget laws

[Local force](258_PIN_CONTACT.md) · [Junction cost](259_JUNCTION_COST.md) · [Earlier local dichotomy](54_PIN_DICHOTOMY.md)

## 1. Removing the finite-reaction assumption at many pins

Assume the constant isotropic plate laws and the local disk separation from all footprint boundaries in Stage 258. A pin is called attached here if it is approached by other gap zeros. Call a unit vector a limiting contact direction when it is a limit of normalized displacements from this pin to distinct gap zeros tending to it. Then:

* At an isolated pin the punctured pressure is locally zero and the supporting normal force is finite.
* At a pin with at least two **distinct** limiting contact directions the supporting normal force is finite and zero. Opposite directions count as distinct for this assertion.
* At a pin with a single limiting direction one must still distinguish the regular and singular branches. A finite supporting force there is zero.

For the proof first use reversible membrane-only variations to evaluate f. With these shear multipliers, hard nonnegativity differentiated along hard feasible directions gives a positive functional on nonnegative gaps vanishing at all pins, by subtracting the membrane correction. On each punctured disk this yields a positive pressure supported on the zeros. The compact scalar lift gives precisely
$$
 g\ge0,\quad g(0)=0,\quad \Delta^2 g=\nu+q
 \text{ off }0,\quad \nu\ge0,\quad g\nu=0,\quad q\in L^2,
$$
after division by $D_r$. The bending conditions give local $H^2$. These are the disk hypotheses of Stage 54 Sections 1–4. That argument uses the exterior plate only to identify the flux with a physical placement derivative. The local classification itself applies on each such disk. Infinite punctured mass forces a nonzero blow-up proportional to
$$
 |x|^{3/2}|\sin((\arg x-\arg e)/2)|^3
$$
for a single unit e. The convergence on fixed annuli is locally uniform by the strong Sobolev convergence there. Its only zero on the unit circle is e. Rescaling any sequence of zeros by its own distances therefore forces its directions to converge to e. This proves exclusion by two different directions. With finite mass the scalar point-supported remainder is nonpositive by the local sign calculation of Stage 258. Splitting off compact gap cutoffs around the finite list of pins identifies the least normal supports jointly. This argument also identifies the local coefficient when some other pin is singular, without asserting a finite global vector in that case.

Thus an interior point of a smooth pressure arc, an ordinary crossing, an area interior or a boundary point with a positive lower area fraction has zero supporting normal force. For the last case one limiting direction would confine the entire small contact set to arbitrarily narrow cones, contradicting the area fraction. Two different directions exclude the slit. Two **linearly independent** directions are required to deduce vanishing of the entire quadratic matrix from the gap expansion. These conditions have different meanings.

## 2. Transfer of the second-order estimates

Under Stage 259 use the Hilbert space $Y_B=\{Z\in Y:B[Z]<\infty\}$ with norm squared $\|Z\|_X^2+B[Z]$. Completeness follows by identifying the weighted trace limit on every compact subarc, then exhausting the arcs. The same exhaustion proves weak lower semicontinuity in X. Hard recovery with zero readings gives $\mathcal J=Q+B\ge0$ on $Y_B$. Its kernel N is finite dimensional: on N,
$$
 A[Z]+B[Z]=H G[Z],\qquad RZ=0.
$$
Hence a bounded kernel sequence has a subsequence Cauchy in the graph norm by compactness of G and coercivity of $A+|R|^2$. On the X-orthogonal complement of N in $Y_B$ the form is coercive in graph norm. Otherwise a unit graph sequence with vanishing form would have a weak limit in N orthogonal to N. Then compact G forces $A+B\to0$, a contradiction.

If $N=\{0\}$, the joint expansion (251.2) holds with this graph space and with the **actual zero entries** at attached pins. Indeed the lower bound (251.1) uses (259)'s weak inequality, and its matching trial takes the $h^2$ readings by Section 4 there. The linear right side on $Y_B$ is bounded in graph norm. For Stage 256 the only nonzero first-order normal targets are $\beta_i F_i$ on isolated pins, so the fixed lift used there is available. The affine linear solve uses its translate of $Y_B$. All zero readings at attached pins are held exactly in the upper trials. The second derivative hypotheses of Stage 250 are retained for moving layouts. The fixed-center conclusions require no Taylor estimate for a moving footprint.

This proves (251.2), (256.2) and the associated optimization results under their other hypotheses, even with D reaching a pin, an arc ending there on the finite branch, or several arcs meeting there. The same argument applies to the zero-reaction purchase problem of Stage 257 with the following refinement.

## 3. Exact reduction of expenditure on attached normal rows

Use the single-mode assumptions and notation of [Stage 257](257_INACTIVE_PURCHASES.md). Split N there (the zero-reaction purchase list, distinct from the kernel above) into A, the **attached normal** entries, and B, all remaining zero-reaction entries. Every $Z\in\mathcal Y_*$ has $R_A Z=0$ by continuity and the pressure trace constraints in Stage 259. Thus the infimum defining $T(u,v)$ is independent of $u_A$. This also holds for the zero-target cone in the strict reserve proof. Its lower estimate follows by the weak trace condition, and its upper construction requires no first-order lift at any attached site. The feasibility condition $u\in\mathcal S$ in Stage 257 still involves these entries.

For fixed $u_B$ the best expense on A is exactly
$$
 D_A(u_B)=\min_{y\ge0}
 \left\{p_A\cdot y:
 \sum_{j\in A} y_j(R_j W)^2
 \ge -Q[W]-\sum_{j\in B}u_j(R_j W)^2
 \quad\text{for all active-hard feasible }W\right\}.
$$
Include permanent constraints and take infinity if infeasible. A finite minimum is attained by compact cost sublevels. For a single attached normal coordinate this is its unit price times the supremum of the positive right side divided by its squared opening, with positive over zero infinite and $0/0=0$. For several coordinates take at most $|A|$ normalized trial fields in the mixture formula (228.1), with cost-normalized squared openings and the B work in the background. The target H may exceed the active-and-A-hard stress for a poor choice of $u_B$, in which case a hard trial with lower work gives infinity. The second coefficient is therefore
$$
 \max_{u_B\ge0,\ v}
 \{T((0,u_B),v)-C[p_B\cdot u_B+D_A(u_B)]\}
$$
over finite $D_A$. Here $T((0,u_B),v)$ denotes the same directional infimum even when $(0,u_B)$ itself is outside $\mathcal S$, evaluated equivalently at any feasible A extension. When all zero-reaction purchases are attached normal entries, their optimal bounded cost is just the least cost of preserving the hard ceiling. Omitting them is optimal to this order exactly when that cost is zero. At a threshold tie use the reserve construction in Stage 257. No such elimination applies to the shear rows merely because their patches meet pressure.
