# 191 — Explicit switch equations in stiffness space and on arbitrary affine sections

[Work lists and proof](190_WORK_CELLS.md) · [Layout labels](192_LAYOUT_LABELS.md)

## 1. Strict winners as a union of linear inequalities

Fix the non-stiffness inputs y and hard mask H of Stage 190. Let C,D be two nonempty compact layout classes. The following construction eliminates both unknown eigenvalues and the optimizing fields from the switch equation.

At each d choose a list $I\in\mathcal I_d(C)$. For **each** $J\in\mathcal J_d(D)$ choose one corner $b_J\in J$. One such tuple produces a matrix of rows
$$
(c_\ell,h_\ell)=a-b_J,\qquad a\in I,\quad J\in\mathcal J_d(D),
$$
where $c_\ell$ is the free work difference and $h_\ell$ is the vector of spring work differences. Keep the region
$$
P=\{w\ge0:c_\ell+h_\ell\cdot w>0\ \text{for every row}\}. \tag{191.1}
$$
Discard empty regions by linear feasibility. Denote the countable list of retained regions over all degrees and choices by $\mathcal P_{C>D}$. All row coefficients are explicit dyadic rationals. Geometry selects the tuples by the finite tests of Stage 190.

**Exact identity.** $V_C>V_D$ precisely on $\bigcup_{P\in\mathcal P_{C>D}}P$. Indeed the least lower work of the selected C list beats a particular upper trial bound for each D list. Conversely if the true inequality is strict, for all sufficiently large d the best lower list beats the best upper list. Select a maximizing lower list and a minimizing corner in each upper list. This proves (191.1) with every inequality strict. For more alternatives take D to be their union. With no feasible alternative the whole domain wins. An empty C never wins.

For identical bolts each row is simply
$$
c+h_N\frac{k_N L^2}{ET^3}+h_X\frac{k_X}{ET}+h_Y\frac{k_Y}{ET}>0.
$$
A hard row is imposed before constructing the lists, never evaluated by arithmetic with infinity. The hyperplanes delimiting individual certificates are not necessarily physical switches. The next formulas remove spurious faces and retain accumulation boundaries.

## 2. A scalar equation without an optimization variable

For each nonempty P replace its strict signs by weak ones and append the nonnegative coordinate rows. Write the resulting system as $Hw\ge b$ locally in this paragraph. Its solution set equals the relative closure of P by interpolation with any strict witness. For each independent subset S of at most m rows compute
$$
z_S=w+H_S^T(H_SH_S^T)^{-1}(b_S-H_Sw).
$$
Include $z_\varnothing=w$. Discard candidates violating any weak inequality. Set
$$
d_P(w)=\min_S |w-z_S|,\qquad
D_{C>D}(w)=\lim_{d\to\infty}\min\left(\{1\}\cup
\{d_P(w):P\in\mathcal P_{C>D}\text{ through degree }d\}\right).
$$
The nearest point of a closed polyhedron is orthogonally projected onto the affine hull of its active face: directions annihilating all active rows are locally reversible. An independent row basis therefore gives that point among the candidates, including at a nonsimple vertex. The finite formula equals distance to the closed cell. The decreasing limit is the distance to the closure of the union, capped at one. In particular no interchange of countable union and closure is needed.

Let $D_C$ denote this function for strict victory over all other labels and similarly for D. On a fixed geometry and hard mask, the exact direct switch equation is
$$
\boxed{D_C(w)^2+D_D(w)^2=0.} \tag{191.2}
$$
Every finite term uses only the coefficient lists, inverses of order at most m, comparisons and arithmetic. This is an explicit convergent expression, not an assertion that a finite number of planes suffices. It tests for arbitrarily close strict winners of both labels. For a two-class comparison, equality alone is the complement of the two open winning unions. A plateau between them has two separate borders at its intersections with $D_C=0$ and $D_D=0$. With more classes also check global participation by Stage 192.

## 3. Direct ratios for all switches on a prescribed stiffness path

Let $w=w^0+t v$ on any closed interval $[a,b]$ of admissible finite weights, with b allowed to be unbounded. Directions may have either sign. First restrict to this path, since a tangency in the ambient space need not change the winner along the path. For each tuple put $A_\ell=c_\ell+h_\ell\cdot w^0$ and $B_\ell=h_\ell\cdot v$. Reject any row with $B_\ell=0$ and $A_\ell\le0$. Otherwise compute
$$
\boxed{
L_P=\max\left(a,\max_{B_\ell>0}\frac{-A_\ell}{B_\ell}\right),\qquad
U_P=\min\left(b,\min_{B_\ell<0}\frac{-A_\ell}{B_\ell}\right).
} \tag{191.3}
$$
Empty inner extrema impose no bound. Keep $L_P<U_P$, or a finite singleton satisfying all strict signs. Endpoints are included in the winning set exactly when they pass the signs. For distances use the closed interval. Replace $d_P$ in (191.2) by
$$
\max(0,L_P-t,t-U_P)
$$
on retained intervals only. This gives every direct crossing along the path, including limits of endpoints and repeated exchanges. If a strict winner is known at $t_0$, its first loss to the right within the path is the right endpoint of the connected component of its interval union containing $t_0$, unless that component includes the terminal point. Equivalently take the supremum of right endpoints reachable by finite overlapping chains from $t_0$. Compact subintervals inside a relatively open component have finite subcovers. First loss may lead to an equality interval.

For example while varying only physical normal stiffness, each finite candidate endpoint with $h_N\ne0$ is
$$
k_N=\frac{ET^3}{L^2}
\frac{-c-h_X k_X/(ET)-h_Y k_Y/(ET)}{h_N}.
$$
For axial or transverse shear use the analogous ratio with prefactor $ET$. For common scaling the ratio is $-c/(h\cdot v)$ when $w^0=0$. These formulas use the full finite-stiffness mechanical energy. They do not freeze a weak-limit mode. At one bolt the transverse coordinate may be removed identically by Stage 178.

## 4. Geometry sections, hard endpoints and simultaneous variations

On any semialgebraic one-parameter geometry and stiffness path, restrict each finite tuple to the parameter values where its lists occur. Intersect with (191.1) and the original packing and edge rules. With the substitutions $q_i=w_i/(1+w_i)$ use the finite formula for $q_i<1$ after clearing positive factors and select the corresponding hard mask for $q_i=1$. For each degree, work on compact admissible geometry blocks as in Stage 190. Take a countable exhaustion whose interiors cover all regular material and patch inputs. The resulting finite tests give univariate polynomial signs by real elimination. Sort the real roots and retain the passing intervals and isolated points, including feasibility-only victories. Apply the distance formula of Section 3 to these pieces. This also handles a change of winner driven solely by pitch or by a moving setback.

For a joint parameter-space boundary use the same finite semialgebraic certificate pieces in $(y,q)$, across all masks. The squared distance from a query u to each nonempty piece E is the left endpoint of the univariate set of $r\ge0$ for which
$$
\exists z\in E:\quad\sum_i(z_i-u_i)^2\le r .
$$
This endpoint is obtained by the same polynomial sign and root rule whether attained or not. Use the minimum through each finite exhaustion level, capped at one, then the decreasing limit for each strict winner. The sum of the two limiting squared distances vanishes precisely on the direct switch set relative to the declared domain. This includes approaches from finite stiffness to a hard endpoint. Computing only within the hard mask answers the different question of variation constrained to that face. At packing discontinuities a direct switch can occur without equality at the boundary point. Evaluate the actual point separately.

No finite termination is claimed for testing an arbitrary limiting zero. On an arbitrary bounded query domain the capped distances from growing finite unions converge uniformly on compact subsets: they are uniformly 1-Lipschitz and decrease to a continuous capped distance (use square roots for squared distances). Uniform value convergence alone gives no rate for locating a multiple zero.
