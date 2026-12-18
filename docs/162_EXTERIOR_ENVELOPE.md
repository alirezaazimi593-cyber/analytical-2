# Stage 162 — Exterior energy, force escape and all inverse scales

[Signed problem and cost](161_SIGNED_TILT.md) · [Threshold](120_FORCE_THRESHOLD.md) · [Dual minimum](153_INVERSE_SCALES.md)

Retain Stage 161 hypotheses and notation. All statements at one mode use a fixed sufficiently small disk for that mode. The resulting threshold is independent of this choice.

## 1. An exterior criterion for positive reactions

At each $U$ with $F=F_N(U)>0$ define
$$
\gamma_U=\limsup_{x\to BU,\ t>0}\frac{[-e(x)]_+}{C m},\qquad
m=\frac{t^2}{\log(1/t)},\quad C=4\pi D.
$$
Take zero on an empty family. Then
$$
\boxed{0\le\gamma_U\le1,\qquad
\limsup_{x\to BU} b(x)=\frac{F}{1-\gamma_U}.} \tag{162.1}
$$
Use $+\infty$ for zero denominator. Here $b(x)$ is the Stage 120 crossing, distinct from the signed multiplier $b_x$ of Stage 161. The first bound follows from $p\ge0$ and (161.2). For fixed $f>F$, if $1-F/f>\gamma_U$ then $j_f\ge0$ locally, including $t=0$. In the reverse strict case $j_f<0$ along a sequence. The baseline is $b(BU)=F$, also obtained by positive scaling approaching $BU$. Bracketing proves (162.1).

If all reactions are positive, Stage 120 and compactness yield
$$
\sqrt{C_+}=\sup_{U\in E}\frac{F_N(U)}{1-\gamma_U}.
$$
The local limsup is upper semicontinuous in $BU$ (use nested open balls), so the supremum is attained even if infinite. Thus unbounded winning forces occur exactly when some $\gamma_U=1$. The prediction $c(n)=n(H-\lambda_n)\to F_*^2$ is equivalent to $\gamma_U\le1-F_N(U)/F_*$ at every mode. For mixed reactions take also the supremum of the zero-reaction local crossings as in (158.4). These results use the exterior projection only at positive modes. They do not require a continuum of displaced hard eigenproblems.

## 2. A finite upper endpoint and the lower endpoint

Assume all reactions positive and $C_+<\infty$. For any sequence $n_i\to\infty$ use all subsequences paired with $x_i\to BU$, $t_i>0$, having
$$
n_i C m_i\to y\in(0,\infty),\qquad -e_i/(C m_i)\to g\in\mathbb R .
$$
Do not clip the signed ratio here. With $F=F_N(U)$ put
$$
V_F(y,g)=
\begin{cases}
F^2+yg,& y\le2F^2,\\
3(yF/2)^{2/3}-y(1-g),& y>2F^2 .
\end{cases}
$$
Then
$$
\boxed{\limsup_i c(n_i)=\max\{F_*^2,\ \sup V_F(y,g)\}.} \tag{162.2}
$$
In particular taking the infimum of this right side over increasing integer sequences gives $C_-$ by Stage 117. The only source observations are the signed-disk energy and tilt.

**Proof.** Let $d_n(x)$ denote minus the minimum of $Q+|B\cdot-x|^2+na^2$ on $K$. By (153.3)
$$
nd_n(x)=\min_{f\ge0}\left\{\frac{n}{n-M}f^2-nj_f(x)\right\}.
$$
On a retained pair, $np$ stays bounded. Since $j_f\le p$, testing any fixed $f>F$ bounds the minimizing loads. A limit below $F$ is impossible by strict negativity of $j_f(BU)$ there. At any limiting load $f\ge F$ use monotonicity to bound $j$ from above by its value at $f+\epsilon$, apply (161.2) and send $\epsilon$ to zero. The matching upper tests at fixed loads give the limit
$$
\inf_{f\ge F}\{f^2+yF/f-y(1-g)\}=V_F(y,g).
$$
The minimizing load is $\max(F,(yF/2)^{1/3})$. The auxiliary minimizers converge strongly to $U$ by Stage 153 and furnish $c(n)\ge nd_n(x)/G[Y]$.

Conversely use actual winners $W_i\to U$, $x_i=BW_i$ along a subsequence realizing the limsup. Then $c(n_i)\le n_i d_{n_i}(x_i)$. Sources with $t_i=0$ give at most $F^2$ in the limit by fixed loads. For $t_i>0$, $g_i=-e_i/(Cm_i)$ has upper limit at most $\gamma_U<1$. If $y_i\to\infty$, choose fixed $f>F$ with $1-F/f>\gamma_U$. The objective tends to minus infinity, impossible. If $y_i\to0$, fixed loads give at most $F^2$ on sending $f\downarrow F$. For finite positive limiting $y$, $g_i\to-\infty$ is impossible by the same fixed-load test. This exhausts the alternatives and proves (162.2).

## 3. No scale ambiguity at a strict peak

Suppose $F_*<B_*=\sqrt{C_+}<\infty$. A sequence has $c(n_i)\to B_*^2$ exactly when **every subsequence** has a further subsequence with an exterior pair satisfying
$$
\boxed{g=\gamma_U=1-F/B_*,\qquad y=2B_*^3/F.} \tag{162.3}
$$
Indeed the upper test at $f=B_*$ in the infimum bounds $V_F$ by $B_*^2$, with equality requiring $g=1-F/B_*$ and stationarity in $f$ since $B_*>F$. Necessity follows using actual winners as in the upper proof, avoiding any assumption of attainment over abstract pairs. Sufficiency follows from the lower trial and subsequence characterization of convergence. In particular no oscillation is possible if a maximizing mode has a continuous path of exterior sources tending to $BU$ with $t>0$ and $g_i\to\gamma_U$ along the path. The intermediate value theorem supplies $Cm=2B_*^3/(nF)$ on arbitrarily short tails, hence for all sufficiently large $n$ with choices tending to $BU$.

If instead a mode has $\gamma_U=1$ along such a continuous path, each fixed $f>F$ gives $j_f<0$ on a tail. The continuous opening there is positive and tends to zero. Choosing it equal to $f/(n-M)$ as in Stage 120 gives $\liminf c(n)\ge f^2$ for every such $f$, so $c(n)\to\infty$. A limsup alone does not supply the path.

## 4. Exact calibration against independent pin motion

The signed tilt also recovers the independent flux without differentiating the moving contact set. With $U$ fixed and $F>0$, let $r$ be the magnitude of the flux of the **fully pinned** projection of Stage 129. Then locally $r=0$ exactly when $t=0$, and
$$
rsim 2Ftqquad(t>0, x\to BU).
$$
In fact the **vector** estimate holds:
$$
P(x)=2b_x T(x)+O(t/\sqrt{\log(1/t)}).
$$
Take the material derivative of $I_x$ at the signed projection with respect to a smooth interior translation of the field supported strictly within the signed disk and constant near zero. The signed problem with linear work $2b_x a$ is stationary along this motion in both directions by the exterior inequality. The derivative of the point value is $-T(x)$ in vector notation by (161.1), so the derivative of $I_x$ equals $2b_xT(x)$. The quadratic point penalty has zero derivative here. At the fully pinned projection the derivative of the part without point penalty is $P(x)$ by Stage 129. The two derivatives of that part differ by at most a constant times the bending distance by the material Lipschitz estimate there. The distance is $O(\sqrt m)$ by the coercive minimizing inequality and $p-e$ in (161.2). At $t=0$ the two fields coincide and the derivative vanishes. This proves the vector estimate and both claims since $b_x\to F>0$. In particular $\log(1/r)\sim\log(1/t)$.

Keep the sign in $\widehat\gamma_U=\limsup_{t>0,\ x\to BU}(-e/(Cm))$, with empty value $-\infty$. The mode-restricted logarithmic drop of [Stage 158](158_LOG_DROP.md) satisfies
$$
\boxed{L_U=\frac{F^2}{4\pi D(1-\widehat\gamma_U)}.} \tag{162.4}
$$
Indeed $p/(Cm)=1+e/(Cm)+o(1)$ is strictly positive for nonzero flux. Apply (158.1) and the flux equivalent, interpreting the two extreme ratios by limits. This distinguishes even drops below the force threshold, where clipping the signed ratio to zero would lose information.
