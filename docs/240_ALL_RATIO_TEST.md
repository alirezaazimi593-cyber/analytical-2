# 240 — Exact comparison for every stiffness ratio without a growth assumption

[Least forces](236_ARRAY_REACTIONS.md) · [All-path estimate](238_ARRAY_INVERSE.md) · [Scalar peaks](227_INVERSE_ALLOCATION.md)

Keep bounded hard reactions in Stage 236. Drop the growth test entirely. Write $u(W)=H-A[W]$ on the unpenalized normalized cone, $z=RW$, and use the compact convex set of squared reactions $\mathcal M$ of Stage 238. For any compact convex nonempty $B\subset[0,\infty)^m$ define
$$
 S_B(d)=\max_{b\in B} b\cdot d,\qquad
 h_B(z)=\max_{b\in B}\sum_j |z_j|\sqrt{b_j}.
$$
Taking $B=\mathcal M$ gives $S_B=S$. Convexification precedes the square roots. For instance with two modal vectors $(1,0),(0,1)$, $h_B(z)=\|z\|_2$ by Cauchy–Schwarz. Maximizing only over those two modes would incorrectly give the maximum norm.

## 1. Exact finite compliance box

For fixed $\delta>0$, $H-\lambda(d)\le S_B(d)$ throughout $0\le d_j\le\delta$ if and only if every normalized feasible W satisfies
$$
 u(W)\le\max_{b\in B}\sum_j
 \left[2|z_j|\sqrt{b_j}+
 \frac{(|z_j|-\delta\sqrt{b_j})_+^2}{\delta}\right].
 \tag{240.1}
$$
Indeed on the positive box test the claimed inequality on every W, then minimize $\sum z_j^2/d_j+S_B(d)$ over d. Restrict first to $[\eta,\delta]^m$, $0<\eta<\delta$. The expression before maximization over b is continuous, convex in d and affine in b, so finite-dimensional convex minimax interchanges the two operations. Alternatively separate the convex epigraph of the coordinate costs with a supporting linear form at a minimizing d. For each j the scalar minimum on $(0,\delta]$ is attained at $\min(\delta,|z_j|/\sqrt{b_j})$ with the limiting conventions for zero data. This gives the displayed expression. Truncating below by $\eta$ increases each infimum by at most $\eta b_j$, by increasing smaller d to $\eta$, so the limit is uniform. Hard coordinates follow by taking their compliances to zero on fixed trials with those readings zero. This proves both implications.

## 2. A single sharp factor for the whole array

Let $\beta_*$ be the infimum of $\beta\ge0$ for which some finite $C\ge0$ gives
$$
 u(W)\le 2\beta h_{\mathcal M}(RW)+C|RW|^2
 \quad\text{on the normalized feasible cone}. \tag{240.2}
$$
Then
$$
 \boxed{\lim_{\delta\downarrow0}\sup_{0\le d_j\le\delta}
 \frac{H-\lambda(d)}{S(d)}=\beta_*^2 .}
$$
Use $0/0=0$ and positive over zero equal to infinity. An empty set of factors gives infinity. To prove necessity for any finite box bound $\beta^2$, use (240.1) with $B=\beta^2\mathcal M$ and bound the extra term by $|z|^2/\delta$. Conversely subtract the penalties from (240.2), maximize each linear minus quadratic term, and obtain
$$
 H-\lambda(d)\le\beta^2 S(d)/(1-C\delta)
 \qquad(C\delta<1).
$$
The two comparisons give equality by taking infima. Only a neighborhood of E needs testing in (240.2). Otherwise fields outside that neighborhood with $u>0$ and $|RW|\to0$ would converge along a subsequence into E by the compactness argument of Stage 238. Away from zero readings use $u\le H$ and increase C.

If any hard reaction is nonzero, (236.2) and the finite net argument give $\beta_*\ge1$. Equality is **necessary and sufficient** for the relative leading law of Stage 238 along all paths, with exact saturation on the zero-score faces in a small box. If all reactions vanish, the relative test is a finite saturation test, and its only values are zero and infinity.

## 3. The absolute law even when all reactions vanish

For each $\epsilon>0$ use $B_\epsilon=\mathcal M+\epsilon\mathbf1$. Then
$$
 H-\lambda(d)=S(d)+o(\|d\|_\infty)
 \quad(d\to0)
$$
holds along all paths if and only if for each $\epsilon>0$ there is $C_\epsilon<\infty$ with
$$
 u(W)\le2 h_{B_\epsilon}(RW)+C_\epsilon|RW|^2 . \tag{240.3}
$$
Necessity follows from (240.1) because $\epsilon\sum d_j\ge\epsilon\|d\|_\infty$. Sufficiency follows by completing squares as above with $S_{B_\epsilon}(d)=S(d)+\epsilon\sum d_j$, taking the small-box limit first and then $\epsilon\downarrow0$. The lower estimate of Stage 236 is uniform by the same net argument. Equivalently it suffices to prove the predicted first coefficient on **each fixed strictly positive ray**. For if $d_i/\|d_i\|_\infty\to a$ then eventually $d_i\le\|d_i\|_\infty(a+\epsilon\mathbf1)$, and monotonicity and continuity of S give the upper bound on letting $\epsilon$ vanish.

In the single normal row problem with all other restraints fixed, (240.3) reduces to $[H-A]_+\le 2\sqrt{F_*^2+\epsilon}\,a+C_\epsilon a^2$. For several pins it uses one joint moment set and does not assume any independent scalar limit. The conditions decide comparisons by variational inequalities on the unpenalized section. They do not establish that the predicted coefficient is universal for physical plates.
