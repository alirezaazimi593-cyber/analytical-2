# 248 — Buy stiffness and move the array together

[Displacement law](247_MOVING_OPTIMUM.md) · [Finite budgets](228_ADAPTIVE_BUDGET.md) · [All counts](242_COORDINATE_FORMULA.md)

## 1. Optimal joint expenditure at a sharp rigid optimum

Use the hypotheses for (247.3) and assume convex contingent cones, or a finite union as in Section 4 there. Let each purchased row j have positive unit price $p_j$ and expense fraction $x_j$, with $x\ge0$, $\sum x_j=1$. At total variable expenditure t the stiffness is $t x_j/p_j$. Keep any nonpurchased rows rigid. For a fixed count denote the best stress over positions and purchases by $V_{\mathrm{opt}}(t)$. With
$$
 z_j(U)=p_j r_j(U)^2,\qquad
 \mathcal B_a=\{\pi:\langle c_a\rangle_\pi\in T_a^\circ\},
$$
where $\pi$ is a probability on the hard modes at $P^a$, the formula for a convex cone is
$$
 \boxed{\lim_{t\to\infty}t[H-V_{\mathrm{opt}}(t)]
 =\min_a\max_{\pi\in\mathcal B_a}
 \left(\sum_j\sqrt{\langle z_j\rangle_\pi}\right)^2.} \tag{248.1}
$$
For several cone pieces include the piece in a and use its own polar. The mixture now has a **position balance constraint**. Omitting it would price a mechanically different problem. Normal and shear rows remain attached to the same mode. No stationarity of every individual mode is assumed.

For fixed strictly positive x, (247.3)–(247.4) give $\min_a\max_{\pi\in\mathcal B_a}\sum_j\langle z_j\rangle_\pi/x_j$. Its infimum over positive x is the adaptive coefficient. Indeed the upper bound follows from fixed purchases. On any sequence realizing the lower endpoint take converging optimal fractions with limit $x^*$. For $\epsilon>0$, set $y=(x^*+\epsilon\mathbf1/m)/(1+\epsilon)$ for m purchases. Eventually $(1+\epsilon)y$ dominates all the chosen fractions componentwise. The larger-budget fixed y design can use the same positions, so its scaled deficit is at most $1+\epsilon$ times the adaptive scaled deficit there. Take the limit then send $\epsilon$ to zero. This argument also covers exact zeros in the optimizing fractions, without asserting uniform convergence at the boundary of the simplex.

The two infima over a and x commute. For each a take the compact convex hull of $(c_a(U),z(U))$, intersect with the polar constraint in the first coordinates and project to z. This nonempty compact convex set represents exactly the balanced moments by (247.4) and finite-dimensional convexity. At most $2n+m+1$ hard modes suffice for any moment in the unprojected hull. The square-root maximization argument of Stage 238 applied to the projected set proves (248.1). For a winning a and a maximizing moment with all entries positive, an optimal prescription is
$$
 x_j=\frac{\sqrt{\langle z_j\rangle_\pi}}
 {\sum_i\sqrt{\langle z_i\rangle_\pi}},\qquad
 v\in\operatorname{argmin}_{T_a}\max_U\left(\sum_j z_j(U)/x_j-c_a(U)v\right).
$$
Use a feasible recovery of $P^a+v/t$. Inactive moment coordinates can be approached by small reserves, decreasing them only after the fixed-fraction limit is accurate for each reserve. If there are no active balanced moments the infimum coefficient is zero. No finite saturation follows from this alone. A fixed installation fee for this count replaces t by t minus that fee, leaving the coefficient unchanged.

## 2. Selecting among counts and the continuous benchmark

For the finite feasible counts assume the preceding hypotheses for the counts maximizing the rigid ceiling. Write $H_n$ for each rigid maximum and $C_n$ for (248.1) there. With $H_*=\max_n H_n$,
$$
 \max_n V_{{\mathrm{opt}},n}(t)=H_*-
 \frac{\min_{n:H_n=H_*} C_n}{t}+o(t^{-1}).
$$
This follows by excluding the finitely many strictly lower ceilings then comparing the expansions. Treat a count with no purchases and constant stress as coefficient zero. A count with strictly larger coefficient among ceiling ties eventually loses. Equal coefficients require the full test. For a prescribed relative tolerance from the bonded stress compare $\tau=(1-\epsilon)H_{\mathrm{bond}}$ with each $H_n$. A lower ceiling excludes that count. A strictly higher ceiling guarantees eventual success by fixed positive shares at a rigid optimizer. At equality test attainability at finite budget as below. The fixed packing cap prevents an automatic dense limit at positive pitch.

## 3. Exact target and finite witnesses without sharpness or strict growth

At fixed positions P allow independent nonnegative linear purchases with budget t after fees. Take normalized feasible fields with all fixed constraints and the physical free translation as a variable. Let $A_0(P,W)$ include fixed work and $b_j(P,W)$ be each squared observation per unit price. For a mixture M of at most m such fields set
$$
 a(P,M)=\langle A_0\rangle_M,\qquad d(P,M)=\max_j\langle b_j\rangle_M .
$$
For each count the least total cost to reach target $\tau$ is
$$
 c_0 n+\min_{P\in X_n}\ \sup_M
 \frac{[\tau-a(P,M)]_+}{d(P,M)} .
 \tag{248.2}
$$
Use zero for $0/0$, infinity for positive over zero. This follows by Stage 228 applied at each P, also above the ceiling by a hard trial with zero readings. The order of min and sup matters. Attainment of any finite infimum follows from a bounded budget subsequence and compactness. For no purchases compare the fixed stress directly. At the smallest affordable count recover all positions and purchases by Stage 242 with the target loss. This covers a hardware-specific target even if the compliant optimum is far from every rigid optimum.

Here is a finite **strict impossibility certificate** when there are no position-dependent fixed hard rows, the common trial set is nonempty and the works are continuous in P for each fixed field. At budget t a compact position class fails everywhere exactly when there are finitely many mixtures $M_1,\ldots,M_s$ with
$$
 \max_{P\in X_n}\min_{1\le i\le s}
 [a(P,M_i)+t\,d(P,M_i)]<\tau .
$$
For each failing P the fixed-site infimum supplies one strict witness valid on an open neighborhood. A finite subcover and compactness give the inequality. The reverse is direct. Mixtures may be taken from a countable dense feasible field family with rational probabilities by strictness, continuity and separability. The finite family is a list of adverse trials, not a discretization of the admissible modes in the equality case. With moving fixed hard rows use the invariant transport of Stage 241 locally on each neighborhood and a finite cover by smaller closed neighborhoods. The same proof works with local witnesses there, using the corresponding local reading lists.

At a fixed budget compare the best attainable stress over the frozen-position upgrade family with that over the feasible enlarged family including fees. Stage 242 gives both exactly. Requiring retention of existing positions is a closed constraint. The comparison is distinct from redesigning all centers for the larger count. Neither the finite test nor (248.1) asserts that more installed bolts always win.
