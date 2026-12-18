# 238 — Independent inverse rates, exact saturation and optimal purchases

[Reactions](236_ARRAY_REACTIONS.md) · [Growth test](237_MOVING_GROWTH.md) · [Adaptive budgets](228_ADAPTIVE_BUDGET.md)

Use the general supported domains of Stage 236. Assume bounded hard reactions and (237.1). A weaker sufficient hypothesis throughout Section 1 is just (237.1) with $c=0$. Put
$$
 d_*=\max_j d_j,\qquad S_V(d)=\sum_j d_j r_j(V)^2,\qquad
 S(d)=\sup_{V\in E} S_V(d).
$$
No positive lower bound on $d_j/d_*$ is required. In particular one fastener may be effectively rigid on another's scale. All zero compliances are enforced exactly.

## 1. Stress and forces along every path

For any $\epsilon>0$, throughout a sufficiently small positive or closed compliance box,
$$
 \boxed{(1-\epsilon)S(d)\ \le H-\lambda(d)
 \le \frac{S(d)}{1-Cd_*}.} \tag{238.1}
$$
For the lower bound call a row active if $M_j=\sup_E r_j^2>0$. On the active rows $S(d)\ge\max_j d_j M_j$. The bounded set of squared reaction vectors has finite nets chosen from actual modes, with coordinate errors at most $\epsilon M_j/(4m)$ for m rows. Maximizing over the net loses at most $\epsilon S(d)/4$. Use (236.2) simultaneously at its finitely many members with half the requested tolerance. Zero active rows require only the hard trial.

For the upper bound all normalized soft winners W tend in distance to E by coercivity, compact G and the hard trial. More explicitly, bounded A and $|RW|^2\le H d_*$ give weak compactness. The limit is hard with $G=1$. Lower semicontinuity forces convergence of A to H and hence strong convergence in the coercive norm. For $V\in\Pi W$ write $y_j=(RW)_j/d_j$ on positive compliances only. Completing squares in (237.1) yields
$$
 H-\lambda(d)+c\,\mathrm{dist}(W,E)^2+
 \sum_{d_j>0} d_j(1-Cd_j)
 \left(y_j-\frac{r_j(V)}{1-Cd_j}\right)^2
 \le\sum_j\frac{d_j r_j(V)^2}{1-Cd_j}.
$$
This proves (238.1). Where $S(d)>0$ it also gives $S_V(d)/S(d)\to1$ and
$$
 c\,\mathrm{dist}(W,E)^2+\sum_{d_j>0}d_j|y_j-r_j(V)|^2=o(S(d)).
$$
Thus at fixed positive ratios the force vector tracks that of every nearest hard mode, with ordinary component errors tending to zero. For unequal rates only the weighted conclusion is asserted. The same V supplies all normal and shear components.

If $S(d)=0$ there is **exact saturation** for sufficiently small $d_*$. Conversely any finite penalty on a row with nonzero hard reaction lowers the stress strictly even with all other rows hard. Use a single lift with strictly favorable first variation from Stage 236 and scale its amplitude to zero, so every finite quadratic cost is dominated. Thus under the growth test the rows that must remain rigid for exact saturation are characterized completely. The criterion does not assign a universal screw stiffness.

## 2. A finite threshold when all released reactions vanish

For fixed positive stiffness shapes $b_j$ on released rows I, keep all others hard. If every released reaction vanishes at every hard mode, the least multiplier for exact saturation is
$$
 t_{\mathrm{sat}}=\sup_{W\in K,\,G[W]=1,\,R_{I^c}W=0,\ \sum_{I} b_j(RW)_j^2>0}
 \frac{[H-A[W]]_+}{\sum_I b_j(RW)_j^2}.
$$
Use zero for an empty supremum. Necessity and sufficiency including equality follow by testing every W. Finiteness follows from Section 1. For nonzero reaction data the corresponding threshold is infinite and the least multiplier for a deficit at most $\delta\downarrow0$ is asymptotic to $\sup_E\sum_I r_j^2/b_j$ divided by $\delta$, using monotonicity and (238.1).

## 3. Independent purchases for all pins and slips

With unit costs $c_j>0$ and total expenditure t on all rows, let $V(t)$ be the best stress. Put $\mathcal M=\overline{\mathrm{co}}\{(r_j(U)^2)_j:U\in E\}$. Then
$$
 \lim_{t\to\infty} t(H-V(t))=
 \max_{z\in\mathcal M}\left(\sum_j\sqrt{c_j z_j}\right)^2 .
$$
Indeed a fixed positive expenditure fraction x gives $d_j=c_j/(tx_j)$, so its limit is $\max_{\mathcal M}\sum c_j z_j/x_j$. The smoothing comparison of [Stage 228](228_ADAPTIVE_BUDGET.md) gives equality of the optimized limit with the infimum over these x. To evaluate it omit identically zero coordinates. A maximizer of the sum of square roots has all remaining entries positive, since mixing in a missing active coordinate gains order square root against linear loss. Its first-order maximum condition shows that the fractions proportional to $\sqrt{c_j z_j}$ bound the linear score for all other moments by this same squared sum. Cauchy–Schwarz gives the reverse inequality. Use an arbitrarily small reserve for omitted rows and the diagonal schedule of Stage 228. For no active rows sufficiently large fixed positive fractions give exact saturation. The closure allows discontinuous mode reactions. At most $m+1$ actual modes suffice to approximate a maximizing moment arbitrarily well by finite-dimensional convexity.

## 4. A quantitative deficit estimate when pressure is controlled

At fixed positive ratios $d_j=\beta_j/t$ suppose every positive normal reaction used by a maximizing U has punctured residual mass at most $K r^\alpha$ in a radius r ball, $\alpha>0$. A maximizer is required here, for instance when E is finite. Assume standard rescaled smooth bumps with membrane correction of norm $O(r^{-1})$ or less, true for the bounded shear right inverse and planar bending. With $S_0=\sum\beta_j r_j(U)^2>0$,
$$
 -O(t^{-1-\alpha/(\alpha+2)})\le H-\lambda-S_0/t\le O(t^{-2}).
$$
Indeed the construction of (236.2) loses at most $O(r^\alpha/t)$ in linear work and $O(1/(t^2r^2))$ in quadratic work. Normalization changes the leading term by at most $O(1/(t^2r))$. Choose $r=t^{-1/(\alpha+2)}$. The upper estimate is (238.1). With empty punctured pressure near those pins use fixed bumps for a two-sided $O(t^{-2})$ remainder. No rate of mass decay is needed in Sections 1–3.
