# 229 — Coordinates for moving contact curves without a derivative loss

[Hard projection](161_SIGNED_TILT.md) · [Curve assumptions](165_CURVE_TILT.md) · [Local inversion](230_CURVE_INVERSION.md)

## 1. Scope

Work in the original rectangular one-point model with arbitrary thicknesses and aspect ratio. The normal pin lies strictly inside the fixed shear footprint. Eliminate both membranes at the actual supports. The one free relative transverse constant releases the singleton transverse reading, while the axial coefficient is $k=(M_X+1/k_{sX})^{-1}$, including its two endpoints. Write $a$ for the pin gap, $Q=A_b+k\ell_s^2-HG$ and use the finite source rows B and coercive form $A=Q+|B|^2+Ma^2$ of Stage 119. Here A denotes the full auxiliary form, not a sheet rigidity. Set
$$
 v=(D_1 w_1+D_2 w_2)/(D_1+D_2),\quad g=w_1-w_2,\quad
 D_r=D_1D_2/(D_1+D_2).
$$
These coordinates diagonalize principal bending into $(D_1+D_2)\mathcal B[v]+D_r\mathcal B[g]$. All geometric cross terms are kept.

Take a normalized hard mode U on the zero maximal flux branch, $x_0=BU$. Assume the hypotheses of Stage 165 Section 1 **before** the kernel test (165.1), with smooth meaning smooth of all orders for the closed curves. In particular the pin has positive reaction or zero reaction and positive definite hard gap curvature. The remaining interior contact is a finite union of disjoint smooth closed curves, with strictly positive quadratic opening coefficient and strictly positive pressure per arclength. Retain the end margin and absence of other zeros on the free sides apart from end points. Additionally require the curves to miss the boundary of the rectangular shear patch. They may pass through its interior. No condition is imposed on the dimension of the nullspace of the unaugmented critical second variation.

Use a small disk about the pin as in Stage 161. In the exterior problem the gap may have either sign inside this disk and is pinned at its center. Its unique solution at $x_0$ is U. We construct the nearby exterior solution without assuming that its contact set is fixed. A motivation for changing the normal variable is the [partial hodograph–Legendre approach of Koch, Petrosyan and Shi](https://arxiv.org/abs/1406.5011). Their second-order thin obstacle theorem is not a regularity theorem for this fourth-order plate problem.

## 2. Smoothness needed at the reference solution

In a tube about each curve, $g_0=g_U$ and $v_0=v_U$ are smooth up to each side separately. Here and below use smaller tubes when applying local estimates. Indeed the pressure equation gives a fourth-order system with diagonal biharmonic principal part and second-order volume coupling. The shear load has no support in the tube. The common equation has no interface load. On each side g is clamped along the curve since $g_0=0$ and its normal derivative vanishes. The latter follows also by the assumed quadratic opening and the trace theorem. Start with $H^2$ fields. The common equation gives local $H^4$ and the two clamped problems give piecewise $H^4$. Across the curve v and its first three normal derivatives match. Further regularity follows by iterating the clamped and transmission estimates of Stage 230 with the lower-order terms on the right. The pressure has no derivative-of-line-measure part, so the two normal second derivatives of g coincide. Call the common value $\kappa(s)>0$, with s arclength. The jump in its third derivative gives the pressure $\rho(s)$ after multiplication by $D_r$ in the convention of increasing signed normal coordinate. This also gives smoothness of $\kappa,\rho$ along the reference curve. The B rows have smooth analytic volume densities there: each defining pinned bilateral eigenfield solves a constant-coefficient elliptic system off the pin and patch edges, and the row $G(e_j,\cdot)$ uses second axial derivatives after integration by parts.

## 3. A normal change of variable joined to identity

Use physical tube coordinates $(s,y)$ with position $\Gamma(s)+y\,\mathbf n(s)$. Fix a smooth cutoff $\chi(s,r)$ equal to $-1/\kappa(s)$ near $r=0$ and zero near the tube ends. Choose the tube small, with transition at distances comparable to its width b and $|\partial_r^j\chi|\le C_j b^{-j}$. For a transformed scalar h solve for P and reconstruct the physical graph by
$$
 h_r=P+\tfrac12\chi_r P^2,\qquad
 y=r+\chi P,\qquad
 g(s,y)=\tfrac12\kappa(s)y^2+h(s,r)+\tfrac12\chi P^2. \tag{229.1}
$$
P here is a scalar slope, unrelated to the flux vector in Stage 222. At the base use $P_0=\partial_y g_0(s,y)-\kappa y$ and solve $y=r+\chi P_0$ first. This determines $y_0(s,r)$ and $h_0$ from the last identity. The first identity follows by differentiation. Since $P_0=O(y^2)$ and $\partial_yP_0=O(|y|)$ uniformly, the implicit derivative in y is bounded away from zero and $y_{0,r}=1+O(b)$. Thus the map is a piecewise smooth increasing bijection equal to identity near the tube ends. At the interface $y_0=0$, $y_{0,r}=1$. The base profile $h_0$ is piecewise smooth, $C^2$ across zero, with $h_0=h_{0,r}=h_{0,rr}=0$ there.

Use $h=h_0+h_1$ with $h_1$ piecewise $H^7$, matching derivatives through order two, and zero trace on $r=0$. For small changes the first equation has the unique nearby solution, analytic as a map into piecewise $H^6$, since $1+\chi_rP_0$ stays positive. The map $y(s,r)$ is increasing and globally $C^1$. With y held fixed when taking the physical s derivative,
$$
 g_y=\kappa y+P,\qquad
 g_s=\tfrac12\kappa_s y^2+h_s-\tfrac12\chi_s P^2 . \tag{229.2}
$$
For instance $d(h+\chi P^2/2)-P\,dy$ has zero r component and s component $h_s-\chi_s P^2/2$. Thus first physical derivatives pulled back to r use only first derivatives of h. Higher derivatives are obtained by applying
$$
 \partial_y=y_r^{-1}\partial_r,\qquad
 \partial_s|_y=\partial_s|_r-(y_s/y_r)\partial_r .
$$
In particular physical derivatives of order four pulled back use at most four derivatives of h. The Jacobian of the tube and the Cartesian derivatives involve smooth fixed functions of s and rational functions of y with nonzero denominators. They depend analytically on the new unknown even if the reference curve is only smooth in s.

In the core $\chi=-1/\kappa$, so $g_y=\kappa r$ identically. At $r=0$ one has $g=h=0$ and the physical gradient vanishes. Hence the gap is positive on either side in the core. Its physical Hessian matches across the interface since P and its first derivatives match. In particular it contributes no derivative of a line measure to the biharmonic equation. This core identity is why the coordinate must be chosen with the negative sign.

## 4. Differentiation and a global chart

Represent the common unknown by $V(s,r)=v(s,y(s,r))$, piecewise $H^6$ and matching through order one. Let the reference r coordinates be indexed by the original physical point $(s,y_0(s,r))$. Use the increments $h_1,V-V_0$ on this reference plate, continuing the increments as physical increments off the tube, where $y=y_0=r$. Impose the global $H^2$ and support conditions, including the fixed pin. Use separate disjoint changes on the different tubes.

At the base, differentiating at a fixed physical point gives
$$
 \dot g=\dot h,\qquad
 \dot v=\dot V-(v_0)_y\dot y,\qquad
 \dot y=\frac{\chi\,\dot h_r}{1+\chi_rP_0}. \tag{229.3}
$$
The first cancellation follows from $g_y=\kappa y+P$. On the right the reference r corresponding to that point is understood. These variations hold in global $H^2$: differentiate off the interface, use the uniform piecewise bounds, and note the base second derivatives of both physical fields match there. Equivalently, the difference quotients on the swept strip are bounded through order two because the base Hessians have equal traces and bounded one-sided derivatives. The strip measure tends to zero.

The linear chart is invertible onto physical variations with g variation z of zero trace and continuous first derivative, subject to
$$
 [z_{yy}]=\frac{\rho}{D_r\kappa}\,z_y
 \quad\text{on }\Gamma,\qquad [f]=f(0+)-f(0-). \tag{229.4}
$$
Indeed $[y_{0,rr}]=-[\partial_y^3g_0]/\kappa$ by the core equation, and $[\dot h_{rr}]=[z_{yy}]+z_y[y_{0,rr}]=0$. Conversely these conditions restore all matching second traces of $\dot h$ by tangential differentiation. Equation (229.3) then determines $\dot V$ from any common variation of piecewise $H^6$ matching through first order. The loss of one derivative of $\dot h$ in $\dot y$ is exactly allowed by this choice of spaces. The inverse and forward linear maps are bounded. The contact displacement is $\dot y(s,0)=-z_y(s,0)/\kappa(s)$.
