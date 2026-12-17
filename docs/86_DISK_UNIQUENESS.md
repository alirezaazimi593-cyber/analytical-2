# Stage 86 — Unique full exterior release field, non-atomic pressure and a stronger exact lower witness

[Full disk law](71_DISK_LAW.md) · [Clamped solution](75_CLAMPED_DISK_CONSTANT.md) · [Ray relaxation](77_RAY_RELAXATION.md)

## 1. Uniqueness without prescribing a contact shape

Keep S(r,theta)=r^1.5 |sin(theta/2)|³, the original Stage 71 completed class w(0)=0, square-integrable Hessian and U=S+w>=0 on |z|>=1. The objective is J(w)=-3 int_0^infty w(t,0)t^-1.5 dt-||Delta w||². Stage 75 proves attainment. We prove that the full optimizer is unique, not just unique modulo affine functions.

Two maximizers must have the same Hessian by strict convexity of the squared seminorm and linearity of the trace work. Their difference is affine, the pin removes the constant and finite objective with nonnegative positive-ray tail removes the longitudinal slope. Thus any difference is b y. If b is nonzero, their average U satisfies U(x,y)>=|b y|/2 outside the disk. Average it with its reflection y->-y; S is even and the resulting perturbation w remains locally H², has finite global Hessian norm, is even, and satisfies
$$S+w\ge |b y|/2 \quad(|z|\ge1),\qquad
\int_1^\infty w(x,0)x^{-3/2}dx<\infty,\quad w(x,0)\ge0.$$
For x large, set L=sqrt x. The explicit S(x,L)=L³/[2^1.5(sqrt(x²+L²)+x)^1.5]<=1/8, so w(x,L)>=|b|L/4 for sufficiently large x. For almost every x the vertical slice is H² on bounded intervals with derivative w_y(x,0)=0 by evenness. On the good set w(x,0)<=|b|L/8, Taylor's integral formula and Cauchy--Schwarz give
$$\int_0^L |w_{yy}(x,y)|^2dy\ge 3b²/(64L).$$
On every dyadic interval [X,2X] with X large, the bad set has length o(X): its weighted trace integral is at least (|b|/8) int_bad dx/x, which tends to zero since the total weighted trace is finite. Integrating the slice estimate over the good set gives a lower bound proportional to sqrt X, contrary to finite global Hessian energy. Hence b=0. Uniqueness also implies reflection symmetry of the true full optimizer.

## 2. Actual pressure is non-atomic, including the release circle

Let U_* be the full optimal total gap. Compact first variations with nonnegative tests away from the pin show that Delta²U_* is a positive Radon measure mu off zero, supported on exterior contact. Indeed the gap constraint is unchanged inside the open disk, where all signed variations away from zero are reversible. On exterior positive-gap neighborhoods variations of either sign are also reversible. At zero the point-supported remainder in H^-2 can only be a scalar delta, since the first and higher derivatives of delta are not H^-2 in dimension two. Thus locally at the pin Delta²U_*=-F delta_0 for some real F (no claim about its sign or value here).

At an exterior pressure point z_0, including |z_0|=1, U_*(z_0)=0. Choose a straight line through z_0 with both adjacent sides outside the disk (the tangent line if on the circle). If mu has an atom of mass m>0 there, write locally
$$U_*(z)=m\Gamma(z-z_0)+\Gamma*(\chi\mu_{\rm rest})(z)+h(z),\qquad
\Gamma(z)=|z|²\log|z|/(8\pi),$$
with a compact cutoff equal to one near z_0, non-atomic-at-z_0 remainder and smooth biharmonic h. The centered second difference of the remainder at z_0 in the chosen direction, with step r, is o(r²|log r|). For proof, the second difference of the kernel is bounded by C r²(1+|log r|) uniformly over bounded source distances: for distance <=2r use scaling, for larger distance integrate the log-bounded Hessian. Split the measure into a fixed small ball, whose mass tends to zero as the ball shrinks, and its complement, whose second difference is O(r²) for fixed ball. Take r->0 then shrink the ball. The smooth term is O(r²). The atom contributes m r² log r/(4pi), strictly negative and dominant. This contradicts nonnegativity at the two tangent-line points and zero central value. Hence mu has no atoms anywhere outside the pin, including the circle.

## 3. The true pressure must leave the original ray

Suppose mu were supported on x>=1,y=0. Then U_* is also the global optimizer of the Stage 77 ray relaxation. To see this, for any relaxed competitor of finite objective take the difference of perturbations, cut off by compact radial logarithmic cutoffs that equal one on expanding balls and lie in [0,1]. It is pinned. On the hypothesized pressure support the gap difference is nonnegative (the relaxed competitor is feasible there and U_*=0 there). The residual identity for compact differences v gives
$$J(w_*+v)-J(w_*)=-2\int v\,d\mu-\|\Delta v\|^2\le0.$$
The pin delta does zero work. Compact H² tests follow from smooth approximation and local measure finiteness. The logarithmic cutoffs of Stage 10 converge in Hessian seminorm, and the trace integrals pass by the finite objective and integrability of both nonnegative tails. Therefore the full relaxed competitor cannot improve the value. In particular the explicit Stage 77 optimizer would coincide in Hessian with w_* by (77.3). It has a positive atom at (1,0) that cannot be removed by an affine adjustment, in contradiction with Section 2 (also its off-ray negative gap violates exterior feasibility). Hence the actual full pressure assigns positive mass away from the ray. By symmetry this occurs in both open half-planes, or on the negative axis; in the latter case the reflection does not create two distinct supports. We assert no particular arc shape or topology. This rules out a pure original-ray pressure even when no atom is postulated.

## 4. Explicit stronger feasible lower witness

Use the clamped solution w_cl of Stage 75 extended by zero. Its radial m=0 and cosine m=2 components inside the disk are
$$w_0=-\frac4{3\pi}(r^{3/2}-r²+r²\log r/2),\quad
w_2=-\frac8{35\pi}(r^{3/2}-5r²/4+r⁴/4).$$
Set k_+=1+sqrt(33)/3, k_-=1-sqrt(33)/3 and
$$p(r)=\begin{cases}(r^{k_+}-r²)/(k_+-2),&0\le r\le1,\\
(r^{k_-}-1)/k_-,&r\ge1,\end{cases}\qquad
v(r,\theta)=p(r)(1-\cos 2\theta).$$
Both p and p' match at one (p=0,p'=1), p is nonnegative outside, v(0)=0 and its positive-ray trace is zero. Its Hessian is square-integrable (the exterior p tends to a constant). Thus w_cl+e v is full exterior feasible for every e>=0, not just feasible on a ray.

The cross work is exactly
$$\int_{\mathbb R²}\Delta w_{\rm cl}\Delta v
=\int_{\partial B_1}\Delta w_{\rm cl}\,\partial_r v=-8/21.$$
To verify, the interior distribution of w_cl is minus the slit source plus a center delta. The test v vanishes on the source ray and at the center, so the interior work is zero after integrating twice; v also vanishes on the circle. Equivalently integrate only angular modes zero and two with the displayed radial powers. The boundary Laplacian coefficients are -1/(3pi) and -2/(7pi), and partial_r v=1-cos2theta. The remaining cross integral is -2/3+2/7=-8/21. One may justify the boundary identity on annuli and pass to zero, since v=O(r²), grad v=O(r), w_cl has the displayed slit singularity and the radial inner boundary work tends to zero. The two contributing angular functions are smooth on the outer circle individually.

For L_m p=p''+p'/r-m²p/r²,
$$\|\Delta v\|²=\pi\int_0^\infty(2(L_0p)^2+(L_2p)^2)r\,dr
=\pi(6+2\sqrt{33}).$$
This follows by integrating the finite powers on either side: the interior contribution divided by pi is 9+sqrt(33), the exterior -3+sqrt(33). The chosen exponents are also the two admissible nonintegral roots of the associated radial Euler equation, but no radial restriction is imposed on the full optimizer. Since v has zero ray work,
$$J(w_{\rm cl}+e v)=C_{\rm clamp}+\frac{16}{21}e-\pi(6+2\sqrt{33})e².$$
The maximum over e>=0 is elementary. Therefore
$$\boxed{C_{\rm disk}\ge \frac{9\pi}{16}-\frac{34}{9\pi}
+\frac{32}{441\pi(3+\sqrt{33})}
=0.567283187786352\ldots .}\tag{86.1}$$
The improvement 0.00264133461419139... is rigorous via a full two-dimensional admissible witness, not a ray-only or numerical contact assumption. The Stage 77 exact upper bound (approximately 0.800153942870465) still applies. These decimals are evaluations of exact expressions, not outward-rounded intervals.

The true optimizer is now known to exist, be unique, even, and have non-atomic exterior pressure not confined to the original ray. Its exact full pressure shape and constant remain open. The physical transfer with shear and arbitrary dimensions is Stage 71. No reference stress or optimum coordinate is revised.
