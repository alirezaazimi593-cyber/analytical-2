# Stage 183 — Dimensionless design map and exact boundary decisions

[Similarity](178_SIMILARITY.md) · [Energy](179_ENERGY_MAP.md) · [Interaction](180_COOPERATION.md) · [Measures](181_INTERACTION_MEASURE.md) · [Weak investment](182_SPARSE_DESIGN.md)

## 1. Coordinates and outputs

Use (178.1)–(178.2) with the normalized clearance and pitch domain of Stage 168. A complete query specifies the base layout and stiffnesses, the candidate upgrade and new-site packages per unit expenditure, budget $B>0$, any installation fee, a static test direction when measuring deformation shares, and the allowed relative stress shortfall $0<\epsilon<1$ from the full-area rigid bond. Prices are divided by one common reference price. A response surface without prices can instead compare prescribed increments, or compare hard ceilings.

The four physical descriptions have different observables. The following sets are **overlays** on the same input space. The table includes the full equality conventions.

| Region | Exact membership | Boundary or tie |
|---|---|---|
| Fastener deformation dominates the specified test | $2B_t>E(t)$ | $2B_t=E(t)$ |
| Sheet deformation dominates that test | $2B_t<E(t)$ | Same equality |
| A pure addition beats a pure upgrade at equal cost | $V_A(B)>V_U(B)$ | $V_A=V_U$ |
| Current design meets the bonded stress tolerance | $\Lambda(P)\ge(1-\epsilon)\Lambda_B$ | Equality is success |

$B_t$ denotes spring work in (179.1), unrelated to the budget $B$. The first two rows refer to a test with all springs scaled and pure sheet background. For zero work label the test inactive. Use the modal share interval of Stage 179 instead if the question concerns a buckling mode. In addition to the four rows report $\operatorname{sign}\mathcal C$ from (180.1), whether mixed investment improves both pure options, and the remaining attainable gain. None of the last three tests can be inferred from the first two.

## 2. Exact comparison at fixed cost

Keep old bolts in both alternatives. Use $F_s(x,y)$ as in Stage 181 for budget $x$ spent on a specified upgrade and $y$ on one new package at feasible site $s$. Denote the feasible compact site set by $\mathcal S$. The upgrade-only function $F_s(x,0)=U(x)$ is independent of $s$. A fixed installation fee $f\ge0$ is paid only when adding. For $B>f$ write $C=B-f$ and
$$
\boxed{
V_U(B)=U(B),\quad
V_A(B)=\max_{s\in\mathcal S}F_s(0,C),\quad
V_{\mathrm{best}}(B)=\max\{V_U(B),\ \max_{s\in\mathcal S,\ 0\le y\le C}F_s(C-y,y)\}.} \tag{183.1}
$$
When $B\le f$ or no site exists, only the upgrade is available. Including $y=0$ after paying the fee in the second maximum does not overstate the value since $U(C)\le U(B)$. A strict improvement over both pure options requires $0<y<C$. Incorporate additional positive fixed fees by treating each active subset as a separate branch. The comparison uses nonnegative gains per unit expenditure, including the physical normal and both shear rows. It applies equally to complete packages and to a single component.

For fixed $s$, set $h_s(y)=F_s(C-y,y)$ and $D(W)=b_Q(W)-b_P(W)$. By concavity and the comparison proof of Stage 175, for $0<y<C$,
$$
\boxed{y\text{ maximizes }h_s
\quad\Longleftrightarrow\quad
\min_{\mathrm{active}}D\le0\le\max_{\mathrm{active}}D.} \tag{183.2}
$$
Here active means normalized winners **at that allocation**. The left endpoint maximizes exactly when $\min D\le0$ there, and the right endpoint exactly when $\max D\ge0$ there. If there is a free relative translation at an endpoint, minimize the directional work over that orbit for the inward derivative, equivalently use the bounded representatives of Stage 175. These statements follow by comparing a fixed winner with approaching winners in both feasible directions. If $\min D>0$ at zero and $\max D<0$ at $C$, the fixed-site split strictly beats both endpoints of that branch. Its value must still be compared with the full-budget upgrade if $f>0$, and with other sites. When an interior split is optimal, a single zero slope or a convex combination of two opposite slopes certifies optimality. The slope combination is a dual certificate, not a physical mixture of modes.

For unlimited investment the stronger comparison is $\max_s H_A(s)>H_U$ of Stage 175. For a specified target compare minimum expenditures by (175.1) with the same fee convention. Neither inequality is equivalent to the finite-budget boundary in (183.1).

## 3. Separating the cost of the layout from the cost of spring compliance

For a fixed finite layout $P$, let $H_P$ be its stress after taking all designated variable rows hard. Leave rows that cannot be changed as given. Let $H_{\mathrm{best}}$ be the greatest such ceiling among the allowed layouts, including $P$. Use a common hardware convention in that maximum. The fully bonded benchmark has
$$
\Lambda_B=\frac{1}{12(1-\nu^2)}
\min_{\substack{w\ne0,\ w=0\text{ at both ends}\\ w_{,\xi}=0\text{ at }\xi=0}}
\frac{\int_{\Omega_*}\mathcal B_\nu(\nabla^2w)}{\int_{\Omega_*}w_{,\xi}^2}.
$$
The extra derivative trace follows from the two axial hinge traces and zero relative slip. Stage 167 proves that each finite array has strictly smaller stress even at infinite stiffness. Compact feasible sets, fixed positive pitch and the packing cap give $H_{\mathrm{best}}<\Lambda_B$. The exact budget-independent identity
$$
\boxed{
1-\frac{\Lambda(P)}{\Lambda_B}=
\underbrace{1-\frac{H_{\mathrm{best}}}{\Lambda_B}}_{\text{unavoidable within the family}}+
\underbrace{\frac{H_{\mathrm{best}}-H_P}{\Lambda_B}}_{\text{layout loss}}+
\underbrace{\frac{H_P-\Lambda(P)}{\Lambda_B}}_{\text{remaining stiffness loss}}.} \tag{183.3}
$$
has three nonnegative terms. The first can include fixed hardware restrictions. The second can include count differences. Report the three losses on a common denominator, not as three percentages relative to different ceilings.

For target $\tau=(1-\epsilon)\Lambda_B$ the exact decision sequence is:

1. $\tau>H_{\mathrm{best}}$ excludes the entire feasible family.
2. $H_P<\tau\le H_{\mathrm{best}}$ excludes stiffening the selected layout alone. A ceiling exactly equal to target still needs the finite-plateau test.
3. $\Lambda(P)<\tau<H_P$ admits a finite proportional upgrade if every designated row is scaled with positive weight. For $\tau=H_P$ the threshold can be infinite.
4. $\tau\le\Lambda(P)$ needs no additional stiffness for this criterion.

For a specified positive upgrade pattern $b$ on the designated rows let $A$ be the current work and $G_*=1$. The threshold, also valid for deciding case 3 at equality, is
$$
t_{\min}(\tau)=\sup_{b(W)>0}\frac{[\tau-A[W]]_+}{b(W)}
\quad\text{provided every field with }b(W)=0\text{ meets the target}.
$$
Otherwise it is infinite. A requested fraction $r$ of the remaining improvement uses $\tau=\Lambda(P)+r(H_P-\Lambda(P))$. It is different from both $rH_P$ and $r\Lambda_B$. The hierarchy of Stage 168 gives the minimum integer count independently of any grid assumption. For a continuous elastic layer with finite area stiffness use the two-sided target of Stage 169 instead; the nonnegative ordering in (183.3) relies on perfect bonding.

## 4. Construction of the map without finite elements

For each layout and allocation the two sequences of (168.3) evaluate the minimum stress. The upper sequence uses end-supported polynomials, nonnegative Bernstein gap coefficients and hard point factors. The lower sequence uses independent strains, compatibility moments, contact tests, controlled slope projections and the reconstructed transverse reading. All are finite real polynomial tests after splitting the moving patch integration intervals. Normalization is that of Stage 178.

For clarity on optimizing **both** site and cost, the upper stress sequence converges uniformly on the compact product of sites and the allocation simplex with fixed pre-existing hard rows. To see continuity at zero weights, use the common bounded translation choice of Stage 175, or eliminate the translation by (178.3). If a pre-existing transverse hard constraint fixes it, that constraint persists. A converging sequence of normalized minimizers is then bounded in the representative spaces, compact for geometric work, and continuous in all finite readings along weakly converging fields with converging sites. For upper semicontinuity use polynomial recovery with continuous hard corrections as in Stage 168. The same argument on each sufficiently large finite polynomial space gives continuity there, hence uniform convergence by monotonicity on the compact set. The lower maxima converge by testing a true maximizing design. Thus mixed and pure maxima can be obtained by adding the cost variables and linear constraints to the finite placement tests. A finite union over hardware types or counts is harmless.

Differences of extrema can be enclosed by subtracting opposite bounds. For the signed interaction take the two positive corners at their lower bounds and the negative ones at their upper bounds, then reverse to enclose the opposite side. Strict inequalities separate by refinement. Threshold equalities, ties and contact sets are defined by limits and need not admit finite termination. There is no need to assume the locations of interaction sign changes, that optimizers vary smoothly, or that the plate enters the four regions in a fixed order.
