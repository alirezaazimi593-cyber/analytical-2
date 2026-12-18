# Verification and scope

## Reproduction

Run `OPENBLAS_NUM_THREADS=1 python verification/reference.py` with Python, NumPy and SciPy. The method solves the free transcendental equation using Brent's method and then the bilateral scalar secular equation using the exact transverse Green solution in an edge-anchored exponential basis. It uses the first 1000 and 4000 longitudinal harmonics. It does not use finite elements.

## Executed check

An equivalent script (same numerical expressions, with the main block unwrapped) was executed during the import on 2026-12-16. It produced the following values; the deposited script adds input checks and assertions. Both sets of values agree to less than 3.1e-11 MPa at the displayed points.

| k (N/mm) | site (mm) | M=1000 | M=4000 |
|---:|---|---:|---:|
| 0.0001 | (500,70) | 0.1650375494740804 | 0.1650375494740773 |
| 0.0001 | (500,0) | 0.1650356592502646 | 0.1650356592502615 |
| 0.0001 | (250,70) | 0.1649694290704948 | 0.1649694290704932 |
| 0.001 | (500,70) | 0.1662614214696420 | 0.1662614214693268 |
| 0.001 | (500,0) | 0.1662430046011617 | 0.1662430046008507 |
| 0.001 | (250,70) | 0.1655814200345631 | 0.1655814200344055 |
| 0.005 | (500,70) | 0.1716506009192623 | 0.1716506009115023 |
| 0.005 | (500,0) | 0.1715691542944355 | 0.1715691542867549 |
| 0.005 | (250,70) | 0.1682774562777276 | 0.1682774562738441 |
| 0.01 | (500,70) | 0.1782714958535392 | 0.1782714958230964 |
| 0.01 | (500,0) | 0.1781345075102523 | 0.1781345074800091 |
| 0.01 | (250,70) | 0.1715929714138222 | 0.1715929713985678 |

Free root 0.9551212297233042; free critical stress 0.16490130757743543 MPa; J1 0.7323254143764154. These confirm the reference numbers in the two chats at the stated rounding.

## Limitations

- Floating-point convergence comparison is not a certified truncation bound or a proof of correctness of every continuum claim.
- No numerical whole-domain gap test was performed for these roots. They are bilateral results and lower bounds to the unilateral minimum. The small-stiffness analytic contact theorem supplies existence of a valid interval, not a certified endpoint.
- The example code is restricted to real nondegenerate transverse roots. The general matrix exponential formula in Stage 2 covers other roots, but its implementation and verification are not supplied here.
- No FE, experiments, physical screw calibration, active-contact numerical solve or independent peer review.
- The original chat's interactive diagrams are not executable in GitHub Markdown. Their formulas and numerical data are retained in the technical notes. No claim of verbatim transcript.


## Stages 3–4: additional executed checks (2026-12-16)

Run the advanced script with Python/NumPy/SciPy: `OPENBLAS_NUM_THREADS=1 python verification/advanced.py`. It reproduces the analytical bound (A7), complex-root continuation of the bilateral hard reference, the explicit two-dimensional upper trials, and the single-point contact relaxation. The equivalent numerical code was executed locally during this research turn; no GitHub Actions run is claimed. The reference hard roots differ between 1000 and 4000 harmonics by at most about 1.02e-8 MPa. This is a convergence diagnostic only, not an interval remainder enclosure.

The exact analytical inactive-contact bound evaluates to .006486076611 N/mm (ordinary floating-point evaluation). Thus all earlier bilateral reference results through k=.005 are covered by the theorem. k=.01 is not certified by this sufficient estimate. The Stage 3 hard trial and one-contact-point tables are generated from the same equations; the latter are relaxed continuum lower-bound formulas but their evaluated numbers have not been rounded outward. The hard gradient and finite-gap checks are also numerical diagnostics. No full contact-node convergence experiment, certified active topology, physical shear compliance calculation, FE or experiment has been performed.

A17 adds an analytic remainder bound (uniform in both observation points), and the advanced script also checks hard-root bracket signs and a positive off-diagonal margin for the k=36 N/mm nonadmissible bilateral field. The equivalent calculations were executed locally. Finite arithmetic is ordinary floating point, not interval-certified.

## Stage 5 — Placement algebra checks

Executed `OPENBLAS_NUM_THREADS=1 python verification/placement_checks.py` on 2026-12-16. The free shape, 2 mm half-dimensions footprint, transition ratio 405288.4756934268, and the 15 leading phase examples in Stage 5 were evaluated. All 300 deterministic-seed randomized two-carrier eigenvalue/optimizer checks and comparisons against a 10001-point grid passed. These are floating-point checks of explicit algebraic formulas, not finite-stiffness continuum design runs, active-contact validation, or interval certificates. The new positive polynomial upper trial density and two-sided design recovery are analytical results; the full solver is not implemented in this script.

## Stage 6 — Finite phase and hard saturation

Equivalent code blocks of `verification/finite_phase_checks.py` were executed locally on 2026-12-16: 1000/4000-harmonic bilateral roots and finite-difference coefficients, a truncation-controlled nonadmissibility witness at 35.82 N/mm, 200 randomized condensation/curvature identity checks and 12 scalar power-law maximization checks. The deposited script combines those blocks with the existing advanced kernel functions; it is not a directed-rounding or continuum active-contact validation. The bilateral hard coefficient is not asserted for an inadmissible hard gap. No numerical finite-stiffness global optimizer, physical footprint calibration, or universal hard-force regularity was established.

## Stage 7 — Local contact and hard-site exclusion

Equivalent self-contained numerical code was executed locally during this turn: 25 circular mean quadrature checks, seven generalized-eigenvalue/Schur-complement checks and the 4000-mode central Green diagonal at .489740 MPa. All assertions passed. The deposited `verification/local_contact_checks.py` reuses the existing advanced kernel and free shape rather than duplicating the equivalent functions. The residual margin against the analytical tail bound is 3.63178866e-5 mm/N. The hard normal design exclusion evaluated from (L13) leaves approximately [428.7871, 571.2129] mm in x for the reference model; no outward-rounding arithmetic or full hard contact solve was performed. The theorem's exact implications are distinguished from these floating-point diagnostics. Universal isolation of the hard pin, its actual global optimizer and experimental validation remain open.

## Stage 8 — Radial contact and tighter hard design bounds

Equivalent local Python expressions were executed for 20 radial integral identities, 100 deterministic randomized expansion/quartic identities, the free shape integrals, quartic roots, Bernstein coefficients and reference trial roots. All executed identity assertions passed. The deposited script combines these expressions with the existing advanced free-shape functions; it has not itself been run from a checked-out repository. The Stage 7 central lower diagnostic is reused. The evaluated new normal-only hard bracket is approximately [.489740,.490285] MPa, and the root-based longitudinal exclusion leaves about [457.6654,542.3346] mm. A conservative polynomial sign test at z=.0176 also supplies a slightly wider interval. These are floating-point evaluations of exact analytical inequalities, not directed-rounded certificates. No full hard contact numerical solution, universal isolation proof or experimental validation was carried out.

## Stage 9 — Singular contact and site sensitivity

Executed independent local symbolic expressions for the angular configurational integral (-9pi/4), elementary radial lower cell constant 2.22372449981753, and a standalone equivalent rational nineteen-harmonic calculation (SymPy, NumPy, SciPy). All 100 seeded random sine-expansion/energy checks passed. The central upper trial root is .490103601443 MPa; Bernstein signs on [0,.0176] at .490104 and [.012,.0176] at .489740 are negative with the margins documented in Stage 9. The deposited script reuses advanced.py; it has not been run from a checked-out repository. The Stage 8 lower comparison and exterior exclusion are reused. These evaluations are not directed-rounded certificates. No global contact numerical solve was executed. The global existence theorem uses site differentiability and the supported-end limit, not these numerical comparisons. The 3/2 homogeneous local model and its energy saturation law have not been transferred to the actual global hard-gap blow-up.

## Stage 10 — Global slit transfer and optimal-site selection

Executed the exact deposited standalone `cell_transfer_checks.py` locally on 2026-12-16 with SymPy and SciPy. All assertions passed. Radial radius 11.243134665607636, radial value 3.578800915758598, dual norm squared 3.3853950865608944, upper bound 9.369977421450216, and gradient-law multipliers 0.36865661618472934 and 1.5617932422950902 were evaluated from the exact expressions. These check algebra and integrals only, not the existence of actual slit blow-ups or the full continuum proofs. The conditional global transfer proof uses the far-field sign inequality, compactness and the completed cell; no numerical whole-plate contact solve, placement optimization, directed rounding or physical test was run. Stage 9 reference brackets are unchanged.

## Stage 11 — Exact unrestricted slit cell and release length

Executed the deposited standalone `exact_slit_cell_checks.py` locally on 2026-12-16 with SymPy and SciPy; all assertions passed. The exact unit-opening release endpoint is 4^(2/3)=2.5198420997897464, force 3pi/(2sqrt(d))=2.9686190358396547, unrestricted coefficient 9pi/2^(5/3)=8.905857107518964 and gradient multiplier sqrt(2pi/3)=1.4472025091165353. Independent quadratures of the ray integral and pressure mass give 3.958158714447483 and 2.968619035839655. Four original-slit kernel quadratures also agree with the angular formula. These test formulas and integrals, not existence of actual rectangular slit blow-ups or independent continuum validation. Stage 11 provides the analytical variational proof of exact unrestricted optimality and the conditional strong global field/contact transfer. No new global placement or interval-certified computation or physical experiment was performed; Stage 9 reference bounds are unchanged.

## Stage 12 — Direct finite normal–shear placement certificate

Executed the standalone interval calculation locally on 2026-12-16 with mpmath.iv at 45 digits. All interval assertions passed. The reference geometry uses 5 mm clearances, 4x4 mm footprint and the primary Stage 4 membrane restraint. For 0<kn<=.001 N/mm, 0<=ksx<=4000 kn, inequalities D6, D10, D12 and D13 prove the exact optimizer set (500,+/-70) mm. The regular diagonal at .17 MPa lies in [1.88916812694,1.89807044134] by 32-mode interval Gaussian elimination and analytic tail; upper bound 2 used. At worst stiffness and ratio, lower margins exceed .00372256845 (spectral), .00020022331 (contact), .00041737401 and .67189313460 (localization), .36344515662 and .37585424373 (global comparisons). 128 harmonics plus analytic tail give strictly negative and positive residual intervals at .166261421 and .166261422 MPa respectively. This is interval verification of the specific analytical certificate, not interval solution of arbitrary active contact. Equivalent local code with the same numerical expressions and assertions was executed; the deposited script has explanatory edits. An exploratory 200-case floating-point matrix check passed the D4 identity and score derivative. No independent physical validation, hard normal optimizer or general phase diagram was completed.

## Stage 13 — Coupled normal/shear certificates through hard normal

Executed equivalent standalone SymPy/mpmath.iv (45-digit) local code on 2026-12-16. All assertions passed. Three extra exact wedges (n_max,ratio_max)=(.0015,1000),(.0001,30000),(.00001,200000) use the Stage 12 R_b<2 premise and the six positive margins tabulated in E1. Three finite strong-shear regions exclude the midpoint via E3–E6. Exact rational polynomial expansions and interval Bernstein coverage prove best stress <.490104 MPa for every normal stiffness including hard and physical axial shear <=1000. At .489740 MPa center H_nn lies between -.000054174362 and -.000020864170; the negative residual for n>=100000 proves the coupled lower bound, including hard. Additional center targets .489700 (n>=1000) and .489000 (n>=100) passed. Coupled polynomial exclusions yield the four longitudinal intervals in Stage 13, using dyadic cosine endpoints. Float conversions of x endpoints/margins are display only; the signs use interval comparisons. The deposited code has minor explanatory/ordering edits compared with executed local code. No exact hard optimizing coordinate, global contact solve or physical test is claimed.

## Stage 14 — Finite transition and simultaneous hard normal/shear

The standalone `placement_transition.py` final version was executed locally on 2026-12-16 with SymPy and mpmath.iv at 85 digits. All assertions passed. Exact mid-edge wedge G5: 0<kn<=.001, 0<=ksx<=295000 kn, with localization/longitudinal margins divided by n >.18268796690/.01163995694. Contact-free rectangle G4: kn<=.001, ksx<=1000, spectral/contact margins >.00037378256/.00120406341. Exact elementary footprint integration with 256 longitudinal harmonics and analytic matrix tails gives positive score margins >.00000374414 at (5,70), target .166261422, kn=.001, ksx=416, and >.00032732480 at (410,0), target .4905, kn=100000, ksx=500000. Exact complementary membrane compliance upper bound at (410,0) is 5298329213/77414400000000. Polynomial Bernstein signs for the three intervals in G13 pass with maxima below -2.24867005e-7, -1.26932967e-6, -1.28676920e-6. The earlier Stage 12 and 13 interval premises must be reproduced separately. Lower precision exploratory polynomial tests failed at the ends; final 85-digit root-bracket and 24-mode common trial passed. No global active-contact solution, exact double-hard coordinates, calibrated physical values or FEM/experiment claimed.

## Stage 15 — Weak global transition jump and stronger coupled stress witness

Executed equivalent standalone interval routines locally with mpmath.iv at 60 digits and 1024 longitudinal harmonics. The bending coefficient intervals at x=500 and x=5 are respectively [.05994571867,1.02248532386] and [19.47537993078,19.47912534818]. Using the safe H1 Poisson factor .91 gives midpoint lower bound >33.33 and corner upper bound <22.773; thus strict separation persists after correcting the initially explored factor-free resultant estimate. At .49070 MPa, (410,0), n=100000 and ksx=500000, the score margin is enclosed in [.00008025608,.00008911246] using the Stage 14 complementary upper compliance. The deposited script reuses Stage 14 routines at 85 digits and includes the safe bound. The exact small-stiffness jump theorem follows from the uniform price expansion, not from the floating-point exploration. No explicit positive n endpoint for this theorem, exact new x coordinate, hard global optimizer, FEM or experimental validation is claimed.

## Stage 16 — Hinge-side localization and eventual corner

Executed equivalent local mpmath.iv code at 55 digits, N=256 bending harmonics and J=64 residual membrane modes, with independently verified free root signs. All assertions passed. The cell lower bounds on [5,215], [215,230], [230,350], [350,650], [650,750], [750,995] exceed 19.43505, 22.83221, 22.82011, 23.42779, 47.18717, 45.92967 respectively. With the previous H9 upper witness at 5, these prove 19.4<B_min<22.773 and all departure minimizers x<215. The exact rational reflection comparison gives M_spread(215)<.000091884 and M_L(785)>.000128949. The explicit corner threshold upper comparison is enclosed in [73551.6584,73551.6598], hence below 100000. Deposited script reuses the identical Stage 14 integrated transverse kernel and equivalent local arithmetic. No exact jump x, finite numerical n cutoff, double-hard optimum, full contact solution or physical calibration was obtained. The H9 witness is a previous premise, not rerun by this script.

## Stage 17 — Interior first jump and crossing the normal ceiling

Executed equivalent separate local checks: exact rational Airy trial energies <1.174 at (20,70) and <3.555 at (410,0), 55-digit interval 512-mode B(20) upper comparison [20.26946442945,20.26951296648] and [5,8] cell lower >20.31379549, 256-mode [110,125], [125,150], [150,215] lower bounds >20.41099939,20.55132254,20.77833000. At sigma=.500 MPa the corrected full complement score comparison at (410,0), n=100000, ksx=500000, with 256 harmonics and M<=.0000266625 gives margin [0.00930784607914,0.01044330746907]. Common carrier strip upper at x_a=467 is <.499805617440507. The combined deposited script reuses the Stage 16 kernel and was not rerun end-to-end. Earlier 256-mode weak witness too loose; final 512-mode check used. An exploratory center profile factor was corrected before the final hard witness. J6 analytical bound not interval-tested or used. No exact interior jump or hard maximizing coordinate, full contact computation, FE buckling or physical validation claimed. Previous Stage 16 and Stage 14 exclusions are premises.

## Stage 18 — Cellwise two-component membrane and above-ceiling placement

Equivalent local scripts executed with exact rational primal energy and 55-digit interval Green/curvature bounds, 512 bending modes. In [8,14] at .25 mm cells, all cells in [8,13] passed >20.30; three cells beginning 13.25,13.5,13.75 did not pass. The first broader run timed out on the far interval, which was not counted. A separate complete [70,110] run with 1 mm cells passed, minimum lower comparison >20.43394. Combined with Stage 17 exclusions and B(20)<20.30, this proves the strict first-jump interval (13,70) mm. At .503 MPa, (410,0), n=100000, ksx=500000, 256 harmonics and the earlier J5 M upper, the full complement margin is [.00132019510195,.00244699316289] (outward display). Exact-profile interval two-harmonic trial signs for the five strips in K9 are negative. The combined deposited script was not rerun end-to-end; individual equivalent checks were run. No exact minimizing x, explicit small-n cutoff, full active contact solve, hard optimum, FE buckling or physical validation is claimed.

## Stage 19 — Joint Bernstein and coupled above-ceiling placement

Equivalent local scripts executed separately: exact rational Airy energy at (30,70) <1.479 (display 1.4789228475796965); 55-digit 512-mode upper comparison B(30) in [20.20850812084032,20.20855645605440]; all quarter-mm cells in [13,70] checked via joint L1, all lower comparisons >20.14, and all outside (18.75,43.25) pass >20.21. Initial proposed upper 20.185 failed and was not claimed. A complete independent 133-cell recheck [437,570] at .503 MPa with positive denominator and negative first diagonal or determinant of L6 passed. Deposited script combines equivalent individually executed parts; not run end-to-end after assembly. Prior K7 witness and previous strict exclusions are premises. L2 and L9 are analytical, not separately numerically verified. No unique jump coordinate or double-hard optimizer, explicit small-n cutoff, FE buckling or physical validation claimed.

## Stage 20 — Analytic stationary sites and hard placement

Equivalent local scripts executed separately: refined exact rational Airy energy at (30,70) <1.478747 (display 1.4787464575403813); 512-mode 55-digit upper comparison B(30) [20.20773908595769,20.20778742117177]; all 98 quarter-mm cells in [18.75,43.25] with refined 21384-coordinate primal space and quadratic Taylor/Bernstein lower comparison, minimum >20.1686 (display 20.168641507329472), all cells outside (21,39.75) >20.208. Airy energy at (325,0) <3 (display 2.986830300423253); 512-mode full complement margin at .523 MPa with M<=.0000225, n=100000, ksx=500000 in [.00531998570910,.00576475323224]. Uniform 64-mode residual lower >.53584355. Complete recheck of four strips [395,626], [380,659], [355,900], [339,900] for |y|>=0,30,50,60 passed. The exploratory y>=70 run timed out and is not included; extra gap-polynomial exploration did not exclude either entire residual longitudinal interval. Combined deposited script not rerun end-to-end. Earlier L4/G13 exclusions are premises. M1–M4 and M10–M14 are analytical results; no evaluated curvature/root isolation or full hard-contact stationarity computation, exact unique optimizer, numerical small-n cutoff or physical validation claimed.

## Stage 21 — Strict reflection selection and adaptive gap placement

Executed exact rational local Airy energy / degree-15 Bernstein checks in separate local runs, all ten transverse cells [0,5] through [45,50] passed for T-e_loc>1/2. A constant interior-coefficient trial on the first cell failed; endpoint interpolation used in the final proof. Independently reran 64-mode M8 residual lower check (>.53584355836118). At .58 MPa all 214 [626,840] unit roller cells passed with 40 common harmonics. At .523 MPa adaptive nonnegative degree-six Bernstein gap trials with weights rounded to 1e-7 passed [113,180] for y_a=0, [180,395] for y_a=69 (and redundant y_a=70), [180,230] and [325,395] for y_a=60. Proposed y_a=68 full cover failed in unit cells 272 through 280, and [180,250] at y_a=65 failed in cell 249; neither proposed extension is claimed. The scripts reproduce the locally executed routines but were not rerun from a fresh GitHub checkout. Earlier M7 stress witness and M9/G13 exclusions remain premises. N1–N2 are continuum arguments using the one-negative free interval; no general monotonicity of membrane compliance is claimed. No new weak jump root, exact hard optimizer, physical calibration or independent review obtained.


## Stages 42–43 — Uniform hard limit and pressure-free contact error

Run `python verification/hard_contact42_43_checks.py` with assertions enabled. Executed locally during the preparation of this update: 1380 rational checks (cutoff, matrix order, quadratic identity, quotient, synthetic cone projection), 999 floating-point cap geometry checks, and safe constant comparisons. The checks do not validate the general continuum response, contact boundary or physical optimal coordinates. The historical suite was not rerun. See [Stage 42](../docs/42_UNIFORM_HARD_LIMIT.md) and [Stage 43](../docs/43_ALL_MODE_CONTACT_ERROR.md).


## Stage 44 — Unconditional nodal contact error

Run `python verification/nodal44_checks.py` with assertions enabled. Executed locally during preparation: 5083 exact rational checks (reflected kernel positivity, exact mass, bending factor, threshold algebra). These verify components of the proof and do not compute any new continuum eigenvalue or physical optimal coordinate. See [Stage 44](../docs/44_NODAL_CONTACT_ERROR.md).


## Stages 45–47 — Direct integrals, thickness contrast and stiffness dual

Run `python verification/one_bolt_45_47_checks.py` with assertions enabled. Executed locally during preparation: [189, 144, 121] exact rational checks for synthetic distance/slope identities, reduced scalar pencil error, and the two-mode budget certificate, respectively (454 total). These tests do not solve the continuum plate series or evaluate a new physical optimizer. The historical suite was not rerun. See [Stage 45](../docs/45_DIRECT_INTEGRAL_RECONSTRUCTION.md), [Stage 46](../docs/46_RIGID_BACKING_LIMIT.md), [Stage 47](../docs/47_JOINT_STIFFNESS_DUAL.md).


## Stages 48–50 — Cylinder rigidity, site forces and hard-normal selection

Run `python verification/slit48_checks.py` (SymPy required). Executed locally during preparation: 39 symbolic checks passed, covering the factored cylinder operator, energy dissipation for Fourier/polynomial test modes, slit translation flux angular integral, and scalar cell opening optimization. These checks do not prove the assumed scale bound, validate a physical continuum critical field, or test all analytic assertions of Stage 50. The historical suite was not rerun. See [Stage 48](../docs/48_LOG_CYLINDER_RIGIDITY.md), [Stage 49](../docs/49_SPLIT_SITE_FORCE.md), [Stage 50](../docs/50_HARD_NORMAL_MODE_SELECTION.md).


## Stages 50–51 — Synthetic two-sign cone and pressure coefficient

Run `python verification/force50_checks.py` (SymPy required). Executed locally during preparation: 75 exact synthetic/rational and symbolic checks passed, including finite-section penalty deficits for two critical carrier signs, the maximum-force selection, slit-cell flux coefficient and normalized shell pressure. These are finite test cases and coefficient identities, not an independent proof of regular variation or a continuum contact calculation. See [Stage 51](../docs/51_PRESSURE_REGULAR_VARIATION.md).


## Stages 52–53 — Scalar force dual and physical shear slit transfer

Run `python verification/one_bolt_52_53_checks.py` (SymPy required). Executed locally during preparation: 81 exact rational and symbolic checks passed. These test a scalar force dual and target threshold, an abstract curved-cone counterexample, and the exact cell stress and contact-release coefficients. They do not compute a new continuum plate solution, prove the slit hypothesis, or replace independent review of the analytic proofs. Historical tests were not rerun.


## Stages 73–76

Run `python verification/one_bolt_73_76_checks.py` (SymPy required). The algebraic checks exercise the exact clamped-disk Fourier sum, generating-function coefficients, Euclidean support identity, synthetic mode switching and quadratic tie optimization, and the force square completion. The local execution returned 89 algebraic test cases passed (zero-vector support cases are included); the evaluated coefficient was 0.5646418531721606. An initial direct symbolic integral did not simplify correctly; the final script checks an explicit primitive and its endpoint limit. These are not numerical continuum plate solves, proof of the branch hypotheses, or independent verification of the full analytic arguments. Historical tests were not rerun.


## Stages 77–79

Run `python verification/one_bolt_77_79_checks.py` (SymPy and mpmath). Executed locally during preparation: 41 exact algebraic/rational cases passed, including certified root signs and 32 rational bisections, the two-point dual norm, force square completion, and kernel expression. The final positivity assertion on the length-bound denominator and 60-digit numerical evaluation were also executed. The root bracket is certified by rational bounds; printed decimal coefficient evaluations are not outward-rounded intervals. These tests are not a physical continuum solve, independent proof review, or evidence that the full exterior cell is a ray. Historical tests were not rerun.


## Stages 83–86

Run `python verification/one_bolt_83_86_checks.py` (SymPy). The scalar identities and 16 exact rational penalty cases were executed locally successfully. Checks include the active secular kernel and dark kernel, the anomalous power and exact trial root, the relative comparison square, and the piecewise-power disk witness traces, cross work and energy. The new lower witness evaluates to 0.567283187786351997. These are not a physical continuum solve, independent proof review, or evidence that the abstract anomalous exponents occur in the plates. Historical tests were not rerun.


## Stages 87–89

Run `python verification/one_bolt_87_89_checks.py` (SymPy and mpmath). The corresponding local execution passed eight symbolic assertions/groups and 12 exact rational transformation cases and evaluated the hinged-clamped root and ceiling ratio at 35 digits. The symbolic checks include the three-sine identity, beam ODE and traces, Fourier tail integrals and rigidity identity; the rational cases test the common/relative energy transformation. The tests do not solve the continuum plate, perform quantifier elimination for a physical reference, independently review the analytic proofs or establish the isolated-zero hypothesis. Historical tests were not rerun.


## Stages 90–92

Run `python verification/one_bolt_90_92_checks.py` (SymPy and mpmath). The corresponding local execution passed 51 symbolic/rational cases: the exact effective-shear loss, the normal force square completion, parity identities, 36 weighted quotient cases, nine joint-versus-separate maximum examples and two exact reference inequalities. The illustrative width threshold was evaluated at 35 digits. The cases are not a physical continuum solve, independent proof review, or evidence that every unequal plate satisfies the signed-disk condition. Historical tests were not rerun.


## Stages 93–95

Run `python verification/one_bolt_93_95_checks.py` (SymPy, standard-library Fraction and isqrt). The corresponding local execution passed the symbolic secular determinant, positive complement, singular Schur completion, clamped traces and Euler-root identities, seven exact negative-index examples and rational interval checks of the new exterior witness coefficients and combined lower expression. The exact interval test proves that expression lies strictly between 0.6374755 and 0.6374756. Printed float pairs are approximate display only; Fraction bounds drive the assertions. The tests do not solve the continuum plates or establish the finite-contact geometry and end-opening margin for arbitrary inputs, nor independently review the proofs. Historical tests were not rerun.


## Stages 96–98

Run `python verification/one_bolt_96_98_checks.py` (SymPy and mpmath). The corresponding local execution passed 16 symbolic identities (free-edge Fourier ODE, moment and shear traces, centered-difference coefficient, two end-weight limits, ten Bernstein identities), and evaluated the fixed circle-probe upper expression at 65-digit working precision. The budget has the independent exact proof in Stage 98; its displayed decimal and the upper decimal are not outward-rounded intervals. These tests are algebraic checks, not a continuum plate solve, proof of global end regularity, or independent review of the analytic theorems. Historical tests were not rerun.


## Stages 123–125

Run `python verification/one_bolt_123_125.py` (SymPy, Fraction). Local execution passed 86 checks (five symbolic identities and 81 rational square-completion cases). They check the ratio 3, outer profile coefficient, interval quadratic and missing-opening band algebra, not the continuum projection, the earlier classification theorems, the existence of a zero-flux obstruction, or independent proof review. Historical tests were not rerun. The general degenerate zero-flux uniqueness remains open.


## Stages 126–128

Run `python verification/one_bolt_126_128.py` (SymPy and Fraction). Local execution passed 63 symbolic/rational identities: first harmonic Laplacian and logarithmic energy identities, capacity coefficient, target transfer, reciprocal derivative and load ratios, and outer paraboloid. These are algebraic checks, not independent review of the pressure-tightness or hard-pin classification theorems, a numerical continuum solve, or proof of general inverse uniqueness. Historical tests were not rerun. Stage 125 wording was clarified to require the connected subset to be contained in the indicated small neighborhood.


## Stages 129–131

Run `python verification/one_bolt_129_131.py` (SymPy, Fraction). Local execution passed 88 checks: seven symbolic identities and 81 rational parabola-completion cases. These check the algebra of the flux/radius coefficients, the force envelope and energy transfer, not independent review of the earlier classification and localization theorems, a numerical continuum solve, or proof of general inverse uniqueness. Historical tests were not rerun.


## Stages 132–134

Run `python verification/one_bolt_132_134.py` (SymPy, Fraction). Local execution passed 87 symbolic/rational checks: six symbolic identities for the radial kernel, dilation, radial double zero, tail exponent and exact spring scaling, and 81 rational probability moment identities. The displayed decimal tail exponent is illustrative; the exact expression is in Stage 133. These checks are algebraic, not a continuum plate solve, independent verification of the earlier classification and tightness results, or proof of universal inverse uniqueness. Historical tests were not rerun.


## Stages 135–137

Run `python verification/one_bolt_135_137.py` (SymPy, Fraction). Local execution passed 87 symbolic/rational checks: six symbolic identities and 81 bilinear mass/mean preservation checks. These are algebraic checks, not a numerical continuum solve, independent verification of prior classification theorems, proof of general inverse uniqueness, or an evaluation of the canonical cell moments. Historical tests were not rerun.


## Stages 138–140

Run `python verification/one_bolt_138_140.py` (SymPy, Fraction). Local execution passed 89 checks: eight symbolic identities and 81 exact deviatoric-matrix shift checks. These check the logarithmic-square obstruction coefficient, the kernel Hessian, spring scale, mass renormalization and curvature identities; they are not a continuum solve, independent verification of previous classification results, or proof of general inverse uniqueness. Historical tests were not rerun.


## Stages 141–143

Run `python verification/one_bolt_141_143.py` with SymPy. Local execution passed 13 symbolic checks and 275 exact scalar tangent checks. These cover the compensated gradient and virial cancellations, Gaussian finite part, convexity, tail calculus, spring scaling and axial condensation. They do not prove the compactness, symmetry or inverse-limit arguments. Earlier suites were not rerun.


## Stages 144–146

Run `python verification/one_bolt_144_146.py` with SymPy. The 20 exact checks cover the compensated kernel, cylinder dissipation on an angular mode, the one- and two-ray boundary determinants, slit jump, translation flux, annular mass, Stage 11 normalization and both bolt slope factors. The three preceding suites covering Stages 135–143 were also rerun with 464 checks passing. These checks verify algebra and constants. They do not independently verify compactness, continuum pressure convergence or optimality of any numerical site.


## Stages 147–150

Run `python verification/one_bolt_147_150.py` with SymPy. All 27 symbolic checks passed locally, covering slit boundary conditions, the linearized flux, transverse trace exponents, normalization, the repair expansion and contact scaling. The 20 checks of Stages 144–146 also passed on rerun. These tests do not certify the analytic compactness and uniqueness arguments or replace a physical validation.


## Stages 151–154

Run `python verification/one_bolt_151_154.py` with SymPy. Local execution passed 23 symbolic identities and 600 rational ray cases. The checks cover the two scalings, slit coefficient, fixed-load derivative, optimal scale, square completion, endpoint comparisons and the positive-ray elimination. The five preceding suites for Stages 135–150 also passed on rerun (511 checks). These checks concern the algebra. They do not prove compactness, convergence of the full contact fields or automatic satisfaction of the inverse criteria.


## Stages 155–157

Run `python verification/one_bolt_155_157.py` with SymPy. The 20 exact checks cover flux scaling, the moving response, dual completion of the square, both cutoff minima, endpoint force powers and energy factors. They do not verify the continuum compactness estimates or establish realization of exceptional sources.

## Stages 158–160

Run `python verification/one_bolt_158_160.py` with SymPy. The local run passed 13 identities, 100 exact polygon segments and 950 synthetic joint selection and secant cases including 454 ties. The five suites for Stages 141–157 also passed. These tests check algebra and selection on prescribed data. They do not establish continuum estimates or exhibit an exceptional rectangular plate.

## Stages 161–165

Run `python verification/one_bolt_161_165.py` with SymPy. The local run passed 15 symbolic identities, 583 exact load cases, 1,008 rank-one pressure curvature cases and three exponent checks. The three preceding suites for Stages 151–160 also passed. The tests cover cutoff energy, the sharp tilt price and release, the dual load floor, scale matching, the singular matrix price and error exponents. They do not verify continuum regularity, establish global applicability of a test or produce a plate counterexample.

## Stages 166–171

Run `python verification/multi_bolt_166_171.py` with SymPy. The exact checks compare the condensed and unreduced systems for 50 synthetic shear arrays of one to five bolts, with finite and hard shear, including the two-bolt Schur formula. They also cover 15 identities (transverse reconstruction, composite rigidity, work, signed tents, rigid means and chord expansion), 9,720 allocation cases against direct determinant maximization, and 125 sufficient count thresholds. These are algebraic checks. No structural simulation or assumed plate geometry supplies the count. The complete polynomial quantifier and limit hierarchy is an analytical construction, not an implemented design optimizer.

## Stages 172–177

Run `python verification/stiffness_172_177.py` with SymPy. The local run passed 45 symbolic checks, 2,205 exact mixed-direction tests and 1,944 exact finite-field target tests. These include the annular biharmonic equation and four traces, direct radial bending energy, membrane Navier equations and integrated traction, series laws, pair pricing and tolerance conversion. The Stage 166–171 suite also passed on rerun. The tests check the algebra of the stated idealizations. They do not identify physical hole bearing or verify the earlier continuum asymptotic theorems independently.

## Stages 178–183

Run `python verification/design_map_178_183.py` with SymPy. The local run passed 17 symbolic identities, 792 exact polynomial root classifications, 217 piecewise-affine interaction boxes and 400 two-site allocation checks. The boxes use integration of one-sided slopes at rational breakpoints. The tests verify algebra and reduced examples, not physical experiments or new continuum eigenvalues.

Run `python verification/energy_map_179.py` to redraw the analytical energy diagram from (179.4) using only the Python standard library. Its lines sample the explicit boundary functions for display. No fitted data enter the formulas.

Run `python verification/build_design_manuscript.py` with Pandoc on PATH, or pass the path to the Pandoc executable as the first argument. The local build used Pandoc 3.9. It collects the main Markdown manuscript and Appendices A–F, embeds the diagram and renders equations as native MathML. Save the HTML file locally and open in a modern browser. The manuscript, equations, diagram and appendices can be read offline; external references and links to earlier stages require a connection.
