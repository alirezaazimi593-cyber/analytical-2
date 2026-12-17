# Stage 67 — Specialization to finite positive springs with both forces active

[Two-carrier regime](30_OPENING_AND_COORDINATES.md) · [Switch](32_WIDTH_OBSTRUCTION.md) · [Non-Liouvillian root](66_LIOUVILLE_BARRIER.md) · [Checks](../verification/liouville66_68.py)

## 1. Scope of the impossibility result

For the project's general rectangular family there is no universal finite piecewise **tame Liouvillian** expression for any of the following:

1. fixed-site stress, even in the weak unequal-thickness regime with nonzero normal **and** axial forces,
2. optimal stress over a positive-area site rectangle, even when both forces are nonzero at every optimizer,
3. a choice of one maximizing longitudinal coordinate in that regime,
4. the positive physical shear stiffness at the equal-plate opening switch,
5. the ratio of normal to axial shear force on a specified opening mode even at fixed unequal thicknesses.

Here “tame Liouvillian” means a family built in a common o-minimal expansion of the real field containing restricted analytic functions and exp, with a finite differential tower **in the width variable** as defined below. In particular this rules out finite real arithmetic, algebraic functions, arbitrary finite exp/log nesting, bounded-argument trigonometric branches, real powers via log, finite comparisons including exact zero tests, and definable primitives in width. Parameters independent of width may be arbitrary definable coefficients. As usual the operations must be defined on the claimed input ranges. This does not exclude arbitrary non-Liouvillian special functions, unrestricted oscillatory auxiliaries or implicit solutions. The restriction on the family matters even if every width slice is simple. A limit of functions that happen individually to be elementary cannot be presumed elementary.

The background is [o-minimality of the real field with restricted analytic functions and exp](https://experts.mcmaster.ca/scholarly-works/4008878) and the study of [gradient limits for definable families](https://doi.org/10.1137/24M1638306). The differential-field argument below is supplied explicitly. No valuation or closure theorem about this plate is assumed.

## 2. A specialization lemma for width towers

Let $z$ vary on a one-sided germ of an open width interval, and take positive parameters approaching zero in a specified order, the innermost tending to zero first. A statement about these germs means “for all sufficiently close $z$, for all sufficiently small outer parameters, ... for all sufficiently small inner parameters”, with later bounds allowed to depend on earlier variables. Work with definable functions in this order, identified if equal eventually. Definability and one-variable monotonicity at each step ensure that each definable alternative has an eventual truth value. Real germs form an ordered field: an eventually nonzero germ has a reciprocal. Adding $i$ gives an algebraically closed field, since roots of a polynomial can be selected definably, for instance by sorting real and imaginary parts. Differentiation $D$ in $z$ is well defined by definable piecewise differentiability. For precision, an eventual set contains an eventual open cell by cylindrical cell decomposition in this variable order. Hence equality eventually gives equality of the partial derivatives eventually.

Start a tower with all width-independent definable parameter germs and $z$. Allow algebraic extensions, primitives $Dt\in K$, and nonzero elements with $Dt/t\in K$ at each step over the preceding field $K$. All elements are required to be definable. Finite case distinctions select one branch on the germ. A formula involving trigonometric functions on bounded intervals can use the complex exponential of an imaginary argument there, whose logarithmic derivative is known. Logarithms require only a primitive. This describes the class used in Section 1.

**Lemma.** If the successive parameter limits of a member exist finitely in the stated order, its resulting width germ is Liouvillian over $\mathbb C(z)$.

**The innermost residue.** Write $r$ for the innermost parameter. A real germ has a finite or infinite limit as $r\downarrow0$ with earlier variables fixed, by o-minimality. Classify complex germs by their modulus. Those with finite limit form a valuation ring, with ideal of germs tending to zero. The residue map is the pointwise limit, itself definable in the earlier variables. This ring and ideal are preserved by $D$, and taking residue commutes with $D$.

To check the last assertion subtract the finite limit, considered as a function independent of $r$, and take a real component $b\to0$. If $D b$ did not tend to zero on the germ, the definable extended limit of $D b$ would have strict sign there. Fix the other parameters locally and vary $z$ on a small interval in an open cell of that sign. On a smaller interval the magnitude of the limiting derivative is bounded below by some positive constant. The derivative then has that sign and at least half the bound for all sufficiently small $r$ at each $z$. By definable choice the positive cutoff in $r$ can be chosen as a definable function of $z$. On a closed nontrivial subinterval of continuity it has positive minimum. The mean value theorem there contradicts convergence of $b$ to zero at both endpoints. Undefined derivatives on cell walls do not interfere: include differentiability at the point in the eventual cutoff condition and restrict first to an open cell where it holds eventually. This proves the assertion separately on both components.

**Passing a tower through the residue.** Take relative algebraic closures between steps. The residue of the initial coefficient field with $z$ adjoined is contained in the earlier width-independent coefficient field with $z$ adjoined: for a ratio of polynomials in $z$, divide each polynomial by a coefficient of largest modulus. The normalized polynomial has a nonzero polynomial residue since at least one coefficient has modulus one. Its residue cannot vanish identically as a germ in $z$ with width-independent coefficients (equivalently differentiate the polynomial to its highest nonzero degree). The ratio of the two discarded scalars is therefore finite for a bounded quotient. Algebraic extension gives at most algebraic residue extension by normalizing the coefficients in a polynomial relation in the same way, using a coefficient of largest valuation-ring magnitude. Such a comparison concerns $r$-growth at fixed earlier variables. A nonzero residue coefficient survives.

Let $K$ now be algebraically closed and $t$ one transcendental tower step. If for some $a\ne0,b\in K$ the affine coordinate $w=at+b$ has finite residue $\bar w$ transcendental over the residue field $\bar K$, then the entire residue of $K(t)$ is $\bar K(\bar w)$. Indeed apply polynomial normalization in $w$ as above. Write $Dw=A w+B$ with $A,B\in K$, using the tower rule. Both coefficients have finite residues. Otherwise divide by the larger unbounded coefficient; the left side has residue zero by derivative compatibility while the right gives a nontrivial affine relation on $\bar w$. Consequently
$$
D\bar w=\bar A\bar w+\bar B .
$$
This is a Liouvillian step in the following precise sense. If the original step was exponential or primitive, the transformed linear equation may be solved abstractly by a homogeneous exponential and a primitive. For iteration through more parameters we retain the affine rule $Dt=A t+B$ as an allowed intermediate step. It is stable under every affine change of generator, so no additional definability assumption on an integrating factor in the parameter family is required.

If there is no such $w$, every bounded rational expression in $t$ has residue in $\bar K$. Here are details. Factor numerator and denominator into linear factors over $K$. Among their finitely many centers choose $c$ with $|t-c|$ smallest on the germ. If some scalar multiple of $t-c$ has nonzero finite residue, normalize this factor and all others using their differences from $c$. Each ratio $(t-d)/(t-c)$ with comparable size has residue in $\bar K$ by the affine hypothesis; larger factors are asymptotic to $c-d$. The product after removing scalar factors has residue in $\bar K$ and nonzero, proving the claim. If no scalar multiple is a unit, every $d\ne c$ has $|c-d|/|t-c|$ tending to zero or infinity. Thus each factor is asymptotic to $t-c$ or $c-d$. A nonzero finite residue of the whole quotient would require a scalar times $(t-c)^m$ to be a unit. For $m\ne0$ this contradicts the hypothesis by taking a scalar root in $K$. For $m=0$ only a scalar residue remains. Constants and zero residues are immediate. The affine hypothesis here uses that the residue of an algebraically closed valued field is algebraically closed, which also follows by lifting a monic polynomial: no root of a monic polynomial with bounded coefficients can be unbounded.

This proves that one residue produces at most a tower of definable algebraic and affine differential steps over the earlier coefficient field with $z$. Repeat for all remaining parameters. At the final width germ each affine step is Liouvillian: on a small ordinary interval use $P=\exp(\int A\,dz)$ and $t=P(c+\int B/P\,dz)$. Alternatively work in a differential extension admitting these primitives. For the finite tower one can restrict to a common ordinary interval: proceed inductively from rational functions, take simple local branches of separable algebraic equations off their discriminant zeros and solve the affine equations there. Definability lets one shrink the one-sided interval at each step to keep the chosen branches and derivative equations valid. Thus the final outputs have Liouvillian germs with complex constants. This proves the lemma.

## 3. Application to stress with genuinely active springs

Fix $L,E,\nu,t_1$ and vary $z=\pi b/(2L)$ in a small positive interval. Choose a positive-area admissible site rectangle with $x_e<L/4$ and fixed outer transverse coordinate $y_b>0$. Choose a longitudinal patch half-size $h_x$ smaller than $x_e$. Take
$$
t_2=t_1(1+\tau d_0),\quad n=\tau n_0,\quad k_{sX}=\tau s_0,\qquad d_0,n_0,s_0>0 .
$$
Both physical shear components are included and the free transverse translation cancels the transverse row. In Stage 30 notation $d=d_0\sigma_0(z)$, which does **not** enter the physical input formula. At any fixed off-midpoint site the two limiting relative/common components in (X3) are strictly positive. The normal row acts on the first and the axial bending row on the second, with nonzero factors since $\sin(qx)$ and $\cos(qx)$ are nonzero there. Stage 30's opening theorem and (X2) therefore give nonzero physical forces at small positive $\tau$. The fixed-site stress tends to $\sigma_0(z)$.

For the optimal stress choose the ratio $s_0/n_0$ and small positive transverse patch half-size $h_y$ so that the limiting balance at $d_0=0$ is near $L/4$. The formula in the next section makes this explicit. Then for small fixed $d_0>0$ the two candidate sites stay strictly interior longitudinally and away from midlength. All winning sites have both forces nonzero for sufficiently small positive $\tau$, and their stress tends to the same free stress. Pointwise eventual validity for each width suffices. One can also obtain the limiting stress directly by the free lower bound and a thin first-carrier trial with uniformly $O(\tau)$ added work.

Any proposed tame Liouvillian formula for either finite-spring stress now has a finite $\tau\downarrow0$ limit and would give a Liouvillian $\sigma_0(z)$ by Section 2. This contradicts Stage 66. The use of specialization is essential: a formula singular at zero stiffness is not assumed to be defined there.

## 4. Recovering the free root from a longitudinal selector

Take the nested order $\tau\downarrow0$ first, $d_0\downarrow0$ second and $h_y\downarrow0$ last. Each positive input is a true unequal-thickness, nonzero-stiffness problem. For any proposed optimizing selector $x$ use $u=\sin^2(qx)$, $q=\pi/L$, which removes the longitudinal reflection. By (X3) and its interior maximization formula, after the first two limits
$$
\frac{u}{1-u}=\frac{s_0}{n_0}(t_1 q/2)^2\operatorname{sinc}^2(qh_x)\,J(h_y)^2,\qquad
J(h)=\frac{1}{2h\Phi(y_b)}\int_{y_b-h}^{y_b+h}\Phi(Y)\,dY.
$$
This integral only identifies the physical observation in the proof. Choose the constant prefactor one; $J\to1$ gives the claimed strict interior regime. For each of the positive widths $h,2h$ form the output $\sqrt{u/(1-u)}$ **before** any limits and call these expressions $j_h,j_{2h}$. Their first two successive limits are $J(h),J(2h)$. The limiting positive first profile satisfies
$$
J(h)=1+\frac{\Phi''(y_b)}{6\Phi(y_b)}h^2+
\frac{\Phi^{(4)}(y_b)}{120\Phi(y_b)}h^4+O(h^6).
$$
Apply the lemma to $6(j_h-1)/h^2$ and $10(j_{2h}-4j_h+3)/h^4$. The final outputs would be Liouvillian functions $A_2=\Phi''/\Phi$ and $A_4=\Phi^{(4)}/\Phi$ at $y_b$. The scalar plate equation gives
$$
\boxed{\eta_1^2=1-2 A_2/q^2+A_4/q^4 .}
$$
This contradicts Stage 66. Therefore even a selector allowed to switch arbitrarily among the actual tied candidates by finitely many tame tests cannot have the stated form. One does not need to assume continuity of the selection.

## 5. Switch and limits of the exclusion

For the equal-plate physical switch at a fixed off-midpoint site use (Y3) of Stage 32. The ratio $k_{\rm sw}/\tau$ tends to a known positive width-independent factor times $J(h)^{-2}$. Normalize by that factor and take the reciprocal square root. The same two footprint widths, now with just the $\tau$ and $h$ limits, give the same contradiction. Thus even a parameter-space contact transition is obstructed.

## 6. A scale-free force obstruction with fixed unequal thicknesses

Fix $t_2>t_1$, $0<x<L/2$ and transverse coordinate $y_b$ strictly inside the plate. Let the physical stiffnesses be $\tau n_0,\tau s_0$ with positive constants. As $\tau\downarrow0$, normalized modes converge strongly to the first thin-plate mode in the positive orientation with the second plate zero. Indeed the free lower bound and that trial force convergence of the bending energy, and simplicity and gap positivity fix the sign. Membrane strains vanish by the same comparison, hence the axial membrane observation tends to zero by the hinge condition and Korn's inequality. Both forces are nonzero for small positive $\tau$. With the sign convention of Stage 58,
$$
\frac{F_N}{F_X}\longrightarrow
\frac{2n_0\tan(qx)}{s_0 t_1q\operatorname{sinc}(qh_x)}\,\frac1{J(h_y)} .
$$
No measurement of the mode amplitude enters. A tame Liouvillian formula for this ratio at positive stiffnesses, or simultaneous such formulas for both forces in a common nonzero normalization, would yield the same two-width contradiction as in Section 4. In this application $\tau$ and $h_y$ suffice, and the thicknesses never approach equality. This supplies an obstruction directly on the bolt observations, independently of any proposed formula for stress.

No conclusion is drawn here about a formula containing a suitably chosen non-Liouvillian special function. Nor does a non-Liouvillian observable imply nonexistence of an asymptotic coefficient. These are logically separate questions.
