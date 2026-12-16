# Stage 32 — A width obstruction beyond algebraic formulas

[Free equation](01_ZERO_CONNECTORS.md) · [Equal-plate sectors](12_DIRECT_ONE_CONNECTOR_OPTIMUM.md) · [Two-carrier branches](30_OPENING_AND_COORDINATES.md) · [Checks](../verification/obstruction32.py)

## 1. Statement

Consider the complete rectangular one-bolt family with common prescribed axial stress, simply supported transverse ends, free longitudinal edges, Stage 4 membrane restraints and unilateral frictionless contact. Write $q=\pi/L$, $z=qb/2$ for the width variable. Use fixed physical clearances from the edges and a fixed positive-area rectangular footprint. The two thicknesses, $E$, $\nu$ and the spring stiffnesses are constants when differentiating in $z$.

The following exclusion concerns a precisely specified meaning of a formula. Fix **any finite list** of complex frequencies $\omega_1,\ldots,\omega_m$, including the empty list. Write

$$\mathcal K=\mathbb C(z,e^{\omega_1 z},\ldots,e^{\omega_m z}).$$

Call a branch linearly differential over this field if it satisfies a nonzero homogeneous linear ordinary differential equation of finite order with coefficients in $\mathcal K$. The empty list gives the usual D-finite class. Coefficients and orders may vary with non-width data. Section 6 fixes the frequency list across the parameter neighborhood. Section 7 also treats varying frequencies under a uniform bound on cleared equation complexity.

**Result.** No universal finite piecewise formula of this class gives any of the following over the full input family:

1. Optimal first stress, even at strictly positive normal and axial shear stiffnesses.
2. A selection of one maximizing longitudinal coordinate, even allowing ties and strictly unequal thicknesses.
3. The physical axial shear stiffness at the equal-plate switch between full coincidence and interior opening, as a function of width and prescribed positive normal stiffness.

For 1 and 2, the proof gives actual finite positive parameter pairs where the required branch does not satisfy such an equation on any subinterval of a width interval. For 3 the switch is defined in Section 5. This is a result on a **contact transition in parameter space**, not a theorem that every spatial contact boundary lacks an elementary parametrization.

The excluded class contains algebraic functions of the field elements, their primitives, and finite sums and products of such functions. In particular it includes ordinary trigonometric and hyperbolic functions of fixed linear arguments, and logarithms or inverse trigonometric functions of algebraic field elements where locally defined. To see the closure claims, the derivatives of a branch obeying a linear ODE span a finite-dimensional vector space over the differential field. Sums and products use sums and tensor products of these spaces. A primitive adds at most one generator. Algebraic extensions in characteristic zero are closed under differentiation by implicit differentiation. This argument does not give closure under arbitrary composition, quotients of general solutions, or inverses of arbitrary transcendental maps.

## 2. The exact analytic structure at large width

Let $h=1-\nu$, $a(u)=\sqrt{1-u}$, $c(u)=\sqrt{1+u}$, $R(u)=(u-h)/(u+h)$, $S(u)=a(u)/c(u)$, and $F=R^2-S$. Let $t$ be the half-line root $F(t)=0$ in $(h,1)$. Write $\alpha=2a(t)$, $\beta=2c(t)>\alpha$. For the first scalar carrier parameter $\eta=\eta(z)$, equation Z1 becomes

$$
R(\eta)^2=S(\eta)\frac{1-p}{1+p}\frac{1+r}{1-r},
\qquad p=e^{-2za(\eta)},\quad r=e^{-2zc(\eta)}.
$$

There is an analytic germ $\eta=T(p,r)$ at zero with $T(0,0)=t$ and
$B=T_p(0,0)=-2S(t)/F'(t)\ne0$. The first branch approaches $t$ by Stage 27. Set

$$x=z e^{-\alpha z},\qquad y=z e^{-\beta z},\qquad w=1/z,\qquad
\eta=t+w V,\quad p=w P,\quad r=w Q.$$

The new unknowns solve

$$
V=\frac{T(wP,wQ)-t}{w},\quad
P=x\exp\left(-2\frac{a(t+wV)-a(t)}{w}\right),\quad
Q=y\exp\left(-2\frac{c(t+wV)-c(t)}{w}\right).
$$

All quotients have removable singularities. The Jacobian of the residuals in $(V,P,Q)$ is triangular with unit diagonal at the origin. Hence $V,P,Q$ are analytic in $(x,y,w)$ there. The physical branch enters this germ by U6, which gives $z(\eta-t)\to0$. On $y=w=0$,

$$V=BP,\qquad P=x\exp(\chi P),\qquad \chi=B/a(t)\ne0.\tag{Y1}$$

For any analytic observable $G(\eta,p,r)$, subtract $G(t,0,0)$ and denote the result by $f(z)$. We have an exact convergent representation at sufficiently large positive $z$,

$$f=w\,H(x,y,w),\qquad H(x,0,0)=gP(x),\qquad
g=B G_\eta(t,0,0)+G_p(t,0,0).\tag{Y2}$$

Only observables with $g\ne0$ are used below.

## 3. Why the leading terms cannot satisfy a finite linear ODE

First, $P$ of Y1 is transcendental over $\mathbb C(x)$. Otherwise substitute $x=P e^{-\chi P}$ into a nonzero polynomial relation. Grouping by powers of $x$ gives a finite sum of distinct exponentials in $P$ with polynomial coefficients, identically zero by continuation. On a real ray where $-\chi P$ tends to positive infinity, the largest exponential with nonzero polynomial coefficient cannot cancel. Here $\chi$ is real and nonzero.

Write $\Theta=x\,d/dx$. Then $\Theta P=P/(1-\chi P)$. For $j\ge1$, $\Theta^jP$ is rational in $P$ with a pole of order exactly $2j-1$ at $P=1/\chi$. Indeed differentiation in $P$ followed by multiplication by $P/(1-\chi P)$ increases that order by two. Thus $P,\Theta P,\Theta^2P,\ldots$ are linearly independent over $\mathbb C(x)$: regard $P$ as a transcendental indeterminate and compare the highest pole. The coefficient formula $[x^n]P=\chi^{n-1}n^{n-1}/n!$ also follows from series inversion.

Suppose $f$ in Y2 satisfied a nonzero linear ODE over $\mathcal K$. Clear denominators and collect identical exponential rates. The equation would be a finite sum of terms

$$c_{j,k,\lambda}\,z^k e^{\lambda z} f^{(j)}(z),\qquad k\ge0,$$

with constant coefficients. Discard zero terms and assign each multiplier the weight $k+\operatorname{Re}\lambda/\alpha$. Let $M$ be the largest multiplier weight.

Here are details justifying comparison of the leading terms, including resonant rates:

* The analytic expansion of $wH$ in $x,y$ has coefficients analytic in $w$ after factoring out $w$. At the rate $-n\alpha-l\beta$ the monomial $w x^n y^l w^p$ has power $z^{n+l-1-p}$. Its weight (power plus real rate divided by $\alpha$) is $-1-p-l(\beta/\alpha-1)$. The largest possible weight is $-1$, reached only for $p=l=0$.
* Differentiation never increases weight. At weight $-1$ the action of $d/dz$ on the leading series is $-\alpha\Theta$, since differentiating a power of $z$ lowers weight. Equivalently $x'=(-\alpha+w)x$, $y'=(-\beta+w)y$ and $w'=-w^2$. Any finite derivative still has a convergent expansion of the indicated form.
* Such rate comparisons are unique. Above each real-rate cutoff there are only finitely many distinct rates after the finite multiplier shifts. The omitted tail is exponentially smaller than the retained slowest group if the cutoff lies in a gap: truncate the convergent Taylor series in $x,y$ at sufficiently high total degree and use $|x|+|y|=O(z e^{-\alpha z})$. At any fixed real rate, each complex frequency has a convergent Laurent coefficient in $1/z$ with finite principal part. Divide by the highest power and the real exponential. A nonzero finite trigonometric polynomial cannot tend to zero, as its limiting mean square is the sum of squared coefficient moduli. Repeating for successive powers and using analyticity eliminates the whole group. Apply this argument to each finite initial segment.

At weight $M-1$ only maximal multipliers acting on $gP$ remain. Group maximal multipliers by $\lambda$ modulo $\alpha\mathbb Z$. In one nonempty group choose a representative $(k_0,\lambda_0)$ from it. Equal weight implies $\lambda-\lambda_0=-(k-k_0)\alpha$, so after division by the representative multiplier the ratio is precisely $x^{k-k_0}$. Matching the terms gives

$$
\sum_{j,k,\lambda\ {\rm in\ group}}
 c_{j,k,\lambda}\,x^{k-k_0}(-\alpha\Theta)^j P=0.
$$

This is a nontrivial Laurent-polynomial linear relation, since identical rates and derivative orders were combined. It contradicts the pole argument. No irrationality assumption on $\beta/\alpha$ is needed. A constant is linearly differential, so adding the subtracted constant cannot restore membership. For a real analytic observable along the positive width axis the exclusion holds on every open subinterval by analytic continuation of the cleared equation.

## 4. Three width observables with nonzero leading term

The free stress is a fixed positive multiple of $\eta^2$, hence $g=2tB\ne0$ before scaling. For the other two observables use the transverse carrier evaluated at fixed dimensionless clearance $v=q\,\epsilon_y$ from the upper edge and a patch of transverse half-width $H=q h_y$, $0<H<v$. In the following formulas $H$ denotes the patch size, not the analytic germ in Y2. Write

$$
A=\frac{e^{-a(\eta)v}+p e^{a(\eta)v}}{1+p},\quad
C=R(\eta)\frac{e^{-c(\eta)v}+r e^{c(\eta)v}}{1+r},\quad
J=\frac{A\,\operatorname{sinhc}(a(\eta)H)+C\,\operatorname{sinhc}(c(\eta)H)}{A+C}.
$$

Here $\operatorname{sinhc}(u)=\sinh(u)/u$. The exact Lévy shape in Stage 1 gives $J=\overline\Phi/\Phi$ at the site; the denominator is positive. One can choose strictly interior patch data with $g_J\ne0$ at every fixed admissible Poisson ratio. Indeed formally set $v=0$ in the analytic expression. Then $A=1,C=R$ and $J_p=0$ at fixed $\eta$. The coefficients of $H^2/6$ and $H^4/120$ in the expansion are respectively

$$\frac{a^2+R c^2}{1+R}=\nu,\qquad
\frac{a^4+R c^4}{1+R}=1+\eta^2-2h.$$

Thus $g_J=B(2t H^4/120+O(H^6))\ne0$ for small enough positive $H$ at $v=0$. Fix such an $H$. Analyticity in $v$ prevents vanishing on the whole open interval $v>H$. Select a physical $v>H$ with nonzero coefficient. No patch outside the plate is used in the theorem. Both $\arctan(C_0J)$ for $C_0>0$ and $J^{-2}$ now have nonzero leading terms by the chain rule.

## 5. Exact contact switch and the positive-stiffness branches

Normal work is $n g(s)^2$. The two shear slips before membrane condensation are the footprint averages of $u_{1j}-u_{2j}+(t_1 w_{1,j}+t_2 w_{2,j})/2$. Relative transverse translation cancels the transverse average. Axial membrane compliance $M_x$ changes the physical stiffness $k$ to $k/(1+kM_x)$. The following switch is in terms of **physical** $k$.

For equal thickness $t_p$, fix $0<x<L/2$ inside the clearance interval and the transverse site of Section 4. Set $n=\tau n_0>0$. On any compact width interval strictly inside the admissible range take $\tau$ sufficiently small. Write $\Delta=\sigma_r-\sigma_0$ for the relative sector's stress increment and use the geometric-unit observations of D15,

$$N_0^2=2\Phi^2\sin^2(qx)/J_0,\qquad
S_0^2=2(t_p q/2)^2\operatorname{sinc}^2(qh_x)\overline\Phi^2\cos^2(qx)/J_0,\qquad
J_0=t_p\int\phi_X^2.$$

Here $\operatorname{sinc}(u)=\sin(u)/u$. Let $R_r,R_c$ be the stable relative and common sector compliances of D15 at target $\sigma_r$. The exact small-scale switch is

$$
\Delta=\frac{\tau n_0 N_0^2}{1+\tau n_0 R_r},\qquad
\boxed{k_{\rm sw}=\frac{\Delta}{S_0^2-\Delta(R_c+M_x)}.}\tag{Y3}
$$

The denominator is positive at sufficiently small scale. The common sector is strictly increasing near the crossing because its first unperturbed observation is nonzero. Below the switch the pure common mode has zero gap everywhere. Above it the critical relative mode opens strictly throughout the interior by the end-weighted bound of Stage 12. Monotonicity and the strict local crossing preserve this ordering for larger shear as the relative stress is independent of shear. At equality both alternatives and compatible combinations occur. Zero gap does not imply positive contact pressure.

Consequently $k_{\rm sw}/\tau$ extends analytically to $\tau=0$ with limit $n_0 N_0^2/S_0^2$, a positive fixed multiple of $J^{-2}$. Y3 is a scalar inverse formula conditional on the relative stress and the regular kernels; these inputs have not disappeared.

For unequal thickness choose $t_2/t_1=1+\tau d_0$, $n=\tau n_0$, $k=\tau k_0$ with fixed $n_0,k_0>0$. The Stage 30 parameter is now $d=d_0\sigma_0(z)$, so the **physical thicknesses are fixed when width varies**. Choose a compact width interval with nonempty interior, and choose $k_0/n_0$ so that

$$ x_0(z)=q^{-1}\arctan(C_0 J(z)),\qquad
 C_0=\sqrt{k_0/n_0}\,(t_1 q/2)\operatorname{sinc}(qh_x)$$

lies strictly between the longitudinal clearance and midlength throughout the interval. This is possible by continuity and positivity. For small $d_0>0$, the limiting Stage 30 branch is still strictly interior. On a compact positive $d_0$ interval sufficiently near zero, both finite branches of X2 are analytic for small positive $\tau$, with analytic extension to $\tau=0$. They give the only two candidate longitudinal coordinates. The stress on either branch tends to $\sigma_0(z)$. At $\tau=0$ the two limiting coordinates are $q^{-1}\arcsin\sqrt{U}$ and its reflection, with $U$ as in Stage 30 using $d=d_0\sigma_0(z)$. Those **limiting coordinates** extend analytically in $d_0$ down to zero, where they are $x_0(z)$ and $L-x_0(z)$. A joint analytic eigenvector extension through the double degeneracy is not required.

For these analyticity statements, map the varying width to a fixed rectangle by a transverse dilation about the upper edge, modified to be a translation near the patch (equivalently, keep distance from the upper edge fixed there and vary the distant edge by a smooth cutoff). The Cartesian product with the interior translation of the longitudinal patch gives analytic pulled-back forms, as in Stage 20. The scalar mode and its projection are analytic by the simple secular root. The remaining complement has a positive gap on each compact interval in question. Thus the same local analytic inversions and implicit simple-root tests as in Stage 30 apply uniformly after shrinking the intervals. At $d_0=0$ the limiting interior coordinate comes directly from the displayed analytic formula for $U$.

## 6. Why a limit obstruction applies to actual finite positive parameters

A limiting function outside a function class need not by itself exclude membership at finite parameters. The following argument addresses that issue.

Fix the frequency list of Section 1. For a branch $Y(z)$ a cleared equation is a constant linear dependence among finitely many functions
$z^k e^{\lambda z}Y^{(j)}(z)$, with $\lambda$ in the countable integer span of the fixed frequencies. Use distinct triples and a nonempty finite list. These multiplier functions at a fixed derivative order are linearly independent before multiplication by the derivative, by exponential-polynomial independence. For a prescribed list the dependence condition is equivalent to vanishing of every square evaluation determinant formed with as many width points as columns. This follows by taking the span of the evaluation vectors. One may use a dense countable set of points by continuity.

For analytic parameter families in Section 5 these determinants are analytic in the parameters and continuous to the stated limits. If all determinants for a list vanished on any open parameter region, analytic continuation would give their vanishing at $\tau=0$ and, for the coordinate only, next at $d_0=0$ by the explicit limiting coordinate formula. For the switch use $k_{\rm sw}/\tau$, which differs by a width-independent scalar at each positive $\tau$. The resulting dependence would contradict Sections 3–4. This holds for each candidate branch separately, since reflection adds a constant and changes a sign.

Thus for each list the parameter set of dependence is closed relative to the open parameter rectangle and has empty interior. Countably many lists cannot cover that rectangle by the Baire category theorem. The same applies to the union over both candidates and both observables. For parameters outside that union, neither candidate satisfies an equation of the specified class even locally on the chosen width interval, by analyticity. Any purported finite piecewise solution must agree on an open subinterval with one candidate: on an analytic piece the product of the differences from the two candidates vanishes identically, hence one factor vanishes identically. This proves Section 1. For the equal-plate switch use the same argument on its own positive scale interval.

This proof is for each fixed frequency list, or any prescribed countable catalogue of such lists. It makes no claim that a single parameter pair defeats all uncountably many lists simultaneously. Section 7 supplies a separate argument for bounded equation complexity.

## 7. Extension to variable frequencies with uniformly bounded complexity

The frequency restriction of Section 6 can be relaxed for formulas whose **cleared equations** have uniform finite bounds. Allow all frequencies to depend arbitrarily on the non-width data, but suppose the order $J_*$, maximum polynomial degree $K_*$ and number $m_*$ of distinct exponential frequencies after clearing are bounded across the family. We now exclude such a universal formula too. This is a separate quantifier statement from Section 6.

**Closure lemma.** Suppose real analytic functions $Y_i$ converge with all derivatives locally on a common real interval to an analytic $Y$. Suppose that each $Y_i$ satisfies some nonzero linear equation with the above bounds, with arbitrary complex frequencies. Then $Y$ satisfies a nonzero equation with some finite frequency list, possibly with greater polynomial degree.

Pass to a subsequence with a fixed number $m$ of distinct frequencies. For each frequency include all columns $z^k e^{\lambda z}Y_i^{(j)}$ for $0\le k\le K_*$ and $0\le j\le J_*$. Their Wronskian vanishes identically by dependence. Extract a further subsequence so that each pairwise frequency difference either converges in the complex plane or diverges in modulus. Group frequencies into clusters of bounded differences. Within a cluster remove a common centre $\Lambda_{g,i}$ from the exponents, retaining that factor on the outside of every column. For each subgroup whose offsets tend to the same limit and each fixed $j$, replace the inner polynomial-exponential columns by successive divided differences of $e^{u z}$ in $u$, repeating each offset $K_*+1$ times, and then multiplying by $Y_i^{(j)}$. This is an invertible linear change of columns for each $i$: derivatives at a repeated node give precisely the polynomial powers times the exponential, and the Newton interpolation transformation is triangular in the ordered derivative data. The divided differences converge with all width derivatives to $z^k e^{u_0 z}/k!$ for the successive orders at the limiting offset $u_0$. This follows also by expanding the exponential in the offset around $u_0$. Write the resulting columns as $e^{\Lambda_{g,i}z}f_{l,i}(z)$, with inner factors converging smoothly.

Here is the determinant identity that controls even clusters escaping at different speeds. Number columns $l$ and put $\Lambda_l=\Lambda_{g(l),i}$. Remove the common exponential factors from the Wronskian. With one indeterminate $u_l$ per column, the remaining determinant is

$
\sum_{\mathbf k}
[\mathbf u^{\mathbf k}]
\prod_{l<r}(\Lambda_r-\Lambda_l+u_r-u_l)
\ \prod_l f_{l,i}^{(k_l)}(z).
$

Indeed the coefficient of $u_l^{k_l}$ in $(\Lambda_l+u_l)^j$ is precisely the factor multiplying the $k_l$-th derivative in the shifted derivative of order $j$. Divide by the nonzero product of $\Lambda_r-\Lambda_l$ over pairs in different clusters. Every cross-cluster factor now tends coefficientwise to 1. Within each cluster the Vandermonde factors in the indeterminates remain. The limit of the zero determinant is consequently the product of the Wronskians of the limiting inner columns in each cluster, ordered by clusters. One such Wronskian vanishes identically by analyticity. For analytic functions a zero Wronskian implies dependence over constants: otherwise elimination on their Taylor coefficients produces a basis of distinct orders of vanishing with nonzero leading Wronskian by the Vandermonde determinant of those orders. The limiting columns in that cluster have distinct triples of derivative, power and offset, up to nonzero factorial factors. Their dependence gives the required nontrivial equation. This proves the lemma.

**Application.** For the stress or the switch let the positive scale decrease to zero on the compact width interval of Section 5. The analytic branches converge with all derivatives, after the stated switch rescaling. For the unequal-thickness coordinate first take a sequence $d_0\downarrow0$ and for its $i$-th term take $\tau_i>0$ small enough for both analytic candidates to differ from their zero-scale branches by less than $1/i$ through derivative order $i$ on a common smaller closed width interval. This is possible by the separate analytic extensions in Section 5. The limiting candidates tend with all derivatives to $x_0$ and its reflection. A finite piecewise claimed formula gives an equation on an open width subinterval for one of the candidates at each parameter choice. The cleared equation extends to the entire interval for that candidate by analyticity. Pass to a subsequence keeping the same candidate. The closure lemma would give a finite-frequency equation for the limit, contradicting Sections 3–4, which hold for every finite frequency list.

This rules out a fixed finite recipe whose branches have such uniform equation bounds even if the rates are chosen from the data. It does not exclude arbitrary implicit functions, nonlinear differential definitions or transcendental compositions without these bounds. In particular it would be incorrect to infer the nonexistence of every conceivable special-function representation.

## 8. Verification and remaining questions

Run **python verification/obstruction32.py** with assertions enabled alongside **projection27.py**. It verifies three shifted determinant identities and the first 24 normalized tree coefficients and pole recurrences exactly. Three floating-point width-tail checks compare the leading terms for stress, balance and switch. These checks test the expansions; the nonexistence proof is analytic. The earlier series and two-sided bounds remain useful. A universal finite special-function evaluation outside the specified class and the general spatial contact boundary remain unresolved.
