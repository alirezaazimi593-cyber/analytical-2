# Stage 54 — Hard pin dichotomy without a pressure growth hypothesis

[Preliminaries](48_LOG_CYLINDER_RIGIDITY.md) · [Flux](49_SPLIT_SITE_FORCE.md) · [Potential](51_PRESSURE_REGULAR_VARIATION.md) · [Stress law](55_MOVING_HARD_COMPARISON.md) · [Checks](../verification/pin54_55.py)

## Result

For each hard critical field of the original one-bolt model, at any index, the following alternatives exhaust the possibilities. Use $D_r$, the relative rigidity, and $\mathbf P_N$, the **separate** normal placement derivative of Stage 49. Measure pressure in units of $D_r$, writing $\nu=\mu/D_r$ and $M(r)=\nu\{r\le |x|\le R_0\}$.

* If $\mathbf P_N=0$, the punctured pressure is locally finite **including its total mass up to the pin**. A finite supporting normal reaction exists. It can be zero.
* Otherwise the reaction is infinite and, with the pin at zero,
$$
r^{-3/2}g(r\,\cdot)\longrightarrow A G_e,\qquad
A=\sqrt{4|\mathbf P_N|/(9\pi D_r)},\qquad e=-\mathbf P_N/|\mathbf P_N|,
\qquad \sqrt r\,M(r)\longrightarrow 3A .
$$
Here convergence is strong in $H^2$ on compact balls and $G_e=|x|^{3/2}|\sin((\theta-\arg e)/2)|^3$.

The proof uses a slowly changing exponent in a compactness argument, then a two-point inequality for the logarithmic plate kernel. The compactness strategy is related to [Serra's Liouville and blow-up method](https://arxiv.org/abs/1405.0930). Recent work on [frequency selection for thin obstacles](https://doi.org/10.1016/j.jfa.2025.111115) concerns another operator. Neither paper supplies the plate result. No historical priority claim is intended.

## 1. Local flux for a family

Work on a fixed disk strictly inside the footprint. Allow any family with bounded $H^2$ norm of $g$ and bounded $L^2$ norm of $q$, satisfying
$$
g\ge0,\quad g(0)=0,\qquad \Delta^2 g=\nu+q\quad (x\ne0),\qquad
\nu\ge0,\quad g\nu=0.
$$
This includes the auxiliary gaps of Stage 55. Let $J_R$ be (49.3) with $D_r=1$ and fixed scaled cutoff $\chi_R$. In vector notation
$$
J_R=p-2\int\chi_R q\,\nabla g,\qquad
|J_R-p|\le C\|\nabla g\|_{L^2(B_R)}. \tag{54.1}
$$
Indeed subtract two cutoffs. The difference $\psi$ avoids zero. The first variation of squared Laplacian energy is $-2\int\Delta g\,\Delta(\psi\nabla g)$ componentwise by integration by parts. Stage 48 gives local $H^3$ and continuous first derivatives, so the measure term vanishes on the zero set. This proves cutoff independence of the corrected quantity, bounded uniformly by evaluating at fixed radius. For hard modes $D_r p=\mathbf P_N$ by Stage 49. For any sequence converging strongly in $H^2$ with weakly convergent $q$ in $L^2$, $p$ converges by the fixed-cutoff formula.

## 2. A two-ended exclusion including degree one

Suppose a nonnegative principal solution ($q=0$) on the punctured plane has
$$
\sup_{r>0}\|r^{-\kappa}g(r\,\cdot)\|_{H^2(1/2<|x|<2)}<\infty,\qquad 1\le\kappa<2 .
$$
For $1<\kappa<2$ the Stage 48 energy has finite limits at both ends by uniform strip bounds and monotonicity. On translated strips escaping to either end, subsequences converge strongly in $H^2$ by the local $H^3$ estimate. Dissipation makes the limits stationary. For any stationary profile $f$ the energy equals $\langle Cf,f\rangle/2=0$ because $Cf$ is a measure supported on its zeros, with $C$ as in Stage 48. Strip averages converge to this value by strong second derivative convergence and bounded third derivatives paired with vanishing time derivatives. Thus both end energies vanish and the entire solution is stationary in cylinder coordinates. By (S13) it is zero or a degree $3/2$ slit. The latter has nonzero $J_1$.

At $\kappa=1$, put $u=g/r$, $t=\log r$. The cylinder operator is
$$
L=\partial_t^4+2(\partial_{\theta\theta}-1)\partial_t^2+
(1+\partial_{\theta\theta})^2 .
$$
Test against $\eta(t/T)u$, where $\eta$ is nonnegative, smooth, compactly supported and one on $[-1,1]$. The measure does zero work. Integrating by parts yields the integral with weight $\eta(t/T)$ of
$$
|u_{tt}|^2+2|u_{t\theta}|^2+2|u_t|^2+|u+u_{\theta\theta}|^2
$$
equal to minus the integral of
$$
2\eta_T' (u_{tt}u_t+u_{t\theta}u_\theta+u_tu)+\eta_T''u_{tt}u,\qquad \eta_T=\eta(t/T).
$$
Uniform strip bounds first give $O(1)$ on the right, so the displayed squares are integrable globally. Cauchy–Schwarz then gives $O(T^{-1/2})$ using $O(\sqrt T)$ for the $L^2$ norms of $u,u_\theta$ on the cutoff support. All squares vanish. A time-independent first harmonic cannot be nonnegative unless zero.

## 3. Obtaining the critical scale, uniformly

Use $r_j=r_0 e^{-j}$ for integers $j\ge0$ with $r_0$ small, and put
$$
b_j=\|g(r_j\,\cdot)/r_j\|_{H^2(1/2<|x|<2)}.
$$
These are uniformly bounded. On a ball, subtract an affine approximation controlled in $H^2$ and supremum error by the rescaled Hessian norm. The pin fixes the intercept up to this error and positivity at opposite points bounds both slopes. The rescaled Hessian norm is bounded by the original disk Hessian norm.

We claim $\sup_j e^{j/2} b_j\le C$ uniformly in the family. If false, take fields and indices $m\to\infty$ with $e^{m/2}b_m\to\infty$. Choose $f(0)=0$ with derivative $1/2$ up to $m$, falling linearly to zero over the next $m$ units and zero afterwards. Select $j$ within a factor $1-o(1)$ of the supremum of $e^{f(j)}b_j$ over integers. This supremum is finite for each selection. Then $j\to\infty$, $b_j/r_j^{1/2}\to\infty$ and, after extraction, $f'(j)\to a\in[0,1/2]$. For every fixed signed integer $l$,
$$
\limsup b_{j+l}/b_j\le e^{-al}.
$$
Indeed the change in slope over bounded intervals tends uniformly to zero.

Normalize by $U(x)=g(r_j x)/(r_j b_j)$. On each fixed enlarged annulus the norms are bounded by the preceding estimate and a finite covering. The rescaled forcing has local $L^2$ norm at most $C r_j^2/b_j\to0$. Stage 48 compactness and diagonal extraction give a principal limit of unit annular norm, with a global scale bound at degree $1+a$ (the integer annuli overlap and intermediate dilations have bounded ratios). Positivity and support pass by uniform convergence and local mass bounds from smooth tests. But
$$
J_1(U)=r_j J_{r_j}(g)/b_j^2\to0.
$$
Section 2 excludes every such limit. This proves the claim. Summing inner annuli gives the corresponding ball bound, in particular $\|\nabla g\|_{L^2(B_r)}\le C r^{3/2}$.

For the subfamily $p=0$, repeat with initial slope $a_0$ for any $1/2<a_0<1$. Now $b_j/r_j^{a_0}\to\infty$ in the contradiction sequence and (54.1) gives $|J_1(U)|\le C r_j^{5/2}/b_j^2\to0$. Thus for zero flux the scale bound holds at **every** degree below two and above one. By shell testing as in (51.3), $M(r)=O_\epsilon(r^{-\epsilon})$ for each $0<\epsilon<1$.

For arbitrary converging families as in Section 1 and arbitrary $r\downarrow0$, the uniform degree $3/2$ estimate gives compactness on annuli and summable inner ball tails. Section 2 applies to every limit at that degree. Its $J_1$ equals the limiting $p$ by (54.1). Consequently the rescalings converge to the unique slit specified above or to zero, **even for moving fields**. The slit pressure limit follows by (51.4).

## 4. Excluding unbounded subpower pressure

Suppose $p=0$ and $M$ is unbounded. By Section 3, the renormalized representation of Stage 51 holds. Use fixed length units and $\Gamma(x)=|x|^2\log|x|/(8\pi)$. Restrict the measure to $0<|\xi|\le R$ with $R<1$ small enough that
$$
g(z)=\int [\Gamma(z-\xi)-\Gamma(z)]\,d\nu(\xi)+c\Gamma(z)+h(z),\qquad c\le0
$$
near zero, with $h$ locally $C^2$. Indeed removing an outer annulus subtracts its mass from $c$ and adds a smooth potential near zero to $h$. Infinite mass permits the sign choice. All remaining formulas use this restricted measure. The weighted first logarithmic moment is finite by subpower growth, so the potential is $C^1$ as in Stage 8. Subtract the constant and linear Taylor terms using $g(0)=0,\nabla g(0)=0$.

For $r=|z|$, $t=|\xi|/r$, $x=z\cdot\xi/(r|\xi|)$ and $L=1+t^2-2tx$, the integral kernel after subtraction and multiplication by $8\pi/r^2$ is
$$
K(t,x)=\tfrac12 L\log L-t^2\log t+(2\log t+1)tx
=\tfrac12[L\log(L/t^2)-L+t^2]+\tfrac12+\log t .
$$
Use $0\log0=0$. The bracket is nonnegative by convexity. Hence
$$
K(t,x)+K(1/t,x)\ge1,\qquad
|K(t,x)|\le C\sqrt t\quad (0<t\le1). \tag{54.2}
$$
The second bound follows by expansion at zero with error bounded by $Ct(1+|\log t|)$ for the whole kernel there, and continuity elsewhere. The first inequality pairs **both orders** of a pair of pressure points.

Choose $0<\rho<R$ inside the representation neighborhood. At each contact $0<|z|\le\rho$ we have
$$
\int_{0<|\xi|\le\rho}K(|\xi|/|z|,x)\,d\nu(\xi)\le C_0 .
$$
Indeed $c\log r\ge0$, the Taylor remainder after division is bounded, and the omitted exterior kernel is positive by (54.2)'s convexity formula.

Set $m(T)=\nu\{\rho e^{-T}\le|z|\le\rho\}$. For any $0<\epsilon<1/2$, maximize $e^{-\epsilon T}m(T)$ on $T\ge0$. This upper semicontinuous function tends to zero by the stronger subpower bound with exponent $\epsilon/2$. As $\epsilon\downarrow0$ the maximizing masses tend to infinity. At such a maximum, $m(T+u)-m(T)\le(e^{\epsilon u}-1)m(T)$ for $u\ge0$. Integrate the contact inequality over the annulus defining $m(T)$. Its self contribution is at least $m(T)^2/2$ by symmetry. For each outer test point the missing inner disk contributes in absolute value at most
$$
C\int_{(0,\infty)} e^{-u/2}\,d[m(T+u)-m(T)]
\le C m(T)\frac{\epsilon}{1/2-\epsilon}.
$$
Here $u$ measures log distance inward from the inner circle. The bound follows by integration by parts, with circle mass at $u=0$ already counted in the annulus. All pairings are absolutely integrable for fixed $T$. Therefore
$$
\left(\tfrac12-C\frac{\epsilon}{1/2-\epsilon}\right)m(T)^2\le C_0m(T),
$$
a contradiction. This rules out intermittent as well as regularly varying subpower divergence.

## 5. Reaction and placement

For finite mass, the point-supported remainder of the local residual in $H^{-2}$ can only be a scalar delta. Its coefficient is nonpositive by nonnegativity of the gap (Stage 25). The negative of that coefficient in physical units is the least supporting normal force, by splitting nonnegative tests with a cutoff and shrinking the local part. Conversely any finite support bounds the punctured mass. Stage 49 gives zero flux for finite force, completing both directions.

For a unique normalized mode at an interior hard optimum, $\mathbf P_N=-\mathbf P_S$. Thus a normal-only optimum of this kind has finite reaction. With physical shear it has a slit exactly when $2F_X\nabla_s\ell_s-F_X^2\nabla_s M_x\ne0$. At ties stationarity is a convex-hull condition. This test still needs the actual critical field.
