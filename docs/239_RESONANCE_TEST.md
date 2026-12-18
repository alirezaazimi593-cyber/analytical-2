# 239 — A second-order resonance test without exponential sampling

[Signed exterior variables](233_LOG_RESONANCE.md) · [Two-sided scale bound](235_CORE_WINDOW.md) · [Stationarity](232_ZERO_SIGN.md)

Use the analytic zero-reaction setting of Stage 233, including positive definite regular curvature at the base. Fix any sufficiently small closed source ball about $x_0$. Denote by $v=[-b_x]_+/(2k)$ the normalized negative coefficient, $t=|T(x)|$ the slope magnitude and $w=-e(x)/t^2$ for $t>0$. All three are globally subanalytic on their indicated restricted domains. For prescribed $v,t>0$ let
$$
 W(v,t)=\max\big(\{0\}\cup
 \{w(x):x\text{ in the ball},\ v(x)=v,\ |T(x)|=t\}\big),
 \qquad W_0(v)=\lim_{t\downarrow0} W(v,t).
$$
Use an extended limit at first. This is a finite-source calculation involving only the signed projection at fixed pin, without the loaded contact problem. The orders of the limits matter.

## 1. Failure requires agreement through the linear term with bounded quadratic error

For every such ball,
$$
 W_0(v)\le v+O(v^2)\quad (v\downarrow0).
$$
If $j_f<0$ occurs arbitrarily close to the base for even one fixed $f>0$, then on **every** such ball
$$
 \boxed{W_0(v)=v+A v^2+o(v^2)}
 \tag{239.1}
$$
with a finite real A possibly depending on the ball. In particular an empty fiber near zero, a leading power different from one, a different leading coefficient, or a negative correction of order strictly between one and two excludes failure. It suffices to falsify (239.1) on one ball. A leading coefficient greater than one is already incompatible with hard stability.

To prove this, use $\psi(s)=s/(1+s)$, including $\psi(\infty)=1$. The bounded definable function $\psi(W(v,t))$ has a one-sided limit for fixed v. The threshold argument of Stage 234 gives some integer N and $c>0$ for which
$$
 |\psi(W(v,t))-\psi(W_0(v))|\le v^3,\qquad 0<t<c v^N.
$$
Indeed half the supremum of valid thresholds capped at one is positive definable and its reciprocal has polynomial growth. At $t=\exp(-C/v)$ the hard trial of Stage 235 Section 1 gives $W\le v+O(v^2)$ on the entire fiber. Thus the transformed limit is small and inverting $\psi$ gives the claimed upper bound and $|W-W_0|\le 4v^3$ throughout the indicated strip.

On an offending sequence Stage 233 gives $v\sim C/L$, $w\ge v-O(v^2|\log v|)$, where $L=\log(1/t)$. The strip therefore gives $W_0(v)\ge v-O(v^2|\log v|)$ along the sequence. The one-variable subanalytic function $(W_0(v)-v)/v^2$ has an extended limit and is bounded above. A limit of minus infinity would force its negative to grow at least as a positive power of $1/v$ by applying the one-variable power bound to its reciprocal. This contradicts the sequence. This proves (239.1). By increasing N one may replace the inner limit in this test by $W(v,v^M)$ for every sufficiently large integer M. The argument gives existence of such an order, not an a priori universal M.

## 2. A finite matrix test for a regular zero-tilt family

Here is a class in which the scalar calculation becomes a Hessian calculation even at high nullity. Suppose the analytic tilt has constant positive rank d nearby and $e=0$ on $T=0$. Use local coordinates $(y,z)$ with $z\in\mathbb R^d$ chosen by independent tilt components. Then $T(y,0)=0$ and $D_zT(y,0)=B(y)$ has full column rank. Stage 232 gives $\nabla e(y,0)=0$. Define
$$
 M(y)=-\tfrac12 e_{zz}(y,0),\quad
 h(y)=\max_{\xi\ne0}\frac{\xi^TM(y)\xi}{|B(y)\xi|^2},
 \qquad v_0(y)=v(y,0).
$$
On a sufficiently small compact coordinate box around the base, use
$$
 D(s)=\max\big(\{0\}\cup\{h(y):v_0(y)=s\}\big).
$$
Then failure requires $D(s)=s+A' s^2+o(s^2)$ for some finite $A'$. No assumption about the dimension of the zero-tilt manifold or differentiability of the smaller eigenvalue of $H_x$ is needed.

Indeed uniformly $t\asymp |z|$, $|v-v_0|\le Kt$ by Lipschitz continuity, and $w\le h(y)+O(t)$ by Taylor expansion. Thus a negative sequence in the interior gives $s=v_0(y)\sim v$ with $D(s)\ge s-O(s^2|\log s|)$. For the upper bound at any small positive s choose a maximizing y when $D(s)>0$, and take z along a unit maximizing vector with $|z|=\exp(-1/s)$. On a slightly larger compact ball $v=s+O(|z|)$, $t\asymp |z|$ and $w=D(s)+O(|z|)$. Section 1 gives $D(s)\le s+O(s^2)$. The same power argument completes the proof.

For example if $h(y)\le(1-\delta)v_0(y)$ on all positive levels for any fixed $\delta>0$, or if $h(y)\le v_0(y)-c v_0(y)^{3/2}$ there with $c>0$, the local crossing is zero. If the rank is zero the tilt vanishes locally and Stage 232 already excludes failure. For rank d with nonzero $e$ on parts of $T=0$, use Section 1 instead.

## 3. What this decides

When either exclusion succeeds the local crossing is zero by Stage 120. In combination with the positive-reaction theorem and the other local tests this yields the force and stress law of [Stage 231](231_CURVE_INVERSE.md) when all modes are covered. The proof uses restricted analyticity and the subanalytic growth principle in [Stage 163](163_EXTERIOR_GROWTH.md). It does not prove that the resonant coefficient A is unattainable, or that matching implies a negative loaded energy. The earlier scale and direction restrictions continue to apply to any actual countersequence.
