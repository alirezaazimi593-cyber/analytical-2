# Stage 13 — Direct placement certificates from weak to hard normal stiffness, with shear

Continuation of Stage 12. Keep the full two-plate fields, unilateral frictionless contact, prescribed common axial stress, strictly interior single point normal connection, positive-area rectangular shear footprint and primary Stage 4 membrane support. Physical transverse shear condenses to zero because the relative transverse translation is free; axial shear is retained. The results concern first linear buckling, not postbuckling or real screw calibration. The reference remains L=1000, b=150, t1=1, t2=2 mm, E=200000 MPa, nu=.3, clearances 5 mm and a 4x4 mm shear footprint.

This stage directly extends the exact finite placement region, proves strict global midpoint exclusion under strong shear, and gives interval-verified global stress and longitudinal site bounds through the hard-normal limit, retaining shear. It does not assert a finite elementary optimizer for every stiffness or solve the hard optimizer coordinates exactly.

## 1. New exact finite-stiffness location regions

Use the global theorem D6, D10, D12, D13 of Stage 12. The same reference stress interval ends at bar sigma=.17 MPa, with R_b<2 from its 32-mode interval check. The following additional wedges are certified:
$$
\boxed{\begin{array}{ll}
0<k_n\le .0015,&0\le k_{sx}\le1000 k_n,\\
0<k_n\le .0001,&0\le k_{sx}\le30000 k_n,\\
0<k_n\le .00001,&0\le k_{sx}\le200000 k_n .
\end{array}} \tag{E1}
$$
All physical stiffnesses are in N/mm. The union of E1 with the previous D1 wedge has exactly the global optimizer set
$$\boxed{(x^*,y^*)=(500,\pm70)\ {\rm mm}.} \tag{E2}$$
The two points are alternatives for a single screw. The stress there is the first normal secular root $1+k_n H_{nn}(\sigma,500,70)=0$; axial shear vanishes at the optimizer by reflection parity, not at all competitors. The increase in the maximum certified normal stiffness is 50 percent (for the smaller ratio); the largest certified ratio increases fiftyfold. These are not the first actual transition boundaries.

For reproduction use y_a=61,64,64 mm respectively in D10–D13. Evaluations with outward interval arithmetic give the following conservative lower margins (columns in the order spectral/contact/y-localization/x-localization/longitudinal/transverse):
| n_max | r_max | spectral | contact | y localization / n | x localization / n | longitudinal / n | transverse |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| .0015 | 1000 | .00304963 | .00072794 | .00052114 | .67558059 | .59496305 | .01874234 |
| .0001 | 30000 | .00495233 | .00172099 | .00286480 | .63063151 | 1.06198908 | .93751995 |
| .00001 | 200000 | .00507834 | .00213652 | .00311003 | .34508677 | .59546565 | .99375132 |

As in Stage 12, all margins are worst at the respective upper n and ratio, so their positivity certifies every pair in the wedges. The full proof is the Stage 12 global comparison, which uses uniform positivity of the actual gap and excludes every nonmaximizing site. We use its previously interval-verified R_b<2 premise, and provide a new standalone interval script evaluating all other inequalities.

## 2. A closed global departure certificate valid also with active contact

For unequal thickness with simple first free stress sigma0, choose any target sigma strictly between sigma0 and the second free level, and let R_ss^+ be the stable full two-field complement compliance of the axial bending shear observation, with no normal spring. Let b_s(s) be the first-carrier shear observation of D3. At a given site the shear-only bilateral stress is at least the target exactly when
$$
\frac{k_{sx}b_s(s)^2}{1+k_{sx}(R_{ss}^+(\sigma,s)+M_x(s))}\ge \sigma-\sigma_0. \tag{E3}
$$
This is the one-observation Schur complement of D3. Adding normal stiffness and enforcing unilateral contact can only increase the true stress. In particular no inactive-contact hypothesis is needed to use E3 as a lower bound for the coupled stress. If the inequality is strict, the first stress strictly exceeds the target by compactness and coercivity of the stable complement.

At *any* midpoint site the admissible thin first free carrier has zero axial shear work, and thus for any physical shear
$$
\sigma_{\rm ns}(k_n,k_{sx},L/2,y)
\le\sigma_0+k_n a_b^2. \tag{E4}
$$
This bound needs no reflection symmetry of membrane compliance or knowledge of contact. If additionally S5 holds, the stronger exact shear neutrality theorem applies.

For a target sigma<=bar sigma, define gamma_m and beta_i as in D6. The stable shear compliance is bounded by
$$
\boxed{R_{ss}^+\le \mathcal B_s(\bar\sigma)
=\frac4{Lc_0}\sum_i\frac{(t_i/2)^2}{D_i\beta_i}
\sum_{m\ge1}\frac{\max(1,1/(q_mb))}{q_m^3}
\min(q_m^2,h_x^{-2}).} \tag{E5}
$$
Proof: apply the point kernel bound of A6 to the two transverse averages and the exact longitudinal averaged derivative factor $q_m\operatorname{sinc}(q_mh_x)\cos(q_mx)$. Its square is at most min(q_m^2,h_x^-2). The m series is finite (tail O(m^-3)); it is bounded by elementary finite sums and an integral tail or expressed by harmonic numbers and zeta tails. The membrane upper bound M^+ of D14 is explicit.

Fix a comparison site s_e and target sigma. Put d=sigma-sigma0>0 and $Q_e=\mathcal B_s+M^+(s_e)$. If $b_s(s_e)^2>dQ_e$ then the following entire region is certified to have **no midpoint optimizer**:
$$\boxed{k_n<d/a_b^2,\qquad
k_{sx}>\frac{d}{b_s(s_e)^2-dQ_e}.} \tag{E6}$$
Proof: E3 gives strict stability at the target even without normal work; E4 shows strict instability of every midpoint relative to that target. This is a sufficient global comparison, not a local curvature test and not a claim that the comparison site itself is optimal.

### Reference strong-shear regions

Use comparison site (5,70) mm, bar sigma=.18 MPa. For E5 split the sum at m=2 and m=159 (2qb<1<3qb, 159qh_x<1<160qh_x), and bound the final zeta tail by 1/(2*159^2). Outward interval calculation gives
$$\mathcal B_s<.000287907482021,\quad M^+\le.000008125,\quad
b_s(s_e)^2>.000003361405299600.$$
Each of the following regions, including the limiting hard physical shear endpoint, excludes the entire midpoint line:
| k_n upper (N/mm) | k_sx lower (N/mm) | separating stress MPa | off-midpoint score minus d (lower) | target minus midpoint upper (lower) |
|---:|---:|---:|---:|---:|
| .001 | 500 | .16627 | .00009531356 | .00000601739 |
| .005 | 10000 | .172 | .00138900859 | .00028531727 |
| .007 | 100000 | .1745 | .00138512627 | .00005996721 |

The strict inequalities include the listed endpoints by the margins. For example at k_n=.001 the midpoint is rigorously optimal up to k_sx=4 from Stage 12 and rigorously not optimal from 500 onward. Monotonicity in physical shear and exact midpoint neutrality S6 show that a departure threshold exists in [4,500] N/mm (the actual threshold and the post-departure coordinates remain unresolved). At equality there may be ties. This finite phase-change bracket is not the weak-limit ratio alone.

## 3. Exact finite harmonic trial with normal AND shear, including both hard limits

The normal-only polynomial exclusion of Stages 7–9 is not an upper bound on the combined problem. We now modify it so it is valid for every normal stiffness, every axial shear stiffness, and contact anywhere.

Fix a target sigma below the common normal ceiling sigma_C, and put c=cos(qx_0), q=pi/L. Use a nonnegative pinned gap
$$g=\Phi(y)\sum_{m=1}^N a_m(c)\sin(mqx),\qquad
g=\Phi(y)\sin(qx) f(\cos(qx)-c),$$
with one of the previously proved positive polynomials
$$ f_3(X)=X^2,\qquad f_5(X)=X^2-X^4/4,\qquad
f_{19}(X)=X^2\sum_{i=0}^8 b_i\binom8i(X^2/4)^i(1-X^2/4)^{8-i},$$
where the exact rational weights are those in S21. The gap is nonnegative, has the zero end traces, and vanishes at the screw for *every* transverse coordinate. Thus the trial normal work is zero even for a hard normal constraint. The polynomial sine coefficients are exactly S21–S22 (take zeros above the degree). Allow the common displacement to vary independently in the first 19 longitudinal harmonics with transverse profile Phi, **including harmonics in which the chosen gap has zero coefficient**. This is a conforming finite trial class, not a truncation of the unknown true mode.

Use J and tau_m of R10 (tau_m are the thin-plate Rayleigh stresses in this profile). Define dimensionless work coefficients
$$ A_m=m^2(\tau_m-\sigma),\quad B_m=m^2\rho(\rho^2\tau_m-\sigma),\quad C_m=A_m+B_m>0.$$
At fixed gap the normal-only minimizing amplitudes are B_m a_m/C_m and -A_m a_m/C_m. Let $p(c)=\sum A_mB_m a_m(c)^2/C_m$. Write the additional common amplitude in harmonic m as v_m. The free stress form divided by J is then exactly $p(c)+\sum C_mv_m^2$. Define polynomials using the Chebyshev polynomial T_m:
$$
L_m(c)=q_m\operatorname{sinc}(q_mh_x)T_m(c),\quad
l(c)=\sum_{m=1}^{19}\frac{t_1 B_m-t_2 A_m}{2C_m}a_m(c)L_m(c),\quad
r(c)=\sum_{m=1}^{19}\frac{[(t_1+t_2)L_m(c)/2]^2}{C_m}.
$$
The actual bending shear observation is
$$\bar\Phi(y_0)[l(c)+\sum_m(t_1+t_2)L_m(c)v_m/2].$$
Eliminate the common amplitudes by completing this positive quadratic square after the exact membrane elimination (S2). The optimized *trial* stress form divided by J is
$$
\boxed{
p(c)+\frac{\bar\Phi(y_0)^2l(c)^2}{J(1/k_{sx}+M_x(s))+\bar\Phi(y_0)^2 r(c)}.} \tag{E7}
$$
For k_sx=0 the fraction is zero, and for hard physical shear set 1/k_sx=0. The exact trial common correction is
$$v_m=-\frac{\bar\Phi(y_0)^2l(c)}{J(1/k_{sx}+M_x(s))+\bar\Phi(y_0)^2r(c)}\frac{(t_1+t_2)L_m(c)}{2C_m}.$$
If the observation is identically zero no correction is needed. Reconstruct the membrane minimizer by S1. In the hard physical shear case it enforces the zero total interface slip; the compliance M_x>0 at every permitted site. No prescribed true contact topology or normal-only field is used.

Since Phi is normalized to 1 at the free edge, 0<barPhi<=1. Since M_x>=0, at any finite upper bound K>0 on physical shear,
$$
\boxed{
P_{\sigma,K}(c)=p(c)[J/K+r(c)]+l(c)^2<0
\quad\Longrightarrow\quad
\sigma_{\rm ns}(k_n,k_{sx},x_0,y_0)<\sigma
\quad (0\le k_{sx}\le K,\ 0\le k_n\le\infty).
} \tag{E8}
$$
Indeed the fraction in E7 is nondecreasing in barPhi^2 and k_sx, nonincreasing in M_x, so the left trial is at most p+l^2/(J/K+r). The denominator is strictly positive; its sign test is exactly E8. For K=infinity use J/K=0 wherever r>0 (or use the positive membrane lower bound D14 directly); if r=0 then l=0 and test p alone. These are analytical *upper certificates* for the actual first stress, not the eigenvalues of a finite mode approximation. E8 is an even polynomial in c (reflection parity of the sine coefficients and the cosine observations), so one can equivalently use z=c^2. Different f can be used on different subintervals: their individual admissibility proves the minimum of their upper bounds is an upper bound. No single trial is asserted optimal.

For general unequal material/thickness with the same profile use the actual two harmonic Rayleigh coefficients; the square elimination is unchanged. This argument assumes sigma<sigma_C so the common trial coefficients are positive. It is not a necessary stability test, and does not require the one-negative-mode interval for the *upper* implication.

## 4. Verified strong-normal global location bounds with shear

For the reference at K=1000 N/mm, E8 using the three families covers the entire interval 0<=c<=1 at sigma=.490104 MPa. In particular
$$
\boxed{\sup_{s\in P}\sigma_{\rm ns}(k_n,k_{sx},s)<.490104\ {\rm MPa}
\quad(0\le k_n\le\infty,\ 0\le k_{sx}\le1000).} \tag{E9}
$$
The strict inequality follows from the interval Bernstein coverage and compactness. Unlike S23 this is a combined normal-shear bound, and the finite arithmetic is interval checked. It is not extended to arbitrary physical shear above 1000.

For lower bounds at the actual center (500,0) use its normal-only bilateral first stress. At target sigma in the one-negative-direction interval, $1+k_n H_{nn}(\sigma,500,0)<0$ implies strict positivity of the penalized bilateral form, by the rank-one stable-complement identity. In the hard normal limit the sufficient condition is $H_{nn}<0$. Indeed the free pole has negative coefficient; multiplying the normal price criterion of D3 by its positive denominator gives this sign. The true unilateral coupled stress is at least this bilateral normal stress because shear work is positive and contact restricts the cone. Thus the same lower bound holds for any nonnegative physical shear. For the reference, .489000, .489700 and .489740 MPa are strictly between sigma0 and the second free level by A5.

Evaluate the center diagonal at each target with 512 longitudinal harmonics (odd harmonics contribute) and the A17 rigorous tail. Interval 45-digit complex Gaussian elimination with nonzero pivots gives:
| target MPa | n lower N/mm | H_nn lower | H_nn upper | upper of 1+n H_nn |
|---:|---:|---:|---:|---:|
| .489000 | 100 | -.026763076723 | -.026729766531 | -1.67297665 |
| .489700 | 1000 | -.001500623019 | -.001467312827 | -.46731282 |
| .489740 | 100000 | -.000054174362 | -.000020864170 | -1.08641705 |

All upper signs are strictly negative. By monotonicity they hold for every larger normal stiffness, including hard normal. In combination with E8, the following *global* bounds on all maximizing sites follow (x endpoints displayed conservatively outward, y unrestricted in [-70,70]):
| range k_n (N/mm) | range k_sx (N/mm) | strict best stress bracket MPa | certified x interval mm |
|---|---|---|---|
| >=100 | 0 to 1000 | (.489000,.490104) | (419.56,580.44) |
| >=1000 | 0 to 1000 | (.489700,.490104) | (452.57,547.43) |
| >=100000 or hard | 0 to 1000 | (.489740,.490104) | (457.59,542.41) |
| >=100000 or hard | 0 to 100 | (.489740,.490104) | (464.48,535.52) |

The exact excluded intervals are $|c|\ge c_*$ with dyadic rational c_* respectively 1/4, 19/128, 17/128, 57/512. The exact retained interval is $L\arccos(c_*)/\pi<x<L-L\arccos(c_*)/\pi$. Decimal endpoints are for display. The script uses exact rational coefficients for sine expansions and Chebyshev polynomials; hyperbolic integrals and all other coefficients are enclosed with interval arithmetic. Transform the polynomial to Bernstein coefficients on a cell and certify strict negativity of every coefficient; if necessary bisect a cell. The proof of coverage is finite: for E9 three cells suffice; for the four location bounds respectively two, three, three and two cells suffice. Each trial certificate is valid for all transverse sites and even if the actual critical field has active contact.

For the last two rows the best-stress interval has relative width .0743252 percent; adding shear up to 1000 has therefore not increased the proved best stress upper bound beyond the old numerical normal-only value. This does **not** mean the true optimum or its location is independent of shear. The longitudinal interval is wider than the old normal-only bound; that is the correct consequence of retaining shear. We have not resolved the exact maximizing transverse coordinate at hard normal stiffness or whether the center itself is the maximizer.

## 5. Exact target inversion and phase interpretation

The combined placement map is the union of the exact finite mid-edge regions E1/D1, the weak shear-controlled corner theorem of Stage 12, the strict finite departure exclusions E6, and the hard-normal bounds E8–E9. For a target outside the single-negative-mode range or with active contact the earlier exact finite-face test and two-sided design recovery remain the general method (Stages 3–5). They are convergent analytical-algebraic characterizations, not finite elementary coordinates. In particular the strong-normal intervals above do not resolve the remaining position to a point. No universally valid elementary phase diagram has been proved.

A full phase diagram requires a specified geometry, footprint, membrane support and both physical stiffnesses; no calibrated values for a particular commercial screw were supplied. For any fixed geometry/parameters, the optimization objective continues to be the maximum of the true unilateral first eigenstress, not the maximum of a trial bound. No additional connector has been added.

## 6. Reproduction and scope

See [hard_normal_shear_certificates.py](../verification/hard_normal_shear_certificates.py), run with mpmath.iv and SymPy. Equivalent local code using the displayed formulas and assertions was executed successfully; all polynomial coverage signs, central Green signs, three strict departures and three extended location wedges passed. The new wedges use the previous Stage 12 R_b<2 interval certificate as an explicit premise (rerun its script for a fully independent reproduction). No full active-contact numerical optimum or FEM/experiment was performed. The tests enclose the specific formulas and inequalities, not independent peer review of the continuum derivations. The exact coordinates for E1 are proved, but arbitrary moderate/large stiffness and the hard-normal optimum still require further work.


**Stage 14 update:** [Finite transition and double-hard placement](14_TRANSITION_AND_DOUBLE_HARD_PLACEMENT.md) greatly extends the exact mid-edge wedge to ksx<=295000 kn for 0<kn<=.001, reduces the finite departure bracket at kn=.001 to (295,416), and uses an elementary complementary membrane bound and exact integrated Green matrices to prove strict departure even at simultaneous hard normal and hard physical shear. The E9 upper bound remains limited to ksx<=1000; it is not an all-shear upper bound. Exact general or double-hard optimizing coordinates remain unresolved.
