# Stage 94 — Finite copositive contact certificate with exact normal/shear spectral reconstruction

[Finite-contact theorem](93_FINITE_CONTACT_REDUCTION.md) · [Free spectral modes](01_ZERO_CONNECTORS.md) · [Green functions](02_ONE_CONNECTOR.md) · [General projection](27_GENERAL_PROJECTION_AND_WIDTH.md)

## 1. Exact elimination at all free poles

Use the hypotheses and notation of Stage 93. The result below evaluates the finite-point test (93.2) with the full infinite-dimensional elastic response retained. It can also be used as a sufficient lower stability certificate with any supplied finite subset of contact inequalities, without the equivalence in Stage 93.

Let e_j be the G-orthonormal free pair modes, with levels lambda_j^0. For a proposed tau, let I={j:lambda_j^0<=tau}, including every equal level. Decompose W=sum_{j in I} x_j e_j+Y with Y in the free G-orthogonal positive complement. Put Lambda=diag(lambda_j^0-tau) on I. Let O be the finite observation list containing the normal point a=g(s) if its row is active or required as a contact evaluation, the axial bending average ell if shear is nonzero, and the m ordinary gap evaluations of Stage 93. Remove duplicate point observations. Include a as an observation at hard normal even though the final trial will have a=0. Zero-stiffness rows may be omitted unless they are among the contact evaluations. Distinct point evaluations and the shear average are independent; put E_{ij}=O_i(e_j) and define
$$\boxed{R_{ij}=\sum_{h\notin I}\frac{O_i(e_h)O_j(e_h)}{\lambda_h^0-\tau}.}\tag{94.1}$$
These are convergent free positive-complement Green entries, not an inverse at a pole. The positive form on the complement is B_+=A_b-tau G. It is coercive there. The observation map restricted to this complement is onto: otherwise some nonzero linear combination of its rows is a finite combination of G(e_j,.) on the full space. The latter is an L² density on compact interior tests by integration by parts in X. On common compact tests the shear row, if present, is a nonzero line measure on the two vertical patch sides, whereas the gap rows vanish. Thus its coefficient must vanish. Distinct interior point deltas cannot equal an L² density either, so all other coefficients vanish. This proves positive definiteness of R when rows are present. Empty matrices have their usual zero-dimensional convention.

For prescribed low coordinates x and observation values b=OW, the unique least positive-complement work is attained at
$$Y=B_+^{-1}O_+^*R^{-1}(b-Ex),\qquad
B_+[Y]=(b-Ex)^TR^{-1}(b-Ex).$$
Indeed the correction realizes the required observation values, and the remaining observation-free complement is B_+-orthogonal to it. Consequently the exact relaxed target test is nonnegativity of the finite quadratic form
$$\boxed{x^T\Lambda x+(b-Ex)^TR^{-1}(b-Ex)+n b_a^2+k b_\ell^2}\tag{94.2}$$
with b_j>=0 at each ordinary contact, b_a=0 at hard normal (then omit the n term), and all other coordinates unrestricted. This is not a truncation of the displacement or pressure field. The positive complement has been minimized exactly. If no rows are retained, the test is simply Lambda>=0. If I is empty, the target is stable.

## 2. Exact finite copositivity test

Delete fixed zero coordinates in (94.2), and arrange the remaining variables as p unrestricted (including x) and q>=0 (ordinary evaluations), giving the symmetric matrix blocks A,B,C:
$$p^TAp+2p^TBq+q^TCq.$$
Its nonnegativity for all such p,q is equivalent to
$$\boxed{A\succeq0,\quad\operatorname{ran}B\subseteq\operatorname{ran}A,\quad
C-B^TA^\dagger B\ \text{copositive}.}\tag{94.3}$$
Here dagger is the Moore–Penrose inverse on the range of A. If A fails PSD, take q=0. If the range condition fails, choose a coordinate vector q>=0 whose Bq has a nonzero pairing with ker A and let p diverge in the corresponding sign. Otherwise complete the square to obtain
$$(p+A^\dagger Bq)^TA(p+A^\dagger Bq)+q^T(C-B^TA^\dagger B)q.$$
This proves the equivalence even with neutral poles, no sign-coverage hypothesis and any number of negative directions. The last condition is a finite polynomial nonnegativity test on q>=0 (equivalently q>=0,sum q_i=1 for nonempty q), hence it can be evaluated by real quantifier elimination with supplied exact entries and exact real comparisons. It is not replaced by PSD, which can fail even in a stable finite-contact cone.

This use of finite copositivity is related to general conic reformulations of quadratic programs, e.g. [Conic optimization: A survey with special focus on copositive optimization and binary quadratic problems](https://doi.org/10.1016/j.ejco.2021.100021), and [Interplay of non-convex quadratically constrained problems with adjustable robust optimization](https://doi.org/10.1007/s00186-020-00726-6). The identities here follow by the displayed direct elimination, rather than a transfer of an exactness theorem for a different constraint class.

## 3. Finite-contact spectral reconstruction

Stage 93 shows that a finite-contact actual winner with the specified margin is a bilateral null field in the applicable linear space. Thus all candidates in this family are obtained from the two physical active observations (normal and axial shear), even though contact constraints still select the stable root. Remove zero-stiffness observations. Let O_c be this active list, with compliances C_c=diag(1/n,1/k) on retained rows, 1/n=0 at hard normal. For positive physical shear 1/k=M_x+1/k_sX (at hard shear M_x). The transverse force is zero under the original supports.

At a nonfree-pole tau define the full signed Green matrix
$$H_c(\tau)=\sum_j\frac{O_c(e_j)O_c(e_j)^T}{\lambda_j^0-\tau}.$$
Writing f for the signed connector reaction vector, the bilateral secular equation and reconstruction are
$$\boxed{(C_c+H_c)f=0,\qquad W=-\sum_j e_j\,\frac{O_c(e_j)^Tf}{\lambda_j^0-\tau}.}\tag{94.4}$$
At a free pole omit all exactly equal levels from the sum and denote the regular matrix by H_c^reg. Let B_c be the matrix whose columns are the observations on the neutral free basis. Then every bilateral solution is represented by
$$\boxed{\begin{pmatrix} C_c+H_c^{reg}&-B_c\\B_c^T&0\end{pmatrix}
\binom{f}{z}=0,\qquad
W=\sum_{\lambda_j^0=\tau}z_j e_j-\sum_{\lambda_j^0\ne\tau}e_j
\,\frac{O_c(e_j)^Tf}{\lambda_j^0-\tau}.}\tag{94.5}$$
This follows by testing the bilateral equation against each free mode; B_c^T f=0 is the pole solvability condition. At hard normal the signed reaction is the Lagrange multiplier of the linear pin, and the relation a=0 follows from the zero compliance. With no observations, simply use the free eigenspaces. Dark modes (f=0) are retained at poles. All fields are normalized by G=1 only after reconstruction. In this family the actual ordinary pressure is zero. At an isolated hard pin the feasible critical normal force, if positive, is the signed multiplier in the restoring convention.

Equations (94.4)-(94.5) themselves are classical finite-rank secular relations already used in earlier stages; their new use here is the **exact first-mode certification in a finite-contact family even when the candidate lies above the first bilateral eigenvalue**. For a candidate with finite zero set and the end margin, check its physical gap orientation, then (94.2)-(94.3) at that zero set. If all pass, tau is exactly the first physical critical stress because the candidate realizes zero work. If the finite test fails, it is not the first unilateral stress even if it is a stationary mode.

The matrix entries still require free Green and membrane responses, and the true candidate's zero set and margin must be established. There is no claim of finite transcendental evaluation of those responses or that every finite or hard physical bolt belongs to this family. Curve or area contact with pressure cannot be solved by this finite-contact test alone. In particular an arbitrary finite sample of contact points is only a sufficient stability test, not the converse unless Stage 93 or another exactness theorem applies. No optimizing site is evaluated here.
