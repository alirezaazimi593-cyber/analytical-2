# Stage 71 — First variation with respect to the radius of local release

[Slit estimates](10_GLOBAL_SLIT_TRANSFER_AND_SELECTION.md) · [Moving fields](54_PIN_DICHOTOMY.md) · [Comparison](55_MOVING_HARD_COMPARISON.md) · [Disk definition](70_LOCAL_RELEASE.md) · [Checks](../verification/disk71_72.py)

## 1. An unconditional rate

Retain the Stage 70 problem, including the original patch average, $k=k_{sX}/(1+M_x k_{sX})$ with hard limit $1/M_x$, and released transverse translation. The normal pin stays hard in both problems. Let $\rho$ denote disk radius, $d_\rho=H-H_\rho$, $D_r=D_1D_2/(D_1+D_2)$, and $P_*=\max_{V\in E}|\mathbf P_N(V)|$ the Stage 55 **independent normal** flux, not the derivative moving both rows. For every fixed geometry and every multiplicity,
$$
\boxed{d_\rho=\frac{4C_{\rm disk}}{9\pi}P_*\,\rho+o(\rho),\qquad
\frac{2}{9\pi}\le C_{\rm disk}\le\frac{3(4\log 2-1)}{2\pi}.} \tag{71.1}
$$
In particular the Stage 70 sum necessarily diverges for nonzero flux. For zero flux this proves $o(\rho)$, with no quadratic rate implied. The coefficient uses just one universal planar constant. We give bounds, not a finite evaluation of that constant.

## 2. The planar problem

Write $S(z)=|z|^{3/2}|\sin(\arg(z)/2)|^3$ with ray along $e_1$. Take the supremum
$$
C_{\rm disk}=\sup_w\left[-3\int_0^\infty w(te_1)t^{-3/2}\,dt-\|\Delta w\|_2^2\right]
$$
over locally $H^2$ fields with square integrable Hessian, $w(0)=0$ and $S+w\ge0$ on $|z|\ge1$. The tail of the trace is nonnegative, so divergence gives objective minus infinity. The Stage 10 logarithmic cutoffs at infinity preserve the exterior constraint by convex blending with $S$, preserve the point, and approximate both terms for finite objective. In particular compact trials suffice and the full plane integrated bending density equals the squared Laplacian norm.

For the upper bound use the Stage 10 affine-annihilating functional $L_1$ with $w(0)=0$. Since $w(e_1)\ge0$ and the ray tail is nonnegative, the linear term is at most $L_1(w)$, of squared dual norm $6(4\log2-1)/\pi$. Complete the square. For the lower bound take the clamped radial trial
$$
f(t)=16t^2-8t^2\log t-16t^{3/2}\quad(0<t<1),
$$
zero at zero and outside. Both traces at one vanish. Its linear term is $16/3$ and its squared Laplacian norm is $32\pi$. Use $w=f/(12\pi)$. These calculations do not assume radiality of the optimizer.

## 3. Upper transfer

Take $G$-unit winners $W_\rho$ of the signed-disk problems. Along subsequences they converge strongly in the bending space to $W\in E$ by Stage 70 compactness and convergence of the norms. Take the moving hard projection $V_\rho$ of Stage 55 Section 2 with source $HG(W_\rho,\cdot)$, and write $h=W_\rho-V_\rho$, $T=A_0(V_\rho,\cdot)-HG(W_\rho,\cdot)$. Then $V_\rho\to W$ strongly and
$$
-d_\rho=Q[V_\rho]+2T(h)+A_0[h]+HG[h].
$$
For any local cutoff equal to one on the released disk, $T((1-\chi)h)\ge0$ since $(1-\chi)W_\rho$ is hard feasible and both complementary pieces of $V_\rho$ are hard feasible. In coordinates rotated to the limiting slit, set
$$
u_\rho(z)=\rho^{-3/2}g_{V_\rho}(s+\rho z),\quad
w_\rho(z)=\rho^{-3/2}g_h(s+\rho z),\quad X=\|h\|_{H^2}/\sqrt\rho .
$$
By the moving version of Stage 54, $u_\rho\to AS$ strongly on compact balls, $A^2=4|\mathbf P_N(W)|/(9\pi D_r)$, including zero. We have $w_\rho(0)=0$ and $w_\rho\ge-u_\rho$ **only outside** the unit disk. On $B_3$ subtract an affine approximant with $H^2$ error at most $CX$ by the second-order Poincaré inequality. The point fixes its constant up to $CX$, and the four values at $\pm 2 e_i$ bound both slopes by $C(1+X)$. Hence $\|w_\rho\|_{H^2(B_3)}\le C(1+X)$.

For a cutoff supported in $B_{2\rho}$ this gives $|T(\chi h)|\le C\rho(1+X)$ by the local gap formula in Stage 55. The bounded $L^2$ forcing contributes only $O(\rho^{5/2}(1+X))$. Coercivity therefore gives $cX^2\le C(1+X)$. On every larger fixed ball the same estimates give subsequential weak local $H^2$ and locally uniform convergence to $w$, with globally square integrable Hessian, zero point value and $AS+w\ge0$ outside the disk.

Divide by $D_r\rho$, retain relative bending on each fixed scaled ball, and use the cutoff sign above at scaled radius $L>1$. The compact residual passes by strong times weak convergence. Exhausting the balls gives
$$
\limsup\frac{d_\rho}{D_r\rho}
\le -3A\int_0^\infty w(te_1)t^{-3/2}dt-\|\Delta w\|_2^2
\le A^2 C_{\rm disk}.
$$
Here the slit pairing is that of Stage 11, with zero point subtraction because $w(0)=0$. Near zero local Hölder exponent above $1/2$ suffices. At infinity use monotone cutoffs on the nonnegative tail. For $A=0$ the residual vanishes before exhaustion and the upper bound is zero.

## 4. Lower transfer

For a fixed hard mode with $A>0$, take a compact trial $w$ from Section 2. Add $\epsilon\zeta$ where $\zeta$ is smooth, compact, nonnegative, zero near the origin and one on the part of the trial support outside the open unit disk. Lift the gap increment
$$
A\rho^{3/2}(w+\epsilon\zeta)((x-s)/\rho)
$$
in the relative proportions $(D_2,-D_1)/(D_1+D_2)$ with the appropriate rotation. The pin is unchanged. Uniform blow-up convergence gives feasibility on the exterior part of the support. Elsewhere outside the disk the increment is nonnegative. Compact support inside the patch leaves the average slope unchanged. The cross term of $Q$ uses strong local convergence of the rescaled hard gap and the lower order forcing estimate above. The increment's relative bending is $D_r A^2\rho\|\Delta(w+\epsilon\zeta)\|_2^2$, its geometric work is $O(\rho^3)$, and the total denominator tends to one. Thus division by $D_r\rho$, followed by $\epsilon\downarrow0$, gives the trial objective times $A^2$ as a lower bound. Take the supremum and maximize the flux. For zero flux use $d_\rho\ge0$. This proves (71.1) and selection of maximal flux by every cluster mode of signed-disk winners when $P_*>0$.
