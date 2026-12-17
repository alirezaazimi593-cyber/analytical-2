# Stage 129 — A hard-source flux criterion for the entire positive-force inverse problem

[Hard envelope](119_HARD_ENVELOPE.md) · [Threshold](120_FORCE_THRESHOLD.md) · [Logarithmic energy](127_LOG_TILT_ENERGY.md) · [Reciprocal law](128_RECIPROCAL_LOAD.md)

## 1. Definitions and scope

Retain the original arbitrary positive rectangular dimensions and thicknesses, common prescribed stress, simply supported transverse ends, free longitudinal edges, continuous nonpenetration and interior normal point and shear patch. Both physical shear rows enter the original work; the free relative transverse translation releases the transverse row. Keep the patch fixed, with condensed axial stiffness k=(M_x+1/k_sX)^(-1), including zero and hard endpoints. Use Q,A,B,M,K,V_x,p(x),S and the fixed-load minimizer Z_{x,f} from Stages 119–120. Assume zero maximal hard normal flux and hence finite continuous hard reactions F_N(U) on the G-unit hard critical set E.

For a fixed smooth inner translation supported strictly inside the patch, let W^y be the field transported by the inverse of z->z+chi(z)y, with chi=1 near the pin. Define the vector
$$P_x(W)\cdot y=\left.\frac{d}{dt}\{Q[W^{ty}]+|BW^{ty}-x|^2\}\right|_{t=0},\qquad P(x)=P_x(V_x).$$
The inner transport leaves the averaged shear observation exactly unchanged. For Q the derivative follows from the material change of variables in the bending and geometric forms. For the finite source rows use G(W,e_j)=-sum t_i int w_i e_{j,i,XX}, so the first derivative under transport is bounded by the H² norm. Thus P_x(W) is locally Lipschitz in W and x on bounded sets. At V_x it is independent of the inner cutoff: differences generate reversible pinned variations. The corrected local relative flux of Stage 54, in physical units, equals P(x); this follows as in Stage 49 by integrating the finite source and prestress volume terms and shrinking the cutoff. The source rows contribute only L² volume densities in the patch. In particular P(x)=0 exactly for regular sources as defined in Stage 119, using the existing Stage 54 dichotomy. At x=BU for U in E it equals the independent normal flux of U, which is zero. This argument uses the previous local classification and energy-split theorems; it does not independently establish them.

## 2. Flux determines the excess-load branch

Let singular x_i->BU, U in E, F=F_N(U)>0. Write P_i=P(x_i), P_i^0=|P_i|>0, V_i=V_{x_i}. For any compact load interval strictly in (F,infinity), set W_i=Z_{x_i,f_i}, a_i=a(W_i), N_i=f_i+Ma_i, and let l_i e_i locate any nearest zero relative to the pin. Then, uniformly in the stated load interval,
$$\boxed{P_i=-4 f_i(a_i/l_i)e_i+o(a_i/l_i).}\tag{129.1}$$
Indeed, the stationarity of the fixed-load minimum under both signs of translation gives P_{x_i}(W_i)=2N_i grad g_i(s). Stage 126 gives l_i grad g_i(s)/a_i=-2e_i+o(1), and Stage 127 gives ||V_i-W_i||_H²=O(sqrt(a_i)). The Lipschitz bound therefore changes the flux by O(sqrt(a_i))=o(a_i/l_i) because l_i²=o(a_i). All these assertions hold along every sequence with f_i converging within the interval, which proves uniformity by compactness.

From (122.1), a_i~F l_i² log(1/l_i)/(8pi D_r), so P_i^0~f_i F l_i log(1/l_i)/(2pi D_r) and log(1/P_i^0)~log(1/l_i). Use fixed reference units in all logarithms; any positive fixed scale inside a logarithm leaves the equivalent unchanged. Hence
$$\boxed{
l_i\sim\frac{2\pi D_r}{F f_i}\frac{P_i^0}{\log(1/P_i^0)},\qquad
a_i\sim\frac{\pi D_r}{2F f_i^2}\frac{(P_i^0)^2}{\log(1/P_i^0)},\qquad
e_i+\frac{P_i}{P_i^0}\to0 .
}\tag{129.2}$$
Every nearest zero has the same asymptotic direction; no uniqueness of a finite-i contact point is assumed. The local diameter law of Stage 122 also holds at these varying loads by its identical two-point proof (the limits are evaluated with f_i, which stays away from F). Consequently log(1/d_i)/log(1/P_i^0)=f_i/(f_i-F)+o(1).

The release R_i(f)=p(x_i)-j_f(x_i) from Stage 128 therefore has the single-source invariant
$$\boxed{R_i(f)\sim\frac{\pi D_r}{F f}\frac{(P_i^0)^2}{\log(1/P_i^0)}.}\tag{129.3}$$
This computes the coefficient K_i in the reciprocal law from the hard-source flux, independent of the chosen fixed load.

For F=0 the same direction and vector formula (129.1) holds along sequences satisfying l_i²=o(a_i) by Stage 127, but the positive-force coefficient cannot be used. In that case (122.1) and (129.1) give (P_i^0)^2/[a_i log(1/P_i^0)]->0: indeed a_i/l_i² diverges but is o(log(1/l_i)), and log(1/P_i^0)~log(1/l_i). The claim is restricted to that subscale regime.

## 3. Exact threshold expressed only through hard-source data

For the positive-F singular sequence define
$$T_i=\frac{\pi D_r (P_i^0)^2}{F p(x_i)\log(1/P_i^0)}.$$
Here p(x_i)>0, since p=0 would make V_x a scaled critical field of finite force and hence the source regular. For every fixed f>F, (129.3) implies R_i(f)/p(x_i)~T_i/f. By the definition of b(x) and monotonicity of j_f in f, along any sequence T_i->T in [0,infinity],
$$\boxed{\max\{F,b(x_i)\}\longrightarrow\max\{F,T\}.}\tag{129.4}$$
If T>F, bracket b(x_i) between any two fixed loads on either side of T and above F; if T=infinity use arbitrarily large fixed loads. If T<=F, j_f>0 eventually for every f>F. These arguments prove (129.4) without information about the threshold below F.

Now assume F_min=min_E F_N>0. For x approaching S, choose any nearest y in S and put F_y=F_N(V_y). For singular x sufficiently close to S use
$$T(x)=\frac{\pi D_r |P(x)|^2}{F_y p(x)\log(1/|P(x)|)}.$$
Every such sequence has a subsequence x,y->BU and F_y->F>0, by compactness, injectivity on E of B (V_BU=U), and Stage 72 continuity. The asymptotic expression is thus independent of the choice of nearest y in the endpoint formula. At regular sources b(x)<=f_x, with f_x->F along converging sequences by Stage 119. Equations (120.1) and (129.4) now prove the exact equality
$$\boxed{
\limsup_{n\to\infty} n(H-\lambda_n)
=\max\{F_*^2,T_*^2\},\qquad
T_*=\lim_{\epsilon\downarrow0}\sup_{\substack{\operatorname{dist}(x,S)<\epsilon\\x\notin\mathcal R}}T(x).
}\tag{129.5}$$
Use zero for the supremum of an empty singular set. The result includes infinity. In particular T_*<=F_* is necessary and sufficient for the predicted inverse law and force convergence in the strictly positive-hard-force family. This eliminates the auxiliary variable f from the exact upper endpoint criterion; only hard projections and their material flux are needed. A simple sufficient bound is |P(x)|²=O(p(x)) near S, but neither that bound nor the weaker sharp ratio test is proved automatic. An anomalous unique coefficient and distinct endpoints are both still possible logically; this note provides no physical example of either.

Background: Poliquin and Rockafellar, [A Calculus of Epi-Derivatives Applicable to Optimization](https://doi.org/10.4153/CJM-1993-015-2) concerns higher-order variational sensitivity under qualifications. Aleksanyan, [Regularity of the free boundary in the biharmonic obstacle problem](https://doi.org/10.1007/s00526-019-1638-5) treats a flatness regime. The displayed argument uses direct material and convex comparisons instead of assuming their hypotheses for this constrained eigenproblem. No priority claim is made.
