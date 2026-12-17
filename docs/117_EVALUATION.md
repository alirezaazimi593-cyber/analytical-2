# Stage 117 — Evaluating the solution, checking errors and reading the stiff-spring limit

[Analytical moments](115_ANALYTICAL_SOLUTION.md) · [Reconstruction](116_FIELD_AND_CONTACT.md) · [Python evaluator](../verification/one_bolt_ritz.py) · [Regression tests](../verification/check_115_117.py)

## 1. A smaller finite evaluation of the same continuum limit

For implementation remove the upper bounds on polynomial coefficients at each degree. Keep the same nonnegative gap coefficients and use any spanning basis for the unconstrained polynomials. Multiplication by $X/L$ and by $(X/L)(1-X/L)$ instead of their dimensional versions only rescales coordinates. The feasible spaces remain nested and dense as in Stage 115. The corresponding stress values $\lambda_d$ decrease to the exact stress. Strong subsequential compactness of the normalized polynomial winners follows from (115.1) after rescaling. This does not imply convergence to a unique mode at a tie.

Eliminate the polynomial membrane variables exactly within the selected space. Write $K_i$ for the membrane stiffness matrix after removing constant transverse translation, $r_i$ for its unit axial patch mean row and $\ell$ for the averaged weighted bending slope row. For bending coefficients $c$ set
$$
M_d^x=\sum_i r_i K_i^{-1}r_i^T,\quad
k_d=(M_d^x+1/k_{sX})^{-1},\quad
F_X=k_d\ell c,\qquad
u_i^{\rm coeff}=(-1)^i F_X K_i^{-1}r_i^T .
$$
Here $u_i^{\rm coeff}$ includes both membrane components. Use zero effective stiffness when physical axial stiffness is zero. At infinite stiffness $1/k_{sX}=0$. The diagnostic axial slip is $\ell c-M_d^x F_X$. The relative transverse constant is adjusted to give zero transverse slip, including hard shear. The common constant is fixed by the mean gauge. In this basis both unshifted transverse means vanish because the constant Legendre mode was removed.

With $K_b$ the bending matrix, $a$ the point row and $G_d$ the geometric matrix, set
$$
K_d=K_b+k_d\ell^T\ell+n a^Ta .
$$
For hard normal omit the penalty and use the pinned polynomial gap factor. For arbitrary positive dimensions $G_d$ is positive definite because the end traces exclude nonzero longitudinal constants and the bending basis is independent. A vector on a face has support $I$ in the nonnegative gap coefficients and all unrestricted common coordinates. A minimizing vector in its relative interior must be a **lowest** generalized eigenvector of that face. Otherwise a small tangential change along a lower eigenvector would preserve strict positivity of the active coefficients and decrease the quotient. Thus the exact degree value is the least of the lowest face eigenvalues whose eigenspaces meet the corresponding cone nontrivially. On a repeated lowest space one can test strict feasibility by scaling all active coefficients to be at least one, or pass to smaller faces for boundary vectors. Faces with no active gap coefficient are allowed. A feasible lowest vector on a parent already minimizes over all its children. The parent unconstrained minimum is also a lower bound for all its children.

This gives a finite alternative to taking very high powers in Stage 115. The two degree formulas need not coincide before the limit since the moment boxes bound coefficients. The face count can grow as $2^{(d+1)^2}$. The following implementation is an illustrative small-degree evaluator. It does not evaluate the infinite moments or the full contact geometry in one finite run.

## 2. Usage and checks

Use NumPy and SciPy. Keep [cells31.py](../verification/cells31.py) beside the evaluator. Run from the repository root in consistent units. Coordinates start at the lower left. Here is an illustrative asymmetric case in mm, N and MPa, with no claim that these are measured stiffnesses.

~~~sh
python verification/one_bolt_ritz.py --L 1000 --b 150 --E 200000 --nu 0.3 --t1 1 --t2 2 --x 350 --y 55 --hx 20 --hy 10 --kn 10 --kx 10000 --ky 500 --degree 2
python verification/check_115_117.py
~~~

Use inf for an ideal hard spring. The tests additionally require SymPy. To obtain the fields, put the verification directory on the Python import path and use

~~~python
from one_bolt_ritz import Plate, solution, evaluate
P = Plate(1000, 150, 200000, .3, 1, 2, 350, 55, 20, 10, 10, 10000, 500)
result = solution(P, 2)
w1, w2, gap, u1, v1, u2, v2 = evaluate(P, result, P.x, P.y)
~~~

The evaluator returns one normalized mode, $G=1$. Array arguments to evaluate can be broadcast over a plot grid. The output stress is the polynomial Rayleigh quotient. The total load uses both plate thicknesses. At hard normal the returned FN is null, since the bending basis has eliminated the pin row. The analytical cutoff formula of Stage 116 must be applied to the limiting field to get that reaction. The script does not identify a pressure distribution or optimize the bolt position. Stages 115–116 give those series. In particular at finite normal any nonzero Bernstein gap of this type is strictly positive in the open rectangle at finite degree. Its zero set must **not** be reported as the continuum contact set.

The polynomial integrals in the code use $d+5$ Gauss–Legendre nodes per variable. This is exact in real arithmetic since the largest single-variable degree before multiplication is at most $d+4$, and products have degree at most $2d+8$. The actual computation uses floating point, including eigenspace decisions and pruning. It supplies estimates, not directed-rounded bounds. At high degree conditioning and work can deteriorate sharply.

| Degree | Ritz stress (MPa) | Normal modal force | Axial shear modal force |
|---:|---:|---:|---:|
| 0 | 0.6658140 | 0.2530737 | 11.0032593 |
| 1 | 0.6585449 | 0.3386891 | 10.3085007 |
| 2 | 0.5020700 | 0.2469324 | 12.1047093 |
| 3 | 0.5006484 | 0.2848487 | 11.9391313 |

The separate lower estimate in this example is about 0.2938311 MPa, so these rows do not resolve the exact stress to the displayed precision. With active axial shear, reflecting the site about midlength can change the membrane compliance because the hinge and roller differ. The tests check reflection across the transverse midpoint, longitudinal reflection at zero shear, full versus condensed energies, both finite and infinite stiffnesses, repeated-face examples and the independent Stage 1 free dispersion value. These tests are not experimental or nonlinear validation.

## 3. Convergent two-sided stopping rule

The script reports the larger of the simple bound $\pi^2 E\min_i(t_i^2)/(12L^2)$ and the two-cell Stage 31 lower bound, and the smaller of the Ritz and Stage 31 common-trial upper values. The simple bound follows by completing the bending square and applying the mean-zero Poincaré inequality to $w_X$ at each transverse position. Those inexpensive lower estimates do not tighten automatically with degree.

For arbitrarily tight two-sided results use the independent-strain relaxation of [Stage 31 Sections 4–5](31_STRAIN_CERTIFICATES.md). At level $j$ its finite Gram matrix contains the hard equalities, tested compatibility, tent rows and dense contact samples. Let $B_j$ be the maximum projected geometric work with relaxed elastic work at most one, as defined there. For cell lengths $h_X,h_Y$ take
$$
e_j=\frac19\max_i(t_i/D_i)
\max\{h_X^2/(1-\nu^2),h_Y^2/[2(1-\nu)]\}.
$$
Then the exact interval
$$
\max_{i\le j}(B_i+e_i)^{-1}\ \le\lambda\le\lambda_j
$$
has vanishing width. The upper endpoint uses the exact unrestricted-coefficient face evaluation above. The proof on the lower side requires the tent tests controlling the high transverse slope details. Omitting these tests is not justified. This tightening hierarchy is separate from the small-degree script. For a global placement tolerance use [Stage 64 Section 1](64_SINGLE_INDEX.md).

## 4. A general analytical answer for the entire stiffness curve and its cluster data

All finite $n$ and $H=\lambda_\infty$ have the exact series of Stage 115. To resolve the inverse scaling at a fixed site choose a reference stiffness $n_0>0$ in consistent units. For $n_j=j n_0$ obtain rigorous stress brackets at $n_j$ and at hard normal with widths at most $\sigma_0/j^3$ for any reference stress $\sigma_0>0$, using Section 3 in exact arithmetic. Denote the midpoints by $s_j,h_j$. Put
$$
z_j=n_j[h_j-s_j]_+,\qquad
L=\lim_{k\to\infty}\inf_{j\ge k} z_j,\qquad
U=\lim_{k\to\infty}\sup_{j\ge k} z_j.
$$
These endpoints need no guessed asymptotic exponent or active mode. They can also be evaluated with exact stresses in place of midpoints. The entire cluster set of $n(H-\lambda_n)$ is the extended interval $[L,U]$. Indeed the midpoint error in the scaled quantity is at most $n_0\sigma_0/j^2$. For $n_j\le n\le n_{j+1}$, the decreasing deficit gives lower and upper bounds by the exact scaled values at $j+1$ and $j$ multiplied by $j/(j+1)$ and $(j+1)/j$ respectively. This proves equality of the endpoint limits for integer sampling and the full continuous parameter. Continuity for positive finite $n$ gives every intermediate cluster value. Equivalently take finite tail minima and maxima out to $J$, then $J\to\infty$, then $k\to\infty$.

If $L=U<\infty$ the inverse coefficient is that value and all normalized normal forces converge to its square root by the two-sided concavity secants. If $P_*>0$, [Stage 55](55_MOVING_HARD_COMPARISON.md) instead gives the unique leading square-root coefficient $\sqrt{2\pi D_r/3}\,P_*$ and $L=U=\infty$. The equality $L=U$ at **every** zero-flux geometry is a separate unresolved assertion. A convergent forward solution for every stiffness does not prove that assertion. The disk comparison constant, when needed, is given by the converging two-sided constructions of [Stage 112](112_COMPLETE_CELL_BOUNDS.md).

The results solve the specified linear forward and placement problems by convergent expressions within the model. They do not claim a finite special-function evaluation, uniquely selected physical amplitude or general proof of the additional inverse-limit conjecture.
