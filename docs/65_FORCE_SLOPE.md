# Stage 65 — A sharp kernel bound, finite-mode slope test and one-index stiffness sequence

[Pressure collapse](60_PRESSURE_COLLAPSE.md) · [Cluster obstruction](62_CLUSTER_OBSTRUCTION.md) · [Finite envelopes](63_FINITE_ENVELOPES.md) · [Checks](../verification/single63_65.py)

## 1. Quantitative alternative at a physical coincident bolt

Keep the normal point and shear patch at the **same fixed site**. Let $n$ denote the normal stiffness, $H$ the hard stress, $\lambda_n$ the finite stress, $\delta_n=H-\lambda_n$ and $N_n=n g_n(s)$ on any $G$-unit finite critical field. Include finite, zero or hard physical shear with the original supports. No derivative or lower support of the hard stress as a function of site is assumed. The local gap is $C^1$ at the finite pin by Stage 60.

For any sequence converging strongly to a hard mode $W$ with finite supporting force $F$, the cutoff identity in Stage 60 implies $\liminf N_n\ge F$. Suppose on a subsequence $N_n\ge F+\eta$, $\eta>0$. Then
$$
\boxed{\liminf\frac{\sqrt{\pi D_r n}\,|\nabla g_n(s)|}{N_n}
\ \ge\sqrt{2-\mathrm e/2}.} \tag{65.1}
$$
In this formula $\mathrm e$ is Euler's number. If $F>0$ and $N_n$ remains bounded on the excess subsequence, this ratio tends to infinity. The gradient here is the actual **spatial gap slope** of the finite mode, not the total placement derivative of the optimized stress. The result is independent of aspect ratio and spectral index.

## 2. Derivation

The best lower constant for the kernel derivative $D=tK_t$ of (60.4) over $t\ge1,-1\le x\le1$ is
$$
c_*=2-\mathrm e/2 .
$$
Indeed in Stage 60 variables $a=1/t,\ v=1+a^2-2ax$, write
$$
D=\frac{(1+v)\log(v)/2+1-v}{a^2}+1-\tfrac12\log v .
$$
For $v<1$ the proof in Stage 60 gives $D\ge1$. For $1\le v\le4$ the numerator of the fraction is nonnegative, so $a\le1$ gives $D\ge2-v+(v/2)\log v$. Its minimum is at $v=\mathrm e$, attained for $t=1,\ x=1-\mathrm e/2$. This proves sharpness of the **kernel** bound, not optimality of the resulting mechanical inequality.

Use (60.5) and the notation of Stage 60, in particular $l=l_n$ the nearest contact distance, $A=8\pi D_r N_n/n$ and $B=8\pi D_r\nabla g_n(s)\cdot e_n$ in the nearest direction. The cutoff pressure satisfies $M_n-N_n\to\int\chi\,d\mu-F$. Since $N_n\ge\eta$ and the limiting punctured mass in shrinking disks tends to zero, for every $c<c_*$ sufficiently close to $c_*$ one can first fix a disk and then take $n$ large so that
$$
l C_n'(l)\le-c N_n.
$$
This follows from the estimate $(1-c_*)M_n-N_n+O((1+N_n)l^\alpha)$ and $l\to0$. The exact double-zero identity yields
$$
-B\ge 2A/l+c N_n l\ge 2\sqrt{2AcN_n}.
$$
Division by $8\pi D_r$ proves (65.1) after increasing $c$ to $c_*$. If $F>0$ and $N_n$ is bounded, $n l^2\log(1/l)$ stays bounded by (60.6), so $-B\ge2A/l$ gives the stronger assertion. In particular any excess contact must lie in the open half-plane opposite the slope for **every** nearest direction. Two opposite nearest contacts exclude such excess.

## 3. Force law from a sparse family of finite fields

Take **any** strictly increasing $n_i\to\infty$ with $n_{i+1}/n_i\to1$. At each $n_i$ it suffices to find *one* normalized critical mode satisfying for a fixed $\gamma<\sqrt{2-\mathrm e/2}$, $\gamma\ge0$,
$$
\sqrt{\pi D_r n_i}\,|\nabla g_{n_i}(s)|\le\gamma N_{n_i}. \tag{65.2}
$$
Assume each hard mode has finite force, without assuming these forces uniformly bounded or that the active set is discrete. Then
$$
\boxed{\lim_n n(H-\lambda_n)=\max_{W\in E}F_N(W)^2,\quad
\lim_n N_n=\max_{W\in E}F_N(W).} \tag{65.3}
$$
The second limit holds for every selection at every stiffness. In (65.2) one may instead require zero slope or two opposite nearest contacts whenever the opening is positive. For example, reflection in the bolt point preserving the gap of the chosen field suffices. Geometric symmetry alone does not force every individual critical field to have this property. If a hard force is infinite then the inverse quantity already diverges by (50.2).

To prove the assertion, select the indicated fields. Strong subsequential compactness, (65.1) and the cutoff lower bound show that their forces tend to the limiting mode's force on each convergent field subsequence. In particular their limsup $L$ is finite and attained as a hard-mode force. For every $i$ the affine trial at $n_i$ gives
$$
\lambda_{n_{i+1}}-\lambda_{n_i}\le(n_{i+1}-n_i) N_{n_i}^2/n_i^2.
$$
If the force and ratio on the tail are bounded above by $L+\epsilon$ and $1+\epsilon$, sum the inequalities using
$$
(n_{i+1}-n_i)/n_i^2=(n_{i+1}/n_i)(1/n_i-1/n_{i+1}).
$$
Thus $n_i\delta_{n_i}\le(1+\epsilon)(L+\epsilon)^2$. Monotonicity and the ratio condition extend the upper limit to all $n$. The Stage 50 lower bound gives equality and attainment. Secants as in Stage 60 then give the force assertion. This argument uses no integration over stiffness.

## 4. One sequence with no hidden stiffness limits

There is a subtlety in replacing the nested cluster formulas of (61.6). No universal error rate for a finite polynomial list is given. Evaluating a growing stiffness at a matching list index need not approximate its scaled deficit. The following finite recurrence resolves that synchronization problem. Fix units, a site and shear. Use the same grid at hard normal and every finite stiffness.

At stage $j$ use the Stage 63 stress intervals for hard normal and each positive integer stiffness up to $j$. Denote their midpoints by $m_j^\infty,m_j^k$. Use the following synchronized index:
$$
\boxed{t_j=1+\min\left(j,\ \min_{1\le a\le j}
\{(j-a)+r_a\}\right),\qquad
r_a=\sum_{k=1}^a [1-k^2 W_{a,k}]_+.} \tag{65.4}
$$
Here $W_{a,k}$ is the largest of the hard-plus-finite width sums at stage $a$ for integers $1,\ldots,k$. Keep the best earlier endpoints at each integer. For clarity use $q_j=t_j-1$ and the following interpolation of integer samples, with no rounding of an unknown real input. Put
$$
d_{j,k}=[k(m_j^\infty-m_j^k)]_+,\qquad
z_j=\sum_{k=1}^j[1-|q_j-k|]_+\frac{d_{j,k}}{1+d_{j,k}} . \tag{65.5}
$$
The unused weight when $q_j<1$ contributes zero.

For fixed $k$ the width tends to zero by Stage 63. Thus $r_a$ is nondecreasing, unbounded and at most $a$. The clipped running value $q_j$ is nondecreasing, grows by at most one per step and diverges, with $q_j\le r_j$. In fact $q_1=r_1$ and $q_{j+1}=\min(q_j+1,r_{j+1})$. The positive summands in $r_j$ are an initial segment because $W_{j,k}$ is nondecreasing in $k$. Therefore any integer $k$ with positive interpolation weight satisfies $k\le\lceil q_j\rceil\le\lceil r_j\rceil$ and $k^2 W_{j,k}<1$. This gives
$$
|d_{j,k}-k\delta_k|\le k W_{j,k}/2<1/(2k).
$$
The displayed ceiling is used only in the proof. Every term of the recurrence is obtained by finite absolute-value arithmetic and the finite envelopes. The compactified values $\varphi(k\delta_k)$, $\varphi(v)=v/(1+v)$, need not have symmetric small increments. However, for $m\ge k$,
$$
\varphi(m\delta_m)\le\varphi(k\delta_k)+(m/k-1).
$$
This one-sided estimate is enough. An arbitrarily late high value at integer $k$ has comparably high values at $k-2,k-1$. An arbitrarily late low value has comparably low values at $k+1,k+2$. Since $q_j$ crosses every interval of length one, the interpolants capture both extrema asymptotically. The reverse inequalities follow from convex interpolation and the vanishing errors. Stage 61's integer sandwich gives the same extrema for real stiffness. For intermediate cluster values one can use the upward crossing from any low to a later high: positive increments of the interpolants tend to zero by the same one-sided estimate and $0\le q_{j+1}-q_j\le1$.

Thus **one explicit sequence** has exactly the compactified cluster interval of the continuum scaled deficit. Wherever the inverse coefficient is unique, including under Section 3, $z_j$ converges to its compactification and the single telescope of Stage 64 applies. In the absence of a uniqueness theorem this statement is about the cluster set of a sequence, not a formula returning two endpoints in finite operations. Convergence of $z_j$ for all physical data is not proved here. Stage 62 shows why a general argument must use more than the abstract spectral split.

## 5. A weaker growth condition when all hard reactions are positive

For any finite limiting $F>0$ the two separate bounds in Stage 60 can be combined quantitatively. Along the excess subsequence (60.5) they give
$$
l^2\le C/n,\qquad l^2\log(1/l)\le C N_n/n .
$$
Indeed the proof of the second uses $A=8\pi D_r N_n/n$ and absorbs the $O(N_n l^2)$ term by the first bound, so it remains valid even when $N_n$ grows. Thus $\log(1/l)\ge (\log n)/3$ eventually, in fixed units. Using $-B\ge2A/l$ gives
$$
\boxed{n|\nabla g_n(s)|^2\ge c(W,\eta)\,N_n\log n} \tag{65.6}
$$
eventually on that subsequence, with a strictly positive constant. No uniformity over limiting modes is required. Consequently if every hard reaction is positive and finite, (65.3) holds as soon as one can select critical modes at $n_i$ as in Section 3 with
$$
|\nabla g_{n_i}(s)|=o\!\left(\sqrt{\log(n_i)/n_i}\right).
$$
Otherwise a convergent subsequence with a fixed force excess would contradict (65.6) since $N_{n_i}\ge\eta$. The argument in Section 3 then applies unchanged. This allows unbounded scaled slopes $\sqrt n|\nabla g_n(s)|$ and does not assume any estimate on $H(p+y)$. For a zero-force limiting mode the logarithmic gain in this proof fails.

The missing general step is to exclude, or determine the asymptotics of, sequences with persistent pressure excess and the large slopes above. The kernel bound is a necessary consequence of excess. It cannot itself be used as evidence that the slopes stay below that bound.
