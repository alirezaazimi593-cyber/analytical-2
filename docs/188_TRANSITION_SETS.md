# 188 — Extracting the transition sets without assuming smooth branches

[Map](187_DIMENSIONLESS_ATLAS.md) · [Mechanical examples](189_WEAK_PHASES.md)

A continuous motion of the best centers, an equality with no change of winner, a jump to a different pattern and disappearance of feasible layouts are distinct events. The following tests give sets in the full parameter space or on any chosen semialgebraic parameter slice. Use the relative topology of that slice. A transition on a slice can be absent on another slice.

## 1. Geometry and continuity

Encode stiffness by $q=k/(1+k)$ with $q=1$ at infinity, using dimensionless k here. For fixed count the field value is continuous on the admissible parameter-layout graph. To see this, transport the transverse coordinate to the unit interval. In a neighborhood of any admissible input, bending and gauged membrane coercivity are uniform. A bounded-energy trial is available from the all-hard problem by Stage 168 with continuous polynomial corrections. Bounded normalized winners have weakly convergent subsequences, strong bending convergence in $H^1$ and uniform gap convergence. The moving positive-area averages pass to the limit, and penalties diverging to infinity force the limiting readings to zero. For the relative transverse constant use the following detail. If any weight persists or diverges it bounds the constant on energy sublevels. If all vanish, choose the optimal shift between the extreme negative readings, also bounded. These facts give the lower inequality.

For the upper inequality approximate a limiting winner by Stage 168 polynomials with every limiting hard row enforced. Transport their hard normal factors with the sites and correct every limiting hard shear row exactly using the locally full-rank membrane right inverse, even if those rows have only large finite stiffness nearby. All other terms converge. Taking the approximation error down proves the upper inequality. The supports, positive patch dimensions and row independence of that stage are retained.

For any finite list of semialgebraic layout families with compact fibers, apply [Hardt's semialgebraic triviality theorem](https://doi.org/10.2307/2374240) to the projections onto parameter space and refine their partitions simultaneously. On each resulting piece every selected family is empty throughout or has a continuous trivialization with a fixed compact fiber. On that piece each nonempty class optimum is continuous by maximization on that fixed compact fiber. This argument uses semialgebraicity of **geometry only**. It makes no assertion that the continuum stress is semialgebraic. One can also use a countable cover by compact parameter boxes away from degenerate material and patch data. No continuity of a packing optimum through a loss of feasible components is presumed.

## 2. Counting and comparing layout classes

Use the full design universe at a fixed count or the disjoint union of counts through n. Let C and D be compact competing families, possibly different counts. For disjoint exhaustive alternatives a strict winner on the common feasibility domain is determined by
$$
W_C=\bigcup_d\{l_d(C)>u_d(D)\},\qquad
W_D=\bigcup_d\{l_d(D)>u_d(C)\}.
$$
Indeed strict gaps separate at a finite level by (187.1). With more competitors replace the right side of the inequality by the maximum of all other nonempty upper bounds. Add parameters with only the winning class feasible. The exact direct switch set is
$$
\boxed{\mathcal B_{CD}=\overline{W_C}\cap\overline{W_D}.} \tag{188.1}
$$
This requires arbitrarily close strict winners of both types. On a common continuity piece, using closures relative to it, both values must tie for first place there. On geometry interfaces evaluate feasibility and (187.1) anew. For a tie zone of positive width its two borders are obtained separately from $\overline{W_C}\cap T$ and $\overline{W_D}\cap T$, where T denotes joint global equality. Persistent ties are not counted as direct switches. The strict test against the complement gives the analogous exact count regions. Ties with a third, better alternative are excluded by the global comparison.

Each closure in (188.1) uses only a countable test. For every integer $m\ge1$ there must be a parameter within $1/m$ satisfying a finite-level certificate for some d. For fixed m and d this is real polynomial quantification, including feasibility. Taking the union over degrees **before** closing avoids relying on a sign change of a finite-order surrogate. No crossing transversality is needed.

## 3. Detecting competing positions without naming patterns in advance

For identical bolts quotient out permutations, using permutation-invariant sets (finite unions of permuted boxes suffice). If a physical symmetry is also to be identified, use it only where the actual supports, edge rules and hardware preserve it. For a compact family C,
$$
O_{\rm all}\cap C\ne\varnothing
\quad\Longleftrightarrow\quad
C\ne\varnothing\ \text{and}\ \forall d:\ u_d(C)\ge l_d({\rm all}).
$$
For a relatively open layout window U, **all** winners lie in U exactly when the closed complement is empty or some $l_d({\rm all})>u_d({\rm all}\setminus U)$. Call this set of parameters $W(U)$. Use rational open boxes and finite unions in the normalized coordinate space, with count labels. For two windows U,V with disjoint closures the set
$$
\overline{W(U)}\cap\overline{W(V)}
$$
detects an abrupt exchange between separated groups of global winners. The union over these countably many window pairs captures every exchange in which the two limiting compact winner sets are disjoint: disjoint compact sets admit such separating neighborhoods, and subsequences converging in Hausdorff distance eventually lie inside the corresponding windows. Conversely compactness locally in parameter space gives subsequential compact limiting sets inside the two disjoint closures. On continuity pieces both groups consist of optimal layouts at the transition by continuity and closed feasibility. If some winners persist on both sides, track participation of individual windows by the compact-family intersection test instead. This distinguishes moving coordinates from an exchange of separated sets.

## 4. Changes in the active edge and pitch constraints

Write every geometric inequality as $h_j(\theta,s)\ge0$, using squared pitch and signed box clearances. For a specified active index set I define compact families
$$
C_{I,m}=\{s\in P_k:h_i=0\ (i\in I),\ h_j\ge1/m\ (j\notin I)\}.
$$
The exact occurrence region for this active set among winners is
$$
R_I=\bigcup_{m\ge1}\bigcap_{d\ge d_0}
\{\theta:C_{I,m}\ne\varnothing,\ u_d(C_{I,m})\ge l_d({\rm all})\}. \tag{188.2}
$$
Use any sufficiently large starting degree at each parameter, or allow initial infinite upper values. Positive slack at the finitely many remaining inequalities proves the union assertion. The boundary is $\overline{R_I}\cap\overline{R_I^c}$ relative to the feasible domain. This identifies even a continuous slide into an edge or spacing constraint. Pure active-set regions are obtained by subtracting the other occurrence regions. The same construction with unions over label permutations yields unlabelled patterns.

For clarity, closures of (188.2) require the **same** nearby parameter and margin m for all degrees. One analytical implementation on a compact parameter subset of a common geometry piece for fixed m uses continuity of $V_{\rm all}-V_{C_{I,m}}$. Its minimum on any nonempty compact subbox of that piece is the infimum on a countable dense subset. A zero minimum is an exact occurrence. Cover the piece by countably many compact semialgebraic subsets inside a requested open ball (use a cell decomposition and closed boxes in cell coordinates). This evaluates intersection with that ball. For general Boolean complements one can retain the displayed ordered parameter quantifiers. Interchanging the closure with an infinite intersection or certifying a tie by rounded stresses would be unjustified.

Equations (187.1), (188.1) and (188.2) give a set-valued analytical map. They do not imply a finite list of smooth boundaries. Stage 189 gives explicit stiffness and pitch sections and a positive-stiffness exclusion band.

## 5. A certified region in stiffness space from a single comparison

For fixed geometry and fixed layout classes take finite stiffness vectors $w,w'$ with the same positive coordinates and the same zero rows. Let $m=\min(1,\min_i w'_i/w_i)$ and $M=\max(1,\max_i w'_i/w_i)$ on positive rows. With the common unbolted stress $\lambda_0$, every admissible unit field has nonnegative excess base energy $A-\lambda_0$. Comparing each spring term, minimizing over fields, then maximizing over the same layouts gives
$$
m(V_C(w)-\lambda_0)\le V_C(w')-\lambda_0
\le M(V_C(w)-\lambda_0).
$$
Therefore a winner C cannot be displaced by D anywhere satisfying
$$
m(l_d(C;w)-\lambda_0)>M(u_d(D;w)-\lambda_0).
$$
For positive gains and strict certified ordering this excludes a log-stiffness cube of radius strictly less than
$\tfrac12\log[(l_d(C;w)-\lambda_0)/(u_d(D;w)-\lambda_0)]$
from their transition set. For a common multiplier the full log ratio is allowed as the strict radius since only one of m and M departs from one. This works at arbitrary positive intensity with normal and both shear channels. It does not extend across a change in the feasible geometry or activation of an absent row.
