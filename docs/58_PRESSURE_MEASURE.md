# Stage 58 — Contact boundary, pressure measure and both bolt forces from scalar observations

[Quadratures](57_UNIVERSAL_TRIAL.md) · [Zero-set formulas](45_DIRECT_INTEGRAL_RECONSTRUCTION.md) · [Pin classification](54_PIN_DICHOTOMY.md)

## 1. Normalization and forces

At any allowed site and either finite or hard stiffness choose a critical direction from (57.4), with $\tau=\lambda(s)$, and denote its $B$-unit representative by $p$. Write $\mathcal L(L)$ for the value from (45.6) with (57.4) for a bounded linear functional $L$. This is an evaluation on one specified mode and retains signs. Use the same direction in every probe.

For a continuous nonnegative scalar function $f$ of a positive parameter define
$$
\mathcal M(f)=\int_0^1\frac{{\bf1}_{\langle b_+(f(T)-z/(1-z))\rangle>0}}{(1-z)^2}\,dz.
$$
This equals its supremum, also for infinite supremum. The notation uses the compactifying average of Stage 57 with a **fresh** variable each time. For $G$-unit results use
$$
g_0=\mathcal M\left(T\mapsto[2\mathcal L(G(\cdot,Y_T))-G[Y_T]]_+\right),\qquad
\mathcal O(L)=\mathcal L(L)/\sqrt{g_0}.
$$
Indeed the untruncated expression is $G[p]-G[p-Y_T]$ and $Y_T$ approximates $p$. Hence $g_0=G[p]>0$. Below $W=p/\sqrt{g_0}$ and every linear evaluation on $W$ means $\mathcal O$.

At finite normal stiffness $F_N=n g_W(s)$, and at finite axial shear $F_X=k_{sX} S_X(W)$. Even at hard axial shear the signed force is given by the same membrane formula
$$
\boxed{F_X=-\mathcal O\big(m_1(\mathbf u_1(\cdot),(X/s_X,0))\big),\qquad F_Y=0.} \tag{58.1}
$$
Here $m_1$ is the polarized twice-work and the test has unit average axial component. Axial membrane stationarity gives the identity for finite shear. For hard shear, minimizing membrane work at fixed bending imposes one independent linear constraint, with multiplier obtained by the same unit test. The sign corresponds to $+F_X S_X$ in first variation. The test only defines a probe and need not itself satisfy the hard row. The transverse row is released by free relative translation. Thus no membrane Green function or differentiation of an unknown displacement is required.

## 2. Boundary without pressure assumptions

Let $P$ be the closed plate and $g(z)=\mathcal O(W'\mapsto w'_1(z)-w'_2(z))$. For $A=P\cap B(z,r)$, $r>0$, set
$$
I(A)=\int_0^1{\bf1}_{\int_A {\bf1}_{g(u)<t}\,du=0}\,dt,\qquad
J(A)=\int_A{\bf1}_{g(u)>0}\,du.
$$
The cap one uses fixed gap units. Continuity implies $I(A)=\min(1,\inf_A g)$ and $J(A)>0$ exactly when the ball meets the open set of positive gap. With $D>\operatorname{diam}P$,
$$
d_C(z)=\int_0^D{\bf1}_{I(A)>0}\,dr,\qquad
d_O(z)=\int_0^D{\bf1}_{J(A)=0}\,dr,\qquad
\boxed{C=\{d_C=0\},\quad\partial_P C=\{d_C+d_O=0\}.} \tag{58.2}
$$
The ball in each integrand uses its integration radius. These are distances to the contact set and closure of the positive set, with cap $D$ for an empty set. This includes isolated zeros, zero-pressure contact and edge contact. Select the internal interface by intersecting with the open plate. The pressure support alone would miss some of these cases.

## 3. Pressure on arbitrary interior rectangles

Let $\psi$ be a smooth test supported in the interior, and define the scalar residual from bounded observations
$$
R(\psi)=D_1\mathcal O(B(w_1(\cdot),\psi))
-\lambda t_1\mathcal O\left(\int_\Omega w_{1,X}(\cdot)\psi_X\right)
+\tfrac12 t_1F_X\overline{\psi_X}
+\begin{cases}F_N\psi(s)& n<\infty,\\0& n=\infty.\end{cases} \tag{58.3}
$$
$B(w_1,\psi)$ here denotes the scalar plate bending bilinear form of (57.2), not the coercive split. The overbar is the actual patch average. At hard normal this expression omits the point reaction. For nonnegative tests, off the hard pin or everywhere at finite stiffness, admissible variations of plate one give $R(\psi)\ge0$. At hard shear the correction by $-X t_1\overline{\psi_X}/(2s_X)$ in plate one's axial field gives exactly the shear term by (58.1). Reversible tests on the positive-gap set give zero. Thus $R$ there is a positive Radon measure supported on contact. Its definition includes patch-perimeter effects.

Here is a definite-integral evaluation of that measure, including components singular relative to area. Use a smooth nondecreasing step
$$
h(t)=\frac{e_+(t)}{e_+(t)+e_+(1-t)},\qquad e_+(t)=
\begin{cases}e^{-1/t}&t>0,\\0&t\le0.\end{cases}
$$
For an open axis-aligned rectangle $A$ compactly inside the plate, let $d_i$ be the four affine inward signed distances to its sides. Put
$$
\psi_{A,T}(z)=\prod_{i=1}^4 h(Td_i(z)-1)
\begin{cases}1&n<\infty,\\ h(T^2|z-s|^2-1)&n=\infty.\end{cases}
$$
As $T$ increases these tests rise to the indicator of the open rectangle with the hard pin removed if applicable. Therefore for any prescribed smooth nonnegative weight $\eta$,
$$
\boxed{\int_A\eta\,d\mu=\mathcal M\big(T\mapsto R(\eta\psi_{A,T})\big).} \tag{58.4}
$$
The right side uses continuous test scores, by continuity in $H^2$ at finite $T$. Monotone convergence proves equality also for infinite punctured mass. Open rectangles with rational endpoints determine the measure uniquely by local finiteness on the punctured interior and exhaustion. This is a distribution of force, not an assumed area density. In particular no pointwise density is assigned to line pressure.

At hard normal choose a nonnegative smooth cutoff $\eta$ supported inside such an $A$, equal to one near $s$. For example, use the four side factors alone at sufficiently large fixed $T$. Then
$$
\boxed{F_N=\mathcal M\big(T\mapsto R(\eta\psi_{A,T})\big)-R(\eta).} \tag{58.5}
$$
If the mass is finite, Stage 54 gives $R=\mu-F_N\delta_s$ locally. If infinite, the first term diverges while $R(\eta)$ is finite and the supporting force is infinite. This formula distinguishes finite, zero and infinite force without a pressure-tail fit. Equations (58.2) and (58.4) solve different questions. One returns the full contact geometry in the relative topology, the other the interior reaction measure. End support reactions are not included.

All evaluations inherit the exact-integral comparisons of Stage 57. Neither a finite curve parametrization nor a closed elementary density for general geometry is implied.
