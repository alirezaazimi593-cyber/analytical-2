# Stage 175 — How much bolt stiffness is useful for buckling? Upgrade or add?

[One-bolt sheet compliance](172_SHEET_STIFFNESS.md) · [Full array model](166_TWO_TO_MANY.md) · [Count and placement](168_MINIMUM_COUNT.md) · [Earlier two-mode allocation](47_JOINT_STIFFNESS_DUAL.md)

## 1. Exact saturation of a chosen bolt in its actual array

Use arbitrary supported rectangles of the project and a fixed admissible layout. Include contact, all existing hard rows and all existing finite springs in the base physical work $A$. Retain both membranes and the free relative transverse constant as a variable if it can be activated. Only fix common rigid translation. Let $T W$ collect **all readings to be stiffened**. For example one bolt has point opening and both mean slips. A new bolt starts with zero physical stiffness at a feasible new site. Upgrading a single component is allowed. For a positive definite increment pattern $D$ on the selected coordinates write $b(W)=(TW)^T D(TW)$. Omit unchanged rows from the pattern. With twice energy and $G=1$ set
$$
\lambda(t)=\min_W(A[W]+t b(W)),\qquad
\lambda_0=\lambda(0),\qquad H=\min_{TW=0}A[W].
$$
All minima use feasible normalized fields. The result concerns normal and shear jointly at the same field. A series stiffness already containing plate compliance would double count deformation here.

The curve is continuous, concave and nondecreasing, with limit $H$ by coercivity, compactness and testing hard fields. If a transverse constant is unrestrained at $t=0$, use a representative minimizing $b$ within that translation orbit when needed. Define the **useful fraction of the available stress gain** as $(\lambda(t)-\lambda_0)/(H-\lambda_0)$ when the denominator is positive. If $H=\lambda_0$, every upgrade on this pattern is ineffective for this critical stress.

For any target $\lambda_0<\tau\le H$,
$$
\boxed{t_{\rm req}(\tau)=
\sup_{\substack{W\ {\rm feasible},\,G=1\\ b(W)>0}}
\frac{[\tau-A[W]]_+}{b(W)}.} \tag{175.1}
$$
Take zero if $\tau\le\lambda_0$ and infinity if $\tau>H$. At $\tau=H$ a finite answer is **exact plateau onset**. An infinite answer means no finite exact plateau. For any smaller target the answer is finite. Necessity and sufficiency follow by imposing the work inequality on every field; zero readings already satisfy it. For $0<r<1$ choose $\tau=\lambda_0+r(H-\lambda_0)$ to get the fraction of gain, or $\tau=rH$ for a fraction of total hard stress. These conventions can give very different thresholds. If using the fully bonded member as target take $\tau=r\lambda_B$ from Stage 167; even the hard **one-bolt** result may be insufficient.

The supremum is an analytical series of increasing finite maxima. Use the dense polynomial fields of Stage 168 with only the **base** hard constraints, normalize by $\sqrt G$, and enumerate rational coefficients in the feasible gap parameterization and the free membrane basis after solving hard linear equalities. Include the free transverse constant when relevant. Each strict violation on $b>0$ persists under approximation. Values of $H$ use the extra hard rows in the same two-sided hierarchy. There is no finite termination claim at a threshold equality. In particular singular point reactions do not have to be replaced by a guessed finite normal cap.

## 2. How one extra bolt can outperform unlimited stiffening

Let $H_U$ be the hard ceiling for stiffening the selected existing bolt(s). Let $s$ range over the closed clearance rectangle with all inter-center distances from retained bolts at least the specified pitch, including any additional footprint rules. Use the hardware pattern $D_A$ for an added bolt, defining $\lambda_A(s,t)$ and $H_A(s)$ by Section 1. Set
$$
H_A^*=\max_s H_A(s),\qquad
t_A^*(\tau)=\min_s t_{{\rm req},s}(\tau).
$$
If there is no feasible site the new option is unavailable. Otherwise the first maximum exists by Stage 168. The second minimum exists in extended values since its sublevel sets $\{s:\lambda_A(s,t)\ge\tau\}$ are closed for every finite $t$. Evaluate it by the least $t$ for which the maximum finite-stiffness stress reaches $\tau$ using Stage 168, or by nested polynomial violation tests. These choices allow moving only the new bolt.

* Some **finite** addition beats every upgrade including its hard ceiling exactly when $H_A^*>H_U$. Necessity follows from the hard upper bound. For sufficiency take a maximizing site and use convergence to its hard limit.
* For a specified target above $H_U$, upgrading is impossible. For $\tau<H_A^*$ an addition suffices at finite scale. Equality at a ceiling requires (175.1).
* For a cost comparison specify increasing costs $C_U(t),C_A(t)$ including any fixed installation price. For continuous costs the minimum expenditures are $C_U(t_{\rm req,U})$ and $C_A(t_A^*)$ on the feasible branches. Infeasible finite designs are assigned infinite expenditure. Equal nominal spring constants alone do not determine purchase or installation cost.

The gain from adding a bolt can be **exactly zero** even before stiffness saturation. Under positive added stiffness, Stage 166's equality test requires an old winning field with all its added readings zero. This must use a common old mode and a compatible transverse translation.

## 3. Infinitesimal comparison at ties

For $t>0$, let $E_t$ be the normalized winning set. Direct comparison of old and new winners and subsequential compactness give
$$
\lambda'_+(t)=\min_{E_t} b(W),\qquad
\lambda'_-(t)=\max_{E_t} b(W).
$$
At zero the right derivative takes the minimum over the old winners, including free translation choices. To verify this when a relative constant first becomes active, minimize $b$ over it first. This is a fixed scalar weighted least-squares elimination, leaving a continuous quadratic form on the old representatives. For the remaining cases the base norm already controls that constant or it can be removed. These formulas give a lower and upper marginal return at a mode switch. In particular $\lambda'_+(t)=0$ if and only if $\lambda(t)=H$ for finite $t$ by concavity and the upper limit. This is a statement about **stress**, independent of whether the measured static force has plateaued.

For a new diagonal bolt the derivative at a fixed site when the old array controls transverse translation is the minimum over old normalized winners of
$$
D_Ng(s)^2+D_X\overline S_X(s)^2+D_Y\overline S_Y(s)^2 .
$$
For a single old active transverse bolt its actual transverse slip is zero, so the last term at the new site is the squared difference of the two transverse readings in any common representative. For a first transverse bolt with no old restraint it vanishes after translation. This term is easily missed by repeating a one-bolt condensation independently.

## 4. Joint allocation with a finite certificate

For $m$ candidate increments define $b_i\ge0$ as the squared physical reading per unit cost (or a fixed positive semidefinite package of readings per cost). Free relative transverse translation is allowed, including when its first restraints are funded by the allocation. For a finite budget $B>0$ allocate $x_i\ge0$, $\sum x_i=B$. Then
$$
\boxed{
\max_x\min_W\{A[W]+\sum_i x_i b_i(W)\}
=
\min_{\substack{p_j\ge0,\ \sum p_j=1\\ W_j\ {\rm feasible},\,G=1,\ j\le m}}
\left\{\sum_jp_j A[W_j]+B\max_i\sum_jp_j b_i(W_j)\right\}.} \tag{175.2}
$$
An optimal certificate uses at most $m$ actual winners at a single optimal allocation, regardless of the dimension of the bending space. These weights certify a design. They do not mix physical forces from different modes.

To justify a common compact set of active reading vectors even on the boundary of the budget simplex, use a bonded trial to bound the optimal stress uniformly. If the base leaves the relative translation $z$ free, normalize the other representatives by their means. Their norms are uniformly bounded at minimizers by the elastic part of the base work. Each package dependent on $z$ has the form $a_i(z-z_i(W))^2+r_i(W)$ with fixed $a_i>0$ and a bounded linear reading $z_i$ of those representatives. Positive semidefiniteness makes the other packages independent of $z$. For any allocation an optimal $z$ is a weighted mean of the $z_i$ with weights $x_i a_i$, or zero if every weight vanishes. Thus imposing one sufficiently large fixed bound on $|z|$ preserves all values on the simplex. Use the compact active sets with this bound: convergent allocations and weakly convergent optimal fields give equality of the limiting energy norms by comparison and continuity of all finite readings, hence strong subsequential convergence. This step does not minimize each package over a separate translation.

For any mixture the right expression is an upper bound by averaging and maximizing the resulting linear function on the simplex. Conversely at a maximizing allocation $x^*$ the directional derivative along $y-x^*$ is the minimum over its compact active set of $(y-x^*)\cdot b(W)$ by the comparison above. It is nonpositive for every $y$ in the simplex. By finite-dimensional convex separation (or bilinear minimax on the simplex and the compact convex hull of active reading vectors), there exists a convex combination $\bar b$ of active vectors satisfying $(y-x^*)\cdot\bar b\le0$ for all such $y$. Only the projection onto the $(m-1)$-dimensional zero-sum hyperplane matters. Carathéodory reduction on that projection retains at most $m$ active vectors with the same inequalities. Since each is a winner at $x^*$, averaging their works gives equality in (175.2). Equivalently all funded coordinates share the greatest averaged return, and unfunded coordinates have no larger one.

For two packages this reduces to at most two witnesses for the choice between strengthening and adding at a given site. If a mixed design is feasible, an optimum can lie strictly between the two pure options. For a variable new site optimize this fixed-site theorem **after** evaluating each layout; the site and mode extrema have not been interchanged. A fixed installation charge is a separate discrete choice. Stage 168 supplies the polynomial placement limits for that outer choice.
