# Stage 90 — Joint normal and shear compliance: exact first-order law and uniform design comparison

[Robust normal pin](73_ROBUST_PIN_EQUIVALENCE.md) · [Split placement forces](49_SPLIT_SITE_FORCE.md) · [Hard normal dichotomy](54_PIN_DICHOTOMY.md) · [Shear condensation](04_ONE_CONNECTOR_SHEAR.md)

## 1. Scope

Keep arbitrary rectangular proportions, positive thicknesses and material parameters in the original coincident-plate model, with the original simply supported transverse ends and free longitudinal edges, common prescribed prestress, nonnegative gap, strictly interior point normal spring and positive-area shear footprint. Both physical shear components occur before membrane condensation; the free relative transverse translation releases the transverse row. At physical site s let M=M_x(s)>0, ell=ell_s(W), G[W]=sum_i t_i int w_i,X². Use physical axial shear compliance rho=1/k_sX, with rho=0 at hard shear. The effective coefficient is k_rho=(M+rho)^(-1). Write
$$A_\infty[W]=\sum_i D_i B[w_i]+\ell_s(W)^2/M,\quad F_\infty(W)=\ell_s(W)/M.$$
Thus the difference in work between hard axial shear and finite axial shear is exactly
$$\boxed{A_\infty[W]-A_\rho[W]=\frac{\rho F_\infty(W)^2}{1+\rho/M}.}\tag{90.1}$$
Let n=k_n, epsilon=n^(-1/2), and H_s be the stress with both physical rows hard. Denote by E_s its compact G-unit hard critical set and by P_N(V) the independent normal flux of Stage 49 for V in E_s. Set gamma=sqrt(2 pi D_r/3), D_r=D_1 D_2/(D_1+D_2). No restriction on spectral index or critical multiplicity is imposed.

## 2. Joint first-order law at a fixed site

As epsilon,rho tend to zero independently through nonnegative values (epsilon=0 denotes hard normal),
$$\boxed{H_s-\lambda_{n,\rho}(s)=
\max_{V\in E_s}\{\epsilon\gamma |P_N(V)|+\rho F_\infty(V)^2\}
+o(\epsilon+\rho).}\tag{90.2}$$
In particular this is a simultaneous first-order result valid for every ratio of normal and shear compliance scales, including ties. The maximum is over the SAME mode for the two terms. Summing the two separate maxima generally overestimates the leading loss. For epsilon/rho comparable and positive, equality of those two ways of combining the coefficients holds exactly when a hard critical field maximizes both individual coefficients. This follows by attainment of the maximum on E_s.

Proof: Stage 73, uniformly over sites and physical shear, gives
$$\lambda_{n,\rho}(s)=\min_{|p-s|\le\gamma\epsilon}H(p;s,\rho)+o(\epsilon).$$
Here H(p;s,rho) is the independent hard-normal point problem with the same frozen shear patch, not a second physical bolt. At epsilon=0 this equality is exact. Transport a G-unit hard trial V at s to p=s+epsilon d by the fixed inner cutoff of Stage 49 with |d|<=gamma. The gap sign and hard point are preserved. The compact inner transport leaves the averaged axial slope exactly unchanged in the frozen patch. Its action on the quotient gives, for bounded trials,
$$A_\infty[V]+\epsilon P_s(V)\cdot d-\rho F_\infty(V)^2+
O((\epsilon+\rho)^2)+O(\epsilon |A_\infty[V]-H_s|).$$
Here P_s(V) is the material derivative of A_infty-H_s G under that fixed inner transport; on E_s it is P_N. The denominator expansion is included in the last error. The bound is uniform for bounded bending norms by the fixed-domain Jacobian formulas of Stage 37 and (90.1). For near minimizers the bending norm is bounded by coercivity and the elastic excess A_infty[V]-H_s is O(epsilon+rho). Minimizing over d gives -epsilon gamma |P_s(V)|. For the remaining trial minimization, every sequence of near minimizers converges along subsequences strongly in bending norm to E_s, by weak compactness, compact geometric work and equality of limiting energies. The material derivative and F_infty are continuous in that norm. Divide by epsilon+rho and extract a limiting ratio if needed; this proves the lower value bound in (90.2). Testing with E_s proves the reverse. Thus the remainder is little-oh along every joint path, not only along a prescribed ratio. This uses the previously established Stage 73 theorem and does not constitute a new proof of its hard-pin classification.

When epsilon/(epsilon+rho)->a in [0,1], every limiting actual G-unit critical field maximizes a gamma |P_N|+(1-a)F_infty² on E_s. For completeness use the all-trial comparison (73.3)-(73.4): it associates to a finite-normal winner a hard trial with the same strong limit, and the lower comparison retains its nonnegative hard elastic excess. Apply this at the moving shear rho, and use (90.1) to express the trial's elastic excess at the fixed double-hard form. Its limiting normalized loss must attain the maximum in (90.2). For hard-normal sequences directly use the quotient Taylor comparison at the fixed pin. No equality of the two force maximizers is assumed.

## 3. Uniform all-trial objective for actual site optimization

On the entire compact site rectangle, with the same geometry and patch clearance, define
$$L_{\epsilon,\rho}(s)=\inf_{\substack{V\in K_s^H\\G[V]=1}}
\left\{A_\infty[V]-\epsilon\gamma|P_s(V)|-\rho F_\infty(V)^2\right\}.$$
Here K_s^H imposes continuum nonpenetration and zero gap at s, and P_s uses the fixed translated cutoff described in Section 2. All trial fields, not just exactly critical fields, enter this definition. The Taylor comparison just proved, combined with the uniform Stage 73 error, gives
$$\boxed{\sup_s|\lambda_{n,\rho}(s)-L_{\epsilon,\rho}(s)|=o(\epsilon+\rho),\qquad
\max_s\lambda_{n,\rho}(s)=\sup_s L_{\epsilon,\rho}(s)+o(\epsilon+\rho).}\tag{90.3}$$
Indeed the coercivity, inner support margin, bounded Jacobian derivatives and positive minimum of M are uniform on the compact site set. Near minimizers of either trial objective have excess O(epsilon+rho) uniformly. The uniform Taylor error is O((epsilon+rho)^2). The cutoff is fixed before minimization. Formula (90.3) remains valid through changes in active hard modes and does not infer a site-uniform expansion using only the exactly active E_s, which could be discontinuous in s. It supplies a hard-only design comparison, not explicit optimizing coordinates.

At zero flux, (90.2) controls only the epsilon scale and the shear scale. It cannot determine the normal inverse coefficient when rho is smaller than epsilon. Stage 91 provides a sharper joint law in rigorously specified regimes. The continuum contact fields and global optimum still need evaluation. No historical priority claim is made. As background for the optimization perspective see [Dür and Rendl, Conic optimization: A survey (2021)](https://doi.org/10.1016/j.ejco.2021.100021); the proof here is the direct Rayleigh and transport comparison.
