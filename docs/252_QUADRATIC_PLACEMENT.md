# 252 — Optimal locations with quadratic or mixed placement loss

[Local quadratic data](251_LOCAL_EXPANSION.md) · [Earlier linear loss](247_MOVING_OPTIMUM.md) · [Purchases](253_BALANCED_BUDGET.md)

Use any compact admissible layout class X of Stage 241 with finitely many rigid maximizers $P^a$ of common stress H. Keep fixed labels. At each maximizer assume the hypotheses of Stage 251 at all rigid winners indexed by i. Thus there are finitely many such modes, with linear forms $c_i$, quadratic forms $K_i$ and reactions $r_i$ (the index a is suppressed). Set $\eta_j=\beta_j/t$ with fixed $\beta_j\ge0$, $J_i=\sum_j\beta_j r_{ij}^2$. A zero coefficient keeps that row rigid. The purchase version is in Stage 253.

## 1. Test for quadratic growth using the computed forms

Write $H(P)$ for the rigid stress. The exact test for
$$
 H-H(P)\ge c|P-P^a|^2
 \tag{252.1}
$$
near each maximizer with some $c>0$ is
$$
 \liminf_{\substack{d\to0,\ d\ne0\\P^a+d\in X}}
 \max_i\frac{-c_i d-K_i(d)}{|d|^2}>0 .
$$
This follows by (251.2) with zero compliance, with infinity for an isolated layout. In particular linear loss is allowed. At a smooth interior maximum of a single rigid mode the test is ordinary negative definiteness of its relaxed quadratic coefficient. Use (252.1) below. Other flat cases are treated in Stage 254.

## 2. A finite-dimensional problem with a small scalar parameter

Write $V(t)=\max_{P\in X}\lambda(P,k(t))$, $h=t^{-1/2}$ and choose $R^2>(1+\max_{a,i}J_i)/c$. Testing $P^a$ gives $H-V(t)\le(\max J_i+o(1))/t$. The rigid stress bounds every soft stress above, so compactness and (252.1) localize all winners within Rh of some $P^a$. Uniformly for bounded v at feasible positions,
$$
 t[H-\lambda(P^a+hv,k(t))]
 =\max_i\{J_i-c_i v/h-K_i(v)\}+o(1).
$$
Consequently
$$
 t[H-V(t)]=
 \min_{a,\ |v|\le R,\ P^a+hv\in X}
 \max_i\{J_i-c_i v/h-K_i(v)\}+o(1). \tag{252.2}
$$
All coefficients are computed on the rigid layouts alone. This is valid for arbitrary closed constraints. In particular $c_i v/h$ cannot simply be set to zero on the limiting tangent cone. A smaller displacement of order $1/t$ can affect the answer even when the principal displacement has order $1/\sqrt t$.

If the admissible germs at the rigid optima are semialgebraic, the right-hand finite extremum is a bounded one-variable semialgebraic function of positive h, since quantifier elimination applies with the computed real coefficients as parameters. It therefore has a finite limit. This uses semialgebraicity of the local placement rules only. The plate outlines and contact equations need not be algebraic. More generally the same argument works for constraint germs definable in one o-minimal structure. In the semialgebraic case one may eliminate h as follows.

## 3. A formula with no stiffness parameter

For each a let $\mathcal B_a$ be the set of all limits with finite v
$$
 (v,b)=\lim_{k\to\infty}
 \left(v_k,\,\big(c_i v_k/h_k+K_i(v_k)\big)_i\right),\qquad
 h_k\downarrow0,\quad P^a+h_kv_k\in X .
$$
Allow **individual** $b_i=+\infty$ and require at least one finite component and none equal to $-\infty$. Equivalently take a closure using the semialgebraic map $s\mapsto s/(1+|s|)$ in each b coordinate, then read the section at $h=0$. A diverging positive component drops out of the maximum. Under the definability assumption of Section 2,
$$
 \boxed{\lim_{t\to\infty}t[H-V(t)]
 =\min_{a,(v,b)\in\mathcal B_a}\max_i(J_i-b_i).} \tag{252.3}
$$
Indeed along optimizers the finite bound and (252.2) exclude negative infinity. Rigid growth gives $\min b_i\le-c|v|^2$ on any such record, including the zero record, so at least one entry is finite. Extraction establishes attainment by one limiting record. Conversely every record supplies a sequence of competing layouts and the already established unique value limit bounds their score below. Without definability the same argument gives the **lower endpoint** in (252.3), by testing each record on its own sequence. The upper endpoint is the limsup of the finite expression (252.2). All scaled optimal location cluster vectors occur among the minimizing records if the limit exists, with no assertion of the converse for ties. A unique minimizing location label and vector up to permutation imply $P_{\mathrm{opt}}=P^a+v_*/\sqrt t+o(1/\sqrt t)$.

## 4. Stationary ties, explicit two-mode solution and sharper rates

If all $c_i=0$ at the maximizing layouts and feasible tangent directions are recoverable at all small scales as in Stage 247, the formula simplifies to
$$
 \min_{a,v\in T_a}\max_i(J_i-K_i(v)).
$$
No definability is then needed. At a single fixed a, put $J_*=\max_i J_i$. A strict improvement over staying fixed occurs exactly when a feasible tangent v has $K_i(v)>0$ for **every** mode with $J_i=J_*$. Necessity follows from a strictly improved maximum. Sufficiency follows by taking a sufficiently small positive multiple of v and using the finite gap to the other modes. In particular a simple stationary mode with negative definite K gives $v_*=0$. This only gives displacement $o(t^{-1/2})$, not exact persistence.

For two modes on a single admissible ray with $K_1(v)=A v^2$, $K_2(v)=-B v^2$, $A,B>0$, $J_1>J_2$, the unique nonnegative solution and stress loss coefficient are
$$
 v_*=\sqrt{(J_1-J_2)/(A+B)},\qquad
 C_*=(B J_1+A J_2)/(A+B).
$$
Indeed these are the intersection and value of the decreasing and increasing costs as functions of $v^2$. On a full line both signs tie. This is a conditional calculation for these modal data, not a claim that every supported plate realizes them. If linear loss holds instead use the sharper displacement of Stage 247, which is recovered here from $v\to0$ and the finite $b_i$ at that scale.
