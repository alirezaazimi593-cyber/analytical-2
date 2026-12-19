# 257 — How much to buy for components carrying zero limiting force

[Second coefficient](256_SECOND_COEFFICIENT.md) · [General lower bound](254_FLAT_PLACEMENT.md) · [Finite saturation](238_ARRAY_INVERSE.md)

## 1. The question and assumptions

Take the unique interior rigid optimum $P^0$ and unique normalized hard mode U of Stage 256 Section 4, with $c_U=0$, $K_U(v)=-v^TMv$, $M\succ0$. Use full physical fields and a compact layout class. Purchase individual normal and shear stiffnesses at positive unit prices $p_j$, at total variable expenditure t. Any permanently rigid rows remain zero throughout. Let I be the purchased rows with $r_i\ne0$, N the remaining purchased rows with **zero** reaction at U. Assume I nonempty. If I is empty, the finite saturation result of Stage 238 at $P^0$ suffices. Define
$$
 S=\sum_{i\in I}\sqrt{p_i}|r_i|,\quad C=S^2,\quad
 x_i^*=\sqrt{p_i}|r_i|/S,\quad
 \beta_i^*=p_i/x_i^*,\qquad z_i^*=\beta_i^* r_i .
$$
For j in N write $u_j$ for actual stiffness, $D(u)=\sum_{j\in N}p_j u_j$ for expenditure. The compactness and gauge conventions of Stage 241 apply. Identify the rigid maximizing array up to permutations preserving the purchase data.

At the fixed position $P^0$ define the **closed** upward set
$$
 \mathcal S=\{u\ge0: Q[W]+\sum_{j\in N}u_j (RW)_j^2\ge0
 \text{ on } K\cap\ker R_I\text{ with permanent rows hard}\}.
$$
It is the intersection of explicit half-spaces. It is nonempty by (251.1) near U on the normalized section, since $r_N=0$. Away from U, if arbitrarily large common u failed, violating fields would have bounded A and vanishing readings and would converge strongly along a subsequence to U. This is impossible. Zero-G tests are automatic.

For $u\in\mathcal S$ put
$$
 \begin{aligned}
 \mathcal Y_*=\{Z:\ &G(U,Z)=0,\quad g_Z|_{D\cup\Gamma}=0,\quad R_I Z=z^*,\\
 & R_{\mathrm{permanent}}Z=0,\quad (R_N Z)_j\ge0\text{ on normal entries of N}\},\\
 T(u,v)={}&\tfrac12Q''_{vv}[U]+C G'_v[U]\\
 &+\inf_{Z\in\mathcal Y_*}\left(\mathcal J[Z]+
 \sum_{j\in N}u_j(RZ)_j^2+2Q'_v(U,Z)\right).
 \end{aligned}
$$
In the trace condition D is the contact region of Stage 249. The distinct notation $D(u)$ always denotes expenditure. The infimum may be minus infinity at a boundary of $\mathcal S$. It is a concave upper semicontinuous function of u for fixed v, as an infimum of affine functions plus constants. N shear entries have either sign.

## 2. Result

The optimal stress with freely varying positions and purchases satisfies
$$
 \boxed{V_{\mathrm{opt}}(t)=H-\frac Ct+
 \frac{1}{t^2}\max_{u\in\mathcal S,\ v\in\mathbb R^{2n}}
 \{T(u,v)-C D(u)\}+o(t^{-2}).} \tag{257.1}
$$
For every optimal design sequence the expenditure on N is bounded, $P_t=P^0+O(1/t)$ and the active expense shares relative to the remaining budget satisfy $x_i=x_i^*+o(t^{-1/2})$. Every cluster pair $(u,t(P_t-P^0))$ maximizes (257.1). At a boundary optimum it may be necessary to approach the optimal inactive stiffness from above. Equality of the leading reactions alone cannot be used to set all u to zero.

With no N the formula reduces to (256.3) at $\beta^*$, including its displacement correction. The formulas use the purchase model with zero stiffness allowed at a site. Positive required base costs or stiffness floors must be included in the original work or feasible set before using them.

## 3. Fixed inactive stiffness with a strict reserve

For $u^0\in\mathcal S$ take $u=u^0+\epsilon\mathbf1$, $\epsilon>0$. At the active-hard limit every winner must have zero N readings, otherwise the reserve raises its work strictly above H. Thus U is the only winner. On the cone $\mathcal Y_0$ defined like $\mathcal Y_*$ with $z^*=0$, the form $\mathcal J+\sum u_j^0(R_j)^2$ is nonnegative. Indeed apply the recovery of Stage 256 with active readings zero and first-order N readings $R_N Z$, including positive normal and signed shear readings. It is an active-hard trial, so the defining inequality for $\mathcal S$ gives nonnegativity in the limit. The reserve makes the form coercive on this cone. A unit sequence with vanishing form would have $R_N Z\to0$, a weak limit in Y with $\mathcal J\le0$, hence zero by Stage 249. Compactness of G and coercivity with all rows give the contradiction. The same proof as for (251.1), with $R_I$ in the error term, now holds for $Q+\sum u_j R_j^2$. The limiting directions belong to $\mathcal Y_0$ by nonpenetration at each inactive normal point.

At positions $P^0+v/t$ use the fixed u and active expenditures $(t-D(u))x_i^*$. Stage 256's proof applies with the additional transported quadratic work $\sum u_j R_j^2$, which is exactly unchanged under the transport, and with the affine **inequality** set $\mathcal Y_*$. More explicitly the coercive bound gives $W-U=O(1/t)$ and $t R_I W\to z^*$ after pullback. Weak limits of $t(W-U)$ have nonnegative inactive normal readings and satisfy the stated traces. The quadratic lower bound is the infimum in T by (249.1), retaining the N penalties by continuity of the readings. Every direction in $\mathcal Y_*$ has the recovery of Stage 256, using its own N readings. This proves matching without needing uniqueness of a minimizing direction. Active readings before normalization can be set exactly to $p_i r_i/((t-D(u))x_i^*)$ by adding $O(t^{-2})$ adjustments **to the initial lift coefficients**, maintaining their nonnegative normal sign. Since $-C/(t-D(u))=-C/t-CD(u)/t^2+O(t^{-3})$, the second coefficient is $T(u,v)-CD(u)$. This proves a finite lower bound on the optimal second coefficient. For arbitrary $u^0\in\mathcal S$, monotonicity of T gives at least $T(u^0,v)-CD(u^0)$ on sending the reserve to zero after the budget limit.

## 4. Why the unknown inactive expenditure stays bounded

Take optimal designs, spending the whole budget by monotonicity. By Stage 254 the leading coefficient is C, since the preceding trial gives the upper bound on the loss. Every limiting expense vector is $x^*$ on I and zero on N, using fractions of t. Thus $D(u)=o(t)$ and the active fractions x relative to $t-D(u)$ converge to $x^*>0$.

For an upper comparison set N rigid for free at the same positions and active budget. Write $h=1/t$ and
$$
 J_t=\frac{\sum_{i\in I} p_i r_i^2/x_i}{1-D(u)/t}\ge C.
$$
The new active compliance ratios are in a compact subset of the positive orthant. The Stage 256 estimates for this comparison are uniform there by extraction, since lift coefficients stay bounded and converge on every convergent ratio subsequence. In particular if $d=P_t-P^0$ satisfies $|d|/h\to\infty$ on a subsequence, compactness first gives $d\to0$, then the last comparison in Stage 256 yields stress at most $H-hJ_t-c|d|^2+o(|d|^2)$ for some $c>0$. This contradicts the lower trial. Hence $d=O(h)$. Now the comparison gives stress at most $H-hJ_t+O(h^2)$, forcing $J_t-C=O(h)$. Since $J_t\ge C/(1-D(u)/t)$, this proves bounded expenditure. Also
$$
 \sum_{i\in I}p_i r_i^2/x_i-C
 = C\sum_{i\in I}(x_i-x_i^*)^2/x_i ,
$$
so $x-x^*=O(\sqrt h)$ initially.

## 5. Upper bound including threshold ties

Extract $u_t\to u$ and $t(P_t-P^0)\to v$. Necessarily $u\in\mathcal S$. Otherwise a fixed strict active-hard violating trial at $P^0$ transports to a trial with a fixed stress loss, contradicting convergence to H. For any fixed $Z\in\mathcal Y_*$ use the recovery of Section 3 on these actual designs. The active target readings before normalization are now $h p_i r_i/[(1-D(u_t)/t)x_i]$. They differ from $h z_i^*$ by $o(h)$ and are imposed by varying the lift coefficients before the diagonal limit. The change in scaled directions vanishes, and the scaled pressure work is unchanged because all lifts avoid pressure. For zero inactive normal readings choose zero lifts there. The expansion on this trial bounds
$$
 \limsup t^2[V_{\mathrm{opt}}(t)-H+C/t]
 \le T(u,v)-C D(u)-
 \liminf t\left(\sum_{i\in I}p_i r_i^2/x_i-C\right)
$$
along the extracted sequence, taking the infimum over Z. Combined with Section 3 along every subsequence this proves (257.1) and attainment by the cluster pair. Extracting also along any subsequence with the last nonnegative term bounded away from zero rules it out. The displayed square identity now gives the claimed little-oh for x. Nonuniqueness at the threshold causes no loss because the reserve argument is one-sided.

For a fixed installation fee f paid out of total budget t, the second coefficient becomes the one in (257.1) minus $C f$. For finitely many counts first maximize H, then minimize C, then maximize this fee-adjusted coefficient whenever the hypotheses apply to all surviving candidates. Ties beyond this order use the exact finite comparison.
