# Stage 63 — Finite continuous upper and lower evaluations for a single refinement index

[Strains](31_STRAIN_CERTIFICATES.md) · [Grid and tents](33_CRITICAL_FIELD_COORDINATES.md) · [Outputs](64_SINGLE_INDEX.md) · [Checks](../verification/single63_65.py)

## 1. Target and inputs

Here a *finite level* means a prescribed finite number of arithmetic operations, absolute values and nonnegative square roots. The index and the sufficient geometric grid are integers. No numerical rank decision, feasibility test, contact-set guess, continuum integral or test of equality between unknown real values occurs at a level. The exact answers in Stage 64 still require passage along one sequence of such levels. This is not a finite closed solution.

Keep arbitrary rectangular data and positive footprint clearance as in Stage 33. Use full bending and membrane work $A$ with finite normal and axial shear contributions and the hard rows imposed if specified. Both shear components enter the kinematics. Relative transverse translation cancels the transverse row. Work on the membrane quotient. Use the fixed weighted slope coordinates $C$, upper stress $U$, and residual $R=G-\|C\cdot\|^2$ of Stage 33. Use a sufficiently fine fixed grid so $Ue\le1/2$. The same grid works over all sites and stiffnesses of this plate.

For $s$ in the site box, $0\le\tau\le U$, and $\theta$ in the closed unit ball define
$$
F(s,\tau,\theta)=\max_{W\ {\rm feasible}}\{2\sqrt{\tau}\,\theta^TCW-A[W]+\tau R[W]\}.
$$
The linear term is bounded, $A-\tau R\ge A/2$, and the feasible set is a closed convex cone. The unique projection and support are continuous in these parameters. For example, take any converging sequence of data with fixed hard/finite flags. Bounded maximizing fields have weakly convergent subsequences with strong lower-order convergence. The limiting inequalities and hard observations pass by compactness and continuity of the moving rows. Each feasible field at the limit is approximable by continuous polynomial trials of Stage 24 evaluated at neighboring sites. This proves both inequalities for the values and convergence of energy norms. Write $\lambda(s)$ for the first stress. Maximizing along positive rays yields
$$
\max_{\|\theta\|\le1} F=\sup_{W\ne0}\frac{\tau\|CW\|^2}{A[W]-\tau R[W]},
$$
with feasible fields on the right. This maximum is one at $\tau=\lambda$, at most one below and strictly greater above. At equality the active directions are exactly $CW/\|CW\|$ for critical rays.

The construction uses finite dual witnesses in the spirit of [Strong Duality in Infinite Convex Optimization](https://doi.org/10.1007/s00245-026-10385-4) and [primal-dual error identities for Signorini problems](https://aam.uni-freiburg.de/agba/prof/preprints/BaGuKa24-pre.pdf). Neither another contact operator's regularity nor infinite-dimensional attainment of a pressure multiplier is assumed.

## 2. Lower witnesses and upper stress

Use a nested list of the continuous feasible polynomial trials $Y_i(s)$ of Stage 24, including zero and all amplitudes from a dense rational enumeration. All polynomial products are evaluated by the monomial rule of Stage 61. At level $j$ take the maximum of the first $j$ support scores, including zero, as $F_j^-$. The upper stress is
$$
u_j(s)=U-\max_{i\le j}\frac{[U G[Y_i]-A[Y_i]]_+}{1+G[Y_i]} .
$$
These converge monotonically to $F$ and $\lambda$ by density and the scaling argument of Stage 61. The trial list should be ordered to contain a nonzero common field early. No speed of convergence of this enumeration is assumed.

## 3. Upper witnesses without active-set or rank tests

Relax to independent strains $Z$ of Stage 31 with local squared norm $\mathcal E$. The operators $C$ and the bolt observations are the explicit rows in that stage. Represent $R$ on compatible fields by the weighted tent details of Stage 33. For a finite number $m$ of complete pairs of refinements set
$$
B_m=(1-\tau e_m)\mathcal E-\tau R_m+\sum_{\rm finite} k_i b_i^2,\qquad e_m=4^{-m}e.
$$
Here $R_m$ is the sum of squared tent rows up to that level. On **independent** strains $R_m+e_m\mathcal E\le e\mathcal E$, so $B_m\ge\mathcal E/2$. On actual fields $B_m\le A-\tau R$. Put into a row list $E_m$ the hard equalities and increasing finite prefixes of the polynomial compatibility identities (A31.4). In $D_m$ put increasing finite dyadic samples of gap, with sign $D_m Z\ge0$. At each fixed $m$ include an arbitrary finite prefix of rational vectors $v$ and componentwise nonnegative rational vectors $w$ of the corresponding sizes. For each pair form
$$
b=\sqrt{\tau}\,\theta^TC+v^T E_m+w^T D_m,\qquad T_{m,v,w}=b B_m^{-1}b^* .
$$
For feasible fields the two extra terms together are nonnegative. Completing the square gives $F\le T_{m,v,w}$. At level $j$ take the minimum over $m\le j$ and the first $j$ multiplier pairs for each $m$, including zero. Denote it by $F_j^+$. These are finite rectangular lists at each index, not inner infinite sums.

**Evaluation.** Start in the metric $(1-\tau e_m)\mathcal E$. All needed Gram products are those of piecewise polynomial rows in this local inverse metric. For example each overlap of two interval pieces uses left endpoint $\max(a,c)$ and right endpoint $\max(\max(a,c),\min(b,d))$. Repeated use with the monomial rule avoids sorting by an unknown equality. A rank-one term $\gamma h^2$ added to the metric updates every pair by
$$
P'(a,b)=P(a,b)-\frac{\gamma P(a,h)P(h,b)}{1+\gamma P(h,h)} .
$$
Use the positive finite rows followed by the negative tent rows, coefficient $-\tau$ each. Every intermediate metric is positive since deleting any negative terms leaves a form at least as large as the final one. Each denominator is therefore strictly positive, even with repeated or dependent rows. In an interval extension one may use the explicit lower bound $1/2$ for a negative update: before that update the metric is at least $(1-\tau e_m)\mathcal E$ minus already used tents, and the total remaining negative form is at most half the current metric. Indeed if $D$ is the initial metric including finite rows and $P,N$ denote the magnitudes already used and still to come, $P+N\le D/2$ follows from the tent bound. Thus $N\le(D-P)/2$. Positive updates have denominator at least one.

**Convergence.** For fixed $m$ the supremum of the relaxed objective over $E_m Z=0,D_m Z\ge0$ equals the infimum of $T_{m,v,w}$. One proof is to restrict to the finite span of the row representers in the $B_m$ metric, since perpendicular components cost energy only. At the nearest-point projection the residual is in the polyhedral normal cone, generated by equality rows and negative active inequality rows. Thus real multipliers with the displayed signs give equality. Rational vectors approximate them by continuity. There is no required uniform bound on the multipliers and no need to identify the active rows. As $m$ grows these relaxed suprema tend to $F$: bounded projected strains have weak limit points satisfying every compatibility equality and all gap inequalities. The tent tail is uniformly $O(4^{-l})$ beyond any fixed $l$ on bounded sets. The limiting residual is therefore the actual residual, and weak lower semicontinuity of the remaining positive terms supplies the upper inequality. Stage 31 recovers compatible fields with the prescribed supports. This proves $F_j^+\downarrow F$ by first fixing any sufficient **finite witness** and observing that it remains in every later list.

## 4. A continuous lower stress at each level

A direction net can use all points on a dyadic mesh of $[-1,1]^d$ projected to the ball by $z/\max(1,\|z\|)$, with covering radius $h_j=\sqrt d\,2^{1-j}$ or smaller. Here $d$ is the number of grid coordinates. Put $K=\max_i t_i/D_i$, $D=2U K L^2/[9(1-\nu^2)]$. The longitudinal mean-zero inequality gives $\|CW\|^2\le K L^2\mathcal E/[9(1-\nu^2)]$ on compatible fields. Consequently $\sqrt F$ is a support function Lipschitz in $\theta$ with constant $\sqrt D$ and bounded by $\sqrt D$ on the ball. Thus $F$ is $2D$-Lipschitz there. Set
$$
M_j(s)=2D h_j+\max_{\theta\ {\rm in\ net}} F_j^+(s,u_j(s),\theta),\qquad
l_j(s)=\max_{a\le j}\frac{u_a(s)}{\max(1,M_a(s))}.
$$
For $\tau=u_j\ge\lambda$ and $M\ge1$ bounding the exact maximum, $\tau\|CW\|^2\le M(A-\tau R)$ implies $\tau G\le M A$ on every feasible field. Hence
$$
l_j\le\lambda\le u_j .
$$
All finite expressions are continuous on a fixed data box with the same grid, positive material and size bounds, fixed finite/hard flags and clearance. Monotone convergence to continuous limits gives uniform convergence of the two support envelopes and $u_j$ by Dini's theorem. The net estimate and continuity at $\tau=\lambda$ now imply $M_j\to1$ and $l_j\uparrow\lambda$ uniformly. No decision between an exact multiple eigenvalue and two nearby values occurs.

A finite witness can be prohibitively large. In particular the direction net is exponential in its dimension. These bounds establish a finite coefficient construction, not a practical complexity guarantee.
