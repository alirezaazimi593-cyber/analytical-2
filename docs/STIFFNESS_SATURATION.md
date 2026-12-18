# Stiffness Saturation and Cooperative Effects of Discrete Fasteners in the Unilateral Buckling of Overlapping Thin Plates

**Analytical research manuscript** · Dimensionless formulation, design boundaries and proofs

## Abstract

An increase in fastener stiffness can transfer most of the deformation work to the connected sheets. The resulting stiffness fraction does not determine the critical stress, and the gain from two fasteners need not equal the sum of their individual gains. We study fully overlapping Kirchhoff–Love plates under common longitudinal stress, with unilateral contact, discrete normal springs and two shear components measured over finite patches. Scaling the normal and shear stiffnesses by different powers of total thickness gives an exact dimensionless formulation. For separated opening and shear channels the identity of the dominant energy contribution can change three times as stiffness increases. The critical ratio of channel scales for this behavior is $17+12\sqrt2$. For unequal sheets we prove that the same pair of positive-stiffness fasteners can exhibit positive interaction at low stiffness and negative interaction at a larger common multiplier. A mixed Monge–Ampère formula quantifies the interaction through changes of critical mode. For a small divisible stiffness budget and unrestricted selection of feasible subsets, at most two funded sites suffice at first order for unequal sheets, and at most three for equal sheets. For shrinking shear patches we derive a necessary and sufficient convergence test for the best unequal-sheet array and a limiting density criterion at equal thickness. We distinguish placement loss, remaining stiffness loss and the shortfall that no admissible layout can remove. For partial overlaps we obtain an optimality criterion in terms of the active squared gaps. We derive the inverse stress coefficient for shear stiffening at fixed normal restraints and a budget rule for tied modes. For smooth moving contact curves we obtain a local force threshold at positive reaction and restrict the possible failure at zero reaction by a two-sided scale bound. For general supported overlaps we derive a joint stress estimate at independent stiffness rates under a second-order condition, and an exact comparison test without it. The formulas are variational limits and algebraic boundary tests. They describe linear bifurcation under the specified restraints.

**Keywords** — unilateral contact, thin plates, discrete connectors, stiffness allocation, mixed Monge–Ampère measures, mode switching.

## 1. Research question

Suppose a connected pair has a known critical stress. Would it be better to stiffen the fastener, move it, or install a second fastener? A stiffness measurement alone cannot answer all three questions. In particular one free transverse translation removes one shear reading, even when the corresponding fastener is very stiff. A second site can engage that direction.

Discrete fasteners with adjustable stiffness already occur in [GBT-based buckling analysis of cold-formed steel built-up section columns](https://www.sciencedirect.com/science/article/pii/S0263823125006020). The present problem concerns two overlapping plate fields with a sign constraint on their relative displacement. We focus on explicit interaction inequalities and on the distinction between the energy of an individual connection and stability of the entire assembly. Our use of nonlinear convex analysis draws on [second-order sensitivity analysis of contact](https://doi.org/10.1007/s00245-024-10156-z) and the [mixed Monge–Ampère framework](https://arxiv.org/abs/2111.05648). The plate arguments and their assumptions are given below. Historical priority for any application is not assumed.

## 2. Nondimensional plate problem

Two coincident rectangles of length $L$ and width $b$ have thicknesses $t_1,t_2>0$, common Young modulus $E$ and common $0<\nu<1/2$. Both plates are simply supported in transverse displacement at the ends and free on the long sides. Their axial displacement increments vanish independently at the hinged end; relative transverse translation is free. The member is subject to a prescribed common compressive stress. There is no frictional work on the contact set. The pre-buckling stress distribution is held fixed as the connectors change.

Let $T=t_1+t_2$, $r_i=t_i/T$, $\Omega_*=(0,1)\times(0,b/L)$. Scale transverse deflections by $L$ and in-plane displacements by $T$. With the bending and membrane energy $\mathcal E_*$ and geometric work $G_*$ specified in [Appendix A](178_SIMILARITY.md), the normalized stress is
$$
\Lambda=\frac{\lambda L^2}{ET^2}=
\min_{G_*=1,\ W_1-W_2\ge0}
\left[\mathcal E_*+\sum_j
(\alpha_j g_j^2+\beta_{jX}S_{jX}^2+\beta_{jY}S_{jY}^2)\right].
$$
Here $g_j$ is the point opening and $S_j$ the patch mean of $U_1-U_2+(r_1\nabla W_1+r_2\nabla W_2)/2$. The normal group is $\alpha_j=n_jL^2/(ET^3)$, and the two shear groups are $\beta_{j\gamma}=k_{j\gamma}/(ET)$. Infinite stiffness enforces zero reading. The energy space is $H^2$ for deflection and $H^1$ for in-plane displacement, so the shear patch must have positive area. The cone condition holds throughout the plate. A common rigid translation is fixed by a gauge.

This scaling shows why comparing plates at a fixed physical ratio of normal to shear stiffness can confound two effects. At fixed plan a thickness multiplier $c$ requires a multiplier $c^3$ in normal stiffness and $c$ in shear for similar behavior. In the following, the plan shape, site coordinates, footprint sizes, clearances and pitch are dimensionless. No aspect or thickness ratio is prescribed.

## 3. Energy map and the definition of saturation

A static mismatch test commands displacements $d$ at the springs. Let $J(x)$ be the minimum sheet work for achieved readings $x$ under the same contact constraint, without prestress. Scale the positive spring matrix $K$ by $t>0$. With twice-energy conventions,
$$
E(t)=\min_x\{J(x)+t\|d-x\|_K^2\},\qquad
\phi=\frac{d\log E}{d\log t}.
$$
For $0<J(d)<\infty$, $\phi$ is exactly the spring fraction of total work; the sheet fraction is $1-\phi$. Thus the energy boundary is $\phi=1/2$. By contrast, saturation to fraction $r$ requires $E(t)\ge rJ(d)$. In a single scalar channel, sheet stiffness $K_p$ and spring stiffness $tk$ give $K_{\mathrm{eff}}=tkK_p/(tk+K_p)$. The energy crossover is $tk=K_p$ and 95% of the static ceiling requires $tk=19K_p$.

**Theorem 1.** With two separated active channels, order $p_i=K_i/k_i$ by $p_1\le p_2$, where $K_i$ are the sheet stiffnesses. Let $R=p_2/p_1$ and $w=K_2d_2^2/(K_1d_1^2)$. Three sign changes of $\phi-1/2$ occur exactly when
$$
R>17+12\sqrt2,\qquad f_R(z_+)<w<f_R(z_-),
$$
$$
f_R(z)=\frac{(z-1)(R+z)^2}{(R-z)(1+z)^2},\qquad
z_\pm=\frac{R+1\pm\sqrt{R^2-34R+1}}6 .
$$
The branches meet where the derivative of $f_R$ has a double zero. The graph follows directly from these expressions with no modal sampling.

![Figure 1. Energy dominance boundaries. The shaded set has three sign changes and the smooth bounding branches have one crossing and a tangency.](energy_map_179.svg)

The proof in [Appendix B](179_ENERGY_MAP.md) reduces the crossover condition to $w=f_R(t/p_1)$. The separated case is exact for equal-thickness plates in the one-site static test. The existence of three changes persists at some unequal thickness ratios by continuity. These are changes in how work is divided; the measured stiffness remains monotone. In the coupled problem (179.1) is the general boundary condition.

The buckling threshold must instead use the critical stress. If $A$ is current twice work and $b$ the incremental work pattern, a target $\tau$ requires
$$
t_{\min}=\sup_{G_*=1,\ b>0}\frac{[\tau-A]_+}{b}
$$
provided every admissible field with $b=0$ already meets the target. In the singular normal-flux branch of [Stage 177](177_TWO_TOLERANCES.md), the stiffness required for a small relative stress error scales as the inverse square of that error, whereas the static requirement scales as its inverse first power. The boundary construction here uses the exact quotient and requires no conjecture about the remaining zero-flux cases.

## 4. Cooperation and reversal

Let $F(x,y)$ denote stress when two specified packages are given multipliers $x,y$. Measure their joint gain above the sum of isolated gains by
$$
\mathcal C=F(x,y)-F(x,0)-F(0,y)+F(0,0).
$$
The sign compares four configurations with the same prestate and base constraints. Positive cooperation does not imply that a new site is the best use of a given budget.

**Theorem 2.** For unequal thicknesses and arbitrary positive aspect ratio there are admissible distinct sites and strictly positive spring patterns for which $\mathcal C(t,t)>0$ for all sufficiently small $t>0$ and $\mathcal C(t_2,t_2)<0$ at some finite $t_2$.

The mechanism has two parts. For readings $u_i$ before a free transverse shift, the minimum of $\sum b_i(u_i+z)^2$ is their weighted variance. For two weak sites the interaction to first order is $t b_1b_2(u_1-u_2)^2/(b_1+b_2)$ evaluated on the unique oriented free mode. This term is positive for distinct transverse readings. At finite stiffness, two nearly coincident normal springs can duplicate one another's effect. The single-site stress is strictly below its tangent at zero, so doubling the normal stiffness gives less than twice the original gain. Continuity allows distinct sites and small but strictly positive shear stiffnesses. [Appendix C](180_COOPERATION.md) establishes both inequalities on one proportional stiffness path.

**Theorem 3.** For any fixed admissible layout the interaction on an intensity rectangle $R$ is the signed difference of the mixed Monge–Ampère measures of $-F$ with $(x+y)^2/2$ and $(x-y)^2/2$. Its magnitude is bounded by $\sqrt{L_xL_y}$, where $L_x,L_y$ are the integrated losses of marginal stress return along the coordinate sweeps. [Appendix D](181_INTERACTION_MEASURE.md) proves the formula including singular contributions at branch crossings. At a smooth transverse mode switch the omitted line density in a classical second-derivative calculation would be $-h_xh_y/|\nabla h|$, where $h$ is the difference of branch stresses. The four-value interaction includes this term automatically.

## 5. How many sites should receive the first increment?

**Theorem 4.** For an initially unconnected pair, a small divisible linear stiffness budget with freely selectable feasible subsets admits a first-order optimum on at most two sites for unequal plates and at most three for equal plates. Both bounds can be attained in the stated package class.

For unequal plates the optimal first-order coefficient on a fixed list is $\min_z\max_i\{A_i+b_i(u_i+z)^2\}$, where $A_i$ is the isolated normal and axial work per unit expenditure. At the minimizing shift, at most two active derivatives are needed to bracket zero. For equal plates the free common and relative bending sectors compete, adding one scalar requirement. Fixing the optimizing shift leaves a linear program with at most three funded sites at an optimum. [Appendix E](182_SPARSE_DESIGN.md) gives the pair allocation, the compatible-site search and the sharpness examples. The result concerns the initial derivative with respect to a divisible budget. It cannot be used as an integer count bound at a finite target.

## 6. Design decisions and the continuous limit

For each selected layout let $H_P$ be its stress after hardening the designated rows and $H_{\mathrm{best}}$ the best such stress over admissible layouts. Let $\Lambda_B$ be the perfect full-area bond reference of [Stage 167](167_CONTINUOUS_BOND.md). It includes zero axial slope at the hinged end as a consequence of zero slip. The shortfall splits exactly as
$$
\frac{\Lambda_B-\Lambda}{\Lambda_B}
=\frac{\Lambda_B-H_{\mathrm{best}}}{\Lambda_B}
+\frac{H_{\mathrm{best}}-H_P}{\Lambda_B}
+\frac{H_P-\Lambda}{\Lambda_B}.
$$
The first term is unavoidable in the allowed family. The second is a layout or count loss. The last is the only part removable by increasing the designated stiffnesses in place. With fixed positive pitch, a bounded rectangle and finite rectangular footprints, the first term is positive. A target exceeding $H_P$ cannot be met by stiffening that layout.

For a fixed expenditure, [Appendix F](183_DESIGN_MAP.md) compares pure strengthening, pure addition and an optimal split, accounting for installation cost, edge clearance and pitch. At an interior split, the smallest and largest active differences of returns per cost must bracket zero. This remains valid when the governing mode changes. The four physical descriptions form overlapping sets. A sheet-dominated connection may still be far below the bonded target if the layout loss is large.

### 6.1. What makes an extra bolt useful?

The positioning problem has two distinct objectives. In [Stage 184](184_ORDERED_PLACEMENT.md) the independent optimum $V_k$ permits relocation, while the best installation sequence maximizes the smallest fraction of $V_k$ reached over its prefixes. [Stage 185](185_PLACEMENT_CONFLICT.md) gives a positive-stiffness family where the best pair loses to the best single site because the single optimum blocks a second installation. [Stage 208](208_OVERLAP_REGIONS.md) gives the opposite strict inequality even with overlapping individual bounds. At equal thickness, [Stage 202](202_ARRAY_PLATEAU.md) separates the common and gap sectors. With unequal thickness, [Stage 203](203_UNEQUAL_ARRAYS.md) excludes finite saturation up to the common unreinforced stress on the stated proportional rays. The general tradeoff between normal and shear purchases is the intersection of half spaces in [Stage 211](211_SATURATION_PROFILE.md).

A quantitative result sharpens the sign reversal in Section 4. At unequal thickness scale the normal and axial weights by t and the transverse weights by $t\eta$. Write D for the first transverse variance gain per unit $\eta$ and H for the pairing of the two normal and axial perturbations through the complementary free inverse, as defined in [Stage 215](215_COOPERATION_BOUNDARY.md). For $D,H>0$ the first reversal is locally unique and
$$
 t_c(\eta)=D\eta/(2H)+O(\eta^2).
$$
This is a switch in interaction with both groups feasible. The winning count in [Stage 209](209_PACKING_SWITCH.md) changes at packing thresholds under a sufficient ordering condition. For a specified stress the least successful count uses the previous running maximum in [Stage 213](213_COUNT_CERTIFICATES.md).

### 6.2. When can the best array approach a continuous bond?

Consider a sequence of unequal rectangular pairs with fixed normalized plate data and changing hardware. In each design let n be the count cap, p the minimum pitch, e the largest required setback, and a the shrinking enclosing radius of a footprint of area comparable to its squared radius. Use identical bolts, basic spacing rules and $K=\min(n,p^{-2})$. Then the optimum through the cap tends to the bonded stress if and only if
$$
 e\to0,\quad K\to\infty,\quad
 K\min(\alpha,\beta_X,\beta_Y)\to\infty,\quad
 \log^+(1/a)/K\to0 .
$$
For required disjoint footprints include $a^{-2}$ in the minimum defining K. [Stage 212](212_SHRINKING_PATCHES.md) proves the shear obstruction by a membrane variation vanishing on every patch. [Stage 213](213_COUNT_CERTIFICATES.md) supplies matching feasible constructions. Exponentially small patches can prevent convergence even under rigid hardware.

At equal thickness the shear and geometry tests persist, while the normal requirement changes to a limiting distribution problem. [Stage 214](214_EQUAL_OPTIMAL_DENSITY.md) solves it under the basic pitch rules by ordered limits of linear programs. A vanishing fraction of sites suffices to enforce shear compatibility when the shear and geometry conditions hold. [Stage 210](210_GENERAL_DOMAIN.md) gives the field, contact and layout construction for general overlapping extension domains under its support hypotheses. The rectangular necessity proofs use the bonded lift and end conditions explicitly.

### 6.3. The hard-pin limit at zero reaction

Move only the normal constraint to $s+y$ inside a fixed shear patch, and let $H_y$ denote the resulting hard stress. For the zero maximal flux branch of the single-bolt problem define
$$
 \mathcal D_2=\limsup_{y\to0,\ y\ne0}[H_0-H_y]_+/|y|^2.
$$
[Stage 216](216_ZERO_REACTION_TRANSPORT.md) shows that finite $\mathcal D_2$ bounds all normalized soft normal forces at large stiffness. If $\mathcal D_2=0$, the inverse coefficient is uniquely the square of the largest hard normal reaction, including at ties with zero reaction. The new estimate moves only the gap and makes its second transport cost as small as desired at a zero-reaction mode. [Stage 217](217_STATIONARY_PINS.md) verifies the flat lower support at density points of stationary normal positions. This almost-everywhere statement uses a fixed shear measurement. It does not settle every prescribed concentric center.

### 6.4. Partial overlap and optimal density

[Stage 218](218_GENERAL_BOND_TEST.md) gives equivalent convergence tests for critical stress and, separately, for complete compatibility using convex force responses with a uniform observation error. They apply even when a component of the bond reaction vanishes. [Stage 219](219_GENERAL_DENSITY.md) extends the limiting distribution problem to different outlines, unequal thicknesses and partial overlap under its stated geometric and shear scaling. The optimal normal measure acts on shear-compatible two-plate fields. [Stage 220](220_COMPONENT_TESTS.md) gives local tests under which the simpler four conditions of Section 6.2 are necessary and sufficient on these shapes. Periodic transverse supports supply a counterexample to imposing the transverse necessity on all supports.

At a positive finite limiting normal scale a design is optimal exactly when it maximizes the integral of a uniform limit of convex combinations of its own active squared gaps. With an area density cap this fills the region above a suitable level of that function and allocates any remaining mass on the level set. [Stage 221](221_OPTIMALITY_CERTIFICATE.md) derives this condition, a dual formula for the least scale at target and a transport bound for the loss from approximating the design measure.

### 6.5. What determines the inverse coefficient?

At a zero-reaction mode the quadratic hard drop equals one quarter of the upper limit of squared material flux divided by the pinned source margin. [Stage 222](222_SHARP_TRANSPORT.md) estimates the first transport derivative as a linear functional on variations. Under the additional flat-direction profile conditions of [Stage 223](223_QUADRATIC_PROFILE.md), with all reactions zero and bounded quadratic drop, the scaled deficit at normal stiffness n equals
$$
 n\max_{|y|=\sqrt{2\pi D_r/(3n)}}[H_0-H_y]_++o(1),
$$
where $D_r$ is the relative bending rigidity. This compares corresponding scales even if the coefficient oscillates. [Stage 224](224_FIXED_SITE_SHEAR.md) gives a fixed-center test using actual axial shear. [Stage 225](225_FINITE_PROBES.md) gives a finite list of auxiliary spectral directions with a limiting second-difference test. These are sufficient routes to uniqueness under their own hypotheses.

### 6.6. Shear release and expenditure at high stiffness

For arbitrary supported layouts with independent shear rows, let tD be the added shear stiffness. Let H be the stress after imposing those rows exactly, E its normalized winners and f the shear reactions. At fixed normal restraints [Stage 226](226_SHEAR_INVERSE.md) proves
$$
 \lim_{t\to\infty} t(H-\lambda(t))=\max_{U\in E} f(U)^TD^{-1}f(U).
$$
The reactions include the common transverse balance. Under simultaneous stiffening [Stage 227](227_INVERSE_ALLOCATION.md) adds a mode-local normal peak before maximizing. Taking separate worst normal and shear modes could overestimate the deficit.

For independent shear rows of unit costs $c_i$ the optimal high-budget expenditure shares are proportional to $\sqrt{c_i\langle f_i^2\rangle}$ for a maximizing mixture of hard winners, subject to the zero-share convention of [Stage 228](228_ADAPTIVE_BUDGET.md). That result also gives the exact budget to reach a prescribed stress for arbitrary independent normal and shear purchases, including cases where the inverse tail is described by an interval.

### 6.7. Moving contact and the exceptional normal limit

Consider a single interior pin on the zero maximal flux branch at fixed shear stiffness. Use the end margin and contact hypotheses of [Stage 229](229_CONTACT_COORDINATES.md). Away from the pin the interior contact may consist of finitely many smooth closed curves with positive pressure and positive normal gap curvature, separated from the shear patch edges. Changing the normal coordinate fixes these curves in the equations while allowing their physical positions to vary. The derivative of the auxiliary minimization includes the positive form
$$
 \int_\Gamma \frac{\rho}{\kappa}(\partial_\nu g_Z)^2\,ds,
$$
where $\rho$ is pressure per length and $\kappa$ is the second normal derivative of the reference gap. The [inversion argument](230_CURVE_INVERSION.md) gives analytic dependence of the signed exterior energy, pin coefficient and tilt on the finite spectral sources. It uses coercivity of the augmented projection even at a multiple physical eigenvalue.

At positive pin reaction this proves the local force threshold without a nullity test. At zero reaction with positive definite gap curvature it suffices that the energy Hessian have kernel dimension at most one after removing scaling, by [stationary reduction](232_ZERO_SIGN.md). If every hard mode passes a local threshold test, [Stage 231](231_CURVE_INVERSE.md) gives, for normal stiffness n, normalized winners and maximum hard reaction $F_*$,
$$
 H-\lambda_n=F_*^2/n+o(1/n),\qquad n g_{W_n}(s)\to F_*.
$$
The shear contribution is included in the hard modes. When both channels stiffen, the joint coefficient in Section 6.6 uses both reactions of each candidate mode.

For higher nullity the remaining difficulty is quantitative. In the signed auxiliary solution let $t$ be the magnitude of the pin slope, $-u<0$ the signed coefficient, k the smallest eigenvalue of the regular gap quadratic matrix and m its excess Rayleigh quotient along the slope. With $C=4\pi D_r$, $l=2Ck/u$ and fixed numerical units, failure at zero reaction requires
$$
 m\to0,\qquad
 \frac{c}{\sqrt{1+\log(1+lm)}}\le t\exp(l)\le K(1+lm).
$$
See [logarithmic matching](233_LOG_RESONANCE.md), [directional exclusion](234_TILT_DIRECTION.md) and [the two-measurement bound](235_CORE_WINDOW.md). This is a necessary condition on auxiliary fields. It does not assert that a physical mode realizes the exceptional sequence.

### 6.8. Independent stiffness scales on arbitrary supported overlaps

Fix an admissible array as in [Stage 236](236_ARRAY_REACTIONS.md). Write $RW$ for the list of point openings and signed shear readings, $d_j$ for their individual compliances (zero means hard), and E for the normalized fully hard modes. Disjoint compact opening tests with a membrane correction identify the least normal supports of each mode. Reversible membrane variations identify its signed shear forces. Combine them in $r(U)$, and put
$$
 S(d)=\sup_{U\in E}\sum_j d_j r_j(U)^2,\qquad d_*=\max_j d_j .
$$
Assume bounded reactions and the [second-order condition along E](237_MOVING_GROWTH.md). For every $\epsilon>0$ and sufficiently small $d_*$, [Stage 238](238_ARRAY_INVERSE.md) gives
$$
 (1-\epsilon) S(d)\le H-\lambda(d)\le S(d)/(1-Cd_*).
$$
The estimate includes unequal rates and exactly rigid rows. A row with a nonzero reaction at even one hard mode prevents exact saturation if its stiffness is finite. Under the stated condition the converse holds for sufficiently stiff arrays. At fixed positive ratios and with no pressure in punctured neighborhoods of the loaded pins, a maximizing mode gives a two-sided remainder of order $d_*^2$. The adaptive purchase formula now allows each normal and each shear component its own cost.

Without the second-order condition, [Stage 240](240_ALL_RATIO_TEST.md) gives an exact comparison for the whole compliance box. It takes the closed convex hull of squared reaction vectors **before** taking componentwise square roots. This order matters when different hard modes dominate different rows. The same test distinguishes an absolute error $o(d_*)$ from a relative error $o(S(d))$ when some reactions vanish.

For the separate analytic single-pin setting of Section 6.7, [Stage 239](239_RESONANCE_TEST.md) removes exponential sampling from a necessary failure test. With $v$ the negative signed coefficient divided by twice the smaller regular curvature, the limiting maximum of $[-e]_+/|T|^2$ at fixed v as the tilt tends to zero must have the expansion $v+A v^2+o(v^2)$. Even a negative correction strictly between first and second order excludes failure. At constant tilt rank with zero energy along the zero-tilt set the test uses a finite generalized eigenvalue problem on that set.

## 7. Scope and verification

All formulas retain both normal and shear behavior. The main model covers arbitrary positive length, width and thicknesses within the stated rectangular family, with the same material in each plate. The three-crossover classification, weak-budget support bounds and existence of a sign reversal each have their own hypotheses. The global solution uses ordered analytical limits of finite polynomial extrema, as specified in [Stage 168](168_MINIMUM_COUNT.md). It does not posit finite termination at exact equalities.

The model does not supply screw failure strength, bearing, tilting, clearance, preload, friction or postbuckling capacity. A local attachment stiffness measured with surrounding sheets must not be inserted again into a model already resolving those sheets. The [verification script](../verification/design_map_178_183.py) checks identities, real-root counts, interaction bounds and allocation certificates. It supplies no experimental validation and does not replace the continuum proofs.

[Further symbolic checks](../verification/analytical_210_215.py) cover the new stiffness, capacity, counting and reversal identities. [Additional checks](../verification/analytical_216_221.py) cover moving-pin identities and finite mass allocation. [Inverse and budget checks](../verification/analytical_222_228.py) cover the new algebra and finite allocation examples. [Contact curve checks](../verification/analytical_229_235.py) verify the local coordinate, transmission and energy identities. [Array checks](../verification/analytical_236_240.py) cover the force squares, error balance and capped comparison formulas. The physical single-pin inverse conjecture remains unresolved when none of the growth, transport or profile tests establishes a unique coefficient.

## 8. Conclusions

The best accessible stress depends on both the available count and the spatial extent of the shear readings. Under the assumptions of Section 6.2 even rigid fasteners can fail to recover full bonding if the patches shrink too rapidly. There is no universal ordering of the four design descriptions as fasteners stiffen. Even a separated two-channel measurement can pass the energy boundary three times. In the buckling problem a pair can move from positive interaction to diminishing returns while its layout and normal-to-shear ratios remain fixed. At low investment the number of sites needed to capture the entire first-order gain is bounded independently of the packing count under the specified budget model. At finite investment the relevant comparison is the best feasible stress under equal expenditure, together with the layout and stiffness parts of the bond shortfall.
