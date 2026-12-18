# Stage 152 — A necessary and sufficient pinned-field test for bounded normal force

[Hard data](151_HARD_RESPONSE.md) · [Upper threshold](120_FORCE_THRESHOLD.md) · [Force envelope](130_FORCE_ENVELOPE.md) · [All scales](153_INVERSE_SCALES.md)

## 1. A scalar test valid at mixed and zero hard reactions

Keep the assumptions, fixed units and notation of Stage 151. For every singular source $x$ sufficiently near $S=B(E)$, set
$$
k(x)=\frac1{2\pi |P(x)|^2}\int_{S^1}g_{V_x}(s+|P(x)|e)\,de,\quad
t(x)=\frac{|P(x)|^2}{1+k(x)},\qquad
\alpha(x)=\frac{p(x)}{t(x)} .
$$
All denominators are positive since a singular source has nonzero flux and cannot have zero margin on the zero maximal flux branch. Define $c(n)=n(H-\lambda_n)$, $C_+=\limsup c(n)$, $C_-=\liminf c(n)$. Then
$$
\boxed{
\begin{aligned}
&\text{All normalized winning normal forces are eventually uniformly bounded}\\
&\iff C_+<\infty\\
&\iff \exists C<\infty,\ \epsilon>0:\quad
 |P(x)|^2\le C\,p(x)(1+k(x))
 \quad\text{for every singular }x\text{ with }\operatorname{dist}(x,S)<\epsilon .
\end{aligned}}
\tag{152.1}
$$
Here and below an empty singular family imposes no condition. The only field solve in this test is the pinned projection of Stage 119. In particular no continuation in the normal spring stiffness or auxiliary point load is required for the bound.

## 2. Exact upper coefficient

Use all sequences of singular $x_i\to BU$, $U\in E$, and extract the hard data of Stage 151 and $\alpha_i\to\alpha\in[0,\infty]$. Call each such collection a record. Its $F$ is the reaction of $U$. Use the curve $R$ of (151.3) or (151.4)–(151.5). Define its crossing $b$ by
$$
b=\inf\{f>F:R(f)\le\alpha\},\qquad \inf\varnothing=\infty .
$$
Thus $b=\infty$ if $\alpha=0$, $b=F$ if $\alpha=\infty$ or $\alpha\ge R(F+)$, and otherwise it is the unique root above $F$. Then
$$
\boxed{ C_+=\max\left\{F_*^2,\ \sup_{\rm records} b^2\right\}. }
\tag{152.2}
$$
For a diverging circle mean $b=\max(F,1/(8\alpha))$. For a bounded mean with $Dq=0$ one has $b^2=(1+k_0)\pi D_r/(6\alpha)$. Use the extended positive conventions at zero and infinity. The latter formula covers a flat direction of a rank-one matrix as well as zero curvature.

Proof. For fixed $f>F$,
$$
j_f(x_i)/t_i=\alpha_i-R_i(f)/t_i .
$$
The right side has strict eventual sign whenever $R(f)\ne\alpha$. Since $R$ is strictly decreasing and continuous, comparison at fixed loads on either side of the crossing shows
$\max(F,b(x_i))\to b$, where $b(x_i)$ is the Stage 120 force threshold. At $b=F$ use only upper tests and the floor $F$; at infinite crossing use arbitrarily large lower tests. Regular sequences have upper threshold at most the limiting hard reaction by Stage 119. Compactness of $E$, continuity of $B$ and $V_{BU}=U$ allow extraction at all approaches to $S$. Now (120.1) gives (152.2).

To prove (152.1), the force equivalence is Stage 130. Failure of the displayed inequality gives a sequence $\alpha_i\to0$, hence an infinite crossing. Conversely suppose $C_+=\infty$. Choose sources approaching $S$ whose Stage 120 thresholds tend to infinity. Regular sources are excluded after extraction. Pass to a record. Every fixed load above $F$ is eventually below threshold, so $\alpha\le R(f)$ for every such load. By (151.5), $\alpha=0$. This argument avoids assuming a rate of uniform decay in a family of varying cells.

## 3. Exact test for the predicted coefficient

It follows that
$$
\boxed{
c(n)\to F_*^2\quad\Longleftrightarrow\quad
\alpha\ge R(F_*+)\ \text{on every record}.
}
\tag{152.3}
$$
Indeed $\liminf c(n)\ge F_*^2$ by Stage 50, and $b\le F_*$ is exactly the stated comparison. Equality with infinity on both sides of the comparison means all fixed loads above the endpoint pass. At a finite limit all normalized winning forces converge to $F_*$ by the concavity secants. In particular if $F_*=0$, then the predicted law holds **exactly when**
$$
\frac{|P(x)|^2}{p(x)(1+k(x))}\longrightarrow0
\quad\text{along singular sources approaching }S.
\tag{152.4}
$$
For this last simplification we need $R(0+)=\infty$ also in the general bounded-mean case. Here is a direct proof.

For any unit cell with matrix $A$ and slope direction $q$, test nonnegativity at $z=-r q$, $0<r\le1$. From the split estimates on $P$ in Stages 141–142,
$$
\int |P(-rq,w)|\,d\nu(w)\le C r^2(1+|\log r|).
$$
Indeed for $s=|w|\le r$ use $s\log(r/s)\le r/e$ and the inner expansion. For $s>r$ use (141.1) and the uniform positive log moment from Stage 133. Thus $|b|\le1/r+r\|A\|+Cr(1+|\log r|)$. Taking $r=(1+\|A\|)^{-1/2}$ gives the improved slope estimate
$$
|b|^2\le C'(1+\|A\|).
$$
In (151.4) this implies $w(f)\ge c_D f^{-2}$ for $0<f\le1$ with $c_D>0$ for each fixed finite $D$. Integrate (151.5). Thus every finite $\alpha$ gives a strictly positive crossing at zero hard reaction. This proves (152.4) by subsequence compactness. No conclusion of finite saturation follows just from a vanishing inverse coefficient.

The tests settle which estimates on pinned fields are necessary as well as sufficient. They do not assert that those estimates hold for every plate. In particular a criterion for the predicted value and a criterion for existence of a possibly different limit are distinct.
