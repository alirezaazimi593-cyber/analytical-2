# Stage 77 — Exact ray relaxation of the signed disk and a strict two-dimensional dual improvement

[Disk law](71_DISK_LAW.md) · [Clamped cell](75_CLAMPED_DISK_CONSTANT.md) · [Exact unit-opening slit](11_EXACT_SLIT_CELL_AND_RELEASE.md)

## 1. Scope and main result

Let S(r,theta)=r^(3/2)|sin(theta/2)|^3 with its contact ray on the positive x-axis. The Stage 71 completed cell maximizes
$$J(w)=-3\int_0^\infty w(t,0)t^{-3/2}dt-\|\Delta w\|_2^2$$
over H²_loc fields with square-integrable Hessian, w(0)=0 and S+w>=0 outside the open unit disk. Denote the optimum C_disk. The exterior condition is two-dimensional. This note solves the auxiliary problem C_ray obtained by retaining only S+w>=0 on the ray x>=1,y=0. Its optimizer is determined up to a transverse affine slope. The ray relaxation is not assumed to be the original cell: in fact its explicit optimizer violates the exterior condition. A new exact upper bound compensates for that violation.

The mathematical setting is related to the higher-order fractional obstacle extension (Danielli, Haj Ali and Petrosyan, [The obstacle problem for a higher order fractional Laplacian](https://arxiv.org/abs/2305.07201)) and fourth-order thin obstacles (Danielli and Gravina, [On a class of thin obstacle-type problems for the bi-Laplacian operator](https://arxiv.org/abs/2509.11372), 2025 preprint). The formula here is derived directly from the complex slit fields of Stage 11. No external free-boundary classification or historical priority is assumed.

## 2. A scalar root and the exact relaxed solution

Use the Stage 11 U_d at an arbitrary d>0, not normalized to unit opening. In the upper half-plane set
$$v=\sqrt{d-z},\quad Q_d(z)=\frac3{8\sqrt d}\operatorname{Log}\frac{\sqrt d+v}{\sqrt d-v},$$
$$F_d(z)=(d/4-5z/8)v+\tfrac12 z^2Q_d(z),\quad F'_d=zQ_d-3v/4,$$
$$U_d(x,y)=\operatorname{Re}(F_d(z)-iy F'_d(z))\quad(z=x+iy,\ y>0)$$
and reflect evenly, taking continuous boundary values. The branch is that of Stage 11. Its trace T_d(x) is zero for x>=d and equals the real expression from U1 for x<d, with T_d(0)=d^(3/2)/4. Its source is
$$\Delta^2U_d=-\frac{3\pi}{2\sqrt d}\delta_0+\frac{3\,{\bf1}_{x>d}}{2x\sqrt{x-d}}\,dx\,\delta_{y=0}.$$
Moreover U_d-S has finite global Hessian energy and grows at most as r^1/2 at infinity.

Let t be a root in (743/1000,744/1000) of
$$\boxed{3(1-t^2)^2 L^2+4t(1+t^2)L-20t^2=0,\qquad L=\log\frac{1+t}{1-t}.}\tag{77.1}$$
Define
$$d=\frac1{1-t^2},\qquad B=-\frac{4t}{3(1-t^2)[2t+(1-t^2)L]},\qquad A=1-B.$$
The root exists: the left side is negative at 743/1000 and positive at 744/1000, as certified by the finite rational bounds
$$2\sum_{j=0}^{m-1}\frac{t^{2j+1}}{2j+1}<L<
2\sum_{j=0}^{m-1}\frac{t^{2j+1}}{2j+1}+\frac{2t^{2m+1}}{(2m+1)(1-t^2)},\quad m=100.$$
On this bracket L is between 1.9 and 2, and the displayed A is strictly between 1 and 2, hence A<d. These inequalities follow by substitution of the rational bracket endpoints in each positive factor (see checks).

The exact relaxed total field is
$$\boxed{U_{\rm ray}(x,y)=A U_d(x,y)+B U_{d-1}(x-1,y),\qquad w_{\rm ray}=U_{\rm ray}-S.}\tag{77.2}$$
It is pinned at zero and its trace vanishes at x=1. In fact the two requirements are A T_d(0)+B T_(d-1)(-1)=0 and A T_d(1)+B T_(d-1)(0)=0. The first, together with A+B=1, gives the displayed B; the determinant of the two requirements, divided by d^3, is -3(1-t²)²/(256t) times the left side of (77.1). Thus no root-finding for unknown boundary topology enters the verification of this candidate. This is an elementary field evaluated at a specified scalar transcendental root, not a claim of an elementary expression for that root.

For 1<x<d the trace u=U_ray(x,0) satisfies
$$u'''(x)=-\frac{3(x-A)}{8x(x-1)\sqrt{d-x}},\qquad u(d)=u'(d)=u''(d)=0.$$
Since 1<A<d, u''' is strictly positive on (1,A) and strictly negative on (A,d). Hence u'' is positive on [A,d), and has exactly one zero in (1,A) because u''->-infinity at 1+ (the coefficient B of the logarithm is negative). Therefore u' decreases and then increases, with u'<0 near d and u'(d)=0. Since u(1)=u(d)=0 and u>0 near d, u' must be positive near 1 and change sign exactly once inside (1,d). Thus u>0 on (1,d). On x>=d it is zero. No sign requirement on x<1 or off the ray is imposed in this relaxed problem.

The distributional source on the whole plane, obtained by linearity from Stage 11, is
$$\Delta^2 U_{\rm ray}=-F_a\delta_0+m\delta_{(1,0)}
+\frac{3(x-A){\bf1}_{x>d}}{2x(x-1)\sqrt{x-d}}\,dx\,\delta_{y=0},$$
$$F_a=\frac{3\pi A}{2\sqrt d},\qquad m=-\frac{3\pi B}{2\sqrt{d-1}}>0.$$
The two positive terms are supported on the relaxed contact set. The finite tail density is strictly positive for x>d. At infinity w_ray=O(r^1/2), grad w_ray=O(r^-1/2), D²w_ray=O(r^-3/2), by A+B=1 and the translated exterior expansions of Stage 11. At the two point sources the logarithmic Hessian singularities are square integrable. The common tip d has integrable Hessian as well. This proves admissibility and finite objective for the relaxed class.

## 3. Global certificate and exact energy

For any competing relaxed field w of finite objective put v=w-w_ray. The residual identity gives
$$\boxed{J(w_{\rm ray})-J(w)=\|\Delta v\|_2^2+2m v(1,0)
+3\int_d^\infty\frac{x-A}{x(x-1)\sqrt{x-d}}v(x,0)\,dx.}\tag{77.3}$$
All three terms are nonnegative by the relaxed constraints. The identity first holds for compact tests with v(0)=0; the homogeneous logarithmic cutoffs of Stage 10 extend it to finite-energy differences. At infinity the traces of each competitor are nonnegative on x>=1 and integrable with weight x^-3/2 by finite objective; the tail density has that decay and is integrable near d. At zero the pinned difference is Hölder with exponent above 1/2 locally. These observations justify the residual pairings without imposing a far-field boundary condition. The full-plane integrated Hessian and Laplacian seminorms agree by the same cutoff identity. Equality in (77.3) implies v affine; its constant is zero and the tail forces the x slope zero, leaving only v=b y. This proves unrestricted two-dimensional optimality for the *ray-relaxed* constraints and uniqueness modulo this slope. In particular any other root in the specified bracket produces the same field up to slope, and must have the same d by the strict support x>d of its positive tail. This also proves uniqueness of the bracketed root.

Taking the test w_ray itself, whose trace vanishes on the positive source support, yields J(w_ray)=||Delta w_ray||²=-(3/2) integral_0^d u(x)x^-3/2 dx. For an elementary evaluation use, for c=0 or 1,
$$T'_{d-c}(x-c)=(x-c)q_{d-c}(x-c)-3\sqrt{d-x}/4,$$
where q is the real logarithm of Stage 11 and q'=-3/[8(x-c)sqrt(d-x)]. Integrate the first term against x^-1/2 by parts using primitive (2/3)x^1.5-2c sqrt(x). At c=1 take the symmetric principal value; the two logarithmic boundary terms cancel. The arcsine principal value
$$\operatorname{PV}\int_0^d\frac{dx}{\sqrt{x(d-x)}(x-c)}=0,\qquad 0<c<d,$$
follows by x=d sin²(theta), then t=tan(theta), integrating the resulting rational function with its real logarithmic primitive. Consequently integral_0^d x^-1/2 T'_(d-c)(x-c) dx=-pi d/4-pi c/2 (for c=0 directly). Integration by parts of the pinned trace integral now gives
$$\boxed{C_{\rm ray}=\frac{3\pi}{4}(d+2B)=0.812087357419195\ldots .}\tag{77.4}$$
The decimal is a numerical evaluation of the explicit root expression. This is not the full disk constant.

## 4. A strict quantitative correction enforcing off-ray positivity

The relaxed optimizer cannot satisfy the actual exterior obstacle. Near (1,0) its residual consists only of the positive atom m, so U_ray=m Gamma(x-1,y)+h(x,y) with Gamma(z)=|z|² log|z|/(8pi) and h biharmonic smooth near that point. Because the field is even, h(1,0)=0 and h_y(1,0)=0. Thus U_ray(1,y)=m y² log|y|/(8pi)+O(y²)<0 for small nonzero y. These points lie *outside* the disk. Adding any transverse affine slope cannot restore nonnegativity on both sides. A one-dimensional trace reduction of the full disk is therefore invalid.

More strongly, for any fixed h>0 set
$$q=[-U_{\rm ray}(1,h)]_+,\quad Z=h^2\log 2/\pi,\quad \xi=[q-m Z/4]_+.$$
Every full exterior-admissible w has v(1,0)=s>=0 and v(1,+/- h)>=q if q>0. The affine-annihilating observation M(v)=v(1,h)+v(1,-h)-2v(1,0) has squared dual norm Z in the homogeneous bending norm: the fundamental solution gives 2Gamma(2h)-8Gamma(h)=Z. This follows by the Riesz potential of the three signed point masses (zero total mass and first moment), whose Hessian is square-integrable and whose work equals its norm squared. By Cauchy--Schwarz,
$$\|\Delta v\|_2^2\ge 4[q-s]_+^2/Z$$
when q>0; when q=0 the right side is simply zero and is valid without a sign assertion about v at the two probes. Combining with (77.3) and minimizing 2m s+4[q-s]_+²/Z over s>=0 gives the exact bound
$$\boxed{C_{\rm disk}\le C_{\rm ray}-2m\xi-4(q-\xi)^2/Z.}\tag{77.5}$$
For small h, q>0, proving strict improvement. With the fixed rational h=3/20, numerical evaluation of the exact bound is 0.8001539428704649..., smaller than the previous upper 0.8463487716402236... . The decimal evaluation is illustrative, not an outward-rounded interval computation; the exact expression (77.5) is the proved bound. The lower bound from Stage 75 remains 9pi/16-34/(9pi)=0.5646418531721606... with strict inequality. This improves the upper bound without assuming a contact shape for the actual cell.

The physical radius law (71.1) consequently has a smaller universal coefficient interval. Its transfer to plates includes physical shear and arbitrary spectral index as in Stage 71. The two-dimensional exterior cell itself, its actual pressure/contact shape and its exact value remain open. No geometry-specific stress or location is inferred from this auxiliary solution.
