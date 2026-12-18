# 227 — A stiffness-independent peak law and optimal high-stiffness budgets

[Exact shear release](226_SHEAR_INVERSE.md) · [Work boundary](160_JOINT_GERM.md) · [Finite expenditure](175_UPGRADE_OR_ADD.md)

## 1. A local peak for every hard mode

Keep the arbitrary supported overlap and physical row assumptions of Stage 226. Use s equal to $\gamma t$ with $\gamma>0$ and shear matrix $tD$, $D\succ0$. The fixed normal package b may include multiple points. All definitions below are on the normalized **shear-hard** section with the normal package still free. For $b(Z)>0$ set
$$
 u(Z)=[H-A[Z]]_+,\quad
 P(Z)=\frac{u(Z)^2}{4b(Z)},\quad
 x(Z)=\frac{u(Z)}{2b(Z)} .
$$
For each fully hard mode U define
$$
 P_U=\lim_{\delta\downarrow0}\sup_{\|Z-U\|<\delta,\ b(Z)>0}P(Z)
$$
with empty supremum zero. These are stiffness-independent calculations from a single admissible section. For example the cone projection construction of Stage 219 followed by normalization gives a dense sequence in that section. On the relatively open positive-b sets the peak and location are continuous, so the suprema can use that sequence. Upper semicontinuity of $P_U$ follows by inclusion of neighborhoods.

For **every** fixed positive ratio and positive definite shear matrix,
$$
 \boxed{\limsup_{t\to\infty}t(H-\lambda(\gamma t,t))
 =\max_{U\in E}\left\{P_U/\gamma+f(U)^TD^{-1}f(U)\right\}.} \tag{227.1}
$$
Indeed the normal score obeys $t(H-A)-\gamma t^2 b\le P(Z)/\gamma$ for positive b and is nonpositive at zero b. Use the compact localization of Stage 226 for the upper bound. The hard trial gives the pure shear contribution. For $P_U>0$ take $Z_i\to U$ realizing its upper peak. Then $u_i\to0$ and $x_i=2P_i/u_i\to\infty$. Use $t_i=x_i/\gamma$ in (226.1). This proves the opposite bound even for infinite peaks. The formula does not require a normal inverse limit. It also gives a boundedness test using a single constant uniformly near the fully hard set.

## 2. Are the peaks reached at every scale?

Write $J_D=f^TD^{-1}f$ and L for the value of (227.1). If L is finite and equals $\max_E J_D$, convergence to L is automatic. If $L>\max_E J_D$ is finite, define, for each $\epsilon>0$, the subset of the real line
$$
 X_\epsilon=\{\log(x(Z)/\gamma):b(Z)>0,\ u(Z)>0,\
 P(Z)/\gamma+J_D(Z)>L-\epsilon\}.
$$
Then **uniqueness of the inverse coefficient** is equivalent to the following coverage test:
$$
 \boxed{\forall\epsilon>0,\quad
 \lim_{s\to\infty}\operatorname{dist}(s,X_\epsilon)=0.} \tag{227.2}
$$
An equivalent countable version asks, for every integer j, that the open $1/j$ neighborhoods of $X_{1/j}$ cover a final ray. Strict inequalities allow dense trials in the open tests. This test uses unbounded scales and makes no finite-decision assertion.

For proof use the exact identity, for $u>0$,
$$
 t(H-A)-\gamma t^2b=\frac{P}{\gamma}
 \left[1-\left(\frac{\gamma t}{x}-1\right)^2\right].
$$
If $\log(x_i/\gamma)\to\infty$, then $b_i\to0$ since $u_i\le H$, and $A_i<H$. Compactness gives subsequential strong convergence to E and hence $\limsup(P_i/\gamma+J_D(Z_i))\le L$. If the inverse converges to the larger L, take maximizing fields of (226.3) with the rescaled normal term. The normal score stays strictly positive, so $x>\gamma t/2$ and P stays bounded away from zero. The identity then forces $\gamma t/x\to1$ and the combined peak to tend to L. This proves (227.2) by testing arbitrary diverging t. Conversely choose trials at successively tighter tolerances with log centers approaching $\log t$. Their peaks are bounded by localization, the identity loses $o(1)$, and (226.1) proves convergence.

For infinite L the inverse tends to infinity precisely when, for every positive integer m, the union over $P>\gamma m$ and $u>0$ of the open intervals
$$
 \frac{x}{\gamma}\left(1-\sqrt{1-\gamma m/P},
                         1+\sqrt{1-\gamma m/P}\right)
$$
contains a final positive ray. Indeed this is exactly where some normal score exceeds m. The joint and normal-only scaled deficits differ by a bounded amount for large t by Stage 226. This covers unbounded force scales without dividing by any hard reaction.

For finite L the same completion of the square gives the **lower endpoint** without a limit of soft eigenproblems. For $a>\max_E J_D$ take the union of the intervals
$$
 \frac{x}{\gamma}\left(1-\sqrt{1-\gamma(a-J_D)/P},\
                         1+\sqrt{1-\gamma(a-J_D)/P}\right)
$$
over $u>0,b>0,P>0,\ J_D<a<J_D+P/\gamma$. Take the supremum of a for which this union covers a final ray, with baseline $\max_E J_D$. To verify this, on any sequence of late intervals $x>\gamma t/2$ forces localization, hence eventually $J_D<a$. Conversely near-maximizing trials above a fixed level strictly between the baseline and the lower endpoint have positive normal score and eventually satisfy the interval conditions. Testing these intervals in (226.1) gives the reverse bound by $J_t-J_D=o(1)$ on localized trials. Strict levels avoid a convention at a missing endpoint. The same proof works with an infinite upper peak using the interval formula for each finite a. Continuity in t implies every intermediate limit occurs. These tests distinguish exact set-valued evaluation from the separate conjecture of universal physical uniqueness.

## 3. Optimal sharing of a high-stiffness budget

Suppose $P_U$ is bounded. Use independent shear coordinates $D=\operatorname{diag}(d_i)$ and a common scale $\gamma$ for the specified normal package. Set $x_0=\gamma$, $x_i=d_i$ for this section only. Fix costs $c_i>0$ and require $\sum c_i x_i=1$, all $x_i>0$. Define the compact downward data set
$$
 \mathcal A=\{(p,f_1(U)^2,\ldots,f_m(U)^2):
 U\in E,\quad 0\le p\le P_U\}.
$$
It is compact by upper semicontinuity. Then the least possible **upper** inverse coefficient among fixed ratios is
$$
 \boxed{\inf_x \max_{a\in\mathcal A}\sum_i a_i/x_i
 =\max_{\bar a\in\operatorname{conv}\mathcal A}
       \left(\sum_i\sqrt{c_i\bar a_i}\right)^2.} \tag{227.3}
$$
Include index zero in both sums. This is an optimization of a tail criterion. It need not solve a finite-stiffness design.

For any mixture the lower bound follows by Cauchy–Schwarz. Let $\bar a$ maximize the right side. Every coordinate positive somewhere must be positive at this maximizer: moving toward an entry activating a missing coordinate gains order square root of the mixing fraction and loses at most linear order on positive coordinates. Discard identically zero coordinates temporarily. At the maximum of the sum of square roots the directional derivative toward any a is nonpositive. With $S=\sum\sqrt{c_i\bar a_i}$, set
$$
 x_i=\sqrt{\bar a_i/c_i}/S .
$$
The derivative condition gives $\sum a_i/x_i\le S^2$, proving equality. A maximizing mixture uses at most $m+2$ data vectors by affine dependence. If all data vanish the value is zero for any allocation. If only some coordinates vanish identically, reserve an arbitrarily small positive cost there and rescale the others. The infimum then need not be attained in the strictly positive simplex. In particular a free single transverse reading has no leading cost benefit in this model. The procedure uses normal peaks at the **same** modes as the shear reactions, so it remains valid when mode switches prevent one scalar inverse coefficient.

For a single hard mode with normal peak $F_N^2$ the optimal shares are proportional to $|F_i|/\sqrt{c_i}$ in the stiffness variables and to $|F_i|\sqrt{c_i}$ in the expense variables. For groups of correlated shear readings, a specified positive definite matrix shape per block can be factored out first, replacing the squared force by its squared inverse-shape norm. Independently varying individual normal ratios requires recomputing the normal package peaks.
