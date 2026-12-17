# Stage 61 — Integral-free order formulas and an obstruction to continuous selection

[Density](24_ONE_BOLT_SERIES.md) · [Critical coordinates](33_CRITICAL_FIELD_COORDINATES.md) · [Pressure](58_PRESSURE_MEASURE.md) · [Jump](16_JUMP_LOCATION_AND_CORNER.md) · [Checks](../verification/pressure60_61.py)

## 1. What operations are needed?

In this note no right-hand side for the requested scalar outputs requires a definite integral, an equality test on an unknown real, a sign branch at a tie or a continuum optimization. The remaining non-finite operation is **nested monotone summation**. Eliminating equality tests in this way does not give a quadrature-free finite closed form. Section 6 proves why a globally continuous selection formula cannot meet the full request.

In fixed units, for a bounded real sequence $a_1,a_2,\ldots$ use
$$
S(a)=a_1+\sum_{j\ge1}(a_{j+1}-m_j)_+,\qquad
m_1=a_1,\quad m_{j+1}=m_j+(a_{j+1}-m_j)_+,\qquad I(a)=-S(-a).
$$
Here $u_+=(u+|u|)/2$. The partial sums are running maxima, so these absolutely convergent evaluations give the supremum and infimum. Allow $S$ of nonnegative sequences to return positive infinity for an infinite reaction. For continuous functions on a specified rectangle, use $S_X$ or $I_X$ on its countable dense dyadic grids, including the endpoints. Use the same rule on the unit ball with the continuous parametrization $z\mapsto z/\max(1,\|z\|)$ of the cube. All maxima of two numbers below mean arithmetic with absolute values.

If $f$ is continuous on compact $X$, nonnegative with minimum zero, and $b$ continuous, define
$$
\boxed{P_X(f,b)=S_{j\ge1}\ I_X\{b+2^j f\}.} \tag{61.1}
$$
This is the minimum of $b$ on the zero set of $f$. Indeed the inner values increase and are bounded by that minimum. At minimizers $2^j f$ stays bounded by the oscillation of $b$, so compactness puts every limiting minimizer on the zero set. No test of $f=0$ occurs in (61.1). For $b(y)=|y-x|$ this returns distance. For a selected coordinate tuple, first take the smallest first coordinate by (61.1), add its squared mismatch to $f$, repeat for each succeeding coordinate. These are ordered evaluations. A fixed finite truncation need not return the true winning branch.

## 2. Stress, all winning sites and a selected site

Use the full polynomial family $Y_i(s)$ of Stage 24 with all amplitudes dense, including membrane fields. The constrained normal case uses the squared-distance factor. Include both shear components and cancel transverse slip by the free translation. For hard axial shear correct the axial slip by $-X S_X/s_X$ in the first membrane field. For finite shear use the physical slip work. The hard/finite model choice is given in the input. All work coefficients are **finite**: for a monomial $X^pY^q$ on $[a,b]\times[c,d]$ apply
$$
\mathcal R(X^pY^q)=
\frac{(b^{p+1}-a^{p+1})(d^{q+1}-c^{q+1})}{(p+1)(q+1)}
$$
and extend by linearity after polynomial differentiation and multiplication. Use this rule for the plate, patch, grid cells and test rectangles. Let $U$ be the common upper bound from Stage 33. With $A_s$ the full work and $G$ geometric work,
$$
\boxed{\lambda(s)=U-S_i\frac{[U G[Y_i]-A_s[Y_i]]_+}{1+G[Y_i]},
\qquad \Lambda=S_S\lambda .} \tag{61.2}
$$
The added one avoids a denominator test, even on pure membrane trials. Each score is bounded by $U-\lambda$. Scaling an actual normalized minimizer by arbitrarily large positive factors and using density gives equality. Continuity of the stress licenses the site grids. The distance to the whole optimal set is $P_S(\Lambda-\lambda,|\cdot-s|)$. Use the recursive coordinate prescription of Section 1 with $f=\Lambda-\lambda$ for an actual pair. These formulas avoid the denominator exclusions of Bernstein bounds and the exact integral comparisons of Stage 57.

## 3. Every critical ray and its signed observations

Use any sufficient grid in Stage 33, fixed before the calculation. Set $\tau=\lambda(s)$, $B=A_s-\tau(G-\|C\cdot\|^2)$ and $J=\sqrt\tau C$. For $\theta$ in the **closed unit ball** and a bounded real linear observation $L$ evaluable on the polynomial trials put
$$
F_L(t)=S_i\big(2\theta^T JY_i+2t L(Y_i)-B[Y_i]\big).
$$
Include the zero field. Coercivity bounds the scores above. If the sequence is unbounded below, use positive parts since zero is included. This is the support of Stage 45 by density. Its unique maximizing projection $p$ satisfies $F_L'(0)=2L(p)$ by comparing the two maximizing fields at zero and at $t$ and using continuity of the projection. Thus convexity gives
$$
\boxed{L(p)= I_{j\ge1}\ 2^{j-1}\{F_L(2^{-j})-F_L(0)\}.} \tag{61.3}
$$
There is no sign test on the slope. At $t=0$ the support is independent of $L$, continuous in $\theta$, and at most $\|\theta\|^2$ since $B\ge\|J\cdot\|^2$ on the cone. Its maximum is one and its maximizers are exactly the critical directions of Stage 45. Use $f=1-F_L(0)$ on the ball in (61.1) to obtain the distance to every critical direction or a selected one. This construction can also select the direction closest to a prescribed vector by adding the squared mismatch from the attained minimum distance to $f$.

Normalize by dividing (61.3) by
$$
\sqrt{S_i[2G(p,Y_i)-G[Y_i]]_+}.
$$
Each $G(p,Y_i)$ is itself obtained from (61.3). The expression under the root equals $G[p]>0$ at any winning direction by the squared geometric distance identity. This gives point values of the continuous bending fields and gap, patch observations, and (58.1) for the signed shear force. Interior pressure requires only further linear observations.

## 4. Entire contact boundary and pressure without test integrals

Let $P$ denote the closed plate, $g$ the recovered normalized gap and $D>\operatorname{diam}P$. The gap vanishes at the ends. For each query point $x$ define
$$
d_C(x)=P_P(g,|\cdot-x|),\qquad
d_O(x)=I_{j\ge1} I_{z\in P}\left\{|x-z|+D[1-jg(z)]_+\right\}.
$$
The second formula is the distance to the closure of the positive set, returning $D$ if it is empty. At zero-gap points the cost is at least $D$, and every positive point eventually costs only its distance. Thus $b=d_C+d_O$ is a continuous nonnegative boundary defect. Even when the boundary is empty the following capped distance requires no branch:
$$
\boxed{d_{\partial C}(x)=S_{j\ge1}\min\big(D,\ I_{z\in P}\{|x-z|+j b(z)\}\big).} \tag{61.4}
$$
If the boundary exists this follows by (61.1). Otherwise compactness gives a positive minimum defect and the cap is reached. The resulting scalar distance represents the entire relative boundary, including zero-pressure contact. It can be used without deciding exact membership. A Boolean answer at a point of zero distance is a different output.

For any interior open rectangle $A=(a,b)\times(c,d)$ in the plate let
$$
u_A=\frac{16(X-a)(b-X)(Y-c)(d-Y)}{(b-a)^2(d-c)^2}
$$
inside it. At hard normal multiply by $|(X,Y)-s|^2/D^2$. The product stays in $[0,1]$ and is strictly positive in $A$ except at the hard point. Define the polynomial mask on $A$, extended by zero outside,
$$
\phi_j=[1-(1-u_A)^j]^3,\qquad j=1,2,\ldots .
$$
It is $C^2$ across the rectangle sides, and vanishes at least to order six at an interior hard point. The masks increase to the open indicator, excluding the hard point. Let $R$ be (58.3) using (61.3) and the monomial rule, including the finite normal force $n g(s)$ only in the finite case. For a nonnegative polynomial weight $\eta$ on $A$,
$$
\boxed{\mu(\eta\,{\bf1}_A)=S_{j\ge1}R(\eta\phi_j).} \tag{61.5}
$$
No distribution is applied to an indicator. To justify the formula at an infinite-reaction pin, multiply the test for fixed $j$ by a smooth cutoff vanishing on a disk of radius $r$ and equal to one beyond $2r$. Choose these cutoffs increasing as $r$ decreases. The removed part tends to zero in $H^2$ by the order-six zero and first and second cutoff derivative bounds $O(r^{-1}),O(r^{-2})$. Away from the pin mollification gives the pressure pairing by uniform and $H^2$ convergence. Monotone convergence first in the cutoff and then in $j$ proves (61.5). Rectangles crossing patch sides use ordinary rectangle intersections in the monomial rule with side lengths clipped to nonnegative values.

For the hard reaction choose a smaller rectangle $A$ centered at the pin. Set $\eta=u_{\rm plain}^3$ inside it using the **unmodified** rectangle polynomial and zero outside. This test is one at the center and positive nearby. Then $F_N=S_j R(\eta\phi_j)-R(\eta)$ by (58.5), including positive infinity. The membrane and bending probes use only polynomial products on rectangles. A rectangle for the reaction can be fixed using half the patch half-widths.

## 5. Cluster endpoints without stiffness integrals

At the same site let $H$ be (61.2) with hard normal. Choose a positive stiffness unit and express $n$ in that unit. On positive integers $k$ put $r_k=k(H-\lambda_k)$, $v_k=r_k/(1+r_k)$. In compactified units the lower and upper endpoints of Stage 59 are
$$
\boxed{v_-=S_j I_{k\ge j}v_k,\qquad v_+=I_j S_{k\ge j}v_k.} \tag{61.6}
$$
Indeed on $[k,k+1]$ monotonicity of the deficit bounds the real-scaled value between $k r_{k+1}/(k+1)$ and $(k+1)r_k/k$. Compactification makes both multiplicative errors uniformly negligible. When a coefficient is proved unique by Stage 60, (61.6) gives its compactified value without an equality test on forces. Formula (61.6) alone proves no equality of endpoints.

## 6. Why continuous closed operations cannot always select an optimizer

Use the Stage 15–16 reference and fix a sufficiently small strictly positive normal stiffness. Along the positive axial shear stiffness axis let $k_*$ be the first transition. Just below it every optimizer has $X=500$ mm. At the transition every other winner has $X<215$ mm by Stage 16. Immediately above it the Stage 15 exclusion keeps all optimizers outside a fixed neighborhood of mid-length. Compactness and continuity imply that every right cluster point has $X<215$ mm. Thus any single-valued exact selector has a jump of at least 285 mm between left and right cluster values. This uses a reference case to disprove a universal claim, without imposing its dimensions on the preceding formulas.

Consequently no finite composition of everywhere continuous operations on the admissible inputs can always select one optimal pair. This includes arithmetic with nonzero denominators, continuous real radicals, absolute values, continuous special-function branches and finite min/max. Nor can a uniformly convergent sequence of continuous formulas on a closed interval around this transition return such a selector. A single continuous approximation with uniform longitudinal error strictly below 142.5 mm is already impossible by the triangle inequality at the two one-sided limits. The same jump prevents continuous evaluation of the distance from a mid-edge winner to the full winning set.

Even an algorithm given arbitrary-precision input names by rational enclosures cannot uniformly return a selected coordinate with, say, 100 mm guaranteed error there: choose enclosures with the transition strictly in their interiors. A terminating run reads finitely many of them. Their intersection still admits inputs on both sides, which could give precisely the same replies so far. The shared output cannot satisfy both tolerances. This is a direct continuity argument in the spirit of [Type-2 computable analysis](https://doi.org/10.1016/S0304-3975(98)00045-0). It concerns arbitrary real data and exact optimizer selection, not rational-only input lists or approximation of the optimal stress.

These obstructions do not exclude every discontinuous special function or every implicit description. In (61.1) the outer summation can converge nonuniformly, allowing the jump. No claim is made that removing quadrature and explicit zero tests also removes the cost of arbitrarily fine resolution.
