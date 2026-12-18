# Stage 153 — The lower inverse endpoint and the scales of exceptional sources

[Fixed-load curves](151_HARD_RESPONSE.md) · [Upper coefficient](152_FORCE_BOUND.md) · [Earlier interval test](125_PROJECTED_ENDPOINTS.md) · [Force selection](130_FORCE_ENVELOPE.md)

## 1. The formula

Keep all assumptions and definitions of Stages 151–152. For any real sequence $n_i\to\infty$ define $\mathcal D(n_i)$ as follows. Take **any subsequence** and pair it with singular sources tending to $BU$ for some normalized hard winner $U$. Extract the Stage 152 record, including $\alpha=\lim p(x_i)/t_i$, and also
$$
y=\lim n_i t_i\in[0,\infty].
$$
All such joint limits belong to $\mathcal D(n_i)$. They use the pinned projection only. Equivalently the reciprocals $1/n_i$ label a sequence of positive scales approaching zero, with no stress computations at those scales.

For $0<y<\infty$ and $\alpha<\infty$ define
$$
\mathcal V=\inf_{f>F}\{ f^2+y[R(f)-\alpha]\}.
\tag{153.1}
$$
Ignore boundary pairs in this supremum. A separate admissibility condition below handles escaping scales. Put
$$
\mathcal M(n_i)=\max\{F_*^2,\sup_{\mathcal D(n_i)}\mathcal V\},
$$
using the baseline alone if there are no retained records. When $C_+<\infty$, for every sequence,
$$
\boxed{\limsup_i n_i(H-\lambda_{n_i})=\mathcal M(n_i),\quad
C_-=\inf_{n_i\to\infty}\mathcal M(n_i),\quad
C_+=\sup_{n_i\to\infty}\mathcal M(n_i).}
\tag{153.2}
$$
For the last two operations it suffices to consider increasing integer labels in fixed stiffness units by Stage 117. Thus all cluster values are specified by the pinned data with the earlier interval convention. The formula is an ordered limiting representation, not a finite decision procedure for whether an exceptional source sequence exists.

## 2. Coercive dual and the threshold at the limiting hard force

For $n>M$ and any source $x$ let $Y$ minimize $Q[Y]+|BY-x|^2+n a(Y)^2$ over $K$. Let $d_n(x)$ be minus this minimum. Then
$$
n d_n(x)=\min_{f\ge0}\left\{\frac{n}{n-M}f^2-n\,j_f(x)\right\}.
\tag{153.3}
$$
Here $-j_f(x)$ is the release minus the margin. Indeed completing the square gives the upper bound for $nd_n$ for each $f$. At $\widehat f=(n-M)a(Y)$, $Y$ satisfies exactly the first variation of the strictly convex problem defining $j_{\widehat f}$. Hence equality holds. For $x_i\to BU$ and $n_i\to\infty$ one has $Y_i\to U$ strongly. To check this, test by $U$, use coercivity of $\mathcal A$ to bound $Y_i$ and force $a(Y_i)\to0$, and use weak lower semicontinuity to identify the limit with the unique pinned minimizer $V_{BU}=U$. Equality of coercive norms gives strong convergence. In particular $G[Y_i]\to1$.

For a finite retained pair $(y,\alpha)$ the minima in (153.3) converge to (153.1). Fixed $f>F$ gives the upper bound by Stage 151. Minimizing loads stay bounded because $n_i p_i$ is bounded and release is nonnegative. No cluster load can be strictly below $F$: there the limiting $j_f(BU)$ is strictly negative by Stage 120 and continuity, giving divergence of the scaled objective. At a cluster load $f>F$, use the varying-load convergence of Stage 151. At $F$ itself, compare the decreasing release to that at any fixed $F+\epsilon$, then let $\epsilon$ decrease to zero. The lower limit is at least $F^2+y(R(F+)-\alpha)$, with infinity allowed. This proves convergence without assuming that (151.2) is uniform down to $F$.

## 3. Which boundary sequences can contribute

For every retained finite pair, reusing $Y_i$ as a Rayleigh trial gives
$$
n_i(H-\lambda_{n_i})\ \ge\ n_i d_{n_i}(x_i)/G[Y_i].
$$
This proves its contribution to the lower bound for the limsup. For the reverse bound take actual unit winners $W_i$ on a subsequence realizing the limsup and put $x_i=BW_i$. Then $n_i(H-\lambda_{n_i})\le n_i d_{n_i}(x_i)$ by using $W_i$ in the auxiliary minimum. Compactness gives $W_i\to U$ after extraction. On regular sources use (119.2) with $y=x_i$ or the threshold upper bound (120.1) to get at most $F^2$. On singular sources a fixed $f>F$ gives the bound
$$
c(n_i)\le\frac{n_i}{n_i-M}f^2+y_i[R_i(f)/t_i-\alpha_i].
\tag{153.4}
$$
If $y=0$, discard the nonpositive margin and send $f\downarrow F$. If $y>0$ and $\alpha=\infty$, or $y=\infty$ and $\alpha>0$, choose fixed $f$ with $R(f)<\alpha$ to obtain a contradiction. When $C_+<\infty$, the remaining possibility $y=\infty,\alpha=0$ is excluded by (152.1). Together with the universal lower trial of Stage 50 this proves (153.2).

## 4. Exact lower endpoint even when the upper endpoint is infinite

For this case add **one scalar cutoff per singular source**, independent of the sequence of stiffness labels. It uses an opening-one section of the original cone. It is not claimed to follow from the local profile alone. Define
$$
n_0(x)=\max\left(0,\ \sup_{Z\in K,\ a(Z)=1}
\left[-Q[Z]-|BZ|^2+\frac{(x\cdot BZ)_+^2}{|x|^2}\right]\right).
\tag{153.5}
$$
Singular sources approaching $S$ are nonzero. For $n>M$, $d_n(x)>0$ exactly when $n<n_0(x)$. Indeed a strict negative trial has positive opening by hard stability. Write $W=Z/\tau$, $\tau>0$. After multiplying by $\tau^2$, minimize $|BZ-\tau x|^2$ over positive $\tau$, using an infimum at zero if needed. Strict inequalities persist there. Finiteness follows since $p(x)>0$ and $j_f(x)\uparrow p(x)$, so (153.3) with a fixed load of positive value eventually gives $d_n(x)<0$. One evaluation is by dense cone trials of [Stage 115](115_ANALYTICAL_SOLUTION.md) at zero normal stiffness, dividing positive-opening trials by their openings. Use the condensed bending fields, or project the uncondensed dense family to them. Continuity and positive rescaling give the same supremum. No normal stiffness sweep occurs in (153.5).

Call a label sequence admissible if on **every** subsequence paired with singular sources approaching $S$ such that $n_i t_i\to\infty$ and $\alpha_i\to0$, one has $\limsup n_0(x_i)/n_i\le1$. Then without a boundedness assumption,
$$
\boxed{ C_-=\inf_{\text{admissible }(n_i)}\mathcal M(n_i). }
\tag{153.6}
$$
Use infinity for the infimum over no sequences. In particular if (152.1) fails, a unique extended limit exists exactly if every admissible sequence has infinite $\mathcal M$, including the vacuous case.

Proof. Whenever $c(n_i)$ stays bounded, the sequence is admissible. Otherwise pass to a violating subsequence with $n_0(x_i)>(1+\epsilon)n_i$. Put $m_i=(1+\epsilon)n_i$. By (153.3) and $d_{m_i}(x_i)>0$, every $j_f(x_i)$ is at most $f^2/(m_i-M)$. At stiffness $n_i$ the minimized expression is therefore bounded below by a fixed positive multiple of $f^2$. For bounded loads $0\le f\le K_0$ with $K_0>F$, it is also at least
$$
n_i t_i\left(R_i(K_0)/t_i-\alpha_i\right)\to\infty
$$
by monotonicity and (151.2). Since $K_0$ is arbitrary, the minimum diverges. The trial inequality of Section 3 contradicts boundedness. If $C_-<\infty$, a sequence attaining it is therefore admissible and $\mathcal M(n_i)\le C_-$ by Section 3.

Conversely take any admissible sequence with finite $\mathcal M(n_i)$ and fix $\epsilon>0$. Use labels $m_i=(1+\epsilon)n_i$. In the upper-bound argument of Section 3 the escaping case now cannot contribute positive values: admissibility gives $n_0(x_i)<m_i$ eventually on that subsequence. Thus $\limsup c(m_i)\le\mathcal M(m_i)$. Each finite pair has the same record and its $y$ is multiplied by $1+\epsilon$. Since $f^2\ge0$ in (153.1), its new value is at most $(1+\epsilon)$ times its old value. The baseline obeys the same comparison. Hence $C_-\le(1+\epsilon)\mathcal M(n_i)$. Let $\epsilon\downarrow0$. This also handles $C_-=\infty$ by contradiction. This argument avoids using a bounded-load asymptotic for a minimizing load that could escape to infinity.

## 5. Exact scale matching at a finite anomalous upper endpoint

Suppose $F_*^2<C_+=b_*^2<\infty$. Then $C_-=C_+$ **if and only if** every sequence of labels tending to infinity admits a subsequence and a singular record with
$$
\boxed{\alpha=R(b_*),\qquad y=b_*/w(b_*).}
\tag{153.7}
$$
Indeed every record satisfies $R(b_*)\le\alpha$ by (152.2). Testing (153.1) at $b_*>F$ gives at most $b_*^2$. Equality requires the first condition, and the strictly convex objective has derivative $2b_*-2y w(b_*)$ there. This proves sufficiency by Section 3 applied also to a sequence approaching $C_-$. For necessity, if all values tend to $b_*^2$, take actual winners along any label sequence. The upper-bound extraction in Section 3 forces a retained finite record with value at least $b_*^2$, hence equality. This avoids assuming abstract attainment of an arbitrary supremum.

In the divergent-mean case the two conditions read $\alpha=1/(8b_*)$ and $y=16b_*^3$. In the bounded-mean case with $Dq=0$ they become $\alpha=(1+k_0)\pi D_r/(6b_*^2)$ and $y=6b_*^4/[(1+k_0)\pi D_r]$. In the latter case $n_i p_i\to b_*^2$, whereas in the former $n_i p_i\to2b_*^2$. For general bounded profiles the scale is determined by (151.4).

The selection test (153.7) uses a limiting direction and scale derived from the pinned source, rather than assuming a connected family of negative fixed-load values. No assertion of automatic scale matching for arbitrary plate geometries is made.
