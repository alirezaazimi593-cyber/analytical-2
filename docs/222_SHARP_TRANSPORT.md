# 222 — An exact quadratic drop formula at a zero-reaction mode

[Vanishing cost](216_ZERO_REACTION_TRANSPORT.md) · [Pinned projection](119_HARD_ENVELOPE.md) · [Log moment](139_ZERO_FORCE_CURVATURE.md)

Keep all hypotheses of Stage 216. In particular the rectangular geometry, thickness ratio, interior pin and fixed rectangular shear patch are arbitrary. The full one-site membrane minimization gives the condensed axial coefficient $k=(M_X+1/k_{sX})^{-1}$ including both endpoints. The free transverse translation gives zero single transverse force. In this note $Q=A_b+k\ell_s^2-HG$, $P(x)$ is the material derivative of the pinned source problem, $p(x)$ its margin, and $r=|P(x)|$. Use fixed units.

For **each** normalized hard winner U with $F_N(U)=0$ define the local drop by
$$
 D_U=\limsup_{\substack{0<|y|\to0,\ W\to U\\
 W\in K,\ G[W]=1,\ g_W(s+y)=0}}
 \frac{[-Q[W]]_+}{|y|^2}.
$$
The field limit is strong in bending norm. Empty nonnegative upper limits count as zero. Then
$$
 \boxed{4D_U=\limsup_{x\to BU,\ r>0}\frac{r^2}{p(x)}.} \tag{222.1}
$$
No assumption on the rank of the hard gap curvature, isolated contact, nonzero spectral gap above a single mode or boundedness of this ratio is needed. If every hard reaction is zero, the global $\mathcal D_2$ of Stage 216 equals $\sup_U D_U$ by compactness of displaced winners. A global drop dominated by a different mode need not measure a specified branch.

## 1. A first derivative small in dual norm

Write $\Psi_x(W)=Q[W]+|BW-x|^2$, with the finite spectral observations B of Stage 119. For the relative transport $S_y$ of Stage 216 define
$$
 L_{\chi,x}(W)e=\left.\frac{d}{dt}\Psi_x(S_{te}W)\right|_{t=0}.
$$
For every $\epsilon>0$ there is a fixed smooth inner cutoff $\chi$ such that at $W=U,x=BU$ both
$$
 \|D_W L_{\chi,BU}(U)\|\le\epsilon,\qquad
 \sup_{|e|=1}|\partial_t^2\Psi_{BU}(S_{te}U)|_{t=0}\le\epsilon . \tag{222.2}
$$
In the second bound the derivative is evaluated at zero. Stage 216 provides the second estimate. We prove both simultaneously using averaged cutoffs.

Let $\chi_j$ equal one on $B_{b_j/2}$ and zero outside $B_{b_j}$ about the pin, obtained by dilating one smooth step, $b_j=2^{-j}R$. Average $m$ such cutoffs, $j=0,\ldots,m-1$. Their derivative annuli $A_j$ have disjoint interiors. The estimates of Stage 216 apply since derivatives of order l on $A_j$ cost $C/(m b_j^l)$ for $l=1,2$. In particular the second derivative bound is $O(1/m)+O(R)$.

For the first derivative consider a variation with relative part h of unit or smaller bending norm up to fixed norm equivalence. Let $g=g_U$, $M=\nabla^2g$ and $\mathcal B$ denote the local isotropic Hessian pairing. Differentiating the pulled-back Hessian in Stage 216 shows that the polarized first derivative of bending for one $\chi_j$ is bounded by a constant times
$$
 b_j^{-1}\|M\|_{2,A_j}\|\nabla^2 h\|_{2,A_j}
 + b_j^{-2}\|\nabla g\|_{2,A_j}\|\nabla^2 h\|_{2,A_j}
 +\left|\int_{A_j} (e\cdot\nabla h)\mathcal B(M,\nabla^2\chi_j)\right|.
$$
Indeed the determinant and inverse Jacobian terms give the first product. The two terms differentiating the Hessian correction give the other two expressions. The first two products cost $C\|\nabla^2h\|_{2,A_j}$ by (216.2). In the last integral subtract the annular mean $v_j$ of $\nabla h$. Its oscillating part costs the same by scaled Poincaré. Hence all these contributions after averaging are $O(m^{-1/2})$ by Cauchy–Schwarz.

It matters that the constant part is integrated **with its sign**. Stage 139 gives
$$
 D_r\int\mathcal B(M,\nabla^2\chi_j)
 =\int\chi_j\,d\mu_H+\int\chi_j q_H ,
$$
with no negative pin atom. Its magnitude is $O(1/\log(1/b_j)+b_j)$ by the log moment and $q_H\in L^2$. Meanwhile
$$
 |v_j|\le C\sqrt{1+\log(1/b_j)} .
$$
To verify this start at a fixed interior radius, compare successive means on adjacent dyadic annuli by scaled Poincaré, and sum the differences using Cauchy–Schwarz and bounded overlap. Take R dyadic relative to that fixed radius. The constant contribution thus tends uniformly to zero as R decreases. Bounding the integrand by its absolute value before applying the pressure equation would lose this gain.

For the geometric terms split w into its unchanged bending-weighted mean and relative gap. The relative-relative first derivative contains only derivatives of $\chi$ after change of variables, and is bounded after polarization by $C\sum_j\|\nabla g\|_{2,A_j}\|\nabla h\|_{2,A_j}/(m b_j)$. For mixed terms integrate by parts as in Stage 216. The displaced derivative is $-\chi\,e\cdot\nabla g$ or $-\chi\,e\cdot\nabla h$. Both tend to zero in $L^2$ uniformly over the unit variation ball, the latter by the planar $H^1$ to $L^4$ bound and shrinking area. The finite source terms obey the same estimates by their integrated representations. The shear term is unchanged exactly. This proves (222.2).

## 2. Two-sided comparison

For fixed cutoff the first derivative is quadratic-affine in the field and continuous in the source, with continuous field derivative. The second derivative is continuous along strongly convergent fields and small translations as in Stage 216. Thus in a sufficiently small neighborhood of $U,BU,0$,
$$
 |\Psi_x(S_yV)-\Psi_x(V)-P(x)\cdot y|
 \le 2\epsilon(|y|^2+|y|\|V-V_x\|).
 \tag{222.3}
$$
Here $V_x$ is the pinned minimizer and $L_{\chi,x}(V_x)=P(x)$ by Stage 216. The neighborhood may depend on the chosen cutoff. The estimate is applied only after fixing it.

For any trial W of the local drop pull back to $V=S_y^{-1}W$, set $x=BV$ and $d=\|V-V_x\|$. Then $\Psi_x(V)\ge p(x)+c d^2$ by strong convexity on the pinned space. Also
$|BW-x|\le C|y|\|\nabla g_V\|_{2,B_R}$ up to enlarging the ball by a fixed factor, by integrating the relative transport against the fixed $L^2$ densities of B. Choose R small and V sufficiently close to U to make its square at most $\epsilon |y|^2$. Absorb the mixed error of (222.3) into the strong convexity term. Thus
$$
 -Q[W]\le -p(x)-P(x)\cdot y+C'\epsilon |y|^2
$$
with $C'$ independent of the cutoff for $\epsilon<1$. For $r>0$ use $r|y|-p\le r^2|y|^2/(4p)$, with p positive on singular sources. For $r=0$ use $p\ge0$. This gives the upper bound in (222.1).

Conversely use $S_yV_x$ and normalize. The nonnegative source square may be dropped, so the drop is bounded from below by
$$
 \frac{-p(x)-P(x)\cdot y-2\epsilon |y|^2}{G[S_yV_x]} .
$$
Along any sequence with $r^2/p$ bounded below by a positive constant choose $y=-2pP/r^2$. Then $|y|\to0$, the denominator tends to one, and division by $|y|^2$ gives the other inequality after sending $\epsilon$ to zero. The proof includes an infinite upper endpoint. If a diagonal sequence is needed, fix the cutoff first for each tolerance and then choose the trial close enough in that neighborhood. This order avoids any uniform differentiability assertion for collapsing cutoffs.
