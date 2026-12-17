# Stage 114 — A universal stress-matching radius and the physical signed-disk reaction

[Finite spring](55_MOVING_HARD_COMPARISON.md) · [Physical disk](109_PHYSICAL_CIRCLE.md) · [Certified constants](111_TEN_PAIR_BOUND.md) · [Sector](113_CELL_LOCALIZATION.md) · [Checks](../verification/disk112.py)

## 1. Stress comparison without prescribing the active mode

For the original two rectangular plates set $D_r=D_1D_2/(D_1+D_2)$. Keep the shear footprint, supports and site fixed. The physical axial force is $k\ell_s(W)$ with $k=k_{sX}/(1+M_x k_{sX})$ including the hard limit $1/M_x$. The transverse row is released by free relative translation. Denote by $\lambda_n$ the first stress with finite normal stiffness $n$, by $H$ its pinned limit, and by $H_\rho$ the first stress with the same pin and with the gap sign condition removed only inside the open disk of radius $\rho$ about that pin. The latter is an auxiliary signed-gap problem. The shear energy remains in all three problems.

Let $P_*=\max_{V\in E}|\mathbf P_N(V)|$ at the hard limit. Stages 55 and 71 give, for every fixed $a>0$,
$$
\sqrt{n/D_r}\,(H_{a\sqrt{D_r/n}}-\lambda_n)
\longrightarrow P_*\left(\sqrt{2\pi/3}-\frac{4a C_{\rm disk}}{9\pi}\right).
$$
Hence the stress-matching factor at this order is
$$
a_*=\frac{9\pi}{4 C_{\rm disk}}\sqrt{2\pi/3},
\qquad \boxed{12.9697<a_*<13.0649}.
$$
For $P_*>0$ the factor is unique and the following strict inequalities hold for all sufficiently large $n$ at each fixed geometry, even with multiple active modes:
$$
\boxed{H_{13.0649\sqrt{D_r/n}}<\lambda_n<H_{12.9697\sqrt{D_r/n}}.}
$$
With the single explicit choice $a=13$, the limiting relative error in **stress loss** is
$$
\lim_{n\to\infty}
\frac{|H_{13\sqrt{D_r/n}}-\lambda_n|}{H-\lambda_n}
=|1-13/a_*|<0.005 .
$$
No uniform finite threshold in $n$ is inferred. This radius is neither the bolt footprint radius nor the nearest soft contact distance of Stage 55. Equality of leading stress losses does not identify displacements or spring forces. For $P_*=0$ every fixed factor matches the zero leading term, with no relative comparison supplied at the next order.

## 2. Reaction on the pinned signed disk

Let $W_\rho$ be any $G$-unit signed-disk winner. Write $-N_\rho$ for the coefficient of $\delta_s$ in its local relative equation on the open released disk after isolating the prestress term. This coefficient exists because all signed variations with zero pin value are reversible there. It is not prescribed to be negative. Put $A_*=\sqrt{4P_* /(9\pi D_r)}$. Then, uniformly in the choice of winner,
$$
\boxed{\sqrt\rho\, N_\rho/D_r\longrightarrow A_* F,\qquad 5.767<F<6.844.}
$$
To prove it take any sequence of winners, rescale and rotate as in Stage 109. On the half unit disk the scaled gap $u_\rho$ satisfies
$$
\Delta^2u_\rho=-\frac{\sqrt\rho\,N_\rho}{D_r}\delta_0+f_\rho,\qquad
\|f_\rho\|_2=O(\rho^{3/2}).
$$
The local compactness there includes the origin by Stage 71. Testing with a smooth radial cutoff supported inside the half disk and equal to one at zero, local uniform convergence to $A_* U_*$ suffices by transferring all derivatives to the cutoff. The limiting right side is $-A_* F\delta_0$ by Stage 107. The limit is independent of subsequence and slit direction.

## 3. Physical circle localization

For $P_*>0$, take the compact set of ray directions
$$
\mathcal D=\{-\mathbf P_N(V)/P_*:V\in E,\ |\mathbf P_N(V)|=P_*\}.
$$
For all sufficiently small $\rho$, for every signed-disk winner there exists one $e\in\mathcal D$ such that **every** contact $s+\rho z$ on the release circle satisfies
$$
z\cdot e>527/625 .
$$
Otherwise extract a violating sequence. Stage 109 supplies a subsequence and one limiting ray $e$ with uniform convergence on the scaled circle to the positive multiple of the corresponding unit field. Violation for that direction gives a subsequential zero outside the open sector, contrary to Stage 113. Positive circle work follows uniformly from (109.1), so the assertion is nonvacuous. These are constraints on a signed-disk comparison with a physical shear patch. No prescribed contact sector for the actual finite spring is being imposed.
