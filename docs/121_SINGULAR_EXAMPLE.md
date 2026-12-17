# Stage 121 — The singular neighborhoods in (119.3) can occur in cone geometry

[Earlier spikes](62_CLUSTER_OBSTRUCTION.md) · [Exclusion inequality](119_HARD_ENVELOPE.md) · [Force threshold](120_FORCE_THRESHOLD.md) · [Checks](../verification/singular120_121.py)

This example has a whole open half-neighborhood of infinite reactions, continuous finite reactions on the regular side, and a $2/3$ opening power. Switching an extra family of generators on or off changes uniqueness while preserving the same hard cone and local regular set. It is an abstract comparison. It does **not** solve the rectangular Kirchhoff–Love equations or establish a plate counterexample.

## 1. Two cones with the same hard projections

Use Stage 62 coordinates $(x,y,t,a)$, $G$ Euclidean squared norm, $Q=2xt-y^2-2f x a$, $f>0$, $H=4+2f$. The bare form $HG+Q-kt^2$ is positive definite for $0<k<1$ by Young's inequality. Include shear $kt^2$ and normal work $na^2$. Take the cone over the convex hull at $x=1$ of the axial generator $(1,0,0,1)$ and
$$
(1,u,u^2/2+u^4-3c u^{4/3}a^{2/3},a),
\qquad 0\le u\le1/8,\quad 0\le a\le u^4 .
$$
Always include $c=u$. In the second cone also include $c=1$ at $u=r_i=2^{-2^i}$ for $i\ge2$. Both generator sets are compact, including their common limit at zero. Both cones are closed. On the generators $t\ge u^2/2-2u^4\ge0$. At $a=0$ Jensen gives $t\ge y^2/2+y^4$ on the base, so the sole normalized hard winner is $U=(1,0,0,0)$ and its least reaction is $f$ by the axial test.

Take $B=(x-t,\sqrt2 y)$, $M>f^2$. Then $A=Q+|B|^2+Ma^2=x^2+y^2+t^2-2f x a+Ma^2$ is positive definite. These are precisely the shifted negative coordinates on the pinned plane of Stage 119. Write $b=(b_1,b_2)$ for the source near $BU=(1,0)$. The hard optimizer is the Euclidean projection of $(b_1,\sqrt2 b_2,-b_1)$ onto the hard cone in three coordinates.

For $b_2\le0$ it equals $b_1U$ since $t,y\ge0$, with residual $b_1(t-fa)-\sqrt2 b_2 y$ and least reaction $b_1 f$. For $b_2>0$ the projection has positive first coordinate by continuity. Its base parameter $u$ is positive because the hard curve has strictly descending squared distance at $u=0$ with first coordinate fixed at $b_1$. For any fixed first and second coordinates the smallest available $t$ minimizes distance, so the optimizer lies on the hard curve. In the residual $T_b$ the coefficient of $t$ is $t(V_b)+b_1>0$. Testing at that same base parameter with $a\downarrow0$ decreases the residual from zero by a positive multiple of $a^{2/3}$ up to $O(a)$. No finite reaction suffices. Thus both examples have exactly the same singular half-neighborhood. The coefficient $c=u$ is strictly positive at every such hard parameter.

## 2. Different limits

Represent a base point as a finite probability mixture of generators, writing $a_j,u_j,c_j$ for their data (use $u_j=c_j=0$ on the axial generator), $a=\mathbb E a_j$, $y=\mathbb E u_j$. Then
$$
-Q=2fa+\mathbb E R_j-\operatorname{Var}(u_j),
\qquad R_j=6c_j u_j^{4/3}a_j^{2/3}-2u_j^4
\le4 c_j^{3/2}a_j .
$$
The inequality is weighted AM–GM, with equality at $u_j^4=c_j^{3/2}a_j$. Completing the square gives $D_n=n(H-\lambda_n)\le(f+2)^2$ since $G\ge1$ on the base. The axial segment gives $\liminf D_n\ge f^2$. At any positive-deficit base trial, $a\le2(f+2)/n$ and $2\mathbb E u_j^4+\operatorname{Var}(u_j)\le2fa+6(\mathbb E u_j^4)^{1/3}a^{2/3}$ by Hölder. Hence $\mathbb E u_j^4=O(a)$ and $y=O(n^{-1/4})$ uniformly.

In the first cone split at any fixed $0<\epsilon<1/8$. For $u_j\ge\epsilon$ eventually $(u_j-y)^2\ge u_j^2/4\ge4u_j^4\ge R_j$. Below the split use $R_j\le4\epsilon^{3/2}a_j$. Therefore $\limsup D_n\le(f+2\epsilon^{3/2})^2$, proving $D_n\to f^2$.

In the second cone take $n_i=(f+2)/r_i^4$ at the extra generator with $a=r_i^4$. Its scaled deficit is $(f+2)^2/G_i\to(f+2)^2$. For the valley take $m_i=(r_i r_{i+1})^{-2}$. Then $y=O(\sqrt{r_i r_{i+1}})=o(r_i)$, so all generators at $u_j\ge r_i$ are absorbed by variance as before. Below $r_i$ the ordinary part contributes at most $4r_i^{3/2}a$, the extra part at most $4r_{i+1}^4$. Thus $D_{m_i}\le(f+2r_i^{3/2})^2+4m_i r_{i+1}^4\to f^2$. This gives two distinct limits despite identical regular sources and identical hard projections.

## 3. Direct verification of (119.3) on actual winners

Take any $G$-unit winner $W=(x,y,t,a)$ at the second cone's peaks. Then $W\to U$ by compactness, $D_n\to(f+2)^2$ and $N=na\to f+2$ by the same upper square (the homogeneous bound is $-Q\le2(f+2)xa$). For every nearby regular $b$ the exact expansion is
$$
n\big(|BW-b|^2-p(b)-\|W-V_b\|_A^2\big)
=D_n+N^2-MN^2/n-2 b_1 f N+2n(b_1t-\sqrt2 b_2 y).
$$
The last term is nonnegative. At $b_1=1$ the first four terms tend to $4(f+2)>0$, so a fixed neighborhood gives a uniform positive lower bound. This is precisely (119.3), with no appeal to a discontinuous finite reaction. Both cones also admit (119.1) by quartic hard growth along the normalized hard curve and Stage 119. Only the second violates the predicted inverse law. Any exclusion for the physical plate must use further structure.
