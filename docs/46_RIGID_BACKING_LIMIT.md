# Stage 46 — Thickness-independent stress ceiling and the rigid-backing law with shear

[Stage 4 membrane condensation](04_ONE_CONNECTOR_SHEAR.md) · [Stage 26](26_GENERAL_ONE_BOLT.md) · [Stage 42](42_UNIFORM_HARD_LIMIT.md) · [Checks](../verification/one_bolt_45_47_checks.py)

## 1. Results

We derive a new thickness-independent upper stress and an explicit uniform O(r^-2) two-sided error for a scalar obstacle model with a corrected shear compliance, where r=t_thick/t_thin. The leading compliance correction contains both membrane and bending response of the thick plate. At zero shear a sharper O(r^-3) law and its exact critical-mode coefficient are obtained. The construction permits arbitrary aspect ratio, all normal stiffnesses including hard, any physical axial shear including hard, arbitrary contact topology and multiple critical modes. No thin-mode truncation is made. The large-r estimates are asymptotic in the mathematical plate model; classical thin-plate applicability to physical specimens at extreme r must still be checked.

The method is a coercive operator Schur complement and norm-controlled perturbation. For general mathematical context see [Schur complement dominant operator matrices](https://doi.org/10.1016/j.jfa.2023.110195) and the recent use of Schur–Feshbach reduction in [Weak Coupling Asymptotics for the Pauli Operator in Two Dimensions (2025)](https://doi.org/10.1007/s00023-025-01601-y). No spectral asymptotic theorem for those different operators is assumed here. The proofs below are direct.

Relabel the thinner plate first, with reversal of both transverse signs if needed to preserve the physical nonnegative gap. Let its thickness be t and rigidity D=Et^3/[12(1-nu^2)]. The second has thickness rt and rigidity r^3 D, r>=1. Write
$$a[u]=DB[u],\quad m[u]=t\int_\Omega u_X^2,\quad
\lambda_0=\inf_{u\ne0}a[u]/m[u],\quad
L_s(u)=\frac t2\overline{u_X}.$$
The scalar H2 space has zero supported end traces. Use the gap g=w_1-w_2>=0 and h=w_2, so w_1=g+h. Normal work N[g]=n g(s)^2 or zero with g(s)=0 for hard normal. Both physical shear rows appear before condensation and the transverse row vanishes under the original free relative translation. Let M(s) denote the axial compliance of **one** membrane of thickness t; by proportional membrane energies and identical supports the total compliance is (1+1/r)M. Define
$$\kappa=(M+1/k_{sX})^{-1},\qquad k_r=(M(1+1/r)+1/k_{sX})^{-1}=\frac{\kappa}{1+\kappa M/r}.$$
At zero shear both are zero. At hard shear take 1/k_sX=0. The original condensed shear work is k_r[L_s(g)+(1+r)L_s(h)]^2. These are physical, not fitted stiffnesses.

## 2. Uniform ceiling independent of thickness contrast

Let h_x be the longitudinal half-width of the shear patch. One of the two longitudinal intervals outside the patch has length at least ell_0=(L-2h_x)/2>0. Use a nonnegative trial in the thin plate only, w_1=sin^2(pi (X-X_0)/ell) on that interval of length ell, zero elsewhere, w_2=0, independent of Y. Its value and first derivative vanish at the interval ends, so it belongs to H2 and satisfies the end traces. The gap vanishes at the bolt and the axial slope is zero throughout the patch, so **both** connector terms vanish, even when both are hard. The exact trial quotient is 4 pi^2 D/(t ell^2). Thus for every site, stiffness and r>=1,
$$\boxed{\lambda_0\le\lambda_r(s)\le U=\frac{16\pi^2D}{t(L-2h_x)^2}.}\tag{46.1}$$
The lower bound follows from the individual free stresses lambda_0 and r^2 lambda_0 and nonnegative connector work. The same upper/lower bounds hold for any scalar thin-gap model with any nonnegative normal and shear work. This improves the *scaling* of the common-field ceiling as r grows; it need not improve numerical bounds at moderate r. It also bounds the maximum number of relevant longitudinal free harmonics independently of thickness contrast: completing the bending square gives each m_x-th harmonic a stress at least (1-nu^2)(D/t)(m_x pi/L)^2, or r^2 times that on the thick plate. In particular the thick plate has no nonpositive free directions at any true first target when r^2 lambda_0>U.

## 3. Exact gap reduction at any target in the bounded interval

Use the a-inner product, identity I, the self-adjoint bounded positive operator T satisfying a(Tu,v)=m(u,v), and the Riesz vector l_s of L_s. Put C_s=||l_s||_a^2, P_s=l_s tensor l_s, so P_s^2=C_s P_s. Then
$$\|T\|\le1/\lambda_0,\quad C_s\le c=\frac{t}{4|A_s|\lambda_0}.$$
The bound follows from Cauchy–Schwarz on the patch and a>=lambda_0 m. The shear patch has fixed positive area. Also 0<=k_r<=kappa<=K=Et Lb/[(1-nu^2)x_-^2], where x_->0 is the minimum site coordinate, by the membrane trial u=(X,0) as in Stage 42.

For 0<=sigma<=U let Z_sigma=I-sigma T. The full target Q in (g,h) coordinates is
$$Q=a(g,Z_\sigma g)+N[g]+k_r L_s(g)^2+
2a(b_r g,h)+a(C_r h,h),$$
$$b_r=Z_\sigma+k_r(1+r)P_s,\qquad
C_r=(1+r^3)I-\sigma(1+r)T+k_r(1+r)^2P_s.$$
For r large enough that C_r>0, minimizing over h for every fixed nonnegative gap gives exactly
$$\boxed{Q_r[g]=a(g,Z_\sigma g)+N[g]+k_r L_s(g)^2-a(b_r g,C_r^{-1}b_r g),\quad
h=-C_r^{-1}b_r g.}\tag{46.2}$$
The hard normal condition is on g only. No free boundary is assumed in eliminating h. Stability at sigma is precisely Q_r>=0 on the gap cone (including the hard restriction), since the eliminated block is strictly positive. The gap cannot be zero for a nonzero critical field in this range. This is a direct Schur reduction equivalent to the full continuum problem, not an approximation.

## 4. Closed compliance correction and explicit error

Let z=K c, c_0=1+2U/lambda_0+4z, c_1=1+U/lambda_0+z, and
$$c_2=2c_1(2z+c_1)+2c_0z^2,\qquad
C_*=z+z(1+z)^2+c_2.$$
For r>=2c_0 write E_r=C_r/r^3, B_r=b_r/r, B_0=kappa P_s. The elementary bounds are
$$\|E_r-I\|\le c_0/r,\quad \|E_r^{-1}\|\le2,\quad
\|E_r^{-1}-I\|\le2c_0/r,\quad
\|B_r-B_0\|\le c_1/r.$$
For the last inequality note kappa M<=1, hence
$$0\le k_r(1+1/r)-\kappa=\frac{\kappa(1-\kappa M)}{r(1+\kappa M/r)}\le K/r.$$
By adding and subtracting the three factors,
$$\|B_r E_r^{-1} B_r-B_0^2\|\le c_2/r.$$
Indeed replace each B_r once and the middle factor once, bounding ||B_r||<=z+c_1; this yields the displayed constant. Consequently the Schur term in (46.2) differs from (kappa^2 C_s/r) L_s(g)^2 by at most c_2 a[g]/r^2.

Define the **scalar corrected shear stiffness**
$$\boxed{\widehat\kappa_r=
\left(1/k_{sX}+M+\frac{M+C_s}{r}\right)^{-1}
=\frac{\kappa}{1+\kappa(M+C_s)/r}.}\tag{46.3}$$
At zero shear take it to be zero. The first M/r is membrane compliance, while C_s/r is the bending compliance contribution of the thick plate's surface motion. Neither can generally be omitted. Expanding the two elementary reciprocal factors with the exact identity 1/(1+x)=1-x+x^2/(1+x) gives
$$\left\|Q_r-\widehat Q_r\right\|_{a,\mathrm{forms}}\le \epsilon_r=C_*/r^2,\qquad
\widehat Q_r[g]=a[g]+N[g]+\widehat\kappa_r L_s(g)^2-\sigma m[g].\tag{46.4}$$
This notation means the absolute quadratic-form error is at most epsilon_r a[g], on the full admissible gap cone. The constants above account for k_r's remainder (<=z/r^2 in operator norm), the corrected reciprocal remainder (<=z(1+z)^2/r^2) and the Schur error. The bound is uniform in sigma,s and all normal/shear stiffnesses, since N is unchanged. The inverse also admits a convergent operator Neumann series in 1/r for sufficiently large r; no contact solution has been assumed analytic in r.

Let hat_lambda_r(s) be the attained scalar first quotient of a+N+hat_kappa_r L_s^2 against m on the same gap cone. Then
$$\boxed{|\lambda_r(s)-\widehat\lambda_r(s)|
\le (1+1/r)U C_*/r^2.}\tag{46.5}$$
If epsilon_r>=1 use the trivial U-lambda_0 bound instead. Proof: at sigma=hat_lambda_r the scalar target is nonnegative, and a[g]<=hat_Q_r[g]+hat_lambda_r m[g]. Thus Q_r>=-epsilon_r U m[g]. Testing a normalized scalar critical gap gives Q_r<=epsilon_r U on that gap. For any sigma_2>sigma_1 in [0,U], the exact reduced target satisfies
$$Q_r(\sigma_2,g)\le Q_r(\sigma_1,g)-(\sigma_2-\sigma_1)\frac r{1+r}m[g],$$
because the full geometric work m[g+h]+r m[h] is at least r/(1+r) m[g] for every h, by completing the square. Moving the target up or down by (1+1/r)epsilon_r U proves both stress bounds, using (46.1) if an endpoint is crossed. This avoids differentiability or uniqueness of the obstacle minimizer.

The same absolute error holds between the globally optimized scalar and full stresses. Every full optimizer has scalar-profile deficit at most twice the bound, and conversely. This is a certified reduction in objective value, not a distance-to-site rate without a growth inequality.

## 5. Rigid-backing limit and the exact first-order coefficient

Let lambda_infty(s) denote the scalar nonnegative-gap stress with shear kappa. The two-plate value never exceeds it, because h=0 is an admissible trial and k_r<=kappa. For fixed s,n and physical shear, scalar critical gaps with m=1 form a strongly compact set M_infty; the usual Rayleigh comparison and compactness give the left derivative in effective shear equal to max_{g in M_infty} L_s(g)^2. Thus (46.3)–(46.5) prove
$$\boxed{\lambda_\infty(s)-\lambda_r(s)=
\frac{\kappa^2(M+C_s)}{r}\max_{g\in\mathcal M_\infty}L_s(g)^2+o(r^{-1}).}\tag{46.6}$$
It includes hard normal and hard physical shear, and ties. If the maximizing squared observation vanishes, this first-order coefficient is zero; a higher-order law is then required. In particular one must not replace the maximum by an arbitrary critical ray.

A uniform O(1/r) upper error also follows directly from (46.5) and
$$0\le\lambda_\infty-\widehat\lambda_r\le
\frac{\kappa(M+C_s)}{r+\kappa(M+C_s)}(\lambda_\infty-\lambda_0)
\le \frac{1+z}{r}(U-\lambda_0).$$
For the first inequality compare the work at the two shear stiffnesses by matrix/scalar order as in Stage 42. Hence the optimal stress converges uniformly in sites and stiffnesses, and a finite-r optimizer has rigid-limit profile deficit at most the uniform error. A pointwise expansion is not promoted to a uniform first-order optimizer expansion across ties.

## 6. Sharper zero-shear law, including arbitrary active contact

At kappa=0 the scalar correction is zero. Now b_r=Z_sigma and ||E_r-I||<=c_0/r (or the sharper O(r^-2)), so the exact Schur loss satisfies
$$0\le a(Z_\sigma g,C_r^{-1} Z_\sigma g)
\le 2(1+U/\lambda_0)^2 a[g]/r^3.$$
Repeat Section 4 with this epsilon to obtain a uniform O(r^-3) stress error, including hard normal. At fixed site and normal stiffness (finite or hard), let M_infty be the scalar zero-shear critical gaps with m=1. Then
$$\boxed{\lambda_\infty-\lambda_r=
\frac1{r^3}\max_{g\in\mathcal M_\infty}\|(I-\lambda_\infty T)g\|_a^2+o(r^{-3}).}\tag{46.7}$$
For the lower bound evaluate Q_r at sigma=lambda_r on any scalar critical g, with Q_r>=0 and E_r^-1->I. For the upper bound take the actual critical gap normalized by m=1 in (46.2): Q_r=0 and the positive scalar quotient is at least lambda_infty. The Schur error gives bounded a[g]; compactness and equality of limiting scalar energies imply strong a-norm convergence of a subsequence to a scalar critical gap. N is fixed and continuous on point values (or the hard constraint), and the geometric norm converges strongly. Thus the upper limsup is bounded by the maximum in (46.7), proving equality. At n=0 the free first gap makes the coefficient zero and the stress is exactly lambda_0. No claim is made that the coefficient is always strictly positive.

## 7. Scope

All formulas allow arbitrary rectangular aspect and thickness ratios; (46.1) is global for every r>=1, (46.2) needs a positive common block, and (46.5)–(46.7) have the stated large-r assumptions. The two-plate geometry and identical membrane support conditions are retained; changing to noncoincident or nonproportional bending layers changes the reduction. A more general domain can use the same argument if a nonnegative shear-null and normal-null thin trial with a uniform quotient U, compact coercive spaces and bounded membrane compliance are established. The result gives a new physical limit law with explicit constants but does not solve the remaining scalar active-contact obstacle by finite functions. The mathematical limit r->infinity should not be confused with validity of Kirchhoff–Love kinematics for a physically thick plate. The [checks](../verification/one_bolt_45_47_checks.py) verify rational reduced pencils and uniform remainder inequalities on synthetic data; no reference continuum stress is recomputed.
