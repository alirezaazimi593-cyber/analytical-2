# 247 — How far to move the bolts when stiffness is large

[Transport of all readings](241_UNIFORM_TRANSPORT.md) · [Local reaction law](238_ARRAY_INVERSE.md) · [Membrane release](226_SHEAR_INVERSE.md)

## 1. Hypotheses at the best rigid positions only

Use a compact placement class X at fixed count from Stage 241, with common prescribed hardware labels. Stiffen each selected row with compliance $d_j=\beta_j/t$, where $\beta_j>0$, leaving any other rows rigid. For simplicity take all remaining rows rigid in this note. Denote the fully rigid stress by H(P), its maximum by H and its maximizing arrays by $P^a$. Assume finitely many such arrays including permutations. Fix Euclidean units in position space. Require a **linear** placement loss in neighborhoods of them,
$$
 H-H(P)\ge c |P-P^a|,\qquad c>0. \tag{247.1}
$$
This allows a corner or a crossing of several modes. One sufficient test is $\min_{U\in E_a} c_a(U)v<0$ on every unit limiting displacement at $P^a$, with $c_a$ from (241.2) at rigid hardware and $E_a$ its normalized winners. Indeed a sequence violating linear loss gives a limiting direction, and transporting one strictly decreasing active mode gives a contradiction. This test permits some active gradients to improve in the same direction, unlike (244.1).

At each $P^a$ assume the bounded reactions of Stage 236, continuity of their vector r on $E_a$, and (237.1) with $c\ge0$. Use the assumptions on the full array including rows left rigid. Only the released components enter
$$
 J_a(U)=\sum_j \beta_j r_j(U)^2 .
$$
For release of shear alone the reaction and growth requirements on the normal part may all be dropped, by the alternative argument below. For an isolated hard winner continuity on its singleton is automatic. No uniformity of (237.1) in a neighborhood of **positions** is required.

## 2. A joint position and compliance derivative

At any bounded scaled displacement v with feasible $P=P^a+v/t$, uniformly on bounded sets,
$$
 t[H-\lambda(P,k(t))]
 =\max_{U\in E_a}\{J_a(U)-c_a(U)v\}+o(1).
 \tag{247.2}
$$
For proof let $v_i\to v$ along any sequence with $t_i\to\infty$. At the fixed array use the recovery perturbations of (236.2) based on any U. They converge strongly to U and achieve at least $(1-\epsilon)J_a(U)$ in the scaled deficit. Transport them to the new array by Stage 241. Every row is unchanged. The quotient derivative tends to $c_a(U)v$ by the trial calculation, since the base stress tends to H and the normalized fields converge. Let $\epsilon$ decrease to zero and maximize to obtain the lower bound on the deficit.

Conversely pull back normalized moving winners to $P^a$ preserving readings before normalization. After normalization they converge subsequentially to an element U of $E_a$ by joint compactness. Indeed the change of A and G is $O(1/t_i)$ and strong continuity of the inverse transport holds along the extracted fields. At the old positions (237.1) and the square completion of Stage 238 bound their scaled deficit above by $J_a(V_i)+o(1)$ for nearest hard modes $V_i\to U$. Apply the forward trial expansion to these same pulled-back fields, giving the reverse bound. Continuity of the right side in v and extraction on compact sets give uniformity.

For shear release alone keep all normal pins hard at the fixed layout. Recovery uses the minimizing membrane lifts of (226.1). For the upper bound decompose any pulled-back trial into its hard-shear part and a membrane lift. Completion of squares bounds the scaled deficit by $t f^T(C+tD)^{-1}f$ evaluated at that hard-shear part, where $D=\operatorname{diag}(1/\beta_j)$. The hard part tends to U and f is continuous. This proves (247.2) in this case without a normal inverse conjecture.

## 3. Optimal displacement, including nonregular geometric constraints

Let $F_a(v)$ be the maximum in (247.2) and $V(t)=\max_X\lambda(P,k(t))$. Testing a rigid-optimal layout gives $H-V(t)=O(1/t)$. Since $\lambda(P,k(t))\le H(P)$, compactness and (247.1) imply every maximizing layout is within $R/t$ of some $P^a$ for a fixed sufficiently large R. Thus even for arbitrary closed X,
$$
 t[H-V(t)]=
 \min_{a,\ |v|\le R,\ P^a+v/t\in X} F_a(v)+o(1).
$$
For an explicit choice take $R>(1+\max_{a,U}J_a(U))/c$. Let $T_a$ be the contingent cone, the limits of feasible displacements divided by positive steps tending to zero. Suppose every $v\in T_a$ is recoverable along **all** small positive steps h by feasible $P^a+h(v+o(1))$. This holds for the box and pitch rules of Stage 186 by straight moves. For arbitrary compact semialgebraic constraints it follows since $\operatorname{dist}(P^a+hv,X)/h$ is definable in h, has a limit and has liminf zero. Then
$$
 \boxed{ \lim_{t\to\infty}t[H-V(t)]
 =\min_a\min_{v\in T_a} F_a(v). } \tag{247.3}
$$
Extraction proves the lower bound and recovery proves the upper. The rigid loss bound implies $F_a(v)\ge c|v|$ on $T_a$ by applying (241.2) along feasible steps with rigid hardware. Thus no minimizer is lost by the large cutoff. Every optimal displacement cluster minimizes (247.3). If the optimal pair is unique up to labels then
$$
 P_{\mathrm{opt}}(t)=P^a+v_*/t+o(1/t).
$$
A tie in the first coefficient need not survive the next order.

## 4. A mechanical balance that decides whether moving helps

For a closed convex $T_a$,
$$
 \min_{v\in T_a}F_a(v)=
 \max_{\pi:\ \langle c_a\rangle_\pi\in T_a^\circ}
 \langle J_a\rangle_\pi,\qquad
 T_a^\circ=\{p:p\cdot v\le0\text{ on }T_a\}. \tag{247.4}
$$
The average uses a probability on modes. Every such average gives a lower bound. At a minimizer the convex first-order condition puts a convex combination of the active slopes $-c_a$ plus a normal to the cone at zero sum. To see the slope formula, the directional derivative of the maximum of these affine functions is the largest active directional slope by compactness, which is the support function of their convex hull. Separation from the negative normal cone would give a descent direction in the closed tangent cone, hence feasible improving steps by approximation. A normal at v to a convex cone is polar and annihilates v. Averaging active equalities proves attainment and equality. At most $2n+1$ active modes are needed by convexity in the $2n$ gradient coordinates. For a finite union of convex cones take the best cone separately.

At one rigid-optimal layout staying fixed is first-order optimal precisely if the modes with **largest J alone** admit this balance at zero displacement. Otherwise movement strictly improves the leading deficit. For example in one free displacement coordinate, if just two active affine costs have gradients of stress $c_1>0>c_2$, the optimal displacement is $(J_1-J_2)/(c_1-c_2)$ and the deficit coefficient is $(c_1 J_2-c_2 J_1)/(c_1-c_2)$. This calculation illustrates the law under the stated mode data, without claiming their realization in every plate.
