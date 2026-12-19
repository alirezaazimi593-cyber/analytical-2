# 255 — Exact optimal decay tests without a prescribed inverse law

[Fixed-position mixtures](228_ADAPTIVE_BUDGET.md) · [Moving-layout certificates](248_JOINT_LOCATION_BUDGET.md) · [Flat optima](254_FLAT_PLACEMENT.md)

The pure force law is a special prediction. This section tests any proposed power for the **fully optimized** deficit without making that prediction. The order of the layout and mode operations matters, because the worst mode can depend on position. There is no assumption of isolated contact, finite point reactions, a simple eigenvalue, definable geometry or a power expansion of the rigid stress.

## 1. Data independent of the total budget

Use the compact position class X and the fixed-position purchase problem of Stage 248 with a common feasible field cone and continuous trial works in P. Allow a finite disjoint union of counts, hardware types and installation rules. For each P let $c(P)\ge0$ be a continuous bounded fee. Use total budget $t>t_0=\max_X c$. Use at most m normalized trial fields in a mixture M at a position with m purchases. Keep the free membrane translation in each field. Define
$$
 a_M(P)=\langle A_0(P,W)\rangle_M,\quad
 d_M(P)=\max_j\left\langle b_j(P,W)\right\rangle_M,\quad
 u_M(P)=H-a_M(P)+c(P)d_M(P)
$$
where H is the **highest** rigid ceiling across X, and $b_j$ is squared reading per unit price, or a fixed positive semidefinite package including the individual components. For a prescribed stiffness ratio use a single package and one field. With no purchase take $d=0$ and one field. Moving hard backgrounds are allowed with local transport charts as explained below. The fixed-site formula (228.1) gives exactly
$$
 H-V(t)=\min_{P\in X}\sup_M (u_M(P)-t d_M(P)).
$$
The optimized deficit decreases to zero by testing any rigid-optimal layout with all shares positive and using hard convergence. With nonzero fees apply the same proof at available expenditure $t-c(P)$. Continuity of the optimized stress on $t>t_0$ follows from Stage 241 and compact maximization. Include all zero-share alternatives. This formulation retains the full coupled fields even for unequal sheets.

## 2. Intervals for every positive exponent

For any $\alpha>0$ and test level $z>0$ form the following open intervals from the two fixed numbers $u=u_M(P)$ and $d=d_M(P)$, restricted to $t>t_0$.

* If $u\le0$ take the empty interval. If $d=0<u$ take $((z/u)^{1/\alpha},\infty)$.
* Otherwise let $s=\alpha u/((1+\alpha)d)$ and $p=s^\alpha u/(1+\alpha)$. For $z\ge p$ use the empty interval. For $0<z<p$ take $(s x_-,s x_+)$ where
$$
 x^\alpha(1+\alpha-\alpha x)=z/p,\qquad
 0<x_-<1<x_+<1+1/\alpha .
$$

Write the result as $I_\alpha(P,M,z)$. Indeed $t^\alpha(u-td)$ has derivative $t^{\alpha-1}(\alpha u-(1+\alpha)td)$, so these are precisely its strict superlevels. For exponent one the roots are $1\pm\sqrt{1-z/p}$. Define a set on the real budget axis
$$
 \mathcal U_\alpha(z)=\bigcap_{P\in X}\ \bigcup_M I_\alpha(P,M,z).
$$
Then
$$
 \boxed{\begin{aligned}
 C_-(\alpha)&=\sup\{z>0:\mathcal U_\alpha(z)\text{ contains a final ray}\},\\
 C_+(\alpha)&=\sup\{z>0:\mathcal U_\alpha(z)\text{ is unbounded}\}.
 \end{aligned}} \tag{255.1}
$$
These are exactly the liminf and limsup of $t^\alpha(H-V(t))$, with empty positive suprema zero. At fixed t membership means every layout has a mixture strictly exceeding z. Because the layout minimum is attained this is equivalent to strict exceedance by the optimized deficit. Tail and unbounded exceedance now prove the formulas. The entire closed extended interval between the endpoints occurs as cluster values by continuity, including the case of divergence. In particular a finite nonzero force coefficient requires equality at exponent one. A finite nonzero coefficient at any exponent excludes a finite nonzero coefficient at all different exponents by rescaling.

## 3. Countable finite covers and exact test of a proposed coefficient

A dense list of positions alone need not detect failure at an isolated exceptional optimizer. Instead choose a countable dense list of normalized feasible fields with rational mixture weights. Existence follows by separability, and Stage 210 provides projection-based dense constructions. In the compact position class use all finite covers by compact relative neighborhoods obtained from closed rational boxes. For each such cover assign one mixture from the list to each member. For a cover member K and assigned M the interval of strict violation throughout K is
$$
 J(K,M)=\{t>t_0:\min_{P\in K}t^\alpha(u_M(P)-td_M(P))>z\}.
$$
It is open by compactness, and an interval by intersection of the intervals of Section 2. Use empty for an impossible intersection. Its endpoints are given by the supremum of lower endpoints and infimum of upper endpoints, treating any empty input separately. The union over these countably many assignments of the finite intersections of J equals $\mathcal U_\alpha(z)$. Indeed a strict witness at every P persists on a neighborhood after approximation by a dense-list mixture. Compactness yields a finite subcover by smaller closed boxes. The reverse implication is immediate. For varying hard backgrounds take a finite atlas of Stage 241 transports from reference positions, with hard readings preserved. Use dense lists on each reference cone and normalize transported trials where G stays positive. Restrict closed boxes to these domains of positivity and their charts. This preserves the open cover proof.

For a proposed finite $C\ge0$, convergence to C is equivalent to final-ray coverage for every rational $0<z<C$ and boundedness of these unions for every rational $z>C$. The case $C=0$ needs only the second test. This is a geometric and field test in ordered limits. It does not assert that every such cover has finitely decidable tail behavior.

## 4. Finding the critical power and the price of accuracy

If exact saturation occurs at any budget, it persists. Otherwise let $D(t)=H-V(t)>0$ on the tail. Define
$$
 \alpha_{\mathrm{slow}}=\sup\{\alpha>0:C_+(\alpha)=0\},\qquad
 \alpha_{\mathrm{fast}}=\sup\{\alpha>0:C_-(\alpha)=0\}.
$$
They equal respectively the liminf and limsup of $-\log D(t)/\log t$, in fixed units. For example any exponent strictly below the liminf gives uniform decay of $t^\alpha D$, and any exponent strictly above it gives divergence along a subsequence. The other assertion follows by reversing the uniform and subsequence comparisons. These tests permit zero, infinite and distinct rates. Equality of powers alone does not give a coefficient.

For $\delta\downarrow0$ write $T(\delta)=\inf\{t\ge t_0:D(t)\le\delta\}$, using any valid endpoint convention at $t_0$. With no finite saturation,
$$
 \liminf_{\delta\downarrow0}\delta T(\delta)^\alpha=C_-(\alpha),\qquad
 \limsup_{\delta\downarrow0}\delta T(\delta)^\alpha=C_+(\alpha).
$$
Indeed $D(T(\delta))=\delta$ by continuity on the tail. Conversely $T(D(t))\le t$ realizes the lower comparison and $T((1-\epsilon)D(t))\ge t$ the upper one. Let $\epsilon\downarrow0$. This proof covers plateaus. Thus a unique positive coefficient C gives $T(\delta)\sim(C/\delta)^{1/\alpha}$. If the target is relative to continuous bonding, first deduct the rigid placement shortfall $H_{\mathrm{bond}}-H$ from the allowed absolute loss. A negative remainder is impossible. Zero remainder demands finite exact saturation. Positive remainder uses the target formulas above.
