# 190 — Eliminate the unknown stresses from layout comparisons

[Inputs](187_DIMENSIONLESS_ATLAS.md) · [Strain and polynomial spaces](168_MINIMUM_COUNT.md) · [Explicit boundaries](191_SWITCH_FORMULAS.md) · [Coordinates and active constraints](192_LAYOUT_LABELS.md)

## 1. What the coefficients contain

Use the normalized geometry of Stage 187, including the two patch half-sizes, four strictly positive center setbacks keeping the patches interior and the positive minimum center distance. Denote all non-stiffness inputs by y. The contact inequality holds on the entire plate. Take a fixed mask H of infinite stiffness channels and list the remaining finite stiffnesses as $w\in[0,\infty)^m$. For identical fasteners $m\le3$. Zero is allowed. In each count and layout P use the same list of controls. Positive known multipliers can be included in the readings. A common longer vector with absent entries set to zero work also handles different finite lists.

For a field with $G_*=1$ let
$$
z=(A,R_1,\ldots,R_m),\quad v=(1,w),\qquad
v\cdot z=A+\sum_i w_i R_i.
$$
Here A is the free bending plus membrane energy of (178.2). With no hard rows and identical hardware,
$$
(R_1,R_2,R_3)=
\left(\sum_j g(s_j)^2,\ \sum_j S_{jX}^2,\
\frac1k\sum_{i<j}(S_{iY}-S_{jY})^2\right).
$$
Use fixed individual transverse gauges before forming the differences. The third entry is zero at one site and includes every pair at higher counts. A hard channel imposes zero on that reading group. For independently varied transverse weights instead retain the scalar shift explicitly and take the individual squared shifted slips as entries. One may restrict the shift to the interval between the extreme negative unshifted readings: this preserves a minimizer for every nonnegative weight vector and any consistent hard rows. For no transverse readings fix the shift to zero. Use the same convention in both finite spaces. These are polynomial conditions with finite alternatives.

The aim is a list of constant affine comparisons for **all** finite w at each y and H. Using only upper trial fields to compare two minimized stresses could give the wrong sign. We use two different lists. Their entries will be rational box corners, independent of w. The existence tests that select lists depend on geometry.

## 2. Two finite sets of attainable work vectors

At level d use the following sets for each layout, with a positive integer cutoff M on A.

* $Z^+_{d,M}$ uses the upper polynomial fields of Stage 168, Section 3, with $G_*=1$, $A\le M$, all hard rows and the nonnegative Bernstein gap times the pinned factors. The full membrane variables are retained.
* $Z^-_{d,M}$ uses the lower strain space of Stage 168, Section 4, with the same hard conditions, $A\le M$, and the **inequality**
$$
G_d+\eta_d A\ge1. \tag{190.1}
$$
Here $G_d$ is the geometric work of the cell means of the longitudinal slopes. Use the Stage 168 value of $\eta_d$ in normalized units ($t_i=r_i$, $D_i=r_i^3/[12(1-\nu^2)]$). For every true field $G_*-G_d\le\eta_d A$ by the cell estimate, which only needs bending. No stiffness appears in (190.1).

For finite representation of the second set, project strains onto the Riesz span of all readings, cell means and test rows. Include one scalar $s\ge0$ for the squared energy norm of the orthogonal remainder. Add s to the projected A in **both** the cutoff and (190.1). This is exact because the strain space is infinite dimensional and all retained rows are finite in number, so any such remainder norm is realizable. Discarding this slack could remove true fields. The transverse scalar is separate. Gram entries are the piecewise polynomial integrals of Stage 168. Thus both membership tests use only finite real polynomial quantifiers, after clearing positive denominators and splitting the orders of moving endpoints.

Use a closed bounded geometry block inside the admissible material and patch ranges, with positive lower pitch. The following two bounds can be obtained without knowing the answer.

1. Choose M so that every layout in the block has an **all-hard** upper trial of work strictly below M at a common polynomial degree. Existence follows by compactness, the hard normal factors and the local membrane right inverses of Stage 168. Search integer pairs (degree,M) by the universal layout and existential polynomial test. A nonzero common bending polynomial and corrected membranes suffice. All true finite or hard minima then have $A<M$.
2. The readings of the relaxed spaces on $A\le M$ are uniformly bounded by the Stage 31 and 168 bounded row representations, including the reconstructed transverse constant in its prescribed interval. The same bounds apply to true polynomials. For each d choose an integer box size $J_d>M$ covering both sets in $[0,J_d]^{m+1}$ by a finite quantified test. Increasing $J_d$ does not change the error estimate. Work on an exhaustion by blocks if the input domain is unbounded or approaches a degenerate geometry.

The strict slack in M allows polynomial approximation even at an all-hard optimum. These arguments use the independence of translated common patches established in Stage 166.

## 3. Corner lists and convergence

Subdivide the work box into closed cubes of side $2^{-d}$. At P collect the **lower** corners of every cube meeting $Z^-_{d,M}$ into $I_d(P)$, and the **upper** corners of every cube meeting $Z^+_{d,M}$ into $J_d^+(P)$. Start at or above the common trial degree. Keep all cells at a shared face. Since $v\ge0$ coordinatewise,
$$
\min_{a\in I_d(P)} v\cdot a\ \le\ \lambda_y(P,w)\
\le\ \min_{b\in J_d^+(P)}v\cdot b . \tag{190.2}
$$
Each rounding costs at most $2^{-d}(1+\sum w_i)$. In particular the half-spaces below are not based on a weak-spring expansion.

For a fixed P and w the lower value tends to the true minimum. To prove the missing inequality choose fields realizing the selected lower cells along a liminf subsequence. Lift any slack to actual relaxed strains. Bounded free work yields a weak limit. All fixed compatibility and contact tests survive. The dyadic tent estimate of Stage 168 gives convergence of $G_d$ to the geometric work of the limit. Thus (190.1) gives $G_*\ge1$. All finite readings pass to the limit and hard rows persist. Lower semicontinuity and scaling down to unit geometric work prove the claim. This proof only uses pointwise convergence for the lower list.

The upper values converge uniformly over P at fixed y,w. Here is a cutoff detail. At each layout choose a polynomial trial within any prescribed positive tolerance of the true minimum with $A<M$, using a smaller tolerance than the uniform all-hard slack. Transport its factors and correct its hard shear rows at nearby layouts. The strict slack persists, the quotient and true value are continuous, and the trial can be normalized continuously. A finite subcover and degree elevation prove the uniform bound before rounding. This argument also covers an isolated packing layout.

## 4. Geometry selects a finite menu of affine comparisons

For a nonempty compact family C (a single count, a compact window, or a finite union over counts), form the finite collections
$$
\mathcal I_d(C)=\{I_d(P):P\in C\},\qquad
\mathcal J_d(C)=\{J_d^+(P):P\in C\}.
$$
There are finitely many subsets of the finite corner set. Test occurrence of a proposed list by existence of a layout, membership for each included cell and nonmembership for each excluded cell. For semialgebraic C these tests depend on y alone. They work even when the winning layouts cannot be approximated by rational sites. No meshing of the centers is involved.

The maximum over lower lists of their least affine work tends to the optimal class stress $V_C$ by testing a true optimizer. The analogous upper expression tends to it by uniform upper convergence. At every d these bracket $V_C$. Individual lists need not be nested. Only finite subset enumeration, polynomial sign tests and rational corners remain. The number of subsets can be very large. This is a constructive analytical representation, not a complexity bound.
