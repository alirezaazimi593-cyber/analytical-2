# 253 — Independent purchases at a quadratic placement transition

[Placement records](252_QUADRATIC_PLACEMENT.md) · [Fixed-layout purchases](228_ADAPTIVE_BUDGET.md) · [Linear balance](248_JOINT_LOCATION_BUDGET.md)

Assume Stage 252 with definable placement germs, or with recoverable stationary ties as in its Section 4. In the latter case use $b_i=K_i(v)$ on the contingent cone. Only a fixed count is needed. A finite list of counts can be compared at the end. Use positive unit prices $p_j$ for purchased normal and shear stiffnesses, total expenditure t and nonnegative expenditure fractions x summing to one. Unpurchased rows remain rigid. For a rigid layout a let $z_{ij}=p_j r_{ij}^2$ for each rigid winning mode i. Assume at least one purchased row.

For a record $(v,b)\in\mathcal B_a$ let I be the indices with finite $b_i$. Let $\Delta_I$ denote probabilities on I. Then the best stress over positions and purchases satisfies
$$
 \boxed{\lim_{t\to\infty}t[H-V_{\mathrm{opt}}(t)]
 =\min_{a,(v,b)\in\mathcal B_a}
 \max_{\pi\in\Delta_I}
 \left\{\left(\sum_j\sqrt{\sum_{i\in I}\pi_i z_{ij}}\right)^2
            -\sum_{i\in I}\pi_i b_i\right\}.} \tag{253.1}
$$
This prices improvement or deterioration of each mode under relocation separately. Optimizing over positions after averaging the modal offset with a single predetermined mixture is not justified.

## 1. Fixed fractions and limits

For any strictly positive x the limiting coefficient exists by Stage 252 and is
$$
 \min_{a,(v,b)\in\mathcal B_a}
 \max_{i\in I}\left\{\sum_j z_{ij}/x_j-b_i\right\}.
$$
As in Stage 248 take a subsequence realizing the adaptive lower endpoint and extract limiting fractions $x^*$. For fixed $\epsilon>0$ the positive fractions $(x^*+\epsilon\mathbf1/m)/(1+\epsilon)$ at budget $(1+\epsilon)t$ dominate the subsequence eventually in every stiffness at its own positions. This gives the lower comparison with the infimum over strictly positive fixed x on letting $\epsilon\downarrow0$. The upper comparison uses those x as trials. Hence the adaptive coefficient exists and equals the infimum over fixed x. The infima over x and records commute. In particular no expansion uniform down to zero shares was used.

## 2. Solving the fraction problem

At a fixed record set $m_j(\pi)=\sum_i\pi_i z_{ij}$ and $S(\pi)=\sum_j\sqrt{m_j(\pi)}$. For any positive x the worst modal score is at least $S(\pi)^2-\pi\cdot b$ by Cauchy–Schwarz. Equality after infimizing over x follows by convex minimax applied to
$$
 \sum_j m_j(\pi)/x_j-\pi\cdot b .
$$
For an explicit justification first impose $x_j\ge\epsilon/m$, obtaining a compact convex simplex and the ordinary continuous convex-affine minimax theorem. The inner minimum for fixed $\pi$ lies between $S^2-\pi\cdot b$ and $S^2/(1-\epsilon)-\pi\cdot b$, by reserving $\epsilon/m$ from the square-root fractions. When $S=0$ use arbitrary positive shares. The gap tends uniformly to zero. This proves the claimed dual formula, including records with zero-force modes.

If a maximizing mixture has $S>0$, then every column positive anywhere on I has $m_j>0$. Otherwise mixing in a mode using that column gives an order square-root gain against linear losses, including the offset. The first variation at the mixture in the direction of each pure mode gives
$$
 \sum_{j:m_j>0} z_{ij} S/\sqrt{m_j}-b_i\le S^2-\pi\cdot b .
$$
Thus the optimal expense fractions on active columns are $\sqrt{m_j}/S$, in the limiting sense if reserves are needed. If all maximizing mixtures have $S=0$, a large negative offset can determine the score. Do not divide by zero. Use the primal inequalities $\sum_j z_{ij}/x_j\le C+b_i$ for all i with the optimal C, or with $C+\epsilon$ for positive approximations. The latter have a solution by the proved identity.

## 3. Attainment and use

To verify the minimum over records take a minimizing sequence with bounded scores. Since the pure scores are at least $-b_i$, the offsets are uniformly bounded below. The inequality $\min b_i\le-c|v|^2$ bounds v and excludes all entries tending to positive infinity. The compactified closure in Stage 252 gives a limiting record after extraction. Every mixture supported on its finite indices gives a continuous limiting score along the subsequence, so the record maximum is lower semicontinuous. This proves attainment. The same proof works with stationary tangent records. Feasible realizing sequences for a given definable record can be obtained at every small h by minimizing distance to that record in the bounded compactified coordinates, with a closed v ball strictly containing the limiting v. The distance tends to zero by definability and the sequence defining the record. Correct the positions at each h before using them. For strictly positive fractions the expansion then applies. For vanishing shares take a diagonal sequence of shrinking fixed reserves after successive large-budget thresholds.

For finitely many counts only the counts attaining the largest rigid ceiling can survive asymptotically. Among them retain the smallest coefficient in (253.1). Fixed fees per installation do not change this coefficient. Equal coefficients require the finite target and design tests of Stages 242 and 248. At a positive optimized coefficient C the minimum variable cost for stress $H-\delta$ is asymptotic to $C/\delta$ by monotonicity. A zero coefficient alone does not imply finite saturation.
