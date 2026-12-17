# Stage 83 — Unconditional zero-flux inverse law for equal plates, including all neutral poles

[Sector split](26_GENERAL_ONE_BOLT.md) · [Plateau](39_MODE_RESOLVED_CONTACT.md) · [Hard-force continuity](72_PRESSURE_TIGHTNESS.md) · [Spectral comparison](79_SHEAR_SHIFTED_INDEX.md)

## 1. Statement

Keep the original rectangular plate model, with any aspect ratio, admissible material, interior point, positive-area rectangular footprint, finite or hard physical shear, simply supported transverse ends and free longitudinal edges. In this stage the thicknesses are equal, t_1=t_2=t, with D_1=D_2=D. This is a material symmetry subfamily, not a particular numerical geometry. The transverse shear row is present before elimination and is released by free relative translation, as in Stage 4. Set k=(M_x+1/k_sX)^(-1), with the standard zero and hard endpoints.

Put v=(w_1+w_2)/2, g=w_1-w_2. Define the sector energies and geometric norms
$$A_C[v]=2DB[v]+kt^2(\overline{v_X})^2,\quad G_C[v]=2t\int v_X^2,$$
$$A_R[g]=DB[g]/2,\quad G_R[g]=t\int g_X^2/2.$$
The normal stiffness acts only on g. The common sector is unrestricted, the relative sector has g>=0. Write c for the first common-sector quotient, r_n for the first relative quotient with normal stiffness n, r_H for its hard-normal limit. Then the exact full stress is
$$\lambda_n=\min(c,r_n),\qquad H=\min(c,r_H).$$
Let lambda_1<lambda_2 denote the first and second scalar free stresses of a single plate, including any multiplicity at the second. The first is simple with positive mode phi by Stage 1. The rank-one common shear gives
$$\lambda_1\le c\le\lambda_2,\qquad r_H>\lambda_1.$$
The last inequality follows by attainment and positivity of phi at the pin; it is not a statement about a particular clearance rectangle.

At every fixed physical site with zero maximum independent normal flux P_*=0, the following laws are unconditional within this equal-thickness subfamily:
$$\boxed{\lim_{n\to\infty} n(H-\lambda_n)=F_*^2,\qquad \lim_{n\to\infty}n g_{W_n}(s)=F_*.}\tag{83.1}$$
Here W_n is any G-unit actual winner and F_* is the maximum finite supporting normal reaction over G-unit hard critical fields. This includes all neutral multiplicities, c=r_H, and c=lambda_2. Moreover
$$\boxed{F_*=0\ \Longleftrightarrow\ c<r_H\ \Longleftrightarrow\ \text{finite exact saturation}.}\tag{83.2}$$
No hard sign coverage, curvature, growth, disk release or finite-contact assumption is required. The conclusions concern the zero-flux regime; Stage 55 supplies the nonzero-flux law separately.

## 2. Proof

If c<r_H, relative hard convergence yields r_n>c for every sufficiently large n. Thus lambda_n=c eventually, and all normalized winners then have g=0. The hard fields are common eigenfields only, with zero supporting normal reaction. This proves (83.1) and saturation there, including common neutral multiplicity.

Otherwise H=r_H<=c<=lambda_2. Use the relative target form Q_R=A_R-HG_R. Normalize the first relative free carrier phi by G_R[phi]=1 and set C(g)=G_R(g,phi). Because phi=sin(pi X/L)Phi(Y) with Phi>0, integration by parts gives C(g)=(t/2)(pi/L)^2 int g phi>0 for every nonzero feasible g>=0. This strict positivity is valid even for a pinned gap and rules out a purely neutral feasible relative field. Since H>lambda_1 and H<=lambda_2, Q_R is nonnegative on C=0, including the neutral pole. For any G_R-unit hard critical relative field V, define F_R(V) by the supporting inequality
$$Q_R(V,g)\ge-F_R(V)g(s)\qquad(g\ge0).$$
All such forces are finite by Stage 54 and the zero-flux hypothesis: the pure relative field is an actual full hard mode. For any g>=0 with g nonzero, set T=C(g)/C(V)>0. Then
$$Q_R[g]=2T Q_R(V,g)+Q_R[g-TV]\ge-2T F_R(V)g(s). \tag{83.3}$$
The complement term is nonnegative even if it has a kernel. Taking g=phi and using Q_R[phi]=lambda_1-H<0 shows F_R(V)>0 for **every** hard relative critical field. No uncovered sign exists in the relative sector.

The maximum f_R of F_R on the normalized relative hard critical set exists by Stage 72 (applied to the pure relative modes). For a normalized finite relative winner g_n, put N=n g_n(s). Completing the square in (83.3) yields
$$n(r_H-r_n)+(N-TF_R(V))^2+nQ_R[g_n-TV]\le T^2 F_R(V)^2.$$
On every sequence n->infinity extract a strong bending limit V in the relative hard critical set by coercivity and equality of limiting energies. Choosing that V gives T->1 and limsup n(r_H-r_n)<=f_R². The supporting-force affine recovery of Stage 50 gives the opposite lower bound f_R². In particular r_n<r_H for all sufficiently large n. Thus at such n the full winners are pure relative, including when c=r_H. The same square bound and the lower coefficient show N->f_R for every selection and all their cluster relative modes maximize the force.

At H=c=r_H a full G-unit hard winner is the sum of a common hard eigenfield and a relative hard eigenfield, each possibly zero. The common part is in the kernel of A_C-HG_C and contributes no supporting force. The force equals the relative force, homogeneous in its relative amplitude. Since G_C+G_R=1, its maximum is attained on a pure relative mode and equals f_R. The same holds when H=r_H<c. This proves (83.1), with F_*>0 in this case. In particular no finite saturation is possible by the Stage 50 necessary condition. It proves all equivalences (83.2).

## 3. Limits

This result removes the neutral-pole coverage assumption for the entire equal-thickness family, not just for small shear or a specified site. In particular it uses the positive relative carrier rather than the negative eigenspace of the full two-field form; full neutral common fields need not be excluded by compactness. The hard relative field, hard stress and reaction still require continuum evaluation. The result is not an elementary formula for r_n or the maximizing site. Stage 84 treats a different mechanism for unequal plates. Arbitrary unequal-thickness, higher-index zero-flux degeneracy is not resolved by the present sector split.
