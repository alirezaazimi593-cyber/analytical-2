# Stage 45 — Direct integral reconstruction of every optimal site, mode and contact boundary

[Stage 24 trial density](24_ONE_BOLT_SERIES.md) · [Stage 27 cone projection](27_GENERAL_PROJECTION_AND_WIDTH.md) · [Stage 34](34_JOINT_SOLUTION_TEST.md) · [Stage 39](39_MODE_RESOLVED_CONTACT.md) · [Stage 44](44_NODAL_CONTACT_ERROR.md) · [Checks](../verification/one_bolt_45_47_checks.py)

## 1. Scope and meaning of the result

An exact finite nesting of real integrals eliminates the *outer* optimization, root selection, directional search, differentiation of a value function and limiting cell-set reconstruction in the general one-bolt problem. It returns the optimum, a particular optimizer, the distance to the entire optimizer set, all critical directions, signed field values and a mode-specific zero test for the full contact boundary. It applies to active contact, both hard rows and all ties, with arbitrary positive dimensions and thicknesses in the original rectangular family.

The inner support remains an explicitly specified infinite series of polynomial trial scores. Exact zero/positive comparisons of continuum integrals are also needed. This is a closed integral **representation**, not a finite elementary or special-function evaluation in the physical inputs, not an effective algorithm for all exact equality tests, and not a proof of tameness of the active-contact profile. It does not contradict Stage 32. The improvement over Stages 24, 34, 39 and 41 is the removal of outer optimization or set limits even when the stress profile is not known to be definable. For mathematical context see the classical layer-cake representation, and [An Elementary Proof of the Layer Cake Representation Theorem (2025)](https://doi.org/10.1080/00029890.2025.2583888). The zero-set distance and slope constructions below follow directly from continuity, full support and convexity; no new regularity assumption is imported.

Use Stage 34 full bending and membrane fields W, with both physical shear rows before minimizing. Fix irrelevant rigid translations, cancel the free relative transverse average under Stage 4 supports, and impose the hard rows in the trial space when appropriate. Let K be the resulting closed convex cone g=w_1-w_2>=0. Let A_s be the full positive twice-work form including the finite connector terms; G is geometric work. Use the fixed weighted slope-cell observation C, R=G-||C W||^2>=0, and geometry constants l_0,U,e in Stage 34 with Ue<=1/2. For every tau in [l_0,U] the positive form
$$B_{s,\tau}=A_s-\tau R\ge A_s/2,\qquad J=\sqrt{\tau}\,C$$
gives the exact target Q=B-||J W||^2. The cone and work are those of the original model, not those of nodally relaxed contact. All field values below have a specified B-normalization; they are not physical postbuckling amplitudes.

## 2. A single explicit inner function

For a bounded linear observation L on the working Hilbert space, real t, and unit Euclidean theta, define
$$F(t)=F_{s,\tau,\theta,L}(t)=
\max_{W\in K}\{2\theta^TJW+2tL(W)-B[W]\}.$$
There is a unique maximizer for each t by coercivity and strict concavity. We do not leave this maximization as an input: use the explicit dense feasible rays Y_i(s) of Stage 24, with positive Bernstein gaps, squared-distance hard pin factor and affine hard shear correction. For each ray compute
$$f_i(t)=\frac{[(\theta^TJY_i+tL(Y_i))_+]^2}{B[Y_i]},\quad
M_j(t)=\max(0,f_1(t),\ldots,f_j(t)),\quad M_0=0.$$
Then the required function is the nonnegative absolutely convergent series
$$\boxed{F(t)=\sum_{j=1}^{\infty}(M_j(t)-M_{j-1}(t)).}\tag{45.1}$$
All entries for polynomial evaluations and bounded averaged linear observations are elementary integrations, arithmetic and comparisons; no unknown spectral root or contact boundary is an input. Indeed maximizing on a nonnegative ray gives f_i, and density gives the full strictly concave maximum. The scores are bounded by the squared dual B norm of the linear source. At t=0 this is the squared projection support of Stage 27/43, with the normalization J=sqrt(tau) C. For t varying it is convex and continuously differentiable by nonexpansiveness of Hilbert cone projection. At fixed s,tau it is continuous in all finite-dimensional source parameters. The continuous trial coefficients give Borel measurability for the parameter integrals; alternatively transport as in Stage 37 gives continuity on the compact site set with the chosen hard/finite rows. No uniform series evaluation rate for arbitrary probes is claimed.

## 3. Stress, all winning sites and a selected coordinate pair

Use normalized spherical surface measure nu_m on the unit sphere of J's finite direction space (counting probability for dimension one). At t=0 suppress L and put
$$E(s,\tau)=\int_{\mathbb S^{m-1}}[F_{s,\tau,\theta}(0)-1]_+\,d\nu_m(\theta),\qquad
T(s,\tau)=\mathbf1_{\{E(s,\tau)=0\}}.$$
A continuous nonnegative function on a full-support measure space has zero integral exactly when identically zero. By the Stage 27 sign test, T=1 iff tau<=lambda(s). Hence
$$\boxed{\lambda(s)=l_0+\int_{l_0}^U T(s,\tau)\,d\tau.}\tag{45.2}$$
This avoids selecting a free or nonlinear spectral root, including equality at a free pole.

Let S have positive area and use ordinary area measure on it. For each nonempty relatively open subset A of S set
$$V_A(\tau)=\int_A T(s,\tau)\,ds,\qquad
P(A)=l_0+\int_{l_0}^U\mathbf1_{\{V_A(\tau)>0\}}\,d\tau.$$
Use P(empty)=l_0. Continuity of lambda and full support of area on the site rectangle show that P(A)=sup_A lambda: if tau is strictly below this supremum a nonempty relatively open part of A has lambda>tau; above it V_A vanishes. Endpoint equality has no effect on the outer integral. This is crucial: a unique optimum of zero area is not discarded. The exact global optimum and distance to **all** its attaining sites are
$$\boxed{\lambda_*=P(S),\qquad
d_*(s)=\int_0^{D_S}\mathbf1_{\{P(S\cap B(s,r))<\lambda_*\}}\,dr,\qquad S_*=\{d_*=0\}.}\tag{45.3}$$
Here B(s,r) is an open Euclidean ball, and D_S is the diameter of S. To prove the distance identity, if r<dist(s,S_*), the compact closed ball intersected with S is disjoint from S_* and its maximum is strictly less than lambda_*. If r>dist(s,S_*), an optimizer lies inside the open ball. Thus the integrand is exactly the indicator of an interval of length dist(s,S_*), apart from its endpoint. The proof does not assume finitely many isolated optimizers or positive measure of S_*.

A lexicographically selected optimizing pair requires only two further integrals. Write S=[x_-,x_+]x[y_-,y_+]. Then
$$x_*=x_-+\int_{x_-}^{x_+}\mathbf1_{\{P(S\cap\{x<r\})<\lambda_*\}}\,dr.$$
On the slice x=x_* define P_y(A) from the same formulas with one-dimensional measure dy and T((x_*,y),tau). Use P_y(empty)=l_0. The analogous identity gives
$$\boxed{y_*=y_-+\int_{y_-}^{y_+}\mathbf1_{\{P_y([y_-,y_+]\cap\{y<r\})<\lambda_*\}}\,dr.}\tag{45.4}$$
The slice contains an optimizer by compactness, so its maximum is lambda_*. The result is a particular exact pair without assuming uniqueness or longitudinal symmetry. If lambda_*=l_0 the entire site rectangle wins and the formula selects its lower corner. Reflected or disconnected ties remain represented by (45.3). The equality tests and exact nested integrals can be expensive and are not replaced by finite approximate sign tests.

## 4. Every critical direction and a general zero-set distance identity

For any compact metric space X with a full-support finite measure mu, continuous f>=0 and a bound A_0>sup f, define
$$L_f(B)=\int_0^{A_0}\mathbf1_{\{\int_B\mathbf1_{\{f<t\}}d\mu=0\}}\,dt$$
for nonempty relatively open B. Then L_f(B)=inf_B f, by the same strict-sublevel argument. If Z=f^{-1}(0) is nonempty,
$$\boxed{D_f(x)=\int_0^{D_X}\mathbf1_{\{L_f(B_X(x,r))>0\}}\,dr=\operatorname{dist}(x,Z),}\tag{45.5}$$
where D_X>=diam X. If Z is empty this formula returns the chosen cap D_X, which may be chosen strictly larger than the diameter. Proof is the compactness argument of (45.3). This handles isolated zeros, zero intervals, and sets of zero measure without assuming positive pressure there.

At any winning s evaluate tau=lambda_*. The nonnegative continuous direction defect is f(theta)=1-F_{s,tau,theta}(0). Its zero set is exactly the entire critical direction set, since at criticality max F=1. Equation (45.5) on the sphere with chordal distance returns its exact distance. A critical direction uniquely specifies a projected field p with B[p]=1 and Jp=theta. Conversely every nonzero critical ray has exactly one such normalized representative by the Stage 27 projection proof. No direction with merely almost maximal support is declared critical.

## 5. Signed field and force extraction without taking a derivative

Fix a critical direction, and let p be its normalized projection. For a bounded real linear observation L let a=L(p) (with compatible fixed units). Convexity of (45.1) and uniqueness of the maximizing projection give F'(0)=2a. For completeness, comparing the objectives at the old and new projections bounds the slope between 2L(p) and 2L(p_t); nonexpansiveness gives p_t->p strongly. Thus for any test value v and fixed t_0>0
$$I(v)=\int_0^{t_0}[F(0)+2tv-F(t)]_+\,dt$$
is zero iff v<=a. If v<=a the tangent inequality holds for all t; if v>a the differentiability at zero gives a strictly positive integrand on a nonempty interval. Consequently, with any known bound A_L>|a|,
$$\boxed{L(p)=-A_L+\int_{-A_L}^{A_L}\mathbf1_{\{I(v)=0\}}\,dv.}\tag{45.6}$$
One may use a norm bound from B>=A_s/2 and the point or average inequalities of Stages 31/34. Alternatively, without a prior bound choose any positive scale a_0 in the units of L(p) and set
$$p_0=\int_0^1\mathbf1_{\{I(a_0\tan(\pi(u-1/2)))=0\}}du,\qquad
L(p)=a_0\tan(\pi(p_0-1/2)).$$
Here 0<p_0<1 as a is finite; endpoint values are immaterial. This slope extraction is an exact definite-integral identity, not numerical differentiation or an approximation for small t.

Use L(w)=w_i(z) for each plate and z, L=g(z) for the relative opening, L=actual axial slip S_X for finite physical shear, or L=ell(W)=half the thickness-weighted averaged axial slope for condensed shear. Point observations of bending fields and finite-area averages are bounded. The full bending fields are recovered pointwise for each critical ray, with membrane rigid translations fixed as above; arbitrary membrane point values are not asserted bounded in H1. The condensed shear force is
$$F_X=(M_x+1/k_{sX})^{-1}\ell(p),$$
including zero and hard shear by their respective limits. The finite normal restoring magnitude is k_n g(p)(s). The transverse force is zero under the specified free relative translation; other in-plane supports require Stage 4's full matrix condensation.

## 6. The whole contact boundary, including zero-pressure contact

On the closed plate P the reconstructed continuous g>=0 has C={g=0} and O={g>0}. Apply (45.5) to g (an upper bound follows from B[p]=1 and the point inequality). The distance to the closure of O is obtained directly:
$$D_O(z)=\int_0^{D_P}\mathbf1_{\{\int_{P\cap B(z,r)}\mathbf1_{\{g(u)>0\}}du=0\}}\,dr.$$
Take D_P strictly larger than the diameter, and return D_P for an empty O. For nonempty O the same full-support argument shows D_O=dist(z,closure_P O). Therefore the **entire** relative boundary and internal interface have the scalar zero tests
$$\boxed{\Gamma_g=\{z\in P:D_g(z)+D_O(z)=0\},\qquad
\Gamma_{\rm int}=\Gamma_g\cap\operatorname{int}P.}\tag{45.7}$$
If O is empty the boundary is empty. The proof uses the elementary identity boundary_P C=C intersect closure_P O for closed C, not a pressure support approximation. A point or curve of zero-pressure contact is retained. The result is applied separately to each critical direction, not to an arbitrary average gap.

The contact residual distribution is also fixed by the reconstructed fields. For finite normal and a smooth compact interior test psi, define
$$\langle \mathfrak p,\psi\rangle=D_1 B(w_1,\psi)-\tau t_1 G_0(w_1,\psi)+k_n g(s)\psi(s)+F_X(t_1/2)\overline{\psi_X}.$$
Common reversible variations give the negative of this residual on the second plate. First variation on the cone makes it a nonnegative distribution supported on C in the interior. At hard normal use the same expression without the normal term on tests supported away from s. The resulting punctured pressure is uniquely determined, but its mass at the pin may be singular, and a decomposition into a finite normal reaction plus a finite pressure is not guaranteed. Stages 7, 25 and 42 give the associated finite-force criteria. The representation (45.7) does not pretend to compute a finite hard force when it does not exist.

## 7. Exactness and limitations

Equations (45.1)–(45.7) are a unified analytic representation from physical inputs, with finite nesting of real integrals after the explicitly convergent trial series. No unknown set is used as an integration domain; all domains are fixed spheres, site balls, slabs, slices, real intervals or plate balls. The output preserves every tie and contact zero. This removes several *outer* limit constructions of the previous stages and generalizes Stage 41's integral idea beyond its contact-release regime. It does not give a finite expression in elementary or conventional special functions: the inner series and exact comparisons of integrals are essential as currently proved. In particular no practical finite algorithm for an exact zero, uniform count of contact components, or exact reference optimizer is supplied. Finite-tolerance stress remains certified by Stage 44, and field errors by Stages 27/43.

The compact-metric zero-set identity is not restricted to rectangles; extending the physical trial-density/response evaluation to new planforms and supports needs the corresponding coercive spaces and admissible dense trials. The original model with arbitrary rectangular dimensions is unchanged. The [checks](../verification/one_bolt_45_47_checks.py) cover synthetic zero sets with isolated and interval maxima and exact convex slope inequalities. They do not evaluate the physical inner series.
