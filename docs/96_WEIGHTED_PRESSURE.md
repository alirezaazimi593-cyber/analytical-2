# Stage 96 — Global weighted contact measure, supported-end reactions and pressure moments

[Local pressure](25_FORCE_SIGNS_AND_CONTACT.md) · [Interior pressure reconstruction](58_PRESSURE_MEASURE.md) · [Hard force continuity](72_PRESSURE_TIGHTNESS.md) · [Finite-contact reduction](93_FINITE_CONTACT_REDUCTION.md)

## 1. Scope and global positive functional

Retain the original coincident rectangular Kirchhoff–Love plates, arbitrary positive dimensions and thicknesses, common isotropic material and prescribed axial stress, simply supported transverse ends X=0,L, free longitudinal edges, interior normal point and positive-area interior shear footprint. Both physical shear rows enter the original energy; the free relative transverse translation releases the transverse row. Effective axial shear is k=(M_x+1/k_sX)^(-1), including zero and hard shear. Work is twice energy.

Write Q=A_0-lambda G with A_0 including condensed shear but not normal penalty. For any actual finite-normal critical field V, N=n g_V(s). At hard normal in this stage assume the critical field has a finite supporting reaction N=F_N(V), as defined in Stage 50. Infinite-force hard pins are not asserted to have the global finite weighted representation below.

Use the scalar gap space X={h in H²(Omega): h=0 at X=0,L}, and the relative lift P h=(D_2,-D_1)h/(D_1+D_2), D_r=D_1D_2/(D_1+D_2). Reversible common variations yield Q(V,T)=0 whenever g_T=0. The functional
$$\mathcal L(h)=Q(V,P h)+N h(s)$$
is continuous on X, nonnegative on h>=0, and satisfies L(g_V)=0. These statements follow from the finite critical variational inequality or the hard supporting inequality. This is the actual full residual, not an assumed interior density.

Set d(X)=X(L-X). For smooth tests h=d f, f smooth on the closed rectangle, positivity implies
$$|\mathcal L(df)|\le \|f\|_\infty\mathcal L(d).$$
The smooth functions f are uniformly dense in the continuous functions on the compact closed rectangle, and the extension is positive. The Riesz representation theorem therefore gives a unique finite positive Borel measure eta on the CLOSED rectangle with
$$\boxed{\mathcal L(df)=\int_{\bar\Omega} f\,d\eta,\qquad \eta(\bar\Omega)=\mathcal L(d).}\tag{96.1}$$
Every smooth h with the essential end trace is of this form by division by d, extended to the ends by differentiation. Such smooth h are dense in X (odd reflection and smoothing across the straight supported ends, with extension at the free sides). Thus (96.1), extended by continuity in H² of h, determines the functional on the entire scalar bending space. We do not assume h/d is continuous for general H² h, nor identify the extension with a classical pointwise integral for all such h.

## 2. Interior and boundary parts of the contact reaction

Away from the supported ends, define mu=eta/d, locally finite on (0,L) times the closed width interval. This includes the free longitudinal edges; it agrees with the interior pressure distribution of Stage 25. For the two supported ends define measures beta_0=eta|_{X=0}/L and beta_L=eta|_{X=L}/L. For smooth h with zero end traces the exact decomposition is
$$\boxed{\mathcal L(h)=\int_{(0,L)\times[-b/2,b/2]}h\,d\mu+
\int_{X=0}h_X\,d\beta_0+\int_{X=L}(-h_X)\,d\beta_L.}\tag{96.2}$$
All integrals are absolutely convergent for these tests since |h|<=C_h d. The total unweighted mu need not be finite approaching an end. The supported-end terms act on inward slope, not on the zero displacement trace. They represent possible constraint-induced moment reactions, not a prescribed additional rotational restraint. Their vanishing must be justified rather than imposed in a strong formulation of the unilateral problem.

The support of mu is contained in the zero gap set away from the supported ends: on a compact positive-gap neighborhood a sufficiently small signed smooth perturbation is reversible, hence L vanishes there. At a supported end where the gap is C¹ up to that end and the inward derivative is strictly positive, local Taylor expansion supplies g>=c d and the same reversible test argument proves no end measure in that neighborhood.

Neither end measure has a point atom, including corners. Indeed for any point z on a supported end use a smooth nonnegative logarithmic cutoff chi_j equal to one on a shrinking ball at z, zero outside a larger shrinking ball. The tests h_j=d chi_j have ||h_j||_H²->0: d(z)=0, d=O(r), grad d bounded, and the terms involving derivatives of a cutoff eta(log(1/r)/j) have squared integral O(1/j) by polar integration on the partial disk. The remaining Hessian term tends to zero by shrinking support. Thus eta({z})<=L(h_j)->0 by positivity and (96.1). No C¹ regularity of V is needed for this atom exclusion.

## 3. No supported-end measure under a local C² hypothesis

Suppose g_V is C² up to an open segment of either supported end, away from corners. Then the end measure vanishes there, without requiring the inward slope to be positive. For X=0, take nonnegative smooth zeta supported in the segment and h_epsilon=X chi(X/epsilon) zeta(Y), with chi=1 near zero, zero beyond one, 0<=chi<=1. In (96.1) the functions h_epsilon/d are bounded and converge pointwise to zeta/L on X=0 and zero elsewhere. Dominated convergence gives L(h_epsilon)->integral zeta d beta_0.

The same limit computed from the weak relative equilibrium is
$$\int\zeta\,d\beta_0=-D_r\int(g_{XX}+\nu g_{YY})(0,Y)\zeta(Y)\,dY
=-D_r\int g_{XX}(0,Y)\zeta(Y)\,dY.$$
Indeed the leading h_XX has integral -zeta in X, bounded L¹ norm and support shrinking to the end; all h_XY and h_YY terms tend to zero in L¹, and the lower-order prestress contribution tends to zero by Cauchy–Schwarz. The strictly interior connector observations vanish. The last equality uses the zero displacement trace and C² regularity. At X=L use inward distance L-X and obtain the same second-derivative formula.

Positivity makes beta_0 a nonnegative density, supported where the inward slope is zero. At such points the nonnegative gap and its zero value and slope imply g_XX>=0 by Taylor expansion, so the density -D_r g_XX is nonpositive. It must vanish. Together with Section 2's corner atom exclusion, C² regularity up to both open supported ends suffices to eliminate all supported-end reaction. We have not proved this regularity universally; no unconditional strong simply-supported moment condition for each individual plate is inferred at a nonsmooth active end.

## 4. Exact global pressure moments and their continuity

Rescale to unit square coordinates xi=X/L and zeta=(Y+b/2)/b. All weighted pressure moments are explicit linear observations of the critical field and reaction:
$$\boxed{m_{ij}=\int \xi^i\zeta^j\,d\eta
=Q(V,P(d\xi^i\zeta^j))+N d(s)\xi_s^i\zeta_s^j.}\tag{96.3}$$
In particular the total weighted pressure is m_00>=0. If m_00=0 the ENTIRE positive residual vanishes, including boundary reactions, without a separate pressure topology assumption. Conversely residual zero implies m_00=0. This is a scalar diagnostic on a supplied field, not a scalar equation that alone solves the field.

The complete weighted pressure is determined by these moments: for any continuous f, take its tensor Bernstein polynomial of degree j in each variable and integrate using (96.3); the result tends to integral f d eta by uniform approximation. This recovers the global measure including the boundary parts (boundary masses can be separated by continuous masks and monotone limits), not just open interior rectangles. If V_i converge strongly in H², lambda_i->lambda, the effective shear and site data converge with positive clearance, and N_i->N finite, their weighted measures converge weak-* to the measure of the limiting residual. Indeed all moments converge by the weak forms and continuous connector observations; total masses converge, and polynomial approximation then proves convergence on every continuous f. At a fixed site and shear, Stage 72 supplies N_i convergence for strongly converging finite-force hard modes. It also supplies such convergence for actual finite winners in the regimes with a proved inverse law.

These formulas use the classical Riesz theorem and Sobolev cutoff argument, not a transfer of an end regularity theorem for another obstacle. For context on fourth-order free-boundary regularity see [Aleksanyan, Regularity of the free boundary in the biharmonic obstacle problem](https://doi.org/10.1007/s00526-019-1638-5). The original local pressure equation away from a hard pin remains valid without a finite hard reaction; Stage 97 uses it for the free-edge theorem. No general evaluation of the critical field, stress or optimizing site is obtained by the measure representation alone.
