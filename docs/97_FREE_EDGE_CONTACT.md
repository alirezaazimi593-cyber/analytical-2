# Stage 97 — Free-edge nonatomicity and a boundary-complete finite-contact certificate

[Weighted measure](96_WEIGHTED_PRESSURE.md) · [Interior atom exclusion](25_FORCE_SIGNS_AND_CONTACT.md) · [Finite-contact theorem](93_FINITE_CONTACT_REDUCTION.md) · [Matrix certificate](94_COPOSITIVE_CONTACT.md)

## 1. Local free-edge Green field

Use the original model and relative lift of Stage 96. At any point of an open free longitudinal edge choose local coordinates (x,y) with x tangent, y>=0 inward, origin at the edge point. The neighborhood is disjoint from supported ends, pin and shear footprint. For any actual critical field, finite or hard normal (even an infinite hard force), the local relative residual is
$$D_r B(g,h)+\int f h=\int h\,d\mu,\qquad f\in L²_{\rm loc},$$
for smooth tests supported in the closed half-neighborhood. The prestress derivative is integrated in the tangential X direction, so f is square integrable. The positive measure mu is locally finite on the closed half-neighborhood and supported on the zero gap set by local positivity and reversible tests. For the infinite-hard case this local assertion follows from Riesz representation with a cutoff equal to one on a smaller neighborhood; no total force near the pin is needed.

We use the isotropic plate form B on the half-plane, with no essential edge restraint. At tangential wave number k!=0 set p=|k|. A decaying biharmonic Fourier mode responding to a unit edge trace load has
$$\boxed{\widehat K(k,y)=\frac{2}{(1-\nu)(3+\nu)p^3}
\left(1+\frac{1-\nu}{2}p y\right)e^{-p y}.}\tag{97.1}$$
Derivation: the homogeneous mode (A+C y)e^-py satisfies the free moment u_yy-nu p²u=0 at y=0 iff C=(1-nu)p A/2. Integration by parts in B gives the edge trace coefficient u_yyy-(2-nu)p²u_y; substitution yields (1-nu)(3+nu)p³ A/2. The outward normal is -e_y. This sign is important.

To avoid low-frequency divergences multiply (97.1) by an even smooth high-pass cutoff psi(k) with 0<=psi<=1, zero for |k|<=1, one for |k|>=2 in fixed units. Define K_a by inverse Fourier transform with phase exp(ik(x-a)) and normalization 1/(2pi). These fields belong to H² of the half-plane: the energy integral at high p scales as p^-3, and the low cutoff excludes p=0. Integration in the tangential coordinate and normal ODE show
$$B(K_a,h)=(\psi(D_x)h(\cdot,0))(a).$$
In particular K_r+K_-r-2K_0, denoted J_r, represents the high-pass centered second difference of the edge trace.

## 2. A sharp edge point-source singular coefficient

The edge source observation at the origin obeys
$$J_r(0,0)=\frac{2}{\pi(1-\nu)(3+\nu)}
\int_0^\infty \frac{\psi(p)(2\cos(pr)-2)}{p^3}\,dp.$$
As r tends to zero, divide the integral at p=1/r. Below this point use 2cos(pr)-2=-(pr)²+O((pr)^4); the integrated error is O(r²). Above it the integral is O(r²). Hence
$$\boxed{J_r(0,0)=-\frac{2r²\log(1/r)}{\pi(1-\nu)(3+\nu)}+O(r²).}\tag{97.2}$$
The same integral with the factor (1+(1-nu)py/2)e^-py and tangential phase gives the uniform bound |J_r(x,y)|<=C r²(1+|log r|) on y>=0. On every compact set separated from the source point, J_r and all spatial derivatives through order two are O(r²). One justification is the integral second-difference formula for the translated kernels away from the source. When y is bounded below, exponential decay controls the differentiated symbols. When |x| is bounded below, integration by parts in k gives the smooth kernel bounds up to y=0, using the uniform symbol estimate: a k derivative of order j of p^m(1+c p y)e^-py is bounded by C p^(m-j) for p>=1, uniformly in y>=0. An Abel regularization or smooth large-k cutoff justifies these integrations for the differentiated symbols. The high-pass transition contributes smooth terms.

For a finite signed measure with no atom at zero and compact support in the closed half-plane, its pairing with J_r is o(r² log(1/r)). Split into a small ball and its complement: the first bound is proportional to the arbitrarily small total variation in the ball, and the second is O(r²) at fixed ball radius. This argument also applies to a compact L² density.

## 3. No pressure atom on an ordinary free edge

Take a smooth compact cutoff chi equal to one near the contact point in the local half-neighborhood. Apply the representation of the edge second difference to chi g and the local weak equation with test chi J_r. The latter is justified by H² density on the half-plane: local measures integrate continuous tests, and H² embeds continuously in C^0 on bounded rectangles or half-disks. The difference B(chi g,J_r)-B(g,chi J_r) is a sum of products containing derivatives of chi, supported away from zero. It is O(r²) by the derivative bounds in Section 2 and the local H² bound on g. The omitted low-pass trace has centered second difference O(r²), by the smooth compact-frequency symbol and the L² edge trace. The f term is o(r² log(1/r)), by Section 2. All pressure away from the origin, after the cutoff, has the same little-oh estimate.

If mu had an atom m>0 at the edge point, the exact leading edge trace second difference would therefore be
$$\boxed{g(r,0)+g(-r,0)-2g(0,0)=
-\frac{2m}{\pi D_r(1-\nu)(3+\nu)}r²\log(1/r)
+o(r²\log(1/r)).}\tag{97.3}$$
But an atom lies on contact, so g(0,0)=0 and both adjacent values are nonnegative. The leading negative sign is impossible. Thus no positive pressure atom exists anywhere on either open free longitudinal edge, for every normal and axial shear stiffness and all critical multiplicities. This does not exclude distributed edge contact or a non-atomic boundary measure. The constant in (97.3) is the local edge analogue of the interior fundamental solution coefficient, not a global eigenvalue error.

In combination with Stage 25's interior result and Stage 96's supported-end atom exclusion, the global weighted measure is nonatomic at every point when the finite-force representation is available. The only possible separate negative point reaction is the normal connector; it is not part of the positive pressure measure. With infinite hard force the local atom exclusion is still valid away from the pin.

## 4. Extending Stage 93 to contact on free edges

Suppose a finite-normal critical field, or a hard critical field with isolated pin, has finitely many ordinary contact zeros in the strip 0<X<L, now INCLUDING either free longitudinal edge. Suppose additionally either (i) the Stage 93 end-opening margin holds, with finitely many exceptional end points, or (ii) the gap is C² up to both open supported ends. Then the entire ordinary residual vanishes. For a hard field the isolated pin gives finite supporting force by the local criterion of Stage 54 (or simply the local point-supported H^-2 residual and positivity after removing it). The weighted measure exists. Its strip portion is supported on finitely many zeros and has no atoms by Stage 25 and Section 3, hence vanishes. In case (i) its end portion can be supported only on finitely many exceptional points, and Stage 96 excludes atoms there. In case (ii) Stage 96 Section 3 excludes the end portion even when the inward slope vanishes on an interval. Thus the critical field solves the bilateral eigenfield equation on the full finite-normal or linear pinned space.

Under case (i) the exact reduction (93.2) and the negative-index bound (93.3) still hold with the free-edge zeros included. The proof of Stage 93 extends directly: smooth relative lifts with independent point observations exist at these distinct edge points, and the point cutoff estimates are integrals on partial disks, bounded by the same full-disk estimates. A nonnegative smooth perturbation with positive value at an edge point is positive on a relative neighborhood in the closed rectangle. The compact margin argument is unchanged. The Stage 94 observation Green matrix stays positive definite: a linear combination of distinct point observations, now including edge points, cannot equal a finite sum of geometric eigenfield densities and the interior shear line functional; test by shrinking smooth bumps with fixed point value and vanishing L² norm, away from the other observations. The matrix copositivity test remains exact at the candidate target. No new free-edge Green matrix series is required beyond the actual free plate basis.

For a hard critical field with isolated pin in either (i) or (ii), the bilateral identity on the pinned space and the isolated gap zero give d_R=0 by Stage 70, and consequently the all-index inverse coefficient and force limit of Stage 72. This applies even if some other critical fields have a different topology. Case (ii) alone does not imply the finite copositive target test when the end slope has a continuum of zeros: a pressure-free critical field may still need end slope inequalities to certify the first mode.

## 5. Exact target cone reduction including arbitrary end zero sets

Here is a separate exact form of the remaining constraint, without assuming finite ordinary contact. Suppose a feasible bilateral null field V at target tau has g_V/d extending continuously to the closed rectangle (for example C¹ up to the supported ends, with the corresponding continuous inward slopes). Let Z be the zero set of this extended quotient. Use the applicable linear space X_n of Stage 93 and Q_tau including finite normal work. On smooth test fields T in X_n require only g_T/d>=0 on Z, with the quotient evaluated by inward differentiation at the supported ends. Then
$$\boxed{Q_\tau\ge0\ {\rm on}\ K_n
\quad\Longleftrightarrow\quad Q_\tau[T]\ge0\ {\rm on\ all\ such\ smooth\ tests}.}\tag{97.4}$$
The test cone can equivalently be replaced by its H² closure. Forward implication: at finite normal add epsilon d as a relative gap perturbation to T. Its extended quotient is strictly positive on compact Z, so the closure of its negative set is separated from Z. A sufficiently large positive multiple of V restores the gap sign globally; bilateral nullness means adding it costs zero target work. Let epsilon go to zero. At hard normal first cut out the relative gap near the pin by the pinned logarithmic cutoffs, then add epsilon d times a nonnegative smooth factor equal to zero on a still smaller ball, strictly positive away from the ball where the modified test gap already vanishes. The closure of the negative set is separated from Z outside that ball, and it stays away from the pin, so the same addition works. Pass first in epsilon and then in the cutoff by H² convergence. Reverse implication: every feasible smooth field satisfies the retained signs; smooth feasible fields are dense in the original cone by the Stage 24 positive-gap approximation, including hard normal. Pass in H².

Equation (97.4) gives an exact global target reduction for any pressure-free candidate with this regularity, with the missing end constraints explicitly identified. At a supported end it retains the sign of the inward slope only where the candidate's inward slope is zero; in the interior strip it retains sign on the actual zero set. It is not a finite certificate for a continuum of zeros, nor does it remove nonzero pressure from general active contact fields.

The open issue remains the general finite closed evaluation of stress, global optimal site and continuous contact set, and the unrestricted unequal-thickness zero-flux inverse coefficient. No universal end regularity or contact cardinality is claimed.
