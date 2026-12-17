# Stage 87 — Exact contact reduction to the zero set of feasible neutral fields

[Neutral spectral origin](84_NEUTRAL_SPECTRAL_ORIGIN.md) · [Local signed release](70_LOCAL_RELEASE.md) · [Pressure tightness](72_PRESSURE_TIGHTNESS.md) · [General shear model](26_GENERAL_ONE_BOLT.md)

## 1. Setting and scope

Retain the entire original rectangular two-plate problem: arbitrary positive lengths, thicknesses and material parameters, simply supported transverse ends and free longitudinal edges, common prescribed prestress, nonnegative gap, interior point normal connector and positive-area rectangular shear footprint. Both physical shear rows enter before membrane condensation; free relative transverse translation releases the transverse row. Write A_0 for bending plus k ell², k=(M_x+1/k_sX)^(-1) including zero and hard axial shear, G for geometric work, H for hard-normal stress, Q=A_0-HG, a(W)=g_W(s), K={g_W>=0}. Suppose there exists a nonzero feasible bilateral null field Z:
$$Z\in K,\quad a(Z)=0,\quad Q(Z,T)=0\quad\text{for every bending test }T.$$
This is an actual bilateral null vector, not just a hard Rayleigh minimizer. Stage 84 characterizes its possible spectral origin. Existence is not presumed universally. We derive a consequence at every negative index and arbitrary neutral multiplicity, including active shear roots.

## 2. A new exact removal of contact constraints

Choose a closed disk B of radius R about s strictly inside the shear footprint. Let C_Z={g_Z=0} intersect B. Define the relaxed cone
$$K_Z^B=\{W:g_W\ge0\ \text{outside the open disk},\quad g_W\ge0\ \text{on }C_Z\}.$$
There is no gap sign condition on the rest of the disk. Since s is in C_Z, a(W)>=0 is retained. Then, for any n>=0 finite,
$$\boxed{Q+n a^2\ge0\text{ on }K
\quad\Longleftrightarrow\quad Q+n a^2\ge0\text{ on }K_Z^B.}\tag{87.1}$$
At hard normal the analogous equivalence holds after intersecting both cones with ker a. In particular the hard first stress on K_Z^B intersect ker a equals H, and the exact finite saturation threshold may be tested with only this reduced set of local contact inequalities. Equation (87.1) is a target-stability equivalence at H, not equality of the soft stress below H on the two cones.

Proof: the forward implication is nontrivial. Let W belong to the relaxed cone. If a(W)>0 the gap is already positive near s. If a(W)=0, apply the pinned logarithmic cutoffs of Stage 59 to the relative lift P W=(D_2,-D_1)g_W/(D_1+D_2), replacing W by W_j=W-chi_j PW with chi_j=1 near s, support shrinking inside B, 0<=chi_j<=1. Then W_j->W strongly in H², a(W_j)=0 and its gap vanishes near s; its sign on C_Z and outside B is unchanged. For each fixed j choose a smooth nonnegative gap bump supported in a slightly larger interior disk, zero near the pin and strictly positive on the compact annulus in B beyond the smaller neighborhood where the modified gap vanishes. The bump is lifted in the relative proportions and can be supported entirely in the shear footprint. In the case a(W)>0 omit the logarithmic cutoff and take the bump zero near the already positive pin. Add epsilon times the bump (epsilon>0). The resulting field Y has nonnegative gap outside B, and strictly positive gap on C_Z in the compact annulus where negativity could occur. Its negative set has closure separated from C_Z there. Hence g_Z has a strictly positive minimum on that closure, and adding a sufficiently large multiple cZ, c>=0, restores nonnegativity everywhere. The added bump and Z have zero opening. By the bilateral null identity and a(Z)=0,
$$Q[Y+cZ]+n a(Y+cZ)^2=Q[Y]+n a(Y)^2.$$
Use original stability, send epsilon to zero, then remove the logarithmic cutoff by strong convergence. The reverse implication is inclusion. The hard first stress on the relaxed cone cannot be below H by this equivalence; the original hard minimizer gives the upper bound. No coercivity of Q on the complement or bound on the auxiliary c is required.

The same argument permits replacement of C_Z by the intersection of the zero sets of any collection of feasible pinned bilateral null fields: their finite-dimensional cone has a finite spanning collection Z_i. Their sum is feasible, and its gap is zero exactly where every member's gap is zero, since each basis field is nonnegative and all other members are linear combinations. A nonzero sum with nonzero gap suffices for the reduction.

## 3. Analytic structure for unequal thicknesses

For t_1!=t_2 any nonzero feasible pinned bilateral null Z has nonzero gap. Otherwise Z would be a common-sector critical field at H, impossible by Stage 26's strict common ceiling. Off the two vertical shear load segments, the individual null-field equations are homogeneous constant-coefficient elliptic equations D_i Delta² z_i+H t_i z_i,XX=0. Thus the fields and their gap are real analytic in the interior with those two segments removed. That open domain is connected: the finite segments lie strictly inside the plate and paths can pass around their endpoints. An identically zero gap on an open subdisk would, by analytic continuation and continuity, imply a globally zero gap, which is impossible. In particular g_Z is a nontrivial analytic function in a neighborhood of the pin.

Consequently near the pin C_Z consists of an isolated point or finitely many local analytic curve branches and the pin (the branches may have singular parametrizations at the pin). This uses the classical local stratification/curve structure of planar analytic sets; see, for general context, [Zero Set Structure of Real Analytic Beltrami Fields](https://doi.org/10.1007/s12220-021-00633-0), on the analytic-set stratification input only. No theorem about Beltrami fields is transferred to plates. There is no two-dimensional contact region that must be retained inside a sufficiently small disk for the target equivalence (87.1).

If the common zero set of feasible bilateral null gaps has an isolated pin, then K_Z^B intersect ker a is exactly the signed-disk cone of Stage 70 for small R. Thus d_R=0, the sufficient test in Stage 72 is automatic, and
$$\boxed{\lim_{n\to\infty} n(H-\lambda_n)=F_*^2,\qquad
\lim_{n\to\infty}n a(W_n)=F_*}\tag{87.2}$$
for all G-unit actual winners, without a negative-index or sign-coverage restriction. This includes active secular nulls in the unequal-thickness family if they have this property. A finite local sufficient check is that the sum of the Hessians D²g_{Z_i}(s) is positive definite: these Hessians are positive semidefinite because the gaps are analytic and nonnegative with zero at s. Taylor expansion then gives an isolated zero. More generally a positive definite first nonvanishing homogeneous Taylor term of the summed gap suffices. Neither test is proved automatic. Remaining nonisolated analytic branches cannot be discarded by this argument.

## 4. Exact pressure confinement and a quantitative soft estimate

Let V be any hard critical field, finite or infinite supporting reaction, and let mu be its positive pressure measure away from s. For every smooth cutoff 0<=chi<=1 of compact interior support away from s, split Z into the relative lift of chi g_Z and the complementary field. Both are pinned and feasible; the hard variational inequality makes both Q(V,.) values nonnegative and their sum is Q(V,Z)=0. Thus
$$\int chi g_Z\,d\mu=0.$$
Every hard pressure is therefore supported on the zero set of every feasible pinned bilateral null gap, away from the pin. This does not imply equality of geometric contact and pressure support.

For n>0 let W_n be G-unit finite critical, delta=H-lambda_n, and mu_n its local positive pressure, including the usual point-spring term in the residual. The full finite target is Q_n=Q+delta G+n a^2, so Q_n(W_n,Z)=delta G(W_n,Z). Split Z with the same cutoff, now allowed to include the pin since g_Z(s)=0. Positivity on K gives
$$\boxed{0\le \int chi g_Z\,d\mu_n\le \delta G(W_n,Z)\le\delta\sqrt{G[Z]}.}\tag{87.3}$$
In particular on a compact interior set A with g_Z>=m>0, using a cutoff equal to one there,
$$\mu_n(A)\le\delta\sqrt{G[Z]}/m.$$
The pin term does zero work on the test. The pressure integral is local; no finite total mass at the free plate edges is assumed. The estimate identifies where soft contact pressure can persist as n increases and gives a new geometric constraint independent of any proposed contact partition. It does not evaluate the pressure along the remaining analytic branches or prove the general unequal-plate inverse coefficient.

## 5. Scope

This is an exact reduction of local contact inequalities at a neutral hard target and a pressure localization law; for isolated common zeros the inverse coefficient follows at all indices. The nonisolated branch case and geometries without a feasible neutral field still require additional analysis. The general finite-spring eigenfield, optimized stress and exact placement are not evaluated by a finite expression. All statements are within the original specified supports and rectangle family, not arbitrary planforms.
