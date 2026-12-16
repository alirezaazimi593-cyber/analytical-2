# Stage 23 — One bolt at the common stress and on either side

[Previous stage](22_COMMON_MODE_PLACEMENT.md) · [Global series and contact fields](24_ONE_BOLT_SERIES.md)

## 1. Scope and conclusions

The numerical statements use exactly the Stage 22 reference, including its axial hinge restraint, rectangular shear patch and point normal spring. The two coincident plates have dimensions 1000 by 150 mm, thicknesses 1 and 2 mm, $E=200000$ MPa, $\nu=0.3$. Use the stress of the prescribed common axial prestress, simple transverse ends and free longitudinal edges. Coordinates are measured from the hinge and the width centre. One site lies in $[5,995]\times[-70,70]$ mm. Use twice the potential energy throughout. This is a linear buckling model, without bolt yielding or friction.

For $k_n\ge100000$, $k_{sx}\ge500000$ N/mm, including either hard limit, the improved strict bounds are

$$
\boxed{0.523<\sigma_*<0.583\ {\rm MPa},\qquad 195<x_*<388,\quad |y_*|<61\ {\rm mm}.}\tag{Q1}
$$

| Absolute transverse coordinate in mm | Necessary longitudinal interval in mm |
|---|---|
| $[0,30)$ | $(195,388)$ |
| $[30,50)$ | $(205,373)$ |
| $[50,60)$ | $(228,336)$ |
| $[60,61)$ | $(265,300)$ |

For **all** nonnegative stiffnesses in this reference, monotonicity at each site and comparison with the double-hard global maximum give $\lambda(s)\le \sigma_*^{\infty,\infty}<.583$. This extends the *upper stress* conclusion to the full stiffness quadrant. The coordinate bounds and the lower stress conclusion require the stated large stiffnesses. From the free-level bounds of M7 and the checks below, $.583<\sigma_{\rm next}$. Thus the entire reference problem above the first free stress needs only one negative free direction. This observation also bounds the number of critical rays.

## 2. Mechanical variables and signs

Use $g=w_1-w_2\ge0$, $u(W)=g(s)$ and $\ell_j(W)=\overline{t_1 w_{1,j}+t_2 w_{2,j}}/2$ with the bar denoting the footprint average. The uncondensed connector work is

$$k_n u(W)^2+\sum_{j=x,y}k_{sj}(\overline{u_{1j}-u_{2j}}+\ell_j(W))^2.$$

Here $u_{ij}$ denotes membrane displacement. Free relative transverse translation cancels the sole transverse average, so $F_y=0$. Axial membrane work gives $R=M_x+1/k_{sx}$, $\kappa=1/R$, $\ell=\ell_x$, with $M_x>0$ the membrane compliance of Stage 4. Thus $F_x=\kappa\ell(W)$ and the condensed target work is

$$Q_\sigma(W)=(B-\sigma G)[W]+k_nu(W)^2+\kappa\ell(W)^2.$$

Set $\kappa=0$ at zero shear and $R=M_x$ at hard shear. Hard normal imposes $u=0$ and drops the normal penalty. In the finite case the normal restoring force magnitude is $k_nu$. The transverse cancellation relies on the stated supports. Changing a transverse restraint requires the matrix condensation of Stage 4.

For the symbolic statements take $t_1<t_2$, a positive simple scalar first carrier $\phi$, $\int\phi_x^2=1$, and free stresses $\lambda_1<\lambda_2$ on that carrier. Use $T=t_1+t_2$ and the geometrically orthonormal pair

$$c=(\phi,\phi)/\sqrt T,\qquad
r=(t_2\phi,-t_1\phi)/\sqrt{t_1t_2 T}.$$

In order $(r,c)$ the free stress matrix is

$$\begin{pmatrix}P&-\beta\\-\beta&C\end{pmatrix},\qquad
P=\frac{t_2\lambda_1+t_1\lambda_2}{T},\quad
C=\frac{t_1\lambda_1+t_2\lambda_2}{T},\quad
\beta=\frac{\sqrt{t_1t_2}}T(\lambda_2-\lambda_1)>0.$$

Here $C=\sigma_C$, $g_c=0$, $\ell(r)=0$, $l=\ell(c)$. Write $W=a r+z c+h$ with $h$ geometrically orthogonal to both. The amplitude $a=\sqrt{t_1t_2/T}\int g_x\phi_x=\sqrt{t_1t_2/T}\,q^2\int g\phi$ is nonnegative, vanishing exactly at complete coincidence. This uses the end trace and $\phi_{xx}=-q^2\phi$.

## 3. Exact treatment of the common pole

Assume $C<\sigma_{\rm next}$, as verified for the reference. At $\sigma=C$ the higher-mode form $A=(B-CG)|_{\{r,c\}^{\perp_G}}$ is coercive. If $a>0$, scale to $a=1$. The cone section $\mathcal H=\{h:g_{r+h}\ge0\}$ includes the hard pin condition when needed. It is nonempty even then, by taking a smooth positive interior bump away from the pin as gap, normalizing its $a$ and removing the common amplitude. Put $N(h)=k_nu(r+h)^2$ for finite normal stiffness and zero under the hard restriction. Exact section work is

$$P-C-2\beta z+A[h]+N(h)+(lz+\ell(h))^2/R.$$

If $l=0$ or $\kappa=0$, the affine term in $z$ makes negative work possible, so $\lambda(s)<C$. Otherwise write $f=\beta/l$. Completing the square gives

$$
z_*=\frac{fR-\ell(h)}l,\quad
V=P-C+\min_{h\in\mathcal H}\{A[h]+N(h)+2f\ell(h)\},\qquad
\boxed{\min Q_C=V-f^2R\quad(a=1).}\tag{Q2}
$$

The minimizer in $h$ is unique and independent of physical shear stiffness. At $a=0$ the work is $A[h]+(lz+\ell(h))^2/R$, positive except at the zero field. By attainment of the normalized critical minimum,

$$
\boxed{\operatorname{sign}(\lambda(s)-C)
=\operatorname{sign}(D_C-1/k_{sx}),\qquad D_C=V/f^2-M_x.}\tag{Q3}
$$

A positive $D_C$ gives crossing stiffness $1/D_C$, zero requires hard shear, and a negative value rules out crossing. Exactly at crossing the axial force in this normalization is $f$. Neither the normal gap nor the contact set of the fixed-target, fixed-$a$ minimizer changes with positive shear stiffness. The normal stiffness still enters the projection. No use of an inverse of the singular common block is needed. Stage 24 gives an explicit series for $V$.

**Number of critical shapes.** For $\lambda_1<\sigma<\sigma_{\rm next}$, write $W=\epsilon e+h'$ using the geometrically normalized first thin carrier $e$, $G(e,h')=0$, $\epsilon=\pm1$ after positive scaling. At the critical stress each section is strictly convex in $h'$ and has at most one null minimizer. Zero carrier is strictly stable. For $\sigma\le C$ the negative section cannot be critical in the reference. Indeed if the scalar first coefficients of the two plates are $p_1<0$ and $p_2$, nonnegative gap implies $p_2\le p_1$. Their free work is at least $T(C-\sigma)p_1^2$, with equality requiring $p_2=p_1$ since $\lambda_2>C$. Higher-mode work is positive. Equality at $C$ would require a pure common field with zero shear work, which Q2 excludes at a critical crossing. Thus there is exactly one oriented critical ray up to and including $C$, and at most two above. At $\lambda_1$ the only possible critical field is the oriented free thin carrier. In particular for the unequal reference equality at $\lambda_1$ occurs precisely for $k_n=0$ and either zero axial stiffness or $x=500$. At zero normal and zero axial stiffness every permissible site maximizes the same stress.

## 4. Explicit shear threshold through a changing finite contact set

This construction works below, at and above $C$ for $\lambda_1<\sigma<\sigma_{\rm next}$. Fix normal stiffness and a signed thin section as above. Write $d=\sigma-\lambda_1$. Keep a finite set of gap inequalities. For each independent candidate binding subset impose its gap equalities and any hard normal equality. Drop inconsistent faces. Use coordinates $v$ on the complement, finite-normal work included in its positive Hessian $A$ (half-Hessian convention). The equality problem without shear has minimizer $v_0$, work $c_0$ including the normal term but excluding $-d$, and equality multipliers $p_0$ in the convention of subtracting twice the gap times its multiplier. All follow from a linear system. Let $L$ be the row map of equalities and $a$ the restricted shear row. Solve once more:

$$
A w-L^T p_w=a^T,\quad Lw=0,\qquad
m=aw\ge0,\quad b=\ell(\epsilon e+v_0).
$$

Then the face response and work are

$$
\boxed{\tau=\frac{\kappa b}{1+\kappa m},\quad
v=v_0-\tau w,\quad p=p_0-\tau p_w,\quad
Q=c_0-d+\frac{\kappa b^2}{1+\kappa m}.}\tag{Q4}
$$

Substitution gives stationarity, equalities and work. Every inactive gap and every active inequality multiplier must be nonnegative. Hard equality multipliers are unrestricted. Multiplying by $1+\kappa m$ makes each test affine in $\kappa$, including the stability test

$$(c_0-d)+\kappa[(c_0-d)m+b^2]\ge0.$$

For an inequality $u+v\kappa\ge0$ use the lower endpoint $-u/v$ if $v>0$, upper endpoint if $v<0$, or discard the face if $v=0,u<0$. Intersect with $[0,1/M_x]$. Union over faces and intersect over signs. Dependent active rows are handled by passing to the equality quotient and taking an independent conic representation of the reaction. Polyhedral optimality in the finite Riesz span makes these tests exhaustive. At ties multiple faces can encode the same solution. The resulting stable set is an upper interval or empty by monotonicity. Convert its lower endpoint $k$ to physical stiffness $k/(1-M_x k)$, with the right endpoint meaning hard shear.

For nested dense contact tests the finite stable intervals **expand**, since relaxation lowers the critical stress. The union need not include a limiting equality. To avoid a false negative even at hard shear, for a target $\sigma$ use the intersection over $j\ge1$ of the unions over all test levels at $\sigma_j=\sigma-(\sigma-\lambda_1)/(j+1)$. This is exact by pointwise convergence of the relaxed stresses and strict slack at every lower target. No finite active-set assumption is made for continuum contact. Formula Q4 is finite once the face data are supplied.

## 5. Stronger all-width admissible trial

Use the degree-14 nonnegative gap and notation of O7, hence $g_m=0$ for $m>17$. Keep the first 17 even-profile terms. For $1\le m\le17$ add the common field $\sin(kX)Y/a_0$, $k=m\pi/L$, $a_0=b_{\rm width}/2=75$. It is orthogonal by parity to the even profiles in both plate forms. Its common work divided by $J$ is

$$O_m=\frac{Lb_{\rm width}}{2J}
[9D(k^4/3+2(1-\nu)k^2/a_0^2)-\sigma k^2].$$

For $18\le m\le400$ replace the common profile by a constant and 50 complete transverse sine/cosine pairs at $t_j=2\pi j/b_{\rm width}$. These are admissible trial fields at free edges. Orthogonality in the integrated plate forms gives

$$E_m(t)=\frac{Lb_{\rm width}}{2J}[9D(k^2+t^2)^2-3\sigma k^2],\qquad
W_m=\frac94\left[\frac1{E_m(0)}+
2\sum_{j=1}^{50}\frac{\operatorname{sinc}^2(2t_j)}{E_m(t_j)}\right].$$

The pair removes transverse position dependence by $\cos^2+\sin^2=1$. All these modal costs are positive by the displayed formulas at both targets. Put $l_m=\sin(2k)\cos(kx)/2$. In the O7 denominator retain $JM_L$ and the original common sum only through 17, then **add**

$$
\frac94(y_a/a_0)^2\sum_{m=1}^{17}\frac{l_m^2}{O_m}
+\sum_{m=18}^{400}W_m l_m^2.\tag{Q5}
$$

The normalized even profile has $0<\overline\Phi\le1$. The exact new terms after dividing by $\overline\Phi^2$ are at least Q5 for $|y|\ge y_a$. This gives a safe upper work. Both normal and hard constraints remain satisfied by construction, since all added fields are common. The result is a variational exclusion, independent of any hypothesis on the true active set.

For $41\le m\le400$ use blocks of twelve. In each block multiply the smallest $W_m\sin^2(2k)/4$ by $6-1/(2\cdot0.56)$. This lower bound follows by summing the geometric series for $\cos(2m\theta)$, since $\sin\theta>0.56$ on the Stage 22 interval, $\theta=\pi x/L$.

| Target MPa | Minimum absolute y, mm | Closed x intervals with negative upper work, mm |
|---|---:|---|
| .523 | 0 | [191,195], [388,392] |
| .523 | 30 | [195,205], [373,388] |
| .523 | 50 | [205,228], [336,373] |
| .523 | 60 | [228,265], [300,336] |
| .523 | 61 | [265,300] |
| .583 | 0 | [195,388] |

Combining each row with previous rows and O1 proves Q1. The M7 lower witness remains $(325,0)$. These intervals say nothing about uniqueness inside the surviving region.

## 6. Reproduction

Run with assertions enabled, NumPy and SciPy installed, from the repository root.

~~~sh
python verification/pole23.py
python verification/placement23.py
python verification/placement23.py --upper
~~~

The rational tests passed 96 pole and 482 face-path cases. They test algebra in small convex examples. Both interval runs passed all cells in the table using the Stage 22 outward arithmetic and constants. Candidate generation is floating point; only the interval sign of rational-weight trials certifies a cell. In preliminary runs [206,207] at transverse threshold 30 and [338,339] at .583 were not certified. The final table narrows the first interval and the final candidate search continues across a common-only sign change, covering the second. Earlier M7, M8 and O1 are reused premises. The complete historical suite was not rerun. No physical calibration, proof of global uniqueness or finite elementary evaluation of the continuum projections is claimed.
