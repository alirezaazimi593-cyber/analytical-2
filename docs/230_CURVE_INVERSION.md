# 230 — Analytic inversion for strictly pressurized moving contact curves

[Normal coordinates and hypotheses](229_CONTACT_COORDINATES.md) · [Inverse theorem](231_CURVE_INVERSE.md)

## 1. Residual and spaces

Use Stage 229. Let X be the closed space of supported $H^2$ variations with zero gap trace on the reference curves and at the pin. Write
$$
 I_x(W)=Q[W]+|BW-x|^2+Ma(W)^2,\qquad
 L_{x,W}=A(W,\cdot)-x\cdot B .
$$
Let $\Phi$ carry each reference point $(s,y_0(s,r))$ to $(s,y(s,r))$ and be identity off the tubes. Define the residual on X by
$$
 \mathcal F(h_1,V-V_0,x)(Z)=L_{x,W}(Z\circ\Phi^{-1}) .
$$
Composition here is of each scalar physical component; the constant linear change to v and g commutes with it. The maps are piecewise smooth enough, globally $C^1$ with bounded one-sided second derivatives and positive Jacobian. Hence this is an isomorphism of the test spaces at the two interfaces. At the reference state the functional is zero. The pressure and pin reaction annihilate X.

Use the chart domain of Stage 229 Section 4 with the sum of the global $H^2$ and local piecewise $H^7$ gap and $H^6$ common norms. To give the residual space precisely, choose a slightly larger open tube T on which the same Sobolev norms are required, containing the entire moving chart compactly. Use $X^*$ with these additional local requirements on T, in the fixed physical reference coordinates:

* Against gap tests of zero curve trace the functional is integration against piecewise $H^3$ volume densities, with **no** derivative-trace term.
* Against common tests it is integration against piecewise $H^2$ densities plus two curve terms on the normal derivative and value of the test, with coefficients respectively $H^{7/2}$ and $H^{5/2}$ in arclength.

Use the sum of the dual and data norms. The local representations are for compactly supported tests in T. Uniqueness follows by first testing off the curves and then prescribing independent common traces. Completeness follows by passage to limits on these tests. The tube excludes supported ends, the pin and shear patch edges. Its outer boundary is artificial. No boundary conditions on that outer boundary are used.

There is a regularity issue at the artificial outer boundary if the dual data outside T are arbitrary: interior estimates give control on smaller tubes but not up to that boundary. We therefore use the following **localized preconditioning**, which avoids assuming such an estimate. Denote by Y the residual space just described and by $\mathcal J:X\to X^*$ the isomorphism of Section 2. For input increments h in the chart (in this paragraph h denotes the pair of increments) let $\mathcal Lh$ be the linear physical variation (229.3). Use the equation in the chart space
$$
 h+\mathcal L^{-1}\mathcal J^{-1}
 \left[\mathcal F(h,x)-\mathcal J\mathcal Lh\right]=0 . \tag{230.1}
$$
The bracket has local regularity of Y on a **larger** tube $T'$ containing $\bar T$: all nonlinear coordinate changes are supported well inside T. On $T'\setminus T$ and a collar of $\partial T$ the physical perturbation is just $\mathcal Lh$, the tests are unchanged and the linear local terms cancel. The only remaining terms there are smooth fixed B densities times scalar coefficients and the reference residual, zero on X. This cancellation holds distributionally across $\partial T$. Thus (230.1) only needs $\mathcal J^{-1}$ from data on $T'$ to fields on T. Choose all tubes initially with these margins.

## 2. Differential and coercivity

In physical variables the derivative in the field at the reference state is $\mathcal J\mathcal L$, where for $Y,Z\in X$
$$
 (\mathcal JY)(Z)=A(Y,Z)+
 \int_\Gamma\frac{\rho}{\kappa}
 \partial_y g_Y\,\partial_y g_Z\,ds . \tag{230.2}
$$
Indeed the derivative of the fields is (229.3). At the base, the residual on unrestricted tests is $\int_\Gamma\rho\,g_Z\,ds-F_N(U)a(Z)$. The derivative of the transported test at a fixed point on the original curve has gap $-\dot y\,\partial_y g_Z$, and the pin is untouched. Substitution of $\dot y=-\partial_y g_Y/\kappa$ gives the **positive** sign. For smooth reference tests differentiation is valid in $H^2$ since the velocity is globally $C^1$ with piecewise bounded second derivatives. For general tests one can instead use the difference quotient of the trace in the tubular representation: the integral of the first derivative along a normal segment converges in $L^2(ds)$ to the trace by the one-dimensional fundamental theorem and the squared integral of the second derivative. Strong continuity of the transported test in $H^2$ handles the varying field term.

A is coercive on the pinned space by the finite spectral correction of Stage 119. Thus (230.2) is bounded and coercive on X by the trace theorem. The Riesz solution exists uniquely for every dual datum. The critical form Q itself is **not** being inverted. In particular null directions in the unaugmented shape second variation of Stage 165 create no singularity in this derivative.

## 3. Local regularity of the inverse

We detail the transmission estimates used here. The standard local elliptic boundary estimates are the [Agmon–Douglis–Nirenberg complementing-condition estimates](https://doi.org/10.1002/cpa.3160120405), applied after reflecting the two sides into one half-strip. The principal operators are two copies of the scalar biharmonic operator for each field. The plate tensor is isotropic with constant coefficients, and integration by parts gives the interior operator $\Delta^2$ independent of Poisson ratio. The geometric coupling is of order two. The finite B terms have smooth local densities bounded by the global $H^2$ norm times fixed constants. The shear term has no local density in the tubes. Curvilinear coordinates only change the frozen metric and lower-order terms.

For the gap the four conditions are vanishing Dirichlet value on each side, continuity of first derivative, and the moment jump (229.4). In integration by parts the upper-minus-lower moment has a minus sign against the common normal derivative of a test; (230.2) cancels it. Tangential second derivatives in the moment have no jump since the value and first traces agree. There is no prescribed third derivative jump for the gap. For the common field the four conditions are continuity of value and first derivative, a prescribed moment jump and a prescribed shear jump. Once the lower traces agree, the principal parts are jumps of second and third normal derivatives. Tangential derivatives of matched traces cancel; curvature terms multiplying the moment jump are lower order. The two prescribed common data thus have precisely the trace orders needed for $H^6$.

To check complementing, freeze in orthonormal coordinates and put $k=|\xi|>0$ for tangential frequency. The decaying solutions on the two sides are $(a_\pm+b_\pm y)e^{\mp ky}$. For the gap $a_\pm=0$, $b_+=b_-$ and $-2kb_+=2kb_-$ force zero. For common transmission the first four derivatives through order three agree, giving a whole-line decaying solution of $(\partial_y^2-k^2)^2u=0$, necessarily zero. For the base clamped problems of Stage 229, zero value and first derivative separately kill both coefficients on each side.

For clarity on weak regularity, the homogeneous essential traces (two zero values and one matched slope for the gap, matching value and slope for the common field) define the variational space after flattening. Local tangential difference quotients preserve them. With $L^2$ volume data take one and then two tangential differences in the coercive principal form, using the reverse differences of the cutoff times the differenced field as tests. The volume term needs at most two derivatives on that differenced field after moving up to two differences back. Smooth coefficient commutators contain only earlier tangential differences of second derivatives; cutoff terms use one fewer field derivative and are absorbed by interpolation on nested patches. The Robin term has nonnegative leading square and lower-order trace commutators. The smooth common interface data allow two differences by trace duality. This gives the local tangential derivatives through order two in $H^2$. In signed-distance coordinates the principal fourth-order terms have only zero, two or four normal derivatives. The interior equation on each side thus gives the fourth normal derivative in $L^2$ by the one-dimensional interpolation estimate absorbing third normal derivatives (equivalently solve the first-order equation for the third normal derivative with its integration constant controlled on an interior substrip). The missing mixed derivative with three normal derivatives follows by ordinary mixed-derivative interpolation on a half-strip, extending separately on each side. This yields the $H^4$ starting estimate. Integration by parts now identifies the stated natural traces. Higher local estimates follow by the same boundary regularity theorem. Starting at piecewise $H^4$ the second-order coupling permits $H^6$ on both sides and then $H^7$ for the gap. For the reference clamped gap and common transmission the procedure iterates without a ceiling. All estimates use compactly contained smaller tubes.

In particular $\mathcal J^{-1}$ on the indicated data on $T'$ has the local norm bound on T and its gap satisfies (229.4). The inverse linear chart therefore applies. This proves the mapping needed in (230.1).

## 4. Analyticity and inversion

The residual in the $X^*$ norm is real analytic in the chart by change of variables in the bilinear integrals. All differentiated test functions in reference coordinates are fixed. The transformed coefficients are sums, products and inverses with Jacobians separated from zero, in Sobolev algebras on the two fixed sides. For B integrate by parts to use the fixed $L^2$ densities; where the map moves points those densities are real analytic on a larger compact tube, so their Taylor series in the displacement converge with derivatives of each fixed required order. The patch averages of slopes may also be written as boundary integrals on the unmoved patch edges. No analyticity of arbitrary pullback on an $H^2$ ball is asserted.

For the stronger local residual norm use physical integration by parts before pulling the volume densities and interface coefficients back. By (229.2) the fourth gap derivatives use at most seven derivatives of h after three more differentiations. The common fourth derivatives use at most five derivatives of h and four of V, thus lie in piecewise $H^2$. The lower coupling into the gap requires only common derivatives of order two in $H^3$. The gap moment jump is identically zero because g has matching Hessians, and the gap test vanishes on the moving curve. Common second and third derivative traces have orders $7/2$ and $5/2$. Surface Jacobians and the coefficients changing the test normal derivative to reference traces are analytic with sufficient regularity. In particular a tangential derivative of the test value, when converted by integration by parts, costs one order from the moment coefficient. This proves analytic dependence in the stronger norm on T. The collar cancellation in Section 1 proves it for the **bracket** on $T'$. These statements concern the reference tube, with integration on each moving side mapped back to its corresponding fixed side.

At the base the bracket and its field derivative vanish. The differential of (230.1) in h is identity. The real analytic Banach implicit function theorem gives a unique nearby solution in chart coordinates analytic in the finite source x. Applying $\mathcal J\mathcal L$ recovers precisely $\mathcal F=0$. Verification of the exterior inequalities, which are essential for identifying this solution, follows in [Stage 231](231_CURVE_INVERSE.md).
