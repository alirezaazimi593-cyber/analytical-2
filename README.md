# Analytical-2 — Unilateral buckling of overlapping plates

The main model uses two coincident rectangular plates of equal plan dimensions and potentially unequal thickness, under longitudinal compression, simply supported transverse ends (hinge/roller in plane) and free longitudinal edges.

The work retains the full plate fields, frictionless unilateral contact and strictly interior discrete connectors. It uses classical linear Kirchhoff–Love buckling with prescribed common axial stress, not a postbuckling or ultimate-strength model.

## Worked example with one to four fasteners

[گزارش فارسی](docs/286_FA.md) · [1000 by 500 mm plates with 2 and 3 mm thicknesses](docs/286_LAYOUTS.md) · [Interval checks](verification/example_286.py)

For the assumed springs and original supports the four listed layouts are within 0.75%, 0.45%, 0.33% and 0.29% of their respective global optima in first buckling stress. A single central fastener suffices for 99% of the best stress across these four counts.

## Joint normal and shear stiffness limits

[گزارش فارسی](docs/JOINT_LIMITS_FA.md) · [Standalone proofs 280–285](https://github.com/alirezaazimi593-cyber/analytical-2/raw/refs/heads/main/docs/JOINT_LIMITS_280_285.html) · [Exact algebra checks](verification/joint_280_285.py)

- [280 — Hard patch](docs/280_HARD_PATCH.md) and [281 — Joint limits](docs/281_JOINT_PHASES.md) show that for every prescribed positive pair of shear ratios, linked supports can give distinct saturation endpoints even when all three stiffnesses grow together and both rigid shear reactions are nonzero.
- [282 — Conventional supports](docs/282_END_SUPPORTS.md) gives a convergent common-mode expansion for equal thickness and the exact sector rule. [283 — Two-sided tests](docs/283_BLOCK_LIMITS.md) covers arbitrary thickness ratios, optimized layouts and the useful stiffness threshold. Universal endpoint equality for the conventional supports remains unresolved.
- [284 — Scalar slope criterion](docs/284_GENERAL_RAYS.md) treats all positive hardware ratios on general supported domains. [285 — Finite stiffness increments](docs/285_INCREMENT_TEST.md) tests higher coefficients without computing the rigid stress.

## Saturation coefficients need not converge

[راهنمای فارسی](docs/PLATE_COUNTEREXAMPLES_FA.md) · [Standalone proofs 274–279](https://github.com/alirezaazimi593-cyber/analytical-2/raw/refs/heads/main/docs/COUNTEREXAMPLES_274_279.html) · [Exact algebra checks](verification/limits_274_279.py)

[274 — Supported plates](docs/274_TRACE_PLATES.md), [275 — Gap construction](docs/275_GAP_CONSTRUCTION.md) and [276 — Interior correction](docs/276_PIN_REPAIR.md) realize two counterexamples with linked boundary traces, one normal spring and two active positive fixed shear springs. [277](docs/277_FIRST_COUNTEREXAMPLE.md) gives distinct first endpoints with a finite pin force. [278](docs/278_SECOND_COUNTEREXAMPLE.md) gives distinct second endpoints even with quadratic growth and a unique first coefficient. [279](docs/279_LIMIT_MAP.md) characterizes convergence in these families. These negative answers concern universal claims under Stage 210 supports. The manuscript's conventional end conditions remain a separate question.

## Singular normal release and independent shear rates

[راهنمای فارسی](docs/SINGULAR_ARRAY_FA.md) · [Standalone proofs 266–273](https://github.com/alirezaazimi593-cyber/analytical-2/raw/refs/heads/main/docs/SINGULAR_RESULTS_266_273.html) · [Exact algebra checks](verification/singular_266_273.py)

- [266 — Local flux](docs/266_LOCAL_FLUX.md) and [267 — Joint array law](docs/267_ARRAY_SLIT_LAW.md) extend the single-point slit comparison to finitely many separated interior pins on general supported overlaps. The leading scale is the largest square root of normal compliance or shear compliance in fixed units.
- [268 — Optimal expenditure](docs/268_SINGULAR_BUDGET.md) and [269 — Moving arrays](docs/269_SINGULAR_POSITION.md) treat positive singular coefficients, with separate shear purchase and placement conclusions. Vanishing singular coefficients require a finer scale.
- [270 — Rough pressure supports](docs/270_ROUGH_SUPPORT.md), [271 — Dual pressure tests](docs/271_PRESSURE_DUAL.md), [272 — Second-order endpoints](docs/272_SECOND_ENVELOPES.md) and [273 — Extra null directions](docs/273_DEGENERATE_CHART.md) give approximation and comparison tests. See 278 for failure of universal coincidence under linked supports.

## Contact at fasteners and extra zero directions

[راهنمای فارسی](docs/CONTACT_AT_PINS_FA.md) · [Independent proofs 258–265](https://github.com/alirezaazimi593-cyber/analytical-2/raw/refs/heads/main/docs/CONTACT_RESULTS_258_265.html) · [Exact algebra checks](verification/contact_258_265.py)

- [258 — Contact reaching a pin](docs/258_PIN_CONTACT.md), [259 — Arc junctions and area contact](docs/259_JUNCTION_COST.md) and [260 — Force and budget consequences](docs/260_ATTACHED_RELEASE.md) extend the contact calculation to pins on the pressure support under explicit hypotheses.
- [261 — Moving pressure](docs/261_MOVING_PRESSURE.md), [262 — Families of hard modes](docs/262_MODE_FAMILIES.md) and [263 — Further zero directions](docs/263_NULL_DIRECTIONS.md) give a moving-mode bound, a second coefficient for regular families and a separate test for additional zero directions.
- [264 — Radial endpoints](docs/264_RAY_TEST.md) and [265 — Second coefficient test](docs/265_SECOND_TEST.md) separate upper endpoints from full limits. These criteria do not establish an unconditional normal-force law at every singular pin.

## Contact, relocation and the second stiffness coefficient

[راهنمای فارسی](docs/SECOND_ORDER_PLACEMENT_FA.md) · [Standalone proofs 249–257](https://github.com/alirezaazimi593-cyber/analytical-2/raw/refs/heads/main/docs/PLACEMENT_RESULTS_249_257.html) · [Exact checks](verification/placement_249_257.py)

- [249 — Line and area contact](docs/249_CONTACT_COST.md), [250 — Second layout derivatives](docs/250_SECOND_TRANSPORT.md) and [251 — Joint stress expansion](docs/251_LOCAL_EXPANSION.md) give a local linear solve for the relaxed quadratic coefficient under explicit contact and stability hypotheses.
- [252 — Quadratic and mixed placement losses](docs/252_QUADRATIC_PLACEMENT.md) and [253 — Purchases at ties](docs/253_BALANCED_BUDGET.md) treat moving optima beyond linear loss. [254 — Flat optima](docs/254_FLAT_PLACEMENT.md) gives a separate comparison without a placement exponent. [255 — General endpoints](docs/255_GENERAL_ENDPOINTS.md) tests arbitrary decay powers and target prices without assuming a unique normal coefficient.
- [256 — Second coefficient and drift](docs/256_SECOND_COEFFICIENT.md) gives the leading correction to a smooth rigid optimum. [257 — Zero-reaction components](docs/257_INACTIVE_PURCHASES.md) determines the finite expenditure problem for those components under the single-mode assumptions. The universal normal-force law at exceptional contact is still open.

## Optimal locations, row changes and joint purchases

[راهنمای فارسی مکان‌یابی](docs/OPTIMAL_PLACEMENT_FA.md) · [Download separate proof collection](https://github.com/alirezaazimi593-cyber/analytical-2/raw/refs/heads/main/docs/PLACEMENT_RESULTS_241_248.html) · [Exact checks](verification/placement_241_248.py)

- [241 — Uniform transport through rigid stiffness](docs/241_UNIFORM_TRANSPORT.md), [242 — Coordinate and count formulas](docs/242_COORDINATE_FORMULA.md) and [243 — Rows, symmetry and relocation](docs/243_ROW_AND_SYMMETRY.md) apply to general supported overlaps under the stated clearance and reading assumptions.
- [244 — Persistence at positive stiffness](docs/244_PERSISTENT_SITES.md), [245 — A unique two-site row transition](docs/245_TWO_SITE_SWITCH.md) and [246 — Exact regular and irregular trains](docs/246_EXACT_TRAINS.md) give explicit parameter regions. The examples distinguish when adding a bolt preserves the old optimum and when moving it is compulsory.
- [247 — Leading position correction](docs/247_MOVING_OPTIMUM.md) and [248 — Joint placement and budget](docs/248_JOINT_LOCATION_BUDGET.md) balance mode forces and position derivatives at sharp rigid optima. The finite target-cost test in 248 does not require the sharpness assumption.

## Independent normal and shear stiffnesses on general overlaps

[راهنمای فارسی](docs/ARRAY_INVERSE_FA.md) · [Article §6.8](docs/STIFFNESS_SATURATION.md) · [Offline proofs](docs/STIFFNESS_SATURATION.html) · [Exact checks](verification/analytical_236_240.py)

[236 — Individual reactions](docs/236_ARRAY_REACTIONS.md) and [237 — Second variation along tied modes](docs/237_MOVING_GROWTH.md) lead to [238 — Independent rates, saturation and budget](docs/238_ARRAY_INVERSE.md). The result allows partial overlaps and arbitrary ratios of normal and shear compliances under the stated growth condition. [240 — Exact comparison](docs/240_ALL_RATIO_TEST.md) gives a necessary and sufficient test without that condition. For the analytic single-pin branch, [239 — Second-order resonance](docs/239_RESONANCE_TEST.md) gives an additional exclusion at zero reaction. The universal force law remains open.

## Moving contact curves and the single-pin inverse limit

[راهنمای فارسی](docs/CONTACT_CURVE_FA.md) · [Manuscript §6.7](docs/STIFFNESS_SATURATION.md) · [Symbolic checks](verification/analytical_229_235.py)

For smooth closed pressure curves away from shear patch edges, the [change of coordinates](docs/229_CONTACT_COORDINATES.md) and [local inversion](docs/230_CURVE_INVERSION.md) yield a [force threshold](docs/231_CURVE_INVERSE.md) at positive reaction. At zero reaction with positive curvature, [stationary reduction](docs/232_ZERO_SIGN.md) settles the case of at most one extra null direction. Any remaining failure under these analytic assumptions requires [logarithmic matching](docs/233_LOG_RESONANCE.md), [tilt alignment](docs/234_TILT_DIRECTION.md) and a [two-sided scale bound](docs/235_CORE_WINDOW.md). The general single-pin coefficient remains open.

## Normal and shear inverse limits and optimal spending

[راهنمای فارسی](docs/INVERSE_BUDGET_FA.md) · [Article](docs/STIFFNESS_SATURATION.md) · [Download offline proofs](https://github.com/alirezaazimi593-cyber/analytical-2/raw/refs/heads/main/docs/STIFFNESS_SATURATION.html) · [Exact checks](verification/analytical_222_228.py)

- [222 — Sharp transport](docs/222_SHARP_TRANSPORT.md) and [223 — Matched-scale drop](docs/223_QUADRATIC_PROFILE.md) relate a zero-reaction pin to displaced hard stresses. The matched-scale formula requires the specified local profiles.
- [224 — Fixed-center shear sensitivity](docs/224_FIXED_SITE_SHEAR.md) and [225 — Finite spectral probes](docs/225_FINITE_PROBES.md) provide sufficient uniqueness tests. The unconditional normal inverse conjecture at exceptional physical pins remains open.
- [226 — Exact shear release](docs/226_SHEAR_INVERSE.md), [227 — Joint normal and shear peaks](docs/227_INVERSE_ALLOCATION.md) and [228 — Adaptive budget](docs/228_ADAPTIVE_BUDGET.md) cover general supported overlaps. The shear-only coefficient exists for every fixed normal restraint under the row hypotheses. The joint formulas keep both contributions attached to the same mode.

## Stationary hard pins and optimal design on partial overlaps

[راهنمای فارسی](docs/INVERSE_AND_GENERAL_BOND_FA.md) · [Updated article](docs/STIFFNESS_SATURATION.md) · [Offline proofs](docs/STIFFNESS_SATURATION.html) · [Exact checks](verification/analytical_216_221.py)

- [216 — Vanishing transport cost at zero reaction](docs/216_ZERO_REACTION_TRANSPORT.md) and [217 — Density and holes in stationary pin positions](docs/217_STATIONARY_PINS.md) prove inverse uniqueness under a flat lower support of the displaced hard stress. The almost-everywhere result holds on the stationary set for a fixed shear patch. Exceptional prescribed pins remain a separate question.
- [218 — General bond and count tests](docs/218_GENERAL_BOND_TEST.md) uses common load directions with a uniform observation error. [219 — Partial-overlap density limit](docs/219_GENERAL_DENSITY.md) and [220 — Component necessity and a periodic counterexample](docs/220_COMPONENT_TESTS.md) extend the dense-limit analysis under explicit support and activity hypotheses.
- [221 — Dual threshold and optimal density](docs/221_OPTIMALITY_CERTIFICATE.md) gives an active-mode criterion, a spatial error bound and the least limiting normal scale at a given target.

## General overlaps, stiffness thresholds and the dense limit

[راهنمای فارسی نتایج جدید](docs/GENERAL_LIMIT_FA.md) · [Manuscript](docs/STIFFNESS_SATURATION.md) · [Offline proofs](docs/STIFFNESS_SATURATION.html) · [Symbolic checks](verification/analytical_210_215.py)

| Question | Analytical result |
|---|---|
| How can the actual overlap enter the solution? | [210 — General supported domains and contact](docs/210_GENERAL_DOMAIN.md) |
| Which combinations of normal and shear stiffness meet a target? | [211 — Work envelope, forces and inverse limits](docs/211_SATURATION_PROFILE.md) |
| Why can rigid fasteners fail in the dense limit? | [212 — Two-sided logarithmic footprint criterion](docs/212_SHRINKING_PATCHES.md) |
| How many sites are needed and when can a changing cap suffice? | [213 — First success and optimal count limits](docs/213_COUNT_CERTIFICATES.md) |
| Can finite total normal stiffness suffice at equal thickness? | [214 — Limiting distribution and linear programs](docs/214_EQUAL_OPTIMAL_DENSITY.md) |
| Where does cooperative gain first change sign? | [215 — Weak transverse restraint and the first reversal](docs/215_COOPERATION_BOUNDARY.md) |

Stage 210 permits partial overlaps with the specified extension and support assumptions. The sharp dense-limit criteria use the rectangular bonded lift. Stage 215 gives a local asymptotic switch under explicit sign conditions. Stage 211 tests inverse uniqueness for given data. Universal uniqueness in the singular zero-flux case remains unproved. Earlier entries below describe the status at their respective stages.


## Layout decisions with overlapping stress brackets

[راهنمای فارسی](docs/OVERLAP_FA.md) · [206 — Root-free spectral separation](docs/206_ROOT_FREE_GAP.md) · [207 — Shared-field comparisons](docs/207_SHARED_WORK.md) · [208 — Two overlapping cases](docs/208_OVERLAP_REGIONS.md) · [209 — Exact count switches in a certified region](docs/209_PACKING_SWITCH.md) · [Checks](verification/overlap206_209.py)

Direct work differences can separate competitors whose individual brackets overlap. A sufficient condition at each count cap makes the packing thresholds exact winning-count boundaries. The tests can still be inconclusive outside these regions.

## Unequal sheets: finite placement exclusions and limits of nonlinear formulas

[راهنمای فارسی ورق‌های نامساوی](docs/UNEQUAL_SWITCH_FA.md) · [203 — Growth and plateau entry](docs/203_UNEQUAL_ARRAYS.md) · [204 — Finite comparison of positive-gain competitors](docs/204_FINITE_PAIR_EXCLUSION.md) · [205 — Nonlinear formulas with poles and cancellations](docs/205_PAINLEVE_SWITCH.md)

A direct inequality excludes entire competing layout families when its stress bounds separate. A rational example certifies a winning count over a range of positive normal and shear stiffnesses. Overlapping bounds remain inconclusive. The nonlinear obstruction is for the specified function class only.

## Nonlinear special functions and final optimal layouts

[راهنمای فارسی نتایج](docs/ARRAY_PLATEAU_FA.md) · [201 — Nonlinear tower obstruction including Painlevé I](docs/201_NONLINEAR_TOWER.md) · [202 — Entry thresholds for equal-sheet arrays](docs/202_ARRAY_PLATEAU.md)

For equal sheets and fixed shear the final plateau admits a nested optimal set and a conditional matrix threshold at any count. A separate differential argument extends the width obstruction to certain nonlinear calls, subject to regular specialization for the switch outputs. General bounded-call evaluation remains open.

## Four switch outputs and a finite zero-gain test

[راهنمای فارسی حدود محاسبهٔ متناهی](docs/FOUR_SWITCH_FA.md) · [199 — Width recovery from four switch families](docs/199_FOUR_SWITCH_OBSTRUCTION.md) · [200 — Exact activation and geometric winner tests](docs/200_EXACT_ACTIVATION.md)

A four-sample inverse transfers the width obstruction to explicit switching ratios under the differential and specialization hypotheses of Stages 67 and 69. A separate finite test classifies zero gain for any count with all channels active. General positive-gain comparisons remain open for bounded special-function evaluation.

## Scalar switch predicates without a contact projection

[راهنمای فارسی حذف عملگر تماس](docs/SCALAR_SWITCH_FA.md) · [196 — Strict stress certificate](docs/196_SCALAR_CONTACT.md) · [197 — Explicit scalar formula generator](docs/197_SCALAR_SWITCH.md) · [198 — Integer witnesses and hard shear repair](docs/198_INTEGER_WITNESS.md)

For fixed maximum count, exact winner and boundary predicates can be written with finitely many scalar quantifiers and no unknown fields. These formulas use unbounded arithmetic witnesses. Finite syntax does not imply bounded evaluation or a closed-form plate response.

## Operator switch test and limits of algebraic formulas

[راهنمای فارسی](docs/FINITE_SWITCH_FA.md) · [193 — Fixed-size operator test](docs/193_FINITE_OPERATOR_SWITCH.md) · [194 — Algebraic obstruction](docs/194_ALGEBRAIC_OBSTRUCTION.md) · [195 — Determinant sections](docs/195_DETERMINANT_SECTIONS.md)

A single coercive contact projection gives a sign test without a refinement sequence. The projection remains a continuum operation. A positive-stiffness one-bolt switch family rules out a universal semialgebraic formula in the physical inputs. This leaves open representations using more general transcendental functions.

## Explicit switch equations across stiffness and geometry

[راهنمای فارسی روابط مرزها](docs/SWITCH_FA.md) · [190 — Work coefficients](docs/190_WORK_CELLS.md) · [191 — Switch equations and interval endpoints](docs/191_SWITCH_FORMULAS.md) · [192 — Coordinate sets and active constraints](docs/192_LAYOUT_LABELS.md)

For each count from one to n, generate affine strict-winner certificates from two finite work lists. The exact direct boundary is a zero of two capped distances given by decreasing limits. Along a stiffness line the certificate endpoints are explicit ratios. The construction includes zero and hard rows and does not require a weak-spring approximation or a known critical mode.

## Dimensionless layout map and transition boundaries

[راهنمای فارسی نقشهٔ بی‌بعد و مرزهای تغییر آرایش](docs/ATLAS_FA.md) · [187 — Global map and stiffness sections](docs/187_DIMENSIONLESS_ATLAS.md) · [188 — Transition sets and stability regions](docs/188_TRANSITION_SETS.md) · [189 — Explicit weak-stiffness sections and error bands](docs/189_WEAK_PHASES.md)

For each count from one to n, distinguish packing loss, a switch of globally winning layouts, a change of active clearance constraints and a change of winning count. The general boundaries use ordered analytical limits. Explicit one-site and central-row formulas describe the leading weak-stiffness design, with a separate exclusion bound at positive stiffness.

## Optimal bolt locations from one to n

[راهنمای فارسی انتخاب مختصات و ترتیب نصب](docs/PLACEMENT_FA.md) · [184 — Independent and ordered layouts](docs/184_ORDERED_PLACEMENT.md) · [185 — Finite stiffness bounds and a strict placement conflict](docs/185_PLACEMENT_CONFLICT.md) · [186 — Site balance at pitch constraints and mode ties](docs/186_SITE_BALANCE.md)

Recover complete optimal coordinate sets under positive center setbacks and minimum pair spacing. If earlier bolts must stay fixed, a separate maximin ratio measures the cost of using one installation order. An analytical family shows that an optimal single site may block every second bolt and even exceed the best feasible pair in critical stress.

## Stiffness Saturation and Cooperative Effects of Discrete Fasteners in the Unilateral Buckling of Overlapping Thin Plates

[Analytical manuscript](docs/STIFFNESS_SATURATION.md) · [Download the offline manuscript with proofs](https://github.com/alirezaazimi593-cyber/analytical-2/raw/refs/heads/main/docs/STIFFNESS_SATURATION.html) · [راهنمای فارسی نقشهٔ طراحی](docs/DESIGN_MAP_FA.md) · [Analytical diagram](docs/energy_map_179.svg) · [Checks](verification/design_map_178_183.py)

The dimensionless map separates energy sharing, cooperative gain, the choice between adding and strengthening, and the remaining gap to a continuous bond. A single pair can change interaction sign at fixed sites as all stiffnesses scale together. The initial response to a divisible stiffness budget admits an optimum supported on at most two sites for unequal plates and three for equal plates. Finite target counts use the separate placement hierarchy.

[178 — Similarity](docs/178_SIMILARITY.md) · [179 — Energy crossovers](docs/179_ENERGY_MAP.md) · [180 — Sign reversal](docs/180_COOPERATION.md) · [181 — Interaction measures](docs/181_INTERACTION_MEASURE.md) · [182 — Weak investment](docs/182_SPARSE_DESIGN.md) · [183 — Design decisions](docs/183_DESIGN_MAP.md)

## Effective stiffness and the choice between upgrading and adding a bolt

[راهنمای فارسی سختی مؤثر پیچ](docs/STIFFNESS_FA.md) · [172 — Sheet ceilings](docs/172_SHEET_STIFFNESS.md) · [173 — Mixed directions](docs/173_MIXED_STIFFNESS.md) · [174 — Local region](docs/174_LOCAL_REGION.md) · [175 — Upgrade or add](docs/175_UPGRADE_OR_ADD.md) · [176 — Pair complementarity](docs/176_PAIR_COMPLEMENTARITY.md) · [177 — Two tolerances](docs/177_TWO_TOLERANCES.md) · [Checks](verification/stiffness_172_177.py)

در آزمایش تک‌جهته با سایر سختی‌های ثابت، برای رسیدن به ۹۵٪ سقف سختی مجموعه باید سختی خود پیچ ۱۹ برابر سختی معادل ورق‌ها باشد. این نسبت برای بار کمانش تضمین عمومی نمی‌دهد. مراحل ۱۷۲ تا ۱۷۷ سقف ایستا، پاسخ ترکیبی، تغییرشکل ناحیهٔ مهارشده، حداقل سختی برای تنش هدف و شرط برتری افزودن پیچ دوم را جداگانه تعیین می‌کنند. در یک خانوادهٔ واقعی از مدل ورق‌ها بازده افزودن پیچ دوم از بازده همان پیچ به‌تنهایی بیشتر است.

The static series test, the optional clamped attachment region and the full buckling model have different displacement references. Keep the shank and sheet compliances separate to avoid counting the same deformation twice.

## Two bolts, arbitrary arrays and continuous bonding

[راهنمای فارسی و فرمول کمترین تعداد](docs/MULTI_BOLT_FA.md) · [166 — Two bolts and arrays](docs/166_TWO_TO_MANY.md) · [167 — Perfect bond](docs/167_CONTINUOUS_BOND.md) · [168 — Minimum count and sites](docs/168_MINIMUM_COUNT.md) · [169 — Dense limit](docs/169_DENSE_LIMIT.md) · [170 — Sufficient count](docs/170_PAIR_CERTIFICATE.md) · [171 — Coupled lower bound](docs/171_COUNT_SCREEN.md) · [Checks](verification/multi_bolt_166_171.py)

در مدل حاضر هیچ تعداد متناهی پیچ با سطح برشی مستطیلی به تنش بحرانی اتصال کامل سرتاسری نمی‌رسد. مرحلهٔ ۱۶۸ کمترین تعداد برای هر تلرانس و نزدیک‌ترین حالت قابل دستیابی را با قیود فاصله از لبه و بین پیچ‌ها تعیین می‌کند. از دو پیچ به بعد، مجموع برش‌های عرضی صفر است و هر پیچ می‌تواند برش عرضی غیرصفر داشته باشد. برای اتصال پیوستهٔ الاستیک با سختی محدود در واحد سطح، معیار متفاوت بخش چهارم مرحلهٔ ۱۶۹ به کار می‌رود.

The array results use the full variational model and are independent of the outstanding one-bolt inverse asymptotic questions. The exact count is a function of the plate, hardware, clearances and tolerance. The sufficient grid and necessary screens are separate from the optimization over all feasible layouts.

## One-bolt status

[راهنمای فارسی](docs/ONE_BOLT_FA.md) · [165 — Curve contact](docs/165_CURVE_TILT.md) · [164 — Pressure curvature](docs/164_PRESSURE_CURVATURE.md) · [163 — Exterior growth](docs/163_EXTERIOR_GROWTH.md) · [162 — Inverse scales](docs/162_EXTERIOR_ENVELOPE.md) · [161 — Signed disk](docs/161_SIGNED_TILT.md) · [Checks](verification/one_bolt_161_165.py)

در شاخهٔ شار بیشینهٔ صفر، هزینهٔ اصلی بازگرداندن تماس نزدیک پیچ برای واکنش مثبت محاسبه شد. اگر همهٔ واکنش‌های صلب مثبت باشند، برابری نسبت ۱۶۲٫۱ با یک برای دست‌کم یک مود شرط لازم و کافی نامحدود شدن نیرو است. مرحلهٔ ۱۶۴ سهم فشار تماس را در کران پایین تغییرات مرتبهٔ دوم، بدون فرض همواری مرز تماس، مشخص می‌کند. مراحل ۱۶۳ و ۱۶۵ شرایط کافی دیگری برای همگرایی نیرو و ضریب معکوس می‌دهند. برقراری همیشگی این شرایط و حل بی‌قیدوشرط دو پرسش کرانداری و یکتایی برای تمام هندسه‌های مجاز هنوز اثبات نشده است.

[راهنمای فارسی](docs/ONE_BOLT_FA.md) · [Stage 160 — Joint forces and both inverse endpoints](docs/160_JOINT_GERM.md) · [Stage 159 — Hard stress profile](docs/159_HARD_PROFILE.md) · [Stage 158 — Logarithmic drop](docs/158_LOG_DROP.md) · [Checks](verification/one_bolt_158_160.py)

برای سختی نرمال متناهی، رابطهٔ ۱۶۰٫۱ تمام زوج‌های هم‌زمان نیروی نرمال و برشی را از یک مجموعهٔ مستقل از سختی نرمال استخراج می‌کند. رابطهٔ ۱۶۰٫۲ هر دو حد ضریب معکوس را از مرز مقعر یک مجموعهٔ دوبعدی به دست می‌دهد. رابطهٔ ۱۶۰٫۴ وجود حد یکتا را به مشتق‌پذیری اپی مرتبهٔ دوم تابع هزینهٔ بازشدگی مرتبط می‌کند. برای واکنش صلب مثبت مشترک، روابط ۱۵۸٫۵ و ۱۵۹٫۵ حد بالا و آزمون وجود حد متناهی را با تنش صلب نقاط مجاور بیان می‌کنند. اثبات کرانداری نیرو و یکتایی ضریب برای همهٔ هندسه‌های شاخهٔ شار صفر همچنان باز است.

[Stage 157 — Normal force and shear balance](docs/157_FORCE_TRANSITION.md) · [Stage 156 — Pinned cutoff](docs/156_PINNED_CUTOFF.md) · [Stage 155 — Moving loads](docs/155_MOVING_LOAD.md) · [Checks](verification/one_bolt_155_157.py)

در شاخهٔ شار بیشینهٔ صفر، مرحلهٔ ۱۵۵ بازشدگی را برای بار کمکی واگرا از میدان مقید تعیین می‌کند. مرحلهٔ ۱۵۶ نیاز به حل جداگانهٔ مسئلهٔ آستانه روی مخروط را در آزمون حد پایین برطرف می‌کند. مرحلهٔ ۱۵۷ برای دنباله‌های بحرانی با نیروی نامحدود، قانون گذار نیروی نرمال و شرط تعادل با سهم برشی را به دست می‌دهد. این نتایج برای ابعاد و ضخامت‌های دلخواه در مدل مستطیلی مخزن‌اند. وجود یا عدم وجود چنین دنباله‌هایی در کل خانواده و برابری همیشگی دو حد با مربع بیشترین واکنش مقید هنوز اثبات نشده است.

[Stage 154 — A single-load peak and placement test](docs/154_PEAK_PLACEMENT.md) · [Stage 153 — Lower inverse endpoint and scale matching](docs/153_INVERSE_SCALES.md) · [Stage 152 — Necessary and sufficient force bound](docs/152_FORCE_BOUND.md) · [Stage 151 — Hard-field response curves](docs/151_HARD_RESPONSE.md) · [Checks](verification/one_bolt_151_154.py)

در شاخهٔ شار نرمال صفر، با استفاده از میدان تصویر مقید، شار انتقالی آن و میانگین فاصله روی یک دایره، معیار لازم و کافی کرانداری نیروی نرمال برای همهٔ مودهای حاکم به دست آمد. این معیار واکنش‌های صلب صفر و مثبت را هم‌زمان پوشش می‌دهد. پاسخ به بار نقطه‌ای اضافی از میدان مقید استخراج شده و برای هر دو حد ضریب معکوس فرمول‌های تحلیلی ارائه شده‌اند. برای حد بالای متناهی و استثنایی، برابری دو حد با شرط پوشش مقیاس‌ها در یک بار کمکی معین معادل است. در محل بهینهٔ داخلی با شیب فعال یکتا، نرخ و جهت لازم برای خنثی شدن سهم نرمال توسط سهم برشی نیز تعیین شد.

این معیارها به داده‌های مسئلهٔ صلب و در برخی حالت‌ها به یک آزمون اضافی روی مخروط تماس نیاز دارند. برقراری خودکار آن‌ها در همهٔ هندسه‌های مجاز و یکتایی بی‌قیدوشرط ضریب معکوس در شاخهٔ شار صفر هنوز اثبات نشده است. فرمول‌های حل مستقیم و تعیین مجموعهٔ محل‌های بهینه در [مرحلهٔ ۱۱۶](docs/116_FIELD_AND_CONTACT.md) آمده‌اند.

[Stage 150 — Logarithmic force regimes](docs/150_LOG_FORCE_REGIMES.md) · [Stage 149 — Exact pin repair energy](docs/149_PIN_REPAIR.md) · [Stage 148 — All balanced cells](docs/148_ALL_BALANCED_CELLS.md) · [Stage 147 — Difference rigidity](docs/147_DIFFERENCE_RIGIDITY.md) · [Checks](verification/one_bolt_147_150.py)

برای هر ماتریس انحنای دوردست مثبت نیمه‌معین و هر جهت شیب در محل پیچ، سلول متعادل با بازشدگی واحد وجود دارد و یکتاست. این نتیجه میدان کامل و فشار را در شاخهٔ دُم‌سنگین نیز تعیین می‌کند. برای انحنای صفر تنها جواب، تا دوران، شکاف صریح مرحلهٔ ۱۱ با نرمال‌سازی مرحلهٔ ۱۳۶ است. در مقیاس طول فنر، هزینهٔ بازگرداندن قید نرمال به انرژی خمشی و کار فشار تفکیک شد و شار تصویر صلب از شیب سلول به دست آمد. برای نیروهای نامحدود هم‌مرتبه با لگاریتم سختی یا بزرگ‌تر، مقیاس تماس بدون فرض قبلی دربارهٔ فاصلهٔ نزدیک‌ترین صفر تعیین شد. مدل دو ورق مستطیلی کاملاً هم‌پوشان با ابعاد دلخواه، لبه‌های طولی آزاد، پیچ داخلی و سختی نرمال و برشی حفظ شده است.

حل سلول با داده‌های معلوم، انتخاب آن داده‌ها را برای تمام مودهای ورق تعیین نمی‌کند. کرانداری عمومی نیرو در شاخهٔ شار صفر، حالت‌های تباهیده و برابری عمومی حدود ضریب معکوس همچنان بازند. برای حل مستقیم و مجموعهٔ محل‌های بهینه به [مراحل ۱۱۵ تا ۱۱۷](docs/116_FIELD_AND_CONTACT.md) مراجعه کنید.

[Stage 146 — Bolt slope and neutral peak exclusion](docs/146_BOLT_SLOPE_MATCH.md) · [Stage 145 — Exact singular pressure tails](docs/145_SINGULAR_TAIL.md) · [Stage 144 — Logarithmic strip and conserved flux](docs/144_FLAT_FLUX.md) · [Checks](verification/one_bolt_144_146.py)

رفتار دوردست فشار در همهٔ سلول‌های متعادل با انحنای تکین برحسب تصویر شیب بازشدگی روی فضای پوچ انحنا تعیین شد. اگر تصویر صفر باشد، سلول یکی از دو جواب رتبه‌یک مرحلهٔ ۱۴۲ است. در غیر این صورت، پس از کسر بخش درجه‌دوم، میدان دوردست به یک شکاف با دامنه و جهت مشخص میل می‌کند و جرم فشار بیرون شعاع R با ضریب صریح متناسب با معکوس جذر R است. در رتبهٔ یک، همهٔ نقاط تماس دوردست در نواری با جابه‌جایی لگاریتمی قرار دارند. مرحلهٔ ۱۴۶ ضریب فشار را به مشتق مکانی سهم نرمال و در محل بهینهٔ داخلی با شیب یکتا به سهم برشی پیوند می‌دهد. این نتایج به مدل دو ورق مستطیلی کاملاً هم‌پوشان با ابعاد دلخواه مربوط‌اند. یکتایی میدان کامل شاخهٔ دُم‌سنگین، تحقق فیزیکی همهٔ شاخه‌ها و قانون عمومی ضریب معکوس هنوز اثبات نشده‌اند.

[Stage 143 — Neutral peak tail test](docs/143_NEUTRAL_TAIL_TEST.md) · [Stage 142 — Rank-one classification under symmetry or tail control](docs/142_RANK_ONE_CLASSIFICATION.md) · [Stage 141 — Localized virial and sharp half-order obstruction](docs/141_LOCAL_VIRIAL.md) · [Checks](verification/one_bolt_141_143.py)

برای سلول تماس با انحنای دوردست رتبه‌یک و بازشدگی واحد، اگر جرم فشار بیرون شعاع R حداکثر از مرتبهٔ جذر لگاریتم R تقسیم بر R باشد، دقیقاً دو جواب وجود دارد که تصویر آینه‌ای یکدیگرند. همین طبقه‌بندی با فرض تقارن نسبت به تغییر علامت مختصهٔ بدون انحنا نیز برقرار است. جواب‌ها از حد سلول‌های مثبت‌معین ساخته می‌شوند و همهٔ ممان‌های مثبت زیر مرتبهٔ دو متناهی‌اند. در انحنای صفر، ممان مرتبهٔ یک‌دوم الزاماً نامتناهی است. در اوج استثنایی متناهی با مود حدی خنثی و مقیاس تماس هم‌مرتبه با طول فنر، اگر تصحیح همسانگرد صفر باشد، خانوادهٔ رتبه‌یک بالا حذف می‌شود. مسئلهٔ کلی یکتایی ضریب معکوس، دُم‌های سنگین‌تر و انتقال به همهٔ دنباله‌های فیزیکی همچنان باز است. مدل نرمال و برشی مرحلهٔ ۲۶ حفظ شده است.

[Stage 140 — Global neutral pressure work and curvature anomaly](docs/140_NEUTRAL_CURVATURE_ANOMALY.md) · [Stage 139 — Zero-force hard curvature and anisotropic matching](docs/139_ZERO_FORCE_CURVATURE.md) · [Stage 138 — Singular curvature forces infinite second moment](docs/138_SINGULAR_CURVATURE.md) · [Checks](verification/one_bolt_138_140.py)

تمام سلول‌های تماس متعادل با انحنای دوردست تکین (رتبه صفر یا یک) الزاماً ممان دوم نامتناهی دارند؛ در نزدیک‌شدن خانواده سلول‌های نرمال‌شده به انحنای تکین نیز ممان دوم واگرا می‌شود. در مود صلب با واکنش نرمال صفر، بسط درجه دوم فاصله در محل پیچ بدون فرض جدایی صفر به دست آمد. در شاخه نیروی اضافی متناهی هم‌مقیاس فنر، انحنای سلول حدی پس از تغییر مقیاس فقط به اندازه یک جمله همسانگرد از انحنای مود صلب متفاوت است. آزمون کار فشار روی بردارهای خنثای کلی نیز یک نامساوی دقیق برای ممان انحنا فراهم می‌کند و در اوج استثنایی متناهی با مود حدی خنثی و فشار دارای ممان دوم متناهی، جمله همسانگرد اضافی الزاماً مثبت است. این پیشرفت‌ها از قضایای قبلی انتقال و طبقه‌بندی استفاده می‌کنند. حذف تمامی شاخه‌های نیروهای نامحدود، تعادل لگاریتمی جرم و ممان، سلول‌های تکین با ممان نامتناهی و یکتایی عمومی ضریب معکوس هنوز باز است. شرط جواب بسته اعمال نشده است.


[Stage 137 — Physical contact localization and flux matching](docs/137_PHYSICAL_CELL_MATCH.md) · [Stage 136 — Dipole law and zero-curvature cell](docs/136_DIPOLE_AND_ZERO_CURVATURE.md) · [Stage 135 — Existence and classification of positive-curvature cells](docs/135_POSITIVE_CURVATURE_CELL.md) · [Checks](verification/one_bolt_135_137.py)

برای هر ماتریس انحنای دوردست مثبت معین و هر مرکز فشار، وجود و یکتایی سلول غیرنرمال‌شده اثبات شد؛ بازشدگی دقیقاً در مرکز فشار صفر ناپدید می‌شود. در نتیجه برای هر راستای مرکز فشار، سلول با بازشدگی واحد یکتا است و در حالت همسانگرد تنها دوران آزاد می‌ماند. یک الگوریتم تغییراتی همگرا با حفظ دقیق ممان‌ها ارائه شد. رابطه شیب و مرکز فشار با فرض ممان لگاریتمی مرتبه اول به حالت‌های تکین نیز توسعه یافت. سلول شکافی مرحله ۱۱ نمونه معتبر معادله متعادل با انحنای صفر است، نه مثال نقض قانون معکوس ورق واقعی. در شاخه نیروی نامحدود هم‌مرتبه لگاریتم سختی با واکنش صلب مثبت، تمام تماس موضعی در مقیاس فنر محصور و ممان‌ها و شار نرمال‌شده تعیین شدند. وجود فیزیکی یا حذف این شاخه، تعیین مقیاس از انرژی کلی، سلول‌های عمومی با انحنای تکین و یکتایی عمومی ضریب معکوس همچنان باز هستند. قضایای انتقال مراحل قبلی در موارد ذکرشده به کار رفته‌اند و مستقلاً بازاثبات نشده‌اند. شرط جواب بسته اعمال نشده است.


[Stage 134 — Compact balanced-cell pressure and virial identity](docs/134_CELL_MOMENT_PRINCIPLE.md) · [Stage 133 — Uniform pressure tail and far curvature](docs/133_PRESSURE_TAIL.md) · [Stage 132 — Balanced spring-scale cell](docs/132_BALANCED_SPRING_CELL.md) · [Checks](verification/one_bolt_132_134.py)

در شاخه شار صفر و فشار اضافی در مقیاس طول فنر، مرحله ۱۳۲ بخش منظم پتانسیل را حتی برای نیروی نامحدود به طور یکنواخت کراندار می‌کند و یک سلول حدی دوبعدی با فشار مثبت واحد و نیروی نقطه‌ای منفی واحد استخراج می‌کند. مرحله ۱۳۳ کران دُم توانی با توان صریح مثبت و میدان درجه‌دوم دوردست را اثبات می‌کند؛ برای واکنش صلب مثبت و نیروی نامحدود، انحنای دوردست مستقیماً با نسبت log(n)/N تعیین می‌شود. مرحله ۱۳۴ هویت ممان دوم و مرکز فشار، یکتایی سلول با انحنا و ممان اول معین در حالت فشار کراندار، و یک اصل کمینه‌سازی محدب اندازه‌ها را اثبات می‌کند؛ فشار در حالت انحنای همسانگرد مثبت نمی‌تواند شعاعی باشد. این مراحل از قضایای طبقه‌بندی و تمرکز قبلی استفاده می‌کنند و اثبات مستقل آن‌ها نیستند. حذف تمام دنباله‌های اضافی، تعیین داده‌های سلول از مسئله کلی و یکتایی عمومی ضریب معکوس هنوز باز است. شرط جواب بسته اعمال نشده است.


[Stage 131 — Unbounded-force hard-source obstruction](docs/131_UNBOUNDED_FORCE.md) · [Stage 130 — Universal force envelope](docs/130_FORCE_ENVELOPE.md) · [Stage 129 — Hard-source flux criterion](docs/129_HARD_FLUX_THRESHOLD.md) · [Checks](verification/one_bolt_129_131.py)

در شاخه شار صفر و واکنش صلب مثبت، آستانه نیروی مرحله ۱۲۰ تنها با شار و حاشیه انرژی تصویر صلب تعیین می‌شود. اگر همه واکنش‌های صلب مثبت باشند، رابطه 129.5 حد بالای ضریب معکوس را بدون پارامتر نیروی کمکی مشخص می‌کند. مرحله ۱۳۰ برای هر مقدار حدی ضریب، کران دقیق نیروی نرمال ارائه می‌کند و در دنباله‌های اوجِ متناهی نیروی حدی و (برای واکنش صلب مثبت) مقیاس تماس و شار را تعیین می‌کند. مرحله ۱۳۱ نشان می‌دهد هر دنباله نیروی نامحدود در شاخه شار صفر به نسبت نامحدود مربع شار تصویر صلب به حاشیه انرژی نیاز دارد؛ در زیررژیم تماس کوچک‌تر از طول فنر، تجزیه انرژی دقیق است. این نتایج از قضایای قبلی استفاده می‌کنند و اثبات مستقل آن‌ها نیستند. اثبات عمومی کرانداری نیرو، حذف حالات تباهیده واکنش صفر و پوشش بدون شکاف تمام مقیاس‌های سختی همچنان باز است. شرط جواب بسته اعمال نشده است.


[Stage 128 — Reciprocal fixed-load law](docs/128_RECIPROCAL_LOAD.md) · [Stage 127 — Sharp logarithmic tilt energy](docs/127_LOG_TILT_ENERGY.md) · [Stage 126 — Contact below the opening scale](docs/126_CONTACT_SCALE.md) · [Checks](verification/one_bolt_126_128.py)

در شاخه شار صفر، برای دنباله‌های فشار اضافی متناهی با واکنش سخت مثبت، اختلاف انرژی دقیقاً 2fa، هزینه خمشی اصلاح شیب 2Fa و سهم کار فشار (f-F)a در مرتبه پیشرو است. قانون متناسب با 1/f برای اختلاف انرژی و 1/f² برای بازشدگی در پارامترهای نیروی ثابت استخراج شد. نتیجه موضعی و تجزیه انرژی در حالت F=0 نیز تحت شرط l²=o(a) معتبر است. پاسخ کمکی فنر در مقیاس منابع تکین با آستانه متناهی به‌صورت تحلیلی تعیین شد. این نتایج ساختار حالات استثنایی را محدود می‌کنند اما حذف همه آن‌ها، پوشش تمام مقیاس‌های سختی، و یکتایی عمومی ضریب معکوس هنوز اثبات نشده است. شرط جواب بسته اعمال نشده است.


[Stage 125 — Inverse-scale completeness of fixed-load projections](docs/125_PROJECTED_ENDPOINTS.md) · [Stage 124 — Outer pressure-cluster profile and nearby singularity](docs/124_CLUSTER_PROFILE.md) · [Stage 123 — Actual coexistence](docs/123_PRESSURE_AND_PLACEMENT.md) · [Checks](verification/one_bolt_123_125.py)

در شاخه شار غیرصفر، تمرکز فشار و افت تنش ناشی از انتقال نقطه نرمال به نزدیک‌ترین تماس هم‌زمان رخ می‌دهند و نسبت افت به افت فنر به ۳ می‌رسد؛ وجود یک خانواده واقعی با سختی برشی مثبت نیز اثبات شده است. در شاخه شار صفر با واکنش سخت مثبت، شکل بیرونی خوشه فشار و کران شار در نقاط جابه‌جاشده استخراج شد. مرحله ۱۲۵ نمایش هر دو حد بالا و پایین ضریب معکوس را به خانواده مسائل محدب نیروی ثابت با پارامترهای متناهی کاهش می‌دهد، با خطای مطلق صفر در مقیاس معکوس. عدم یکتایی مستلزم مؤلفه‌های منفی جدا از هم و شکاف در مقیاس بازشدگی است. اثبات حذف این حالت برای تمام ورق‌های ناهم‌ضخامت هنوز باز است. هیچ شرط جواب بسته در این مراحل اعمال نشده است.


[Stage 122 — Plate contact at a fixed excess load](docs/122_FIXED_LOAD_CONTACT.md) · [Symbolic checks](verification/fixed_contact122.py)

از معادلهٔ موضعی ورق، رابطهٔ فاصلهٔ نزدیک‌ترین تماس و در حالت واکنش سخت مثبت، توان کاهش قطر مجموعهٔ تماس استخراج شد. بخش چهارم کران تازه‌ای برای ضریب مجانبی می‌دهد. اثبات یکتایی برای همهٔ هندسه‌ها همچنان باز است.


[Stage 120 — Exact upper endpoint from fixed loads](docs/120_FORCE_THRESHOLD.md) · [Stage 121 — Singular neighborhoods in two abstract cones](docs/121_SINGULAR_EXAMPLE.md) · [Symbolic checks](verification/singular120_121.py)

در مدل ورق، رابطهٔ (120.1) حد بالای ضریب را با مسائل کمکی نیروی ثابت تعیین می‌کند. در دو مدل انتزاعی، مجموعهٔ پارامترهای تکین یکسان است و رفتار حدی متفاوت است. این مثال‌ها دربارهٔ ورق واقعی حکم نمی‌دهند. یکتایی عمومی در شاخهٔ شار صفر همچنان باز است.


[Stage 119 — Hard projections and singular neighborhoods](docs/119_HARD_ENVELOPE.md) · [Algebra checks](verification/hard119.py)

وجود دنباله‌های (118.4) با معیار (119.1) معادل است. برای شکست قانون مجانبی، شرط قوی‌تر (119.3) نیز لازم است. مسئلهٔ حذف این حالت برای همهٔ هندسه‌ها باز مانده است.


[Stage 118 — Logarithmic hard repair](docs/118_LOG_REPAIR.md) · [Symbolic checks](verification/log_repair118.py)

در شاخهٔ شار صفر، برآورد جدید یکتایی ضریب جملهٔ معکوس سختی را با شرط رشد ضعیف‌تر از رشد درجهٔ دوم ثابت می‌کند. رابطهٔ (118.4) شرط لازم برای شکست نتیجه را بیان می‌کند. حذف این امکان در تمام حالت‌های تباهیده هنوز باز است.


**[راهنمای فارسی حل تحلیلی تک‌پیچ](docs/ONE_BOLT_FA.md)**

[Stage 115 — Analytical forward solution](docs/115_ANALYTICAL_SOLUTION.md) gives a convergent polynomial-moment expression for the critical stress and load at every admissible site. [Stage 116 — Fields and contact](docs/116_FIELD_AND_CONTACT.md) reconstructs all normalized winners, contact and free boundary, pressure and both force observations, optimal locations and saturation. The solution uses ordered limits and accommodates ties.

[Stage 117 — Evaluation](docs/117_EVALUATION.md) includes a [finite-degree Python evaluator](verification/one_bolt_ritz.py), [tests](verification/check_115_117.py), a two-sided analytical stopping rule and the complete inverse-scaling cluster interval. The code approximates a single mode at a specified site. Its fixed-degree zero set is not the continuum boundary. Equality of the inverse-scaling endpoints at every degenerate zero-flux site remains unresolved.

### Stages 110–114

[Stage 114 — Physical transfer](docs/114_PHYSICAL_TRANSFER.md) gives a universal stress-matching radius for the signed-disk comparison at nonzero normal flux. Using 13 times the spring length gives less than 0.5% limiting relative error in the leading stress loss. It also derives the signed-disk pin reaction scaling and a contact sector for the comparison problem.

[Stage 113 — Contact localization](docs/113_CELL_LOCALIZATION.md) bounds the cell reaction and excludes unit-circle contact for sin(|angle|/2) at least 0.28. [Stage 112 — Complete bounds](docs/112_COMPLETE_CELL_BOUNDS.md) proves convergence of finite lower and upper programs for the unrestricted disk. [Stage 110 — Exterior polynomial](docs/110_EXTERIOR_POLYNOMIAL.md) and [Stage 111 — Ten-pair dual](docs/111_TEN_PAIR_BOUND.md) certify the strict interval **0.782994211125 < C_disk < 0.788735528675**.

Run the linked standard Python checks for the [lower](verification/disk110.py), [upper](verification/disk111.py) and [derived bounds](verification/disk112.py) with assertions enabled. The exact cell value, finite general field and free boundary, unrestricted zero-flux inverse coefficient and general optimal site remain open.

### Stages 107–109

[Stage 109 — Physical circle work](docs/109_PHYSICAL_CIRCLE.md) derives both one-sided radius derivatives at ties and proves uniform convergence of the circle work over all signed-disk winners.

[Stage 108 — Shape derivative](docs/108_RELEASE_SHAPE.md) gives the first variation for arbitrary smooth deformations of the unit release disk. Positive nonatomic pressure must occur on the circle. [Stage 107 — Global balances](docs/107_DISK_BALANCES.md) identifies total reaction, pressure tails and energy partition. [Checks](verification/shape107_108.py) cover transport signs and scaling. The cell constant is represented by circle work but remains unevaluated. General finite closed-form deformation, free boundary, optimum placement and unrestricted zero-flux inverse uniqueness remain open.

### Stages 105–106

[Stage 105 — Pinned index](docs/105_PINNED_INDEX.md) proves the inverse law at zero flux for one negative direction on the pinned space in the absence of feasible full neutral modes, with further sign and neutral cases. This includes a two-negative-direction full-space test and its singular compression endpoint.

[Stage 106 — Eight displacement samples](docs/106_EIGHT_SAMPLES.md) derives a finite inverse formula for the width root on a symmetric physical subfamily. It transfers the Stage 69 mixed-tower exclusion to any universal forward displacement formula in that class. [Checks](verification/pinned105_106.py) test the comparison identities and sample reconstruction. General forward field and boundary evaluation, unrestricted inverse uniqueness, optimum placement and the full disk constant remain open.

### Stages 103–104

[Stage 103 — Dual displacement enclosures](docs/103_DUAL_FIELD.md) converts the finite stress witnesses into simultaneous energy and displacement bounds for all critical modes, including ties. The outer sets converge to the normalized winning set without a supplied stress or direction.

[Stage 104 — Explicit contact disks](docs/104_CONTACT_DISKS.md) derives a fourth-power opening threshold, a common-curvature averaging bound and local free-boundary enclosures in positive forcing regions. [Checks](verification/field103_104.py) cover algebra, iteration and radial moments. These constructions still require refinement. A finite general deformation and free-boundary formula, unconditional zero-flux inverse coefficient, optimal site and full disk constant remain open.

### Stages 101–102

[Stage 102 — Persistence of compressed contact](docs/102_CONTACT_PERSISTENCE.md) proves finite saturation if a cluster mode has an open contact neighborhood of the pin with strictly positive local pressure density. A local energy iteration retains the point spring and uses the common-field equation inside the shear patch.

[Stage 101 — Area and curve pressure](docs/101_AREA_CURVE_PRESSURE.md) derives the Lebesgue density even on measurable contact without interior and a five-point limiting rule for pressure density along smooth arcs, including the shear-side correction. [Checks](verification/contact101_102.py) cover kernel, jump, work and iteration identities. These are recovery laws for a supplied field. The global free boundary, general zero-flux inverse coefficient, finite closed-form stress, optimal site and full disk constant remain open.

### Stages 99–100

[Stage 100 — Countable contact](docs/100_COUNTABLE_CONTACT.md) proves the bilateral equation for countable strip contact without an end margin. One such hard field gives an isolated pin and the inverse law at any index. For finite ordinary contact, nonidentically zero slopes on both supported ends suffice for the finite matrix reduction.

[Stage 99 — Supported ends](docs/99_SUPPORTED_END.md) eliminates supported-end reaction measures without assuming boundary smoothness. A reflected plate kernel and a three-dimensional spherical average give a weighted pressure bound and an end expansion away from corners. [Checks](verification/end99.py) test the kernel identities. The general distributed-contact eigenproblem, unrestricted inverse coefficient, optimal site and full disk constant remain open.

### Stages 96–98

[Stage 98 — Circle-probe disk upper certificate](docs/98_CIRCLE_PROBE_DISK.md) uses affine-annihilating paired observations on the actual release circle and a finite concave quadratic dual. The new exact upper expression evaluates to approximately 0.7888339346 (previous 0.8001539429); the Stage 95 lower expression remains. The decimal upper evaluation is not outward rounded.

[Stage 97 — Free-edge contact](docs/97_FREE_EDGE_CONTACT.md) derives the local half-plane free-edge Green symbol and excludes ordinary positive pressure atoms on the open free edges for all stiffnesses and indices, including away from infinite-force hard pins. It extends Stage 93's finite-contact matrix certificate to free-edge zeros under the stated end margin and gives another pressure-free criterion under C² end regularity. A global weighted-zero-set reduction explicitly retains the possible end slope constraints. A single pressure-free hard field with isolated pin gives the all-index inverse law. Universal end regularity and contact topology are not asserted.

[Stage 96 — Global weighted pressure](docs/96_WEIGHTED_PRESSURE.md) represents the positive residual for finite-normal or finite-hard-reaction critical fields by a finite positive measure on the closed rectangle, weighted by X(L-X). It separates free-edge/interior pressure from possible supported-end slope reactions, excludes supported-end atoms, proves end-reaction absence under C² regularity, and gives exact moments, a scalar pressure-free diagnostic and weak-* continuity when the field and reaction converge.

[Checks for 96–98](verification/one_bolt_96_98_checks.py) cover 16 symbolic identities and high-precision illustrative circle-probe evaluation. These are research drafts. The general finite closed-form critical stress, optimal site, full curve/area contact solution, unrestricted disk constant and remaining unequal-thickness zero-flux inverse coefficient are not completed. No new reference value is claimed.

### Stages 93–95

[Stage 95 — Two-angle disk certificate](docs/95_TWO_ANGLE_DISK.md) uses a logarithmic radial variable and exact half-line fourth-order ODE to optimize the first angular correction, then combines it with the Stage 86 second-angle field. The explicit two-dimensional feasible lower witness exceeds 0.6374755 by certified rational intervals (previous lower witness 0.56728319). The Stage 77 upper certificate remains; the unrestricted constant and its free boundary are not evaluated.

[Stage 94 — Finite copositive contact certificate](docs/94_COPOSITIVE_CONTACT.md) exactly minimizes the full positive spectral complement for a finite observation list, including normal and shear, free poles and hard normal. The remaining finite matrix is tested by a PSD block, range condition and copositivity of its Schur complement. Together with Stage 93 this certifies a candidate finite-contact eigenfield as the first mode, including candidates above the bilateral ground. Free Green/membrane entries and the actual zero set remain inputs.

[Stage 93 — Finite contact reduction](docs/93_FINITE_CONTACT_REDUCTION.md) proves that a critical field with finitely many interior contact zeros and the stated supported-end opening margin is a bilateral eigenfield on the applicable linear space; at its target the continuum sign constraint reduces exactly to the ordinary zero evaluations. With m ordinary zeros the negative index is at most m-1 if m>=1, and zero if m=0. A single such hard critical field also certifies exact local release and the all-index inverse coefficient. This does not assume that all physical contact sets are finite.

[Checks for 93–95](verification/one_bolt_93_95_checks.py) include exact matrix identities, seven negative-index examples and rational interval certificates for the improved disk witness. The general finite closed-form continuum stress, global optimal site, curve/area contact field, unrestricted disk constant and remaining unequal-thickness zero-flux inverse coefficient are still open. No new reference stress or optimum coordinate is claimed.

### Stages 90–92

[Stage 92 — Exact parity reduction](docs/92_PARITY_REDUCTION.md) proves transverse half-domain equivalence below the odd-sector threshold, characterizes all parity ties, and gives a stiffness-independent width test. At a doubly centered bolt in an explicit unequal-thickness family, the critical ray is unique at all stiffnesses, shear is neutral (the midlength part was already proved in Stage 4), and the hard normal force is finite and strictly positive with the exact inverse law.

[Stage 91 — Joint inverse compliance](docs/91_JOINT_INVERSE_COMPLIANCE.md) proves the simultaneous eta F_N² + rho F_X² maximum over the same hard mode, at zero flux under the stated one-negative or signed-disk release conditions, and unconditionally in the equal-thickness zero-flux subfamily. The moving-shear pressure comparison works at arbitrary index under the release rate. General unequal-plate degeneracy remains open.

[Stage 90 — Joint leading compliance](docs/90_JOINT_COMPLIANCE.md) combines the sharp normal square-root scale and the physical shear-compliance scale at any index and multiplicity, and provides a uniform all-trial hard-only design comparison that retains moving ties. Separate maxima of the two force terms need not coincide with the joint coefficient.

[Checks for 90–92](verification/one_bolt_90_92_checks.py) cover 51 symbolic/rational cases and an illustrative width threshold. These results retain the full continuous obstacle. They are research drafts, not the general finite closed-form stress, optimal site or contact field. The unrestricted disk constant and remaining zero-flux inverse degeneracy are still open.

### Stages 87–89

[Stage 89 — Exact local Fourier tail](docs/89_LOCAL_SPECTRAL_TAIL.md) derives the exact high-frequency bending-energy coefficients of a positive finite normal reaction (including a finite positive hard reaction) and the axial shear line in the common field, even with arbitrary exterior contact. It quantifies local spectral approximation, not the global stress error.

[Stage 88 — Sharper upper stress and spectral count](docs/88_HINGED_CLAMPED_CEILING.md) replaces the clamped-clamped trial ceiling by a hinged-clamped exact beam trial, reducing the previous thickness-independent upper ceiling by approximately 48.86 percent. It supplies explicit lattice counts of all relevant free nonpositive modes and a four-dimensional algebraic upper certificate for site optimization. These are rigorous upper bounds, not evaluated optimum coordinates.

[Stage 87 — Neutral zero-set reduction](docs/87_NEUTRAL_ZERO_SET.md) removes all local contact inequalities off the zero set of a feasible pinned bilateral null field at the hard target, proves confinement of hard pressure to that set and a quantitative soft pressure estimate. For unequal plates the remaining local set is analytic of dimension at most one. Isolated common zeros give the all-index inverse coefficient; nonisolated branches and general unequal-thickness degeneracy remain open.

[Checks for 87–89](verification/one_bolt_87_89_checks.py) cover exact trial, transformation and Fourier integral identities. These are research drafts. The finite closed-form continuum solution, general inverse coefficient and unrestricted disk constant are not completed. No new reference stress or optimum coordinate is claimed.

### Stages 83–86

[Stage 86 — Full release cell structure](docs/86_DISK_UNIQUENESS.md) proves uniqueness, reflection symmetry, non-atomic exterior pressure (including the release circle), and that the actual pressure is not confined to the original ray. An explicit two-dimensional feasible trial raises the lower bound to approximately 0.56728319. The full constant and free boundary are not evaluated.

[Stage 85 — Tame cone obstruction](docs/85_TAME_CONE_OBSTRUCTION.md) constructs semialgebraic convex examples with feasible neutral modes, continuous finite hard reactions and zero square-root deficit but either a divergent inverse coefficient or a finite coefficient larger than the maximum hard force squared. These are abstract examples, not physical plate counterexamples.

[Stage 84 — Neutral spectral origin](docs/84_NEUTRAL_SPECTRAL_ORIGIN.md) classifies dark and active bilateral null modes by the free spectrum and the shear rank-one secular root. Dark feasible neutral modes of unequal plates require a first thick/higher thin coincidence. It removes the one-negative pole coverage condition in several physical regimes, including zero shear and arbitrary shear at an unobserved first carrier. General active feasible poles and higher-index angular degeneracy remain open.

[Stage 83 — Equal-plate inverse law](docs/83_EQUAL_PLATE_INVERSE.md) proves the inverse coefficient and saturation equivalence at every zero-flux equal-thickness site, including neutral poles and common/relative ties, for arbitrary aspect ratios and physical shear, without additional regularity or coverage assumptions.

[Checks for 83–86](verification/one_bolt_83_86_checks.py) cover exact spectral and penalty identities and the disk witness energy. These are research drafts. The general unequal-thickness zero-flux inverse law and conventional finite closed-form continuous-contact eigenfield and optimum location remain open.

### Stages 80–82

[Stage 81 — Directional price and physical obstruction](docs/81_POLAR_OBSTRUCTION.md) derives the exact certificate price along hard directions. A family of coincident bolts with active shear and nonzero normal flux rules out universal finite prices at the hard target. With finite reactions and no feasible pinned bilateral null mode, pointwise certificates exist at arbitrary index.

[Stage 82 — Relaxed certificates](docs/82_RELAXED_POLAR.md) constructs certificates at every positive stress tolerance, including neutral poles, and derives their leading budget law. [Checks](verification/polar81_82.py) cover algebraic identities. Unconditional inverse-coefficient uniqueness restricted to zero flux and a finite closed form for general continuum contact remain open.

### Stage 80

[Stage 80 — Polar certificates](docs/80_POLAR_CERTIFICATES.md) gives an alternative to hard-mode sign coverage at a neutral pole, a conditional inverse law at arbitrary negative index and a finite saturation bound from supplied polar data. The [checks](verification/polar80.py) include an abstract uncovered-sign example. Existence of these certificates for all plate data and a finite closed form for general continuum contact remain unresolved.

### Stages 77–79

[Stage 79 — Shear-shifted index and neutral pole](docs/79_SHEAR_SHIFTED_INDEX.md) proves the finite-force inverse law and saturation equivalence for one strictly negative direction of the actual shear-condensed bilateral form. At a neutral pole it additionally requires coverage of the signs that permit negative work by nonzero-carrier hard critical fields. It covers some cases outside the original free-spectrum interval; higher index or uncovered signs remain open.

[Stage 78 — Quantitative curvature criterion](docs/78_EXCESS_LENGTH_CURVATURE.md) gives a sharp two-sided kernel derivative bound outside the nearest contact, an explicit universal upper bound on the excess-force contact length, bounded finite reactions under quadratic independent-pin lower support, and a quantitative sufficient inverse-law criterion that allows mixed positive/zero hard reactions.

[Stage 77 — Exact ray relaxation and disk dual](docs/77_RAY_RELAXATION.md) solves the ray-only exterior relaxation by elementary complex slit fields and a specified scalar root. The exact variational certificate reveals its positive boundary atom violates off-ray nonpenetration. Two symmetric exterior probes improve the strict upper bound for the full disk (approximate evaluation 0.800154); the unrestricted two-dimensional cell is not evaluated exactly.

[Checks for 77–79](verification/one_bolt_77_79_checks.py) cover 41 exact scalar/rational identities and root-bracketing cases, plus high-precision illustrative coefficient evaluations. The inverse laws are conditional as stated; the universal finite closed form and remaining degenerate inverse case are still open.

### Stages 73–76

[Stage 76 — Moving-projection force comparison](docs/76_MOVING_PROJECTION_FORCE.md) gives an exact nonnegative-remainder inequality and an all-index inverse-coefficient theorem if finite-reaction auxiliary projections can be selected on a sparse asymptotically dense stiffness sequence. It does not prove that the limiting zero flux propagates to those moving projections.

[Stage 75 — Clamped release cell](docs/75_CLAMPED_DISK_CONSTANT.md) solves the entire nonradial clamped auxiliary disk field by elementary functions and evaluates its exact energy coefficient as 9 pi/16 - 34/(9 pi). The unrestricted disk constant lies strictly between this improved lower bound and the previous upper bound. Its exterior contact problem remains open.

[Stage 74 — Quadratic placement ties](docs/74_QUADRATIC_SITE_TIES.md) derives the n^(-1/4) placement-displacement law for quadratic hard maxima with unequal compliance losses, under finite smooth branch and quadratic sharpness hypotheses. A finite algebraic root rule evaluates the local displacement optimization from the supplied branch data.

[Stage 73 — Uniform robust-pin equivalence](docs/73_ROBUST_PIN_EQUIVALENCE.md) proves that a finite normal spring is equivalent, up to o(n^-1/2) uniformly in site and physical shear, to the worst independently shifted hard normal point within radius sqrt(2 pi D_r/(3n)), with the shear patch unchanged. It handles moving mode ties without an active-only pointwise correction. The hard response still requires continuum evaluation.

[Checks for 73–76](verification/one_bolt_73_76_checks.py) cover exact clamped-cell coefficients, elementary generating-function coefficients, synthetic robust and quadratic tie examples, and the projection square identity. These are research drafts, not an independently reviewed universal finite closed form or an actual numerical plate solve.

### Stages 71–72

[Stage 71 — Radius law](docs/71_DISK_LAW.md) derives the first variation of hard stress under local sign release for all geometries in the model. The linear coefficient is proportional to the maximal independent normal flux, with explicit bounds on the universal cell factor. Zero flux gives a loss of smaller order than the radius.

[Stage 72 — Pressure tightness](docs/72_PRESSURE_TIGHTNESS.md) proves continuity of finite hard reactions at finite-force limits and localization of excess pressure on the spring scale. A signed-disk loss of little-oh of radius squared suffices for the inverse coefficient, without Dini summability. Establishing that rate or unconditional coefficient uniqueness at every zero-flux geometry and evaluating the full finite-spring contact problem in closed form remain open.

### Stages 69–70

[Stage 69 — Beyond Liouvillian functions](docs/69_SPECIAL_FUNCTIONS.md) gives a regular coupled differential system with explicit initial data for the free width root. In width, its differential order is exactly two. Finite towers mixing scalar first-order algebraic differential equations with Picard–Vessiot systems cannot supply that root. The active-spring specialization has a narrower scope.

[Stage 70 — Local removal of the obstacle](docs/70_LOCAL_RELEASE.md) proves uniqueness of the inverse coefficient for continuum contact under a hard-stress decay test, including degenerate critical sets. A pinned null field with a locally isolated gap zero can certify exact local release. The general decay estimate, unconditional continuum uniqueness at zero leading flux and a finite special-function evaluation of the full one-bolt problem remain open.

### Stages 66–68

[Stage 66 — Liouvillian obstruction](docs/66_LIOUVILLE_BARRIER.md) derives a differential-algebraic obstruction for the free width root and a physical one-bolt subfamily. It covers finite nested elementary operations and Liouvillian quadratures.

[Stage 67 — Specialization to active springs](docs/67_TAME_SPECIALIZATION.md) extends the obstruction to tame Liouvillian families with both normal and axial forces nonzero. It treats fixed-site and optimum stress, longitudinal selectors, the equal-plate switch and a force ratio at fixed unequal thicknesses. The class and proof of the specialization lemma are stated explicitly. This is not a nonexistence result for arbitrary special functions.

[Stage 68 — Opening-cap criterion](docs/68_OPENING_CAP.md) proves a two-way power-law transfer at any spectral index. For a finite inverse coefficient the precise question is existence of a right derivative of the opening-cap gain at zero. It gives an interval criterion, and proves unconditional uniqueness at any multiplicity for each finite contact grid with full continuum displacements. The latter proof does not pass automatically to unrestricted contact.

[Checks for 66–68](verification/liouville66_68.py) cover algebra, physical dispersion roots, reconstruction from two footprints, limiting force ratios and synthetic degenerate problems. These are research drafts without independent proof review. The Stage 64 single-index construction remains available. No finite special-function evaluation or unconditional uniqueness for all degenerate continuum sites is claimed.

### Stages 63–65

[Stage 63 — Finite continuous bounds](docs/63_FINITE_ENVELOPES.md) supplies finite primal and dual witnesses. Every level uses arithmetic, absolute values and nonnegative square roots on a prescribed grid. It avoids rank and exact real zero tests and gives converging two-sided stress bounds.

[Stage 64 — Single-index reconstruction](docs/64_SINGLE_INDEX.md) replaces nested series by one sequence for stress, selection of an optimal site with a compatible mode, continuous field probes and the joint graph of all contact points. For a supplied realized site and direction it also gives boundary distance, pressure on interior rectangles and hard reaction. The construction permits ties and can be very expensive. Discontinuous probes composed with an unknown moving selector still need care.

[Stage 65 — Force and slope](docs/65_FORCE_SLOPE.md) proves a sharp kernel inequality and new sufficient tests for inverse-coefficient uniqueness at a fixed coincident physical bolt, without assuming hard-site lower regularity. It gives one synchronized finite sequence capturing the compactified cluster interval.

[Checks for 63–65](verification/single63_65.py) cover exact finite trial and dual calculations, synthetic selections, error-controlled stiffness sampling and the kernel minimum. These are research drafts. The results remove nesting for the stated outputs, **not the last limiting operation**. Unconditional uniqueness for all degenerate physical sites and a finite closed evaluation remain open.

### Stages 60–62

[Stage 60 — Pressure collapse](docs/60_PRESSURE_COLLAPSE.md) obtains the unique inverse coefficient at any index under a lower support condition on the hard stress as the normal point moves inside a **fixed** shear patch. This bypasses the Stage 59 growth assumption. It covers almost every independent pin position on the finite-force branch. It does not imply an almost-everywhere result on the coincident moving-patch diagonal.

[Stage 61 — Integral-free order formulas](docs/61_ORDER_FORMULAS.md) removes definite integrals and explicit real zero tests for stress, placement, mode probes, contact-boundary distance, interior pressure and cluster endpoints. It uses nested monotone series. A physical placement jump rules out a globally continuous exact selector, even for strictly positive finite stiffnesses. This does not exclude all discontinuous special functions.

[Stage 62 — Cluster obstruction](docs/62_CLUSTER_OBSTRUCTION.md) constructs a convex-cone example with a unique normalized hard mode and positive finite force but distinct inverse cluster endpoints. It identifies a limitation of abstract arguments, not a counterexample for the plates.

[Checks for 60–62](verification/pressure60_61.py) exercise kernel identities and samples, exact polynomial work, pressure masks and synthetic cone scales. The proofs are research drafts. A finite, series-free general evaluation and universal inverse-coefficient uniqueness for the physical coincident bolt at degenerate sites remain unresolved.

### Stages 57–59

[Stage 59 — Inverse-stiffness coefficient and cluster values](docs/59_INVERSE_CLUSTER.md) proves the inverse law at every index under quadratic growth about the whole hard critical set. It gives a finite-saturation result under that condition, integral tests for growth and the force supremum, and unconditional formulas for both endpoints of the coefficient's cluster interval. Equality of those endpoints for every plate remains unproved.

[Stage 58 — Contact geometry and pressure](docs/58_PRESSURE_MEASURE.md) gives the full relative contact boundary, interior pressure measure on open rectangles, and signed shear and supporting normal reactions for each mode, including singular pressure. These are quadratures with exact comparisons.

[Stage 57 — One-parameter trial](docs/57_UNIVERSAL_TRIAL.md) replaces the Stage 45 trial series by fixed definite integrals using zeta universality and an irrational frequency curve. Equations (57.2) and (57.3) give stress and maximizing coordinates for arbitrary rectangular dimensions with normal and physical shear stiffness. Section 6 gives an option using elementary integrands alone.

[Checks for 57–59](verification/universal57_59.py) exercise trial derivatives, constraints, kernel integrals, line pressure, interval identities and synthetic tied modes. The proofs are research drafts. The integral expressions require exact zero tests and give neither a conventional quadrature-free closed form nor a practical finite-precision solver.

### Stages 54–56

[Stage 56 — Joint site and stiffness limit](docs/56_JOINT_SITE_LIMIT.md) gives the simultaneous first variation for a moving bolt, normal compliance and physical shear compliance. It gives the reoptimized leading loss for sharp hard maxima (a dual with at most three active modes) or equal losses at each maximizing site. The base sites still require evaluation.

[Stage 55 — Moving hard comparison](docs/55_MOVING_HARD_COMPARISON.md) derives the matching fixed-site square-root stress coefficient at every spectral index, including ties, physical shear and the common pole. It gives the opening, normal force and, for positive coefficient, the nearest-contact release distance. A zero coefficient leaves a finer-scale problem.

[Stage 54 — Hard pin dichotomy](docs/54_PIN_DICHOTOMY.md) derives a uniform degree-3/2 bound and classifies every hard mode by its separate normal flux. Zero flux gives finite supporting force. Nonzero flux gives a unique strong slit. The proof uses a varying exponent and a symmetric inequality for the logarithmic plate kernel.

[Verification](verification/pin54_55.py) covers symbolic identities, kernel samples and a synthetic placement tie. These new proofs are research drafts. The results apply to the project's arbitrary rectangular dimensions under its specified supports and positive-area shear footprint. They do not give a finite closed form for general finite-stiffness stress, the full contact boundary or maximizing coordinates. See [Stage 45](docs/45_DIRECT_INTEGRAL_RECONSTRUCTION.md) for the convergent representation and [Stage 52](docs/52_ALL_INDEX_FORCE_DUAL.md) for the saturation criterion. The higher-index inverse-stiffness law for all-finite reactions and nonsharp unequal-loss placement ties remain open in general.

### Earlier results in chronological context

Open statements below describe the scope at each earlier stage. Stages 54–59 supersede the corresponding scale, classification and transfer qualifications.

[Stage 53 — Sharp slit transfer with physical shear](docs/53_SHEAR_SLIT_TRANSFER.md) completes the matching upper transfer in the one-negative-free-mode interval under a nonzero strong slit hypothesis. It handles either carrier sign and ties when every active ray is classified as a slit or finite-force ray, gives the sharp normal deficit coefficient including physical shear, and the universal local release length. The scale bound and higher-index upper transfer remain open.

[Stage 52 — All-index scalar force dual](docs/52_ALL_INDEX_FORCE_DUAL.md) proves the exact normal stiffness threshold at a prescribed target, including finite saturation at the hard target, and a monotone exact directional inverse-stiffness coefficient. The matching all-index stress coefficient requires directional upper semicontinuity of the supporting force. A curved-cone counterexample shows zero critical forces alone do not generically imply finite saturation. The continuum support response still requires evaluation.

[Stage 51 — Pressure-growth and regular-variation rigidity](docs/51_PRESSURE_REGULAR_VARIATION.md) proves equivalence between a scalar cumulative-pressure upper power bound and the annular field-scale bound. For regularly varying pressure of index -beta with 0<beta<1, it proves beta=1/2, removes the unknown slowly varying factor, and gives a unique strong slit selected by the normal flux, with no angular or homogeneous-blow-up assumption. Regular variation itself (or another exhaustive classification of singular growth) remains unproved for arbitrary pins.

[Stage 50 — Hard-normal mode selection](docs/50_HARD_NORMAL_MODE_SELECTION.md) proves an all-index lower bound on the inverse-stiffness deficit from supporting normal forces and an exact fixed-site coefficient (maximum over tied rays) and finite-saturation equivalence in the one-negative-free-mode interval, including physical shear. The infinite-force exponent and higher-index upper coefficient remain open.

[Stage 49 — Separate normal and shear placement forces](docs/49_SPLIT_SITE_FORCE.md) splits the actual material site slope into the normal flux and the physical shear slope including membrane-compliance variation. A nonzero normal flux identifies the unique 3/2 slit under the Stage 48 scale bound. It gives the exact cell-based lower stress coefficient at any index and with shear; no matching general upper transfer is claimed.

[Stage 48 — Log-cylinder rigidity](docs/48_LOG_CYLINDER_RIGIDITY.md) proves a local H3 estimate and an exact positive dissipation identity for subquadratic scalings. Under an explicit annular scale bound every nonzero blow-up is homogeneous and necessarily a 3/2 slit. The scale bound itself for arbitrary hard pins remains open.

[Stage 47 — Joint physical stiffness allocation](docs/47_JOINT_STIFFNESS_DUAL.md) gives exact necessary and sufficient active-slope conditions and an attained two-critical-mode dual for a finite normal/shear budget at a site. Each dual pair has an elementary optimal allocation formula. The continuum modes themselves still require evaluation.

[Stage 46 — Rigid-backing and thickness contrast](docs/46_RIGID_BACKING_LIMIT.md) gives a thickness-independent upper stress for every site and stiffness, a corrected scalar shear compliance including thick-plate membrane and bending response, and an explicit uniform O(r^-2) stress reduction error at large thickness ratio r. The pointwise first-order coefficient retains all mode ties, with a sharper O(r^-3) law at zero shear. The scalar contact problem still requires evaluation.

[Stage 45 — Direct integral reconstruction](docs/45_DIRECT_INTEGRAL_RECONSTRUCTION.md) gives finite nested real-integral formulas for the optimum stress, distance to all optimal sites, a selected coordinate pair, all critical directions, signed gap/field observations and the entire mode-specific contact boundary, including both hard rows and active contact. These use an explicit convergent inner trial series and exact sign/equality tests, not a universal finite elementary or special-function formula.

[Stage 44 — Unconditional contact-grid error](docs/44_NODAL_CONTACT_ERROR.md) proves an explicit a priori continuum stress error for nodal contact relaxation without pressure or spectral-index assumptions: O(2^(-j/4)) at fixed finite normal stiffness and O(1/j) uniformly across finite and hard normal/shear stiffnesses on dyadic level j. Site, contact and response errors are separated. Exact general coordinates and free boundary still require limits.

[Stage 43 — Pressure-free contact error](docs/43_ALL_MODE_CONTACT_ERROR.md) gives a spherical integral certificate for uniform directional contact error and direct stress intervals at arbitrary spectral index, with both hard rows and no pressure mass assumption. Finite-tolerance global stress recovery is conditional on certified response evaluation. Exact continuum location and free boundary still use limits.

[Stage 42 — Uniform hard limit](docs/42_UNIFORM_HARD_LIMIT.md) proves a conservative, explicit O(1/log n) upper error for hard normal approximation, uniform in site and physical shear stiffness, including active contact and ties. It gives a joint hard-shear bound, a tied-disk approximation, an exact all-index limsup inverse-normal-stiffness criterion and the pointwise hard-shear first-order force coefficient. The sharp general normal exponent and exact coordinates remain open.

[Stage 41 — Independent stiffness and thickness parameters](docs/41_INTERVAL_RECOVERY.md) gives a real stress integral and an exact-moment rule for all winning intervals throughout the Stage 40 release test. A further smallness test selects the transverse edges uniformly in thickness ratio. The active-contact extension uses limits. No general finite closed form is claimed.

[Stage 40 — Uniform release and split-mode placement](docs/40_UNIFORM_RELEASE.md) gives a sufficient contact test independent of thickness contrast, a two-moment stress representation and a finite candidate rule for small simultaneous positive stiffness and thickness splitting, including clipping transitions. The stress representation still needs continuum response entries and integrals.

[Stage 39 — Stress plateau and contact boundary](docs/39_MODE_RESOLVED_CONTACT.md) gives a saturation threshold for equal thicknesses in a positive weak-shear range. At first saturation every optimal site admits both complete contact and interior opening in different critical modes. For general thicknesses it constructs the whole mode-specific boundary by closed-cell and distance limits and gives finite tests for persistent opening components. The general evaluation still requires limits.

[Stage 38 — Quadratic placement accuracy](docs/38_ENVELOPE_PLACEMENT.md) gives a mode-independent placement error bound with certified site intervals, a three-trial dual and a separate degree-22 improvement of the reference stress and site exclusions. Exact general coordinates and the full contact boundary remain open.

[Stage 37 — Transport and quadratic placement bounds](docs/37_QUADRATIC_PLACEMENT.md) proves semiconcavity of the continuum site stress for all modeled stiffnesses, gives a three-slope optimality test and reduces a finite upper placement envelope to line intersections. Equation (37.6) transfers adaptive contact compression to a direct stress bound under a single low mode and finite dual masses. General finite closed-form placement is still open.

[Stage 36 — Positive contact quadrature](docs/36_POSITIVE_CONTACT_QUADRATURE.md) gives a finite matrix stress certificate conditional on continuum response entries. For finite positive pressure it proves a squared support error bound of order $N^{-2}$ with at most $33N$ nodes per direction. The general finite closed-form optimum remains open.

[Stage 35 — Finite expansions and the shear tail](docs/35_FINITE_RANK_OBSTRUCTION.md) proves strict stress error for every fixed polynomial trial space. Nonzero axial shear requires infinite separation rank at patch corners, and an active normal force obstructs finite gap rank at the bolt. Equations (35.2)–(35.3) bound omitted bending energy. These results leave general finite closed-form placement open.

[Stage 34 — Joint scalar solution test](docs/34_JOINT_SOLUTION_TEST.md) combines the optimum stress, all maximizing sites, critical ray coordinates and pointwise gap in one absolutely convergent residual. It supplies two-sided gap estimates from a scalar observation penalty. The [rational calculator](verification/probes34.py) assembles polynomial plate trials and finite probe envelopes. Exact continuum evaluation still requires limits.

[Stage 33 — Finite coordinates and gap error](docs/33_CRITICAL_FIELD_COORDINATES.md) gives a geometry-based grid that distinguishes every critical ray for all bolt positions and stiffnesses, an explicit pointwise error certificate, and a compatible-strain support construction. Realized directions, exact general maximizing sites and the full contact boundary still require a continuum calculation.

[Stage 32 — Width obstruction beyond algebraic formulas](docs/32_WIDTH_OBSTRUCTION.md) studies optimal stress, a longitudinal optimizer selection and a physical shear contact switch. It excludes finite piecewise solutions in specified linear differential classes, including fixed exponential frequency lists and a separate bounded-complexity result for variable rates. It does not exclude arbitrary special functions or give the full spatial free boundary.

[Stage 31 — Two-sided algebraic stress certificates](docs/31_STRAIN_CERTIFICATES.md) gives a four-row physical normal/shear bound for any aspect ratio, a refining strain-based lower hierarchy, and an all-critical-mode opening test. The [calculator](verification/cells31.py) implements the two-cell bounds. The refining construction needs limits and does not give a finite general optimizer or contact boundary.

[Stage 30 — Opening and coordinate obstruction](docs/30_OPENING_AND_COORDINATES.md) proves exact interior separation and a two-or-four-site classification at every fixed aspect ratio for sufficiently small jointly scaled positive stiffnesses and thickness contrast. It also excludes a universal algebraic longitudinal optimizer selection, even with geometry-dependent constants. This does not rule out inverse trigonometric or general special-function formulas. The full finite evaluation for arbitrary parameters remains open.

[Stage 29 — Optimal edge distance and opening](docs/29_EDGE_LOCATION_AND_CONTACT.md) gives a finite transverse exclusion for an explicit spring range, the sharp large-width optimal stress deficit, uniqueness of the oriented critical mode at each optimum for sufficiently wide unequal plates in that range, and a bounded strip containing possible contact away from the supports. A separate fixed-site result includes hard normal and shear ties. The precise general optimum coordinates and contact boundary remain unresolved.

[Stage 28 — Interacting edge fields](docs/28_EDGE_INTERACTION.md) proves a finite-width stress bound, non-algebraicity in width alone for a fixed positive spring family, a uniform exponential limit including hard connectors, and a sufficient strip-opening test for unequal thicknesses. The full finite-width contact boundary and general maximizing coordinates remain open.

[Stage 27 — Critical fields and limits of algebraic closure](docs/27_GENERAL_PROJECTION_AND_WIDTH.md) gives a projection test at any spectral index, error bounds for gap recovery, an elementary upper trial and a wide-plate limit uniform in site and stiffness. It proves that the general optimum stress cannot be a finite piecewise algebraic function of the inputs, even for strictly positive normal and axial stiffness. This does not exclude transcendental special functions.

[Stage 26 — General one-bolt theorem](docs/26_GENERAL_ONE_BOLT.md) applies to arbitrary dimensions and thickness ratios in the fully overlapping rectangular family. It proves a strict common-sector ceiling for unequal thickness, eliminates the common field across its first pole and gives inverse stiffness tests even with multiple negative individual-plate modes. Spatial contact and general optimal coordinates still require a continuum calculation.

The strongest current reference bounds are in [Stage 38](docs/38_ENVELOPE_PLACEMENT.md), extending [Stage 23](docs/23_ONE_BOLT_COMMON_POLE.md). For the reference plates and normal stiffness at least 100000 N/mm and axial shear stiffness at least 500000 N/mm, including hard limits, the optimum stress lies strictly between 0.523 and 0.582 MPa. Every optimal point has 196 < x < 388 mm and |y| < 60 mm. The site (325,0) is a lower-bound witness only.

[Stage 24](docs/24_ONE_BOLT_SERIES.md) gives exact series for box stresses, optimizer coordinates with ties, and signed critical fields. These involve infinite limits. The finite closed-form continuum optimizer, the evaluated hard-pin contact boundary and the full weak-jump root classification are still open. No uniqueness is assumed.

[Stage 25](docs/25_FORCE_SIGNS_AND_CONTACT.md) gives the force signs on both critical rays, a contact exclusion at one shear-patch edge, non-atomic pressure at the patch perimeter, a fixed-site normal saturation criterion and a quantitative optimal shear-gain bound. These results retain the full unilateral model.

## Research stages

- [Stage 1 — Zero connectors](docs/01_ZERO_CONNECTORS.md): exact Lévy solution, first-mode proof, contact theorem and reference calculation.
- [Stage 2 — One connector](docs/02_ONE_CONNECTOR.md): exact Green representation, scalar secular equation, weak-stiffness optimal placement, hard ceiling, full contact reduction and simple shear extension.
- [Stage 3 — All stiffnesses, contact and design recovery](docs/03_ALL_STIFFNESS_CONTACT.md): strict monotonicity, explicit contact-free bound, exact algebraic contact projection, hard ceilings and convergent global site recovery.
- [Stage 4 — Normal and shear](docs/04_ONE_CONNECTOR_SHEAR.md): exact membrane condensation, midpoint theorem and weak-stiffness location phase boundary.
- [Stage 5 — General one-connector placement](docs/05_ONE_CONNECTOR_PLACEMENT.md): exact equal-thickness sector split, joint thickness/stiffness phase law, quadratic contrast law and two-sided global site recovery, including hard normal pins.
- [Stage 6 — Finite phase criteria and hard saturation](docs/06_FINITE_PHASE_AND_SATURATION.md): coupled gap reduction, target shear and contact thresholds, exact local midpoint curvature transition, hard saturation transform and finite-force criterion.
- [Stage 7 — Local hard-pin structure and site exclusion](docs/07_LOCAL_CONTACT_AND_HARD_SITE.md): exact local operator split, finite-force/isolated-zero equivalence, logarithmic gap, ordinary pressure non-atomicity, moving-critical force law, and elementary hard-site exclusion.
- [Stage 8 — Radial singularity restrictions and improved hard-site bounds](docs/08_RADIAL_CONTACT_AND_SITE_BOUNDS.md): exact circular-mean transform, slow-growth exclusion, strict comparison of alternative hard sites and five-harmonic quartic design bounds.
- [Stage 9 — Infinite hard reactions and singular site sensitivity](docs/09_SINGULAR_CONTACT_AND_SITE_SENSITIVITY.md): exact site derivative, global existence of infinite-force sites, homogeneous 3/2 slit classification, local cell saturation and nineteen-harmonic hard bounds.
- [Stage 10 — Global slit transfer and optimal-site saturation](docs/10_GLOBAL_SLIT_TRANSFER_AND_SELECTION.md): exact radial cell optimizer, explicit unrestricted bounds, completed cell, two-sided transfer under strong annular slit convergence, and exact optimized inverse-stiffness selection.
- [Stage 11 — Exact unrestricted slit cell and contact-release length](docs/11_EXACT_SLIT_CELL_AND_RELEASE.md): elementary nonradial solution, exact universal coefficient, global variational certificate, finite-disk error, conditional strong field and contact convergence, and explicit stress/location/release laws.
- [Stage 12 — Direct global normal–shear placement](docs/12_DIRECT_ONE_CONNECTOR_OPTIMUM.md): exact coupled target comparison, uniform contact certificate, closed Green derivative bounds and strict global location proof. For the reference geometry, every 0 < kn <= .001 N/mm and 0 <= ksx <= 4000 kn has precisely the two alternative optimal sites (500,+/-70) mm, with interval-checked inequalities. Strict weak-stiffness corner and balancing selection also developed.
- [Stage 13 — Direct placement from weak to hard with shear](docs/13_HARD_NORMAL_SHEAR_PLACEMENT.md): three extended exact mid-edge wedges, finite strong-shear midpoint exclusion, coupled harmonic polynomial certificates and interval-verified hard-normal location/value bounds for physical shear up to 1000 N/mm.
- [Stage 14 — Finite placement and double-hard departure](docs/14_TRANSITION_AND_DOUBLE_HARD_PLACEMENT.md): exact mid-edge coordinates for 0<kn<=.001 and ksx<=295000 kn, one-target transition criterion with 295<kdep(.001)<416, exact footprint Green integration, complementary membrane bound, and strict exclusion of midline, center strip and end regions for kn>=100000 and ksx>=500000, including both hard limits.
- [Stage 15 — Discontinuous global transition](docs/15_WEAK_TRANSITION_JUMP.md): exact transverse reduction for bounded weak ratios, uniform second-order global price/location law, reference discontinuous first departure theorem with interval checks, safe membrane resultant bound, and stronger large-stiffness witness above .49070 MPa.
- [Stage 16 — Hinge-side jump and eventual corner](docs/16_JUMP_LOCATION_AND_CORNER.md): stronger analytical membrane residual bound, nonsingular Fourier phase objective, global interval exclusion to 5<=x<215 mm, jump exceeding 285 mm, bracket 19.4<B_min<22.773, monotone leading phase envelope and exact finite-small hinge corner for fixed delta>=100000.
- [Stage 17 — Interior first jump and ceiling crossing](docs/17_INTERIOR_JUMP_AND_CEILING.md): exact complementary Airy stress certificates, coupled membrane lower bound, first-jump localization 8<x<110 mm and 19.4<B_min<20.30, strict attainable stress above .500 MPa in the large-normal/shear regime, and exclusion of the full 467<=x<=533 strip.
- [Stage 18 — Cellwise membrane and above-ceiling placement](docs/18_CELLWISE_AND_ABOVE_CEILING.md): exact two-component primal membrane cell bounds, first-jump localization 13<x<70 mm, .503 MPa coupled stress witness and two-harmonic transverse-dependent central exclusion (all-y strip 454<=x<=546).
- [Stage 19 — Joint Bernstein and coupled above-ceiling placement](docs/19_JOINT_BERNSTEIN_PLACEMENT.md): strict first-jump interval 18.75<x<43.25 mm and 20.14<B_min<20.21, exact two-amplitude pinned-gap trial above the normal ceiling, central exclusion 437<=x<=570 in the large-stiffness regime, and an a posteriori membrane derivative bound.
- [Stage 20 — Analytic stationary sites and hard placement](docs/20_STATIONARY_AND_HARD_PLACEMENT.md): analytic finite stationary-root reduction, compliance curvature and full-contact site derivatives, signed capacity above the common ceiling, 21<x_jump<39.75 mm and 20.1686<B_min<20.208, .523 MPa hard-regime witness and wider two-coordinate exclusions.
- [Stage 21 — Strict reflection selection and adaptive gap placement](docs/21_STRICT_REFLECTION_PLACEMENT.md): strict shear improvement above the common ceiling, rational full-interval membrane reflection inequality, complete elimination of the roller-side branch, and new global hard-regime localization 180<x<395 mm, |y|<69 mm (230<x<325 for |y|>=60).
- [Stage 22 — Common-mode compliance and optimal placement](docs/22_COMMON_MODE_PLACEMENT.md): closed shear elimination for both contact signs, an inverse placement law and sharper strong-stiffness bounds of 191 < x < 392 mm, |y| < 66 mm and 0.523 < optimal stress < 0.590 MPa.
- [Stage 23 — One bolt at the common stress](docs/23_ONE_BOLT_COMMON_POLE.md): common-stress shear threshold, finite-face stiffness paths, critical-ray count and sharper placement exclusions.
- [Stage 24 — One-bolt series](docs/24_ONE_BOLT_SERIES.md): root-free stress series, coordinate selection, all tied locations and contact-field reconstruction.
- [Stage 47 — Joint physical stiffness dual](docs/47_JOINT_STIFFNESS_DUAL.md) and [rational checks](verification/one_bolt_45_47_checks.py).
- [Stage 46 — Rigid-backing limit](docs/46_RIGID_BACKING_LIMIT.md) and [rational checks](verification/one_bolt_45_47_checks.py).
- [Stage 45 — Direct integral reconstruction](docs/45_DIRECT_INTEGRAL_RECONSTRUCTION.md) and [rational checks](verification/one_bolt_45_47_checks.py).
- [Stage 44 — Nodal contact error](docs/44_NODAL_CONTACT_ERROR.md) and [rational checks](verification/nodal44_checks.py).
- [Stage 43 — All-mode contact error](docs/43_ALL_MODE_CONTACT_ERROR.md) and [algebraic checks](verification/hard_contact42_43_checks.py).
- [Stage 42 — Uniform hard limit](docs/42_UNIFORM_HARD_LIMIT.md) and [algebraic checks](verification/hard_contact42_43_checks.py).
- [Stage 41 — Interval recovery](docs/41_INTERVAL_RECOVERY.md) and [rational moment tests](verification/locations41.py).
- [Stage 40 — Uniform release and split-mode placement](docs/40_UNIFORM_RELEASE.md) and [rational checks](verification/split40.py).
- [Stage 39 — Mode-specific contact](docs/39_MODE_RESOLVED_CONTACT.md) and [cell and rank checks](verification/contact39.py).
- [Stage 38 — Envelope placement](docs/38_ENVELOPE_PLACEMENT.md), [interval placement calculator](verification/envelope38.py) and [reference checker](verification/refine38.py).
- [Stage 37 — Quadratic placement bounds](docs/37_QUADRATIC_PLACEMENT.md) and [rational vertex calculator](verification/placement37.py).
- [Stage 36 — Positive contact quadrature](docs/36_POSITIVE_CONTACT_QUADRATURE.md) and [rational recombination code](verification/pressure36.py).
- [Stage 35 — Finite expansions and shear tail](docs/35_FINITE_RANK_OBSTRUCTION.md) and [checks](verification/rank35.py).
- [Stage 34 — Joint solution test](docs/34_JOINT_SOLUTION_TEST.md) and [rational plate probe checks](verification/probes34.py).
- [Stage 33 — Critical field coordinates](docs/33_CRITICAL_FIELD_COORDINATES.md) and [grid and error checks](verification/cells33.py).
- [Stage 32 — Width obstruction](docs/32_WIDTH_OBSTRUCTION.md) and [coefficient and determinant checks](verification/obstruction32.py).
- [Stage 31 — Strain certificates](docs/31_STRAIN_CERTIFICATES.md) and [two-cell bounds](verification/cells31.py).
- [Stage 30 — Opening and coordinate obstruction](docs/30_OPENING_AND_COORDINATES.md) and [phase checks](verification/phases30.py).
- [Stage 29 — Edge location and contact](docs/29_EDGE_LOCATION_AND_CONTACT.md) and [dimensionless calculator](verification/location29.py).
- [Stage 28 — Edge interaction and opening](docs/28_EDGE_INTERACTION.md) and [width checks](verification/edge28.py).
- [Stage 27 — General projection and width theorem](docs/27_GENERAL_PROJECTION_AND_WIDTH.md) and [projection checks](verification/projection27.py).
- [Stage 26 — General common-field elimination](docs/26_GENERAL_ONE_BOLT.md) and [rational modal checks](verification/general26.py).
- [Stage 25 — Force signs and contact](docs/25_FORCE_SIGNS_AND_CONTACT.md) and [interval and sign checks](verification/signs25.py).
- [Placement bounds](verification/placement23.py), [common stress and contact changes](verification/pole23.py), [series checks](verification/series24.py).
- [Stage 22 interval certificates](verification/placement22.py) and [rational cone checks](verification/cone22.py).
- [Verification and scope](verification/README.md): reference numerical checks and limitations.
- [Original reproduction script](verification/reference.py): independent floating-point calculation (NumPy/SciPy).
- [Advanced checks](verification/advanced.py): contact-free bound, hard bilateral roots, explicit upper trials and one-contact-point relaxations.
- [Local reflection checks](verification/local_reflection_certificate.py): rational Airy extension and exact degree-15 Bernstein signs on ten transverse cells.
- [Roller upper checks](verification/roller_upper_certificate.py): residual compliance recheck and 214 interval trial cells at .58 MPa.
- [Adaptive gap checks](verification/adaptive_gap_certificate.py): rational nonnegative gap weights and interval placement exclusions.
- [Stationary and hard placement checks](verification/stationary_and_hard_placement.py): equivalent separately executed refined rational and interval comparisons for Stage 20.
- [Joint placement checks](verification/joint_placement_certificates.py): rational Airy/primal and interval joint Bernstein and coupled above-ceiling certificates.
- [Cellwise and above-ceiling checks](verification/cellwise_placement.py): exact rational membrane cell work and interval Green/above-ceiling trial comparisons.
- [Interior jump and ceiling certificates](verification/interior_jump_and_ceiling.py): rational Airy energies and interval checks of the new location, .500 MPa witness and central-strip exclusion.
- [Jump location certificates](verification/jump_location_certificates.py): executed equivalent 55-digit interval checks of the new location, reflection and corner sufficient bounds.
- [Weak transition jump checks](verification/weak_transition_jump.py): 1024-mode interval comparisons of midpoint and corner transition coefficients and stronger coupled stress witness.
- [Placement transition checks](verification/placement_transition.py): executed 85-digit interval and symbolic checks of Stage 14, including both strong-shear comparisons and polynomial exclusions.
- [Hard normal/shear certificates](verification/hard_normal_shear_certificates.py): executed equivalent interval checks of Stage 13 coupled trial polynomial signs, center Green signs, phase exclusions and extended exact wedges.
- [One-connector optimum interval certificate](verification/one_connector_optimum_interval.py): standalone executed mpmath interval verification of the finite normal–shear reference wedge and optimal stress bracket.
- [Placement checks](verification/placement_checks.py): executed closed-form matrix and optimizer checks for the joint near-equality regime.
- [Finite phase checks](verification/finite_phase_checks.py): bilateral hard coefficients, truncation-controlled contact witness and algebraic identities.
- [Local contact checks](verification/local_contact_checks.py): circular mean identity, admissible three-harmonic upper trial, reference central Green sign and site exclusion.
- [Radial and site checks](verification/radial_and_site_checks.py): radial integral, five-harmonic expansion, quartic and Bernstein sign diagnostics.
- [Exact slit cell checks](verification/exact_slit_cell_checks.py): executed symbolic and quadrature checks of the exact unrestricted solution and coefficients.
- [Cell transfer checks](verification/cell_transfer_checks.py): executed symbolic and numerical identities for the radial cell and explicit dual bound.
- [Singular and site checks](verification/singular_site_checks.py): symbolic configurational integral and rational nineteen-harmonic expansion / Bernstein tests (requires SymPy).

These are research notes reconstructed from the two preceding chat stages, not verbatim UI transcripts or independently peer-reviewed theorems. Equations and numerical tables are retained; interactive figures are represented by their underlying formulas. Stages 3–47 extend the original notes; their final sections distinguish closed formulas, exact convergent solutions and remaining open classifications.

Related earlier project: [analytical-1](https://github.com/alirezaazimi593-cyber/analytical-1). The partially overlapping periodic model in that repository is distinct from this finite, fully overlapping model.
