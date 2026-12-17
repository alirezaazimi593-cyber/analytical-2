# Stage 84 — Exact spectral origin of neutral escape for unequal plates

[Common-sector bound](26_GENERAL_ONE_BOLT.md) · [Neutral pole](79_SHEAR_SHIFTED_INDEX.md) · [Polar comparison](80_POLAR_CERTIFICATES.md) · [Price existence](81_POLAR_OBSTRUCTION.md) · [Equal plates](83_EQUAL_PLATE_INVERSE.md)

## 1. Rank-one classification

Keep all original model assumptions and t_1<t_2 (relabel with the sign convention of Stage 26). Let A_b be the free pair bending form, ell the axial slope average, A_0=A_b+k ell² the shear-condensed work, H the hard-normal stress, Q=A_0-HG. The actual shear force is F_X=k ell, including finite effective k=1/M_x at hard physical shear. Define the free target form D_H=A_b-HG (here D_H is an operator, not a plate rigidity), its finite-dimensional kernel E_H, and its inverse R_H on the G-orthogonal complement of E_H. Interpret R_H ell as the Riesz solution of D_H(U,T)=ell(T) on that complement. This inverse is bounded from bending dual to bending space by the spectral gap away from the pole; it does not invert a neutral mode.

Every bilateral null vector Z of Q satisfies D_H(Z,T)=-F_X(Z)ell(T) for every bending test T. Thus the following alternatives are exhaustive:
* k=0: ker Q=E_H, all dark (F_X=0).
* k>0, ell|E_H not identically zero: ker Q=E_H intersect ker ell, all dark.
* k>0, ell|E_H=0 (including E_H={0}): put R=R_H ell, m=ell(R). Then
$$\boxed{\ker Q=E_H\quad\text{if }1+km\ne0,\qquad
\ker Q=E_H+\operatorname{span}\{R\}\quad\text{if }1+km=0.}\tag{84.1}$$
At the latter scalar root R is nonzero and carries nonzero shear, while E_H is dark. Indeed write Z=Z_0-F_X R and apply F_X=k ell(Z). The root condition is 1+km=0, since ell(Z_0)=0. These equations include nonfree neutral poles created by active shear.

At an active root with m=-1/k<0, the free complement splits as span R plus ker ell in a D_H-orthogonal sum: D_H(R,T)=ell(T), D_H[R]=m. On span R the rank-one update replaces the strictly negative value m by m+km²=0, and on ker ell it changes nothing. Consequently
$$\boxed{\operatorname{ind}_-(Q)=\operatorname{ind}_-(D_H)-1\quad\text{at an active root}.}\tag{84.2}$$
This is an exact inertia formula, including a free dark kernel. It follows by the direct orthogonal decomposition and does not require perturbation across the pole.

## 2. Exclusion of dark feasible neutral modes

Let lambda_T and lambda_B denote the first free thin and thick stresses, respectively. They are distinct since the thicknesses differ. Stage 1 gives the same positive scalar first shape phi for both plates, with phi_XX=-(pi/L)^2 phi. The hard H strictly exceeds lambda_T: equality in the free lower bound would give the pure first thin mode, excluded by the interior hard point and gap positivity.

Suppose a nonzero dark bilateral null Z lies in the hard feasible cone. Then Z belongs to E_H and is a normalized hard critical field after scaling. If H is neither lambda_T nor lambda_B, the free spectral decomposition gives
$$\int z_{1,X}\phi_X=\int z_{2,X}\phi_X=0.$$
By integration by parts in X,
$$\int (z_1-z_2)\phi=0.$$
The gap is nonnegative and phi strictly positive in the interior, so it vanishes identically. But Stage 26 proves strict separation H<lambda_C from the first common-sector shear stress for unequal plates. A common field cannot be critical. This contradiction proves that no dark feasible neutral exists in this case.

If H=lambda_B and the thin plate has no scalar mode at that stress, E_H is just the first thick mode; the pinned condition forces its coefficient to vanish since phi(s)>0. The already excluded H=lambda_T is the remaining first-mode possibility. Hence
$$\boxed{\text{a dark feasible neutral mode requires }H=\lambda_B
\text{ and a coincident higher thin free eigenvalue}.}\tag{84.3}$$
The coincidence is necessary, not sufficient: one must still check the gap sign, pin and dark shear condition in that finite eigenspace.

Combined with (84.1), this gives an exact spectral test for possible feasible bilateral neutral modes: only the exceptional free coincidence of (84.3) or an active secular root with a compatible nonnegative pinned gap can produce them. It is not assumed that the active root or the exceptional free coincidence is physically impossible.

## 3. Consequences for the inverse coefficient, including neutral poles

Assume all normalized hard reactions finite. If Q has exactly one strictly negative direction and has **no feasible bilateral neutral vector**, the full inverse law holds without sign coverage. Indeed Stage 81 gives a finite polar certificate on both scalar signs; Stage 80 then gives n(H-lambda_n)->F_*² and convergence of every normalized normal force. Equivalently, every actual unsaturated sequence has a nonzero-carrier hard limit, so the direct comparison (79.3) with that limit suffices; no coverage of a sign without such a limit is needed. The comparison also proves finite saturation iff F_*=0 by contradiction on a sequence of arbitrarily large unsaturated stiffnesses.

These facts and the exclusions above give the following concrete unconditional conclusions **within the indicated one-negative regimes**:
1. At zero shear for any unequal geometry, no feasible bilateral neutral mode exists. Indeed the common first stress is C mu_1<lambda_B (notation of Stage 26) and H is strictly below it. All null modes are dark. Thus at every one-negative pole the finite-force inverse law and saturation equivalence follow, without sign coverage.
2. With any physical shear for which ell(phi,phi)=0, the common first mode is unshifted, so again H<C mu_1<lambda_B. The individual first shapes are unobserved by the axial shear row. In particular at the midlength symmetric rectangular patch this holds. All dark null modes are infeasible, and the same is true of *active* null modes: testing their bilateral equation against the two individual first carriers forces the two coefficients to vanish, since H differs from both first free stresses. The positivity argument of Section 2 then rules them out. Thus the same one-negative inverse theorem holds for arbitrary shear in this subfamily, including neutral poles.
3. At any site with an observable free pole ell|E_H not identically zero, all bilateral null modes are dark. Unless the exceptional coincidence in (84.3) holds, the one-negative inverse law follows.
4. If H is at or below the second free pair eigenvalue, with one strictly negative direction of Q, there can be no active secular null: the free form has at most one negative direction, whereas (84.2) would leave zero. In particular if H differs from lambda_B, feasible neutral escape is excluded.

The statements at higher negative index are different. The exclusions also give pointwise finite polar certificates at every direction by Stage 81 when no feasible neutral exists, but do not imply their uniform angular control near active directions. The existence of active feasible neutral poles with one negative direction (requiring two free negative directions by (84.2)) and the exceptional dark coincidence case are not resolved in general. No additional universal finite-coefficient claim is made.
