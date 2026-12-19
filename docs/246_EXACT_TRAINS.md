# 246 — Exact coordinates for trains, unequal pitches and reflection pairs

[Two-site notation](245_TWO_SITE_SWITCH.md) · [Persistence theorem](244_PERSISTENT_SITES.md) · [Original plate](189_WEAK_PHASES.md)

These are explicit parameter regions illustrating the general tests. In all three results the normal and both shear stiffnesses are positive. All assertions of exact coordinates are for sufficiently small **positive** overall multiplier t with fixed weights. Sections 1–2 work for every fixed n satisfying the displayed geometry and inequalities. No assumption that the first mode remains the free mode is used.

## 1. A two-dimensional allowed band giving an exact train

Use the positive transverse side of the plate. Take $0<l<r<1/2$, $0<y_0<y_1$, $w=y_1-y_0<p$, $(n-1)p\le r-l$ with strictly interior footprints. Suppose that for identical bolts on this box
$$
 h_x\le-\alpha<0,\qquad |h_x|\le M,\qquad h_y\ge\gamma>0,\qquad
 \gamma>2M n w/p .
$$
Here subscripts on h denote derivatives of the site score of Stage 245. Such a region exists by taking $C>A$ strictly and narrowing the band at a positive ordinate. Let
$$
 X_i=l+(i-1)p,\qquad P_*=\{(X_i,y_1)\}_{i=1}^n .
$$
The transverse contribution at unit weight is $d(Q)=\sum_i(u_i-\bar u)^2$. Take any Lipschitz bound K for it in the sum of absolute coordinate differences on the product box. For example $K=4\sup|u|\,\max(\sup|u_x|,\sup|u_y|)$ follows by differentiation. Choose
$$
 bK<\min\left(\alpha,\frac{\gamma-2M n w/p}{1+2n w/p}\right).
 \tag{246.1}
$$
Then the **unique unordered optimal array is exactly $P_*$**.

Indeed sort the centers by x, possible without ties since $w<p$. Set $q_i=y_1-y_i$ and $N_i=(X_i-x_i)_+$. The pitch implies
$$
 x_{i+1}-x_i\ge p-\frac{(y_i-y_{i+1})^2}{p},
 \qquad \sum N_i\le (2nw/p)\sum q_i ,
$$
by summing the adjacent shortfalls and using $|y_i-y_{i+1}|\le q_i+q_{i+1}$. The loss in summed h from the proposed train is at least
$$
 \alpha\sum_i(x_i-X_i)_++(\gamma-2Mn w/p)\sum_i q_i .
$$
The possible gain in $b d$ is at most $bK$ times $\sum_i(x_i-X_i)_++(1+2nw/p)\sum_i q_i$. Thus the leading loss dominates total position displacement, including the negative x deviations, with a strictly positive coefficient. This gives the strict derivative condition of Stage 244 Section 3 on every incident direction. The result follows. By reversing x one obtains the train at the other end for the opposite derivative sign. For the same fixed data satisfying (246.1) at the largest count, the shorter left trains are nested and optimal simultaneously by taking the smallest of finitely many positive t thresholds.

## 2. A nonuniform optimum with identical hardware

Move the longitudinal window to $[l,1-l]$, keep the positive thin transverse band and take **even** $n=2m\ge4$. Assume $r_*=l+(n-1)p<1/2$, $C>A$ throughout the band, and
$$
 \gamma=\min h_y>2M n w/p,\qquad M=\max |h_x| .
$$
Take extrema on the entire box. Define
$$
 \alpha=\min_{\substack{l\le u\le r_*\\ u\le x\le 1/2}}
 \frac{h(u,y_1)-h(x,y_1)}{x-u}>0
$$
with the continuous diagonal value $-h_x(u,y_1)$. Positivity follows by strict decrease and $r_*<1/2$. Impose (246.1) with these constants.

Split a competitor into j centers left of the middle and $n-j$ to the right, assigning central points to either half. For this split compare with the layout $P_j$ of two end trains, at abscissas $l+i p$ for $0\le i<j$ and $1-l-i p$ for $0\le i<n-j$, all at $y_1$. They are feasible since the inner gap when both trains are present is $1-2l-(n-2)p>p$. Apply the proof of Section 1 on each half measured inward from its end. The secant definition of $\alpha$ handles approach to the middle where the derivative vanishes. It yields the same linear loss relative to $P_j$ for every competitor of this split.

Let $B_j=\sum_{P_j}h$ and $D_j=d(P_j)$. The consecutive difference
$$
 B_{j+1}-B_j=h(l+jp,y_1)-h(l+(n-j-1)p,y_1)
$$
is positive for $j<m$ and negative thereafter. Take b also small enough that
$$
 b\max_j |D_j-D_m|<\min_{j\ne m}(B_m-B_j).
$$
Thus the leading optimum is $P_m$ alone up to labels. It is locally sharp by the linear bound since no point is on the middle. By Stage 244 it is also the unique unordered exact optimum for small positive t. Its pitches are p within each group and $1-2l-(n-2)p>p$ between the two groups. Hence a single row can be uniquely optimal while uniform spacing is strictly suboptimal. These conditions can be met by narrowing the transverse band and reducing b after choosing p. The leading left-right comparison uses symmetry of the free score alone, without imposing a reflection symmetry on the membrane supports.

## 3. Broken symmetry, restoration and relocation of the first bolt

Now allow $[l,r]\times[-Y,Y]$, $0<l<r<1/2$, $0<p<2Y$, with equal transverse edge margins. Use the actual transverse reflection symmetry of the original supports and centered rectangular patches. Write
$$
 A_e=A(Y),\quad C_e=C(Y),\qquad U_e=D_0(Y)>0 .
$$
For one bolt the exact optima for small t are $(l,\pm Y)$ if $A_e<C_e$ and $(r,\pm Y)$ if $A_e>C_e$. Indeed transverse translation removes that row. The leading maxima have strictly negative derivatives in all inward directions by Stage 245's shape formulas. Stage 244 gives exact persistence and reflection gives equality of the two stresses. Neither single optimal layout is reflection invariant.

For two bolts the score is
$$
 \sum_{i=1}^2(h_i+b u_i^2)-b(u_1+u_2)^2/2 .
$$
The summand has maximum at $y=\pm Y$ by strict increase in absolute ordinate, and at $x=x_*$ where
$$
 x_*=\begin{cases}
 l,& A_e+bU_e^2<C_e,\\
 r,& A_e+bU_e^2>C_e.
 \end{cases}
$$
The pair $(x_*,-Y),(x_*,Y)$ attains twice the maximum because the signed slips cancel. No other unordered pair does. The negative square has zero derivative there and all inward directions strictly decrease the summands. Hence this **reflection-invariant pair** is exactly optimal for all sufficiently small positive t.

In particular for $A_e<C_e<A_e+bU_e^2$ the least necessary relocation of an initially optimal bolt upon optimally placing the second is **exactly $r-l$** in dimensionless units. For $A_e+bU_e^2<C_e$ or $C_e<A_e$ it is zero. At the equalities the strict derivative argument gives no persistence. Use the full coordinate test in Stage 242 there. The change is caused by a shear component which contributes no force in the one-bolt problem.
