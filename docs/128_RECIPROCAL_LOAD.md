# Stage 128 — Reciprocal fixed-load law and its spring-scale implication

[Sharp energy split](127_LOG_TILT_ENERGY.md) · [Threshold](120_FORCE_THRESHOLD.md) · [Endpoint representation](125_PROJECTED_ENDPOINTS.md)

Keep the original continuum plate model, with the physical axial shear at any stiffness including its hard limit and free transverse translation as above. Assume zero maximal normal flux, and take singular hard-source parameters x_i->BU with U in the G-unit hard critical set E and F=F_N(U)>0. "Singular" has the precise Stage 119 meaning: V_{x_i} has no finite supporting force on K. The result uses the positivity of F, not a spectral index, multiplicity or a smooth contact boundary assumption. Set p_i=p(x_i)>0, and
$$R_i(f)=p_i-j_f(x_i),\qquad a_i(f)=a(Z_{x_i,f}).$$
At every finite f>=0, R_i(f)>0 and a_i(f)>0; otherwise the hard projection would also minimize the full coercive objective and have a finite supporting force. The p_i are positive because p=0 would be a scaled hard critical field, regular in the zero-maximal-flux branch.

## 1. Exact asymptotic reciprocal dependence

For every compact interval [f_1,f_2] in (F,infinity),
$$\boxed{\sup_{f\in[f_1,f_2]}\left|\frac{R_i(f)}{2 f a_i(f)}-1\right|\to0.}\tag{128.1}$$
To prove uniformity, any violating sequence of f's has a subsequence converging to a load strictly above F. The fixed-load projections converge strongly to U by the Lipschitz dependence of the coercive problem and the support inequality at U. Stage 126 applies; its scale condition is automatic because F>0. Stage 127 yields exactly (128.1) along that subsequence.

The unique fixed-load minimizer is continuous in f by strong convexity, so the two touching trial inequalities give j'_f(x_i)=2a_i(f) and R_i'=-2a_i(f). This is ordinary first differentiation of the auxiliary convex minimum, not a presumed second derivative of the contact map. Equation (128.1) implies uniformly on the same intervals
$$f(\log R_i)'=-1+o(1).$$
Integrate between any two fixed positive loads above F (or varying loads in such a compact interval). Thus
$$\boxed{
\frac{R_i(f_2)}{R_i(f_1)}\to\frac{f_1}{f_2},\qquad
\frac{a_i(f_2)}{a_i(f_1)}\to\left(\frac{f_1}{f_2}\right)^2.
}\tag{128.2}$$
Equivalently set K_i=f_0 R_i(f_0) for an arbitrary fixed f_0>F; uniformly on compact load intervals strictly above F, R_i(f)=(K_i/f)(1+o(1)) and a_i(f)=(K_i/(2 f²))(1+o(1)). The exponent in (128.2) is a limit along x_i->BU at bounded excess loads; it is not the fixed-x, f->infinity asymptotic and is not asserted for F=0.

## 2. Intrinsic ratio at an anomalous threshold

If the Stage 120 threshold b_i=b(x_i) tends to b in (F,infinity), j_{b_i}(x_i)=0. Apply the uniform law at b_i to find
$$\boxed{K_i/p_i\to b,\quad j_f(x_i)/p_i\to1-b/f,\quad
a_i(f)/p_i\to b/(2f²).}\tag{128.3}$$
If b_i->infinity, then for every fixed f>F, R_i(f)>p_i eventually, so K_i/p_i->infinity by (128.1)-(128.2). This links the force threshold to the logarithmic repair energy at the very same source. The conclusion that b_i can actually exceed F_* for physical plates is not inferred.

## 3. Spring response at a fixed anomalous source scale

In the finite-b case take any sequence n_i with n_i p_i->tau>0 and let Y_i minimize
$$Q[Y]+|BY-x_i|²+n_i a(Y)^2$$
over K. For large i this is coercive. Its solution equals Z_{x_i,\widehat f_i}, with \widehat f_i=(n_i-M)a(Y_i). For
$$\tau>2F^3/b,$$
the limiting load is
$$\widehat f_i\to u=(\tau b/2)^{1/3}>F.$$
Indeed a_i(f) is continuous and nonincreasing (compare the two minima at different loads). Therefore f-(n_i-M)a_i(f) is strictly increasing, and by (128.3) it has opposite signs at two fixed loads on either side of u within (F,infinity), for all large i. The same relation with shrinking fixed brackets proves convergence.

The minimized auxiliary value J_{n_i} satisfies J_{n_i}=j_{\widehat f_i}(x_i)-\widehat f_i a_i(\widehat f_i). By (128.3) its exact leading normalized value is
$$\boxed{\frac{J_{n_i}}{p_i}\to1-\frac{3b}{2u}.}\tag{128.4}$$
The actual normalized stress deficit is at least [-J_{n_i}]_+/G[Y_i], since the omitted squared coordinate mismatch is nonnegative and hard stability supplies delta>=0. Also G[Y_i]->1. Consequently
$$\boxed{\liminf n_i(H-\lambda_{n_i})\ge
[3u^2-2u^3/b]_+,\qquad u=(\tau b/2)^{1/3}>F.}\tag{128.5}$$
The maximum of this lower profile is b² at u=b, in agreement with Stage 120's upper endpoint formula. It gives an explicit interval of relative spring scales fed by every positive-F anomalous source, without assuming these source scales cover all sufficiently large n.

## 4. Scope of the progress

The logarithmic split and reciprocal law are more restrictive necessary mechanics than the earlier abstract topology and gap tests. They do not prove that the physical sequence p_i can vary without missing scales, that K_i/p_i<=F_*, or that every zero-force excess satisfies l_i²=o(a_i). The unbounded-force branch is not included in the reciprocal law. General equality of the inverse endpoints C_- and C_+ and equality to F_*² therefore remain unresolved. The forward stress, placement and contact reconstruction via ordered convergent expressions of Stages 115–117 and the disk-cell enclosures of Stage 112 are unaffected. No finite closed-form requirement is imposed.

Background references (not used as a substitute for the displayed comparison proofs): [Aleksanyan, Regularity of the free boundary in the biharmonic obstacle problem](https://doi.org/10.1007/s00526-019-1638-5); [Rockafellar, First- and second-order epi-differentiability in nonlinear programming](https://sites.math.washington.edu/~rtr/papers/rtr115-Epidifferentiability.pdf). Neither result establishes the required continuum degeneracy theorem here.
