# 268 — Optimal expenditure with singular pins and the scale of shear purchases

[Array law](267_ARRAY_SLIT_LAW.md) · [Finite mixtures](175_UPGRADE_OR_ADD.md) · [Adaptive comparison](228_ADAPTIVE_BUDGET.md)

## 1. Independent linear prices at a fixed array

Use Stage 267 with m independent purchases. Index the released normal rows by I and released shear rows by J. All other rows are permanently hard. The unit stiffness prices are $p_j>0$, variable budget t, expense shares $x_j\ge0$ summing to one and physical stiffness $k_j=t x_j/p_j$. Put
$$
 z_i(U)=\sqrt{p_i}\,B_i(U),\quad i\in I,\qquad
 C=\max_\pi\left(\sum_{i\in I}\langle z_i\rangle_\pi^{2/3}\right)^{3/2},
$$
where $\pi$ is a probability on the compact fully hard mode set E. At most $|I|+1$ modes suffice by finite-dimensional convexity. Then the best stress V satisfies
$$
 \boxed{H-V(t)=C/\sqrt t+o(t^{-1/2}).} \tag{268.1}
$$
This includes zero C, in which case the next order requires a separate analysis. If $C>0$ the cost to reach $H-\delta$ is asymptotic to $(C/\delta)^2$ by monotonicity.

For fixed strictly positive x the coefficient by Stage 267 is $\max_E\sum_I z_i/\sqrt{x_i}$. Its infimum over these x gives the adaptive limit. Indeed, along a lower endpoint subsequence with converging optimal shares $x^*$, use the fixed positive shares $(x^*+\epsilon\mathbf1/m)/(1+\epsilon)$ at enlarged budget $(1+\epsilon)t$. These dominate the original purchases eventually, so the associated fixed coefficient is bounded above by $\sqrt{1+\epsilon}$ times that lower endpoint. Fixed shares also bound the upper endpoint from above. Let $\epsilon\downarrow0$.

For a fixed nonnegative moment vector y the infimum of $\sum_i y_i/\sqrt{x_i}$ on the simplex is $(\sum_i y_i^{2/3})^{3/2}$ by differentiation on the positive entries or Hölder. A maximizing y in the compact convex moment set has positive entries wherever any mode contributes, if $C>0$. Mixing in a missing positive coordinate would gain order $\epsilon^{2/3}$ against a linear loss. The first variation of $\sum y_i^{2/3}$ at the maximizer yields
$$
 x_i^*=\frac{y_i^{2/3}}{\sum_\ell y_\ell^{2/3}},\qquad
 \sum_{i:y_i>0}\frac{z_i(U)}{\sqrt{x_i^*}}\le C\quad(U\in E).
$$
Omit identically zero columns and give vanishing shares to the omitted coordinates and shear in taking the infimum. This proves (268.1). In fact every optimal allocation converges to these expense shares, zero on all other rows. Apply the enlarged-budget comparison to any limiting vector and average against the maximizing mixture. Equality in the scalar minimization is necessary and its minimizer is unique when $C>0$.

## 2. A subleading purchase can still diverge

Assume $C>0$. For any optimal allocation choose a finite balancing mixture $\pi_t$ of normalized winning fields at its **actual** stiffnesses, satisfying
$$
 \langle R_j^2\rangle_{\pi_t}\le p_j \mu_t,\qquad
 \langle R_j^2\rangle_{\pi_t}=p_j\mu_t\ \text{if }k_j>0 .
 \tag{268.2}
$$
Here $R_j$ is the signed physical reading (nonnegative for opening) and $\mu_t$ is marginal stress per unit budget. Such a mixture with at most m modes follows by the simplex separation argument of Stage 175. For clarity if an unrestrained transverse shift is left free, use the compact interval between the extreme shifts cancelling individual transverse readings for each field. Clipping to that interval cannot increase any of the squared readings. With an active transverse restraint the minimizing shift is fixed. The compactness and derivative comparison are the same as in Stages 175 and 241. Thus zero purchases are allowed.

Averaging these fields bounds the optimized stress at any other budget s above by $V(t)+(s-t)\mu_t$. Indeed their mean base work is $V(t)-t\mu_t$ and any purchases of total cost s contribute at most $s\mu_t$. Consequently $\mu_t$ lies between the forward and backward secants of the concave V. Apply (268.1) at $t,(1\pm\epsilon)t$, then let $\epsilon$ decrease to zero. This yields
$$
 t^{3/2}\mu_t\to C/2 .
$$
For each shear row j write $F_j=k_j R_j$. These forces are uniformly bounded, including at ties: use a membrane test changing only this purchased shear reading by one and preserving all others and all fixed hard rows. Stationarity gives $F_j=-A(W,P e_j)$, independent of any free translation. The elastic energies are bounded by H. Therefore, for **every** optimal allocation,
$$
 \boxed{k_j=O(t^{3/4})\quad(j\in J),\qquad
 \frac{k_j}{t^{3/4}}=
 \sqrt{\frac{2\langle F_j^2\rangle_{\pi_t}}{p_j C}}+o(1).} \tag{268.3}
$$
The exact identity $k_j^2 p_j\mu_t=\langle F_j^2\rangle_{\pi_t}$ also holds at zero k. This bound does not require the shear forces of competing hard modes to be equal.

## 3. Which force mixtures can enter this formula?

Pad the mixtures to m entries, extract converging weights and keep the terms of positive limiting weight. For each such term (268.2) forces every purchased reading to be $O(t^{-3/4})$. Its actual spring work is $O(t^{-1/2})$ since $k_j\le t/p_j$. Compactness with the chosen shifts therefore gives a subsequential strong limit in E by normalization and convergence of A to H. The membrane test identifies the limiting shear forces with $f_j(U)$ at these modes. Terms of vanishing weight do not affect bounded force moments. Hence every subsequence admits a further limit with
$$
 \frac{k_j}{t^{3/4}}\to
 \sqrt{\frac{2\langle f_j^2\rangle_\pi}{p_j C}},\qquad j\in J ,
$$
for a probability on E. In particular a common nonzero absolute shear force across E gives an actual $t^{3/4}$ equivalent. If the force vanishes on all hard modes, $k_j=o(t^{3/4})$. The same single transverse spring released by free translation has zero reaction and need not be purchased. At multiple hard modes this argument does not identify all attainable mixtures or assert equality between this mixture and the maximizing flux mixture in Section 1.

## 4. A constructive order-optimal allocation

Give each noncontributing normal row a stiffness of order $t^\gamma$ with $0<\gamma<1$ only if a separate error estimate permits it. The absolute little-oh in Stage 267 alone need not control a slower normal scale. A safe analytical construction is a diagonal schedule of fixed positive shares converging to the minimizing vector in Section 1, changing the shares after the error at the current shares has fallen below the next prescribed tolerance. If **every** purchased normal row contributes at some mode, one may directly spend order $t^{3/4}$ on each shear stiffness and divide the remaining budget according to $x_i^*$: here $\epsilon=O(t^{-1/2})$ in Stage 267 and the direct construction attains C. A leading-order schedule does not claim optimality of the next coefficient.
