# 265 — A stiffness-independent test for the second inverse coefficient

[Ray data](264_RAY_TEST.md) · [Local expansion](256_SECOND_COEFFICIENT.md) · [Global rate tests](255_GENERAL_ENDPOINTS.md)

Keep the fixed-array general setting of Stage 264. Write $\lambda_t$ for the least stress with compliances $\beta_j/t$ and H for the rigid stress. Let F be **any finite positive candidate** for the square root of the leading coefficient. In particular take $F=\sup_E(\sum_j\beta_j r_j^2)^{1/2}$ when finite and positive. The formulas use only normalized feasible fields with permanent hard constraints, the unpenalized work A, and the total reading b of Stage 264.

## 1. Second upper endpoint

For $G[W]=1$ and $b=b(W)>0$ set
$$
 L_F(W)=\frac{H-A[W]-2Fb}{2b^2},\qquad
 K_F=\lim_{\epsilon\downarrow0}\sup_{0<b\le\epsilon} L_F(W).
$$
Empty suprema here count as minus infinity. Then, with both signs of infinity allowed,
$$
 \boxed{\limsup_{t\to\infty}t^2\{H-\lambda_t-F^2/t\}=2F^2 K_F.}
 \tag{265.1}
$$
This criterion uses **no** contact topology, kernel or pressure hypotheses. The sign convention is for the loss, opposite to the second coefficient of the stress.

For every field the exact scaled excess is
$$
 t^2(H-A[W]-t b^2-F^2/t)
 =2(tb)^2 L_F(W)-t(tb-F)^2.
$$
Setting $t=F/b$ gives the lower bound. If $K_F$ is bounded above, for any real $k>K_F$ use $H-A[W]\le2Fb+2k b^2$ for small b. The supremum of $2Fb-(t-2k)b^2$ is $F^2/(t-2k)$ at large t. Large b are immaterial since $H-A[W]\le H$, and fields with zero b have nonpositive unscaled gain. Thus the limsup is at most $2F^2 k$. This proves (265.1), including $K_F=-\infty$. A finite K forces the first upper endpoint to be $F^2$ but alone does not establish a first lower endpoint unless the reaction recovery or another lower bound is available.

In the ray chart of Stage 264, for $0<s\le\tau$,
$$
 L_F=\frac{u-s q/2-F a\sqrt{1+s^2G[Z]}}{s a^2}.
$$
Hence $K_F$ is the supremum of the local limiting suprema as $s\downarrow0$ over hard modes U. Indeed every sequence with $b\to0$ and $L_F$ bounded below has $A\le H+o(1)$ and converges after extraction strongly to a rigid mode by coercivity, compact G and lower semicontinuity. All its fields enter a single ray chart. Conversely shrinking rays have $b\to0$. In particular the normalization factor cannot be dropped at this order.

## 2. When is the coefficient reached at every stiffness?

Assume $K_F$ finite real. For each $\epsilon>0$ form the set
$$
 X_\epsilon=\{\sqrt{F/b(W)}:\ b(W)>0,\ L_F(W)>K_F-\epsilon\}.
$$
Then the **full second coefficient** equals the upper value in (265.1) exactly when
$$
 \boxed{\lim_{s\to\infty}\operatorname{dist}(s,X_\epsilon)=0
 \quad\text{for every }\epsilon>0.} \tag{265.2}
$$
Sufficiency follows by taking $s=\sqrt t$, selecting $x=\sqrt{F/b}=s+o(1)$, and using $tb=F s^2/x^2$, so $t(tb-F)^2=o(1)$. Send $\epsilon$ to zero in the exact identity.

For necessity take normalized winners at each large t. Their b tends to zero and is positive eventually since the predicted gain is positive. For any fixed $k>K_F$ the scaled excess is bounded above by
$$
 \frac{2kF^2t}{t-2k}-(t-2k)\left(tb-\frac{tF}{t-2k}\right)^2 .
$$
A finite limit therefore forces $tb=F+O(t^{-1/2})$. The exact identity and $\limsup L_F\le K_F$ then force $L_F\to K_F$ and $t(tb-F)^2\to0$. Consequently $\sqrt{F/b}-\sqrt t\to0$. This also proves a rate for the **norm** of the weighted spring forces of every winner when (265.2) holds. It does not assert convergence to a single vector in the presence of ties.

This square-root spacing requirement is stronger than asking that the logarithms of peak scales have vanishing gaps. For example $t_j=j^2$ has vanishing log gaps while $\sqrt{t_j}$ has gaps one. This illustrates a distinction between the tests, not the realization of this sequence by a plate.

## 3. Zero candidate

When $F=0$ the scale substitution above degenerates. Exact finite saturation instead has the criterion
$$
 \sup_{G[W]=1,\ b>0}\frac{[H-A[W]]_+}{b^2}<\infty
$$
with this supremum the least common multiplier (zero if empty). For a possible nonzero $t^{-2}$ loss after a vanishing first coefficient use the two-root tests of Stage 255 with $\alpha=2$, one position and a single package. They remain valid even if the second coefficient is infinite or fails to exist. Neither this test nor the positive-F formula proves automatic uniqueness at arbitrary singular contacts.
