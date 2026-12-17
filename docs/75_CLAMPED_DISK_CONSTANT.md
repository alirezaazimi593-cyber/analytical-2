# Stage 75 — Elementary solution of the clamped release cell and sharper universal disk constant

[Signed disk problem](71_DISK_LAW.md) · [Slit cell](11_EXACT_SLIT_CELL_AND_RELEASE.md)

## 1. Exact solved subproblem

The Stage 71 signed disk removes the nonnegative-gap constraint inside the unit disk while keeping the hard point at its center. Its full-plane constant C_disk still involves the unknown exterior obstacle. We solve the entire nonradial **clamped perturbation subproblem**, and obtain a stronger strict lower bound on C_disk. The outer clamping here is on a trial perturbation, not an assumption that the physical plate or the true release cell is clamped at the disk circle.

Let S(r,theta)=r^1.5 |sin(theta/2)|³ with ray along the positive x-axis. Maximize
$$J(w)=-3\int_0^1 w(t,0)t^{-3/2}dt-\|\Delta w\|_{L^2(B_1)}^2$$
over H²_0(B_1) with w(0)=0. Extend w by zero outside. This is admissible in Stage 71 since S+w=S>=0 there. The exact unique maximizer and coefficient below require no radial ansatz. Use the angular trace f(theta)=|sin(theta/2)|³ and its harmonic Poisson extension F(r,theta) to the disk. Its constant coefficient is f_0=4/(3pi). Define
$$B(r)=1-r^2+2r^2\log r,\quad B(0)=1.$$
This is the normalized center Green function of the clamped disk, also obtained directly from the biharmonic radial solutions. For background on positive clamped Green kernels see [Positivity for the clamped plate equation under high tension](https://doi.org/10.1007/s10231-022-01188-9). The derivation here needs no general positivity theorem.

The field is
$$\boxed{w_*(r,\theta)=-S(r,\theta)+F(r,\theta)
+\tfrac12(r^2-1)(\tfrac32 F-r F_r)-\tfrac{f_0}{4}B(r).} \tag{75.1}$$
In particular w_*(0)=0, with value and radial derivative zero at r=1. The sum of the second and third terms is the regular biharmonic extension of f and normal derivative 3f/2 (Almansi decomposition). At r=0 it equals f_0/4. The last term subtracts the center value, while preserving clamped traces.

To verify stationarity, for any v in the clamped pinned space the Stage 9 finite-part residual of S gives
$$\int_{B_1}\Delta S\Delta v=\tfrac32\int_0^1 v(t,0)t^{-3/2}dt.$$
Extend the test by zero and use v(0)=0. The regular biharmonic terms in (75.1) pair to zero, and Delta² B is a multiple of the center delta, which also pairs to zero. Consequently <Delta w_*,Delta v>=-3/2 integral(v). The functional is strictly concave in the clamped bending norm, and J(w_*+v)=J(w_*)-||Delta v||². This proves uniqueness and the exact optimizer. The weighted trace is continuous because H² on the planar disk embeds in C^{0,alpha} for alpha>1/2 and the test vanishes at zero.

## 2. Elementary expression for F (no infinite series needed)

Write z=r exp(i theta), u=sqrt(z), L(u)=atanh(u)=.5 log((1+u)/(1-u)) on |u|<1, with the branch analytic at zero. Put
$$T_1(z)=\tfrac12[(u-u^{-1})L(u)+1],$$
$$T_3(z)=\tfrac16[(u^3-u^{-3})L(u)-u^2+u^{-2}+1/3].$$
The apparent singularities at zero are removable; T_a(0)=0. The expressions are independent of the choice of sqrt sign. Then
$$\boxed{F(r,\theta)=\frac4{3\pi}+\frac3\pi\operatorname{Re}(T_3(z)-T_1(z)).} \tag{75.2}$$
For verification expand L in odd powers: T_a(z)=sum_{m>=1} z^m/(4m²-a²) for a=1,3. The cosine coefficients of f are f_m=24/[pi(4m²-9)(4m²-1)] for m>=1, either by integration or by applying the angular principal operator to the unit slit (the source is 3/2 times the angular delta). Since 24/[(4m²-9)(4m²-1)]=3[(4m²-9)^(-1)-(4m²-1)^(-1)], (75.2) is precisely the harmonic extension. The derivative r F_r is the real part of z times the complex derivative of the analytic expression, thus also elementary. Boundary values follow by the continuous harmonic trace; at the center and on the ray use continuous limits. This proves a finite elementary field formula for this auxiliary problem.

## 3. Exact cell value and strict bounds on the full problem

At the maximum J(w_*)=-3/2 integral(w_*)=||Delta w_*||². For m=0 the radial component is -f_0[r^1.5-r²+.5r² log r]; its contribution to J is 2/(9pi), the previous radial lower bound. For each m>=1 the cosine component is
$$-f_m[r^{3/2}-(m+1/2)r^m/2+(m-3/2)r^{m+2}/2].$$
Both boundary traces vanish, including m=1. Set d_m=(9/4-m²)(1/4-m²), so f_m=3/(2pi d_m). Its weighted integral factor after -f_m is
$$I_m=1-\frac{m+1/2}{2(m-1/2)}+\frac{m-3/2}{2(m+3/2)},\qquad
\frac{I_m}{d_m}=\frac{16}{(2m-1)^2(2m+3)^2}.$$
The sum is absolutely convergent. One can justify termwise evaluation by angular partial sums converging in H² (orthogonality of modes in the rotation-invariant norm), and continuity of the weighted trace. Partial fractions telescope:
$$\sum_{m=1}^\infty \frac{16}{(2m-1)^2(2m+3)^2}=\frac{\pi^2}{4}-\frac{16}{9}.$$
Therefore the exact coefficient is
$$\boxed{C_{\rm clamp}=\frac{2}{9\pi}+\frac{9}{4\pi}(\frac{\pi^2}{4}-\frac{16}{9})
=\frac{9\pi}{16}-\frac{34}{9\pi}
=0.5646418531721606\ldots .} \tag{75.3}$$
This improves the previous radial bound 0.070735530263... by a factor approximately 7.98.

In fact the two inequalities for the full exterior-obstacle problem are strict:
$$\boxed{0.5646418531721606\ldots=C_{\rm clamp}< C_{\rm disk}<
\frac{3(4\log2-1)}{2\pi}=0.8463487716402236\ldots .} \tag{75.4}$$

For the lower strictness, if the extended clamped optimum were a full optimizer, every small signed smooth variation supported around an arc of the unit circle disjoint from the ray would be reversible: the exterior total gap there equals S>0 on compact neighborhoods. Hence the extended w_* would be biharmonic across that arc, while vanishing in the exterior. Interior analyticity and unique continuation in the connected slit disk would make w_* zero throughout the disk off the ray; continuity would then give w_*=0, contradicting (75.3). This uses only ordinary constant-coefficient biharmonic unique continuation, not a free-boundary regularity assumption.

For upper strictness, first note the full C_disk maximum is attained in its completed class. Stage 71's affine-annihilating dual bound controls the Hessian norm of any maximizing sequence. Point zero and the lower obstacle bounds at two opposite pairs of points *outside* the disk bound the affine parts locally by second-order Poincare; thus local H² compactness and uniform convergence hold after extraction. The trace near zero is uniformly integrable by a Hölder exponent greater than 1/2, while on the tail the ray trace is nonnegative, so Fatou and energy lower semicontinuity prove attainment. The full-plane bending identity follows by the logarithmic cutoff argument of Stage 10.

The Stage 71 upper bound comes from L_1(w)-||Delta w||², where L_1(w)=-3 integral_0^1 (w(t)-w(0))t^-3/2 dt+6(w(1)-w(0)), with ray notation. Equality requires w(1)=0 and zero ray trace for all t>1, and also w=R_1/2 modulo an affine function, where R_1 is the homogeneous bending Riesz representative of L_1. Indeed complete the square in the Hessian norm, and the discarded tail and endpoint terms are nonnegative. Off the support [0,1] of this compact distribution the representative is its convolution with Gamma(x)=|x|² log|x|/(8pi), up to an affine function: its annihilation of constants and first moments ensures square-integrable exterior Hessian, and the Riesz equation determines the remaining homogeneous solution modulo affine functions. For x>1 along the ray,
$$R_1''(x)=L_{1,t}[\Gamma''(x-t)],\qquad
R_1''(x)=-\frac{1}{2\pi x^2}+O(x^{-3})\quad(x\to\infty).$$
The latter follows by expanding log(x-t); L_1(1)=L_1(t)=0 and L_1(t²)=4. The expansion can be paired termwise since the analytic remainder and its derivatives converge uniformly on the compact support. Thus no affine adjustment makes its tail trace identically zero, excluding equality. This proves upper strictness.

In the radius law (71.1) the dimensionless multiplier 4 C_disk/(9pi) is now strictly between 0.079880481785704... and 0.119733858298929... . Equation (75.3) is a genuinely finite evaluation of the clamped auxiliary optimum; (75.4) is a bracket, not an evaluation of the unrestricted obstacle constant. The exterior contact geometry remains unknown. No reference plate stress or optimum coordinate is changed.
