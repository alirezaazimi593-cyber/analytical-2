# Stage 108 — Shape derivative and pressure on the release circle

[Physical law](71_DISK_LAW.md) · [Uniqueness](86_DISK_UNIQUENESS.md) · [Pressure](107_DISK_BALANCES.md) · [Checks](../verification/shape107_108.py)

## 1. Statement

Preserve the Stage 71 slit at infinity, the central pin and the whole two-dimensional sign constraint outside the released open set. Let $B$ be the unit disk, $X$ any smooth compactly supported planar velocity vanishing near zero, and $T_t=I+tX$. Write $C(t)$ for the supremum of the same objective with release $T_t(B)$. With the actual unit-disk fields of Stage 107,
$$
\boxed{C'(0)=2\int_{\partial B} (X\cdot e_r)\,\partial_r U\,d\mu .} \tag{108.1}
$$
This is a derivative for arbitrary smooth deformations of the disk, with no free-boundary parametrization. The integral is against the restriction of the plane pressure to the circle, not an assumed angular density.

## 2. Compact material changes

Transport the **total gap** by $U_t=U\circ T_t^{-1}$ and set $w_t=U_t-S$. This bijects the feasible classes for sufficiently small $|t|$, keeping the pin and infinity unchanged. For any admissible total field $V=S+v$, the compact difference $h=V\circ T_t^{-1}-V$ vanishes near the origin. By the slit pairing,
$$
J(v+h)-J(v)=-2\int\Delta V\Delta h-\int(\Delta h)^2.
$$
This is minus the change of squared Laplacian energy on a fixed bounded annulus $A$ containing the velocity support in its interior. Change variables before expanding, to get
$$
J(v+h)-J(v)=t\,L_X(V)+O_X(t^2\|V\|_{H^2(A)}^2),
$$
$$
L_X(V)=\int_A\left[4\Delta V\sum_{ij}X_{j,i} V_{,ij}
 +2\Delta V\,\nabla V\cdot\Delta X-(\operatorname{div}X)(\Delta V)^2\right].
$$
Indeed the pulled-back Laplacian changes at first order by $-2\sum X_{j,i}V_{,ij}-\nabla V\cdot\Delta X$ and the Jacobian by $\operatorname{div}X$. The coefficients have uniformly bounded second derivatives in the parameter on the annulus. Smooth approximation gives the expansion in $H^2$ without differentiating a moving field in that norm.

## 3. Why the optimum differentiates

For all sufficiently small $t$, the deformed disk lies in $B_2$. The affine-annihilating observation $L_2$ of Stage 10 bounds the linear slit work above by $c\|D^2v\|_2$ for every competitor there, since $v(0)=0$ and the ray trace is nonnegative from radius two on. The zero trial gives zero. Hence $C(t)$ is finite and trials within $t^2$ of it have uniformly bounded Hessian norms. On any fixed large ball the point value and lower obstacle at the four points $\pm3e_i$ control an affine approximant as in Stage 71. Thus local $H^2$ norms are uniformly bounded. Pulling these trials back by $T_t$ preserves local boundedness and changes the objective by $O(|t|)$. Transport of the unit optimizer gives the reverse comparison, so $C(t)\to C(0)$ and the pulled-back trials maximize asymptotically at zero.

For these pulled-back perturbations $v_j$ along any sequence $t_j\to0$, local compactness yields a locally uniform and weak local $H^2$ limit. Near zero use the uniform Hölder bound with exponent above $1/2$ in the trace integral. At infinity use Fatou on the nonnegative tail. Weak lower semicontinuity of the Hessian norm gives an optimizer, necessarily $w$ by Stage 86. In fact midpoint feasibility and the quadratic identity imply
$$
\|D^2(v_j-w)\|_2^2\le2(C(0)-J(v_j)).
$$
Thus the convergence is strong locally in $H^2$, including the lower derivatives by compactness. In particular $L_X(S+v_j)\to L_X(U)$. Applying the expansion to the unit optimizer gives a lower bound $C(0)+tL_X(U)+O(t^2)$, and applying it to the pulled-back near maximizers gives the matching upper bound with $o(|t|)$. This proves differentiability for both signs of $t$.

## 4. Localizing to the circle

The field $U$ is locally $C^1$ since the fundamental solution has continuous gradient and the local source is a finite measure. Mollify on a neighborhood of the velocity support. For smooth fields integration by parts gives $L_X(U_\epsilon)=2\int X\cdot\nabla U_\epsilon\,\Delta^2U_\epsilon$. Pass by strong local $H^2$, uniform convergence of gradients and weak convergence of the mollified measures with locally bounded mass. This gives
$$
L_X(U)=2\int X\cdot\nabla U\,d\mu .
$$
At exterior contacts strictly outside the circle the gradient vanishes by nonnegativity. On circle contacts the tangential derivative vanishes and the outward radial derivative is nonnegative. This proves (108.1).

Choose $X(z)=z$ near the circle and zero near the pin and far away. Then $T_t(B)=B_{1+t}$. The change $v(z)\mapsto R^{3/2}v(z/R)$ bijects the admissible classes and scales both objective terms by $R$, so $C(t)=(1+t)C(0)$. Therefore
$$
\boxed{\int_{\partial B}\partial_r U\,d\mu=C_{\rm disk}/2>0.}
$$
In particular $\mu(\partial B)>0$ and the set of contacts with strictly positive outward slope has positive circle-restricted mass. By nonatomicity this set is uncountable, with positive mass in each open half-plane above and below the ray by reflection. Each such point has negative total gap just inward along its radius and positive gap just outward. This does not imply a contact arc of positive length.

For a radial boundary velocity $b(\theta)$ the derivative divided by $C_{\rm disk}$ is its expectation under the probability measure $2\partial_rU\,\mu|_{\partial B}/C_{\rm disk}$. In particular it lies between the minimum and maximum of $b$. This identifies which contacts contribute to the first shape variation.

## 5. Relation to the physical bolt

In the original problem keep the actual condensed shear $k\ell_s^2$, $k=k_{sX}/(1+M_x k_{sX})$ with hard limit $1/M_x$, the released transverse translation and the pinned normal observation during disk release. The physical radius derivative from Stage 71 can now be written
$$
\lim_{\rho\downarrow0}\frac{H-H_\rho}{\rho}
=\frac{8P_*}{9\pi}\int_{\partial B}\partial_r U\,d\mu .
$$
The independent normal flux $P_*$ already includes the effect of shear on the critical modes. This formula uses only the circular release transfer. No interchange between the physical small-radius limit and differentiation of a noncircular shape is needed. It still involves unknown cell data. It does not evaluate the general finite-normal eigenfield or prove an inverse coefficient when $P_*=0$.
