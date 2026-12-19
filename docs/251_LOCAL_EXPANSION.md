# 251 — The joint stress expansion at a moving rigid mode

[Contact variations](249_CONTACT_COST.md) · [Layout derivatives](250_SECOND_TRANSPORT.md) · [Position selection](252_QUADRATIC_PLACEMENT.md)

Assume Stages 249 and 250 at a normalized rigid winner U, with $\mathcal J=Q+B$ strictly positive on nonzero elements of Y. Let $d$ be a vector of changes of the centers. For each normal and shear row let $\eta_j\ge0$ denote compliance, with zero imposing a hard equality. No relative rates are imposed. Define $\lambda_U(d,\eta)$ as the minimum on the old normalized contact cone in a fixed sufficiently small closed ball about U after applying the transport of Stage 250. Its quotient is
$$
 H+\frac{Q_d[W]+\sum_{\eta_j>0}(RW)_j^2/\eta_j}{G_d[W]},
 \quad G[W]=1,\qquad (RW)_j=0\text{ if }\eta_j=0.
$$
This is a local variational value. It is not a continuation of an arbitrarily chosen eigenvector.

## 1. Local coercivity in the presence of the contact constraints

For W near U on the normalized cone, there are $c>0,C<\infty$ such that
$$
 Q[W]+2r\cdot RW\ge c\|W-U\|^2-C|RW|^2. \tag{251.1}
$$
In fact, write $W=U+hZ$, $h=\|W-U\|$, and divide the left side by $h^2$. The result is $Q[Z]+2\Lambda(W)/h^2$. If this has no uniform strictly positive lower bound for sufficiently small h and sufficiently small $|RW|/h$, choose a sequence with both tending to zero and limsup of the quotient at most zero. For any nonzero weak limit of Z, (249.1) and weak lower semicontinuity contradict positivity of $\mathcal J$. For a zero weak limit coercivity of $A+|R|^2$ and compact G give the contradiction. Away from the small-ratio regime use $Q[Z]\ge-\|Q\|$ and nonnegative pressure work, raising C. In particular U is isolated among the rigid winners. If every winner at this layout passes this test then there are only finitely many by compactness.

## 2. Formula and displacement of the mode

Define
$$
 c_U d=Q'_d[U],\quad \mathcal J(Z_d,Y_1)=-Q'_d(U,Y_1)
 \quad(Y_1\in Y),\quad Z_d\in Y .
$$
Here primes use d as a direction at zero. The linear equation has a unique solution by coercivity on Y. Put
$$
 K_U(d)=\tfrac12 Q''_{dd}[U]-(c_U d)G'_d[U]-\mathcal J[Z_d].
$$
Then, uniformly as $d,\eta\to0$,
$$
 \boxed{\lambda_U(d,\eta)
 =H+c_U d+K_U(d)-\sum_j\eta_j r_j(U)^2
 +o(|d|^2+\|\eta\|_\infty).} \tag{251.2}
$$
For each minimizing pulled-back field W, with $h=(|d|^2+\|\eta\|_\infty)^{1/2}$,
$$
 W=U+Z_d+o(h),\qquad
 \sum_{\eta_j>0}\eta_j\left((RW)_j/\eta_j-r_j\right)^2=o(h^2). \tag{251.3}
$$
Readings for the physical unit-G field require division by $\sqrt{G_d[W]}=1+O(h)$, which does not alter the weighted assertion. In particular at $d=0$ the ordinary inverse law and force convergence along positive fixed ratios follow without assuming them in advance. The pressure term in the linear solve is required even if pressure is supported on a curve of zero area.

## 3. Proof

Choose the ball in (251.1) so $G_d$ stays positive. The quotient minimum exists by weak compactness, compact geometric work and lower semicontinuity. Compare to the trial U and let $q_d=Q_d[U]/G_d[U]=O(|d|)$. With $a=\|W-U\|$, the form-norm bounds and $G[W]=G[U]$ give
$$
 0\ge Q_d[W]-q_d G_d[W]+\sum (RW)_j^2/\eta_j
 \ge c a^2-O(|d|a)-2r\cdot RW-C|RW|^2+\sum (RW)_j^2/\eta_j .
$$
Use the hard-row convention in every sum. Absorb the finite C and complete squares, retaining a positive fraction of the penalty. This gives $a=O(h)$, $\sum(RW)_j^2/\eta_j=O(h^2)$ and $|RW|=O(h^2)$. In particular the artificial ball boundary is inactive. The exact expansion of the same expression around U gives $\Lambda(W)=O(h^2)$.

Take any subsequence with $d/h\to v$ and $\eta_j/h^2\to\beta_j$, and extract $Y_h=(W-U)/h\rightharpoonup Z$. Then $RY_h\to0$ and $Z\in Y$. Subtract $H+c_U d$ from the quotient and divide by $h^2$. Its expansion is
$$
 \begin{aligned}
 &\tfrac12 Q''_{vv}[U]-(c_Uv)G'_v[U]
 +2Q'_v(U,Y_h)+Q[Y_h]+2\Lambda(W)/h^2\\
 &\quad-\sum_j\beta_j r_j^2
 +h^{-2}\sum_{\eta_j>0}\eta_j\big((RW)_j/\eta_j-r_j\big)^2+o(1).
 \end{aligned}
$$
The denominator correction uses only the first derivative of G. The quadratic transport term uses the second derivative on U alone, because the mixed term requires one derivative and the quadratic increment only continuity. By (249.1) the variable part has lower bound $\mathcal J[Z]+2Q'_v(U,Z)$ plus any remaining nonnegative square. Minimization on Y gives $-\mathcal J[Z_v]$.

For the matching trial use (249.2) with $Z=Z_v$, taking the prescribed readings **before normalization** to be $\eta_j r_j$. This uses the same construction with bounded varying $z_j=\eta_j r_j/h^2$, nonnegative on normal components. Taking the shear correction relative to these exact targets and normalizing multiplies each reading by the same $1+o(1)$, so even vanishing ratios have negligible weighted error. Hence all lower bounds are attained in the limit. The strict quadratic minimum forces $Z=Z_v$. Equality also forces the weighted square to vanish and $A[Y_h-Z]\to0$ by weak polarization, compact G and (249.1). Coercivity with R gives strong convergence. Compactness of the scaled parameters and linearity of $Z_v$ prove the uniform little-oh and (251.3).

If every rigid winner passes the hypotheses, the actual stress is the least of these finitely many local values for all sufficiently small parameters. Indeed any escaping global winners have a strongly convergent subsequence into the rigid set by Stage 241, also after pulling back and restoring the old normalization. No unknown modal branch selection appears in (251.2).
