# Stage 78 — Explicit nearest-contact length bound and mixed finite-force curvature criterion

[Pressure collapse](60_PRESSURE_COLLAPSE.md) · [Kernel lower bound](65_FORCE_SLOPE.md) · [Pressure tightness and force continuity](72_PRESSURE_TIGHTNESS.md)

## 1. Model and statements

At a fixed coincident physical bolt of the original arbitrary rectangular family, freeze the shear footprint and vary only the independent hard normal point p as in Stage 60. Include both physical shear rows before eliminating the free relative transverse translation; k=k_sX/(1+M_x k_sX), with zero and hard endpoints. Write H(p) for this hard-normal stress, H=H(s), lambda_n for finite normal stiffness at the coincident site s, delta_n=H-lambda_n, N_n=n g_n(s) on any G-unit actual critical field. Let E be the compact set of G-unit hard critical fields. Assume all their supporting normal reactions are finite (zero leading normal flux), so Stage 72 proves continuity on E and attainment of F_*=max_E F_N.

Let
$$c_*=2-\mathrm e/2,\quad \theta=1/16,\quad
K_*=\frac{8\pi(1-\theta)^2}{c_*\theta(1-\theta)-2\theta^2\log(1/\theta)}=1390.18474428798656\ldots .$$
For any sequence n_i->infinity of finite winners converging strongly to a finite-force hard mode V, along any excess-force subsequence N_i>=F_N(V)+eta, eta>0, the nearest contact distance l_i obeys the explicit geometry-independent normalized bound
$$\boxed{\limsup_i n_i l_i^2/D_r\le K_*.}\tag{78.1}$$
This is a universal upper estimate, not the sharp constant. It replaces the unspecified constant in the first estimate of (60.6).

Suppose the independent-pin hard response satisfies the local **quadratic lower support** condition
$$H(s+y)\ge H-C|y|^2+o(|y|^2)\quad(y\to0),\qquad 0\le C<\infty.\tag{78.2}$$
Equivalently one may use limsup of the positive deficit divided by |y|² at most C. This is a one-sided curvature bound, not a twice-differentiability assumption. It need not follow from semiconcavity. Then the actual normal forces are bounded at large n and
$$\boxed{F_*^2\le\liminf n\delta_n\le\limsup n\delta_n\le
\max\{F_*^2,\ C K_* D_r-F_*^2\}.}\tag{78.3}$$
In particular, if
$$\boxed{C K_*D_r\le 2F_*^2,}\tag{78.4}$$
the unique inverse law is n delta_n->F_*² and every actual normalized force N_n->F_*. This includes mixed hard modes with positive and zero forces, at any index and with shear. If every hard mode has strictly positive force, any finite C in (78.2) suffices (consistent with Stage 60). If (78.4) is strict and F_*>0, every cluster mode of finite winners maximizes the hard force. At equality the stress and force law holds but this cluster selection need not follow from the proof. Neither the finite curvature condition nor (78.4) has been proved for every physical site.

## 2. Sharp two-sided differentiated kernel bound for source radii outside the nearest contact

For the Stage 60 kernel D=t K_t, the already established sharp lower bound for t>=1 is c_*. Here we prove the sharp upper bound on the same set:
$$\boxed{c_*\le D(t,x)\le 2\quad(t\ge1,\ -1\le x\le1).}\tag{78.5}$$
Let a=1/t in (0,1], v=1+a²-2ax and J(v)=(1+v)log(v)/2+1-v. Then D=J(v)/a²+1-log(v)/2. For v>=1 the numerator J is nonnegative, and a>=sqrt(v)-1. With u=sqrt(v)>1 this yields
$$D\le 2[u\log u-u+1]/(u-1)^2\le1$$
because the second derivative of u log u-u+1 is 1/u<=1 for u>=1. At v=1 use the formula directly. For 0<v<1 the logarithm inequality implies J(v)<=0, hence a<=1 gives
$$D\le J(v)+1-\log(v)/2=2-v+(v/2)\log v\le2.$$
At v=0 take the continuous limit at t=1,x=1 in the original kernel derivative, where D=2. This also proves sharpness of the upper bound. The lower bound is Stage 65. Unlike a global derivative estimate for all t, (78.5) is restricted to source radii not smaller than the observation radius, exactly what nearest-contact geometry supplies.

## 3. Explicit length estimate on an excess subsequence

Use Stage 60's finite residual representation at the pin, translated to zero. On any excess subsequence the nearest gap zero l_i e_i tends to the pin but l_i>0. A fixed sufficiently small smooth cutoff chi in the footprint yields M_i=int chi dmu_i with M_i-N_i->int chi dmu-F_N(V); the latter hard measure is locally finite by Stage 54 and has no atom at zero. The smooth remainder of the kernel formula has uniformly bounded C^(2,alpha) norm after division by 1+N_i. Write, on the line e_i,
$$8\pi D_r g_i(r e_i)=A_i+B_i r+r^2 C_i(r),\qquad A_i=8\pi D_r N_i/n_i.$$
Stage 60 gives
$$r C_i'(r)=M_i-N_i-\int D(|\zeta|/r,e_i\cdot\hat\zeta)\chi(\zeta)d\mu_i(\zeta)+O((1+N_i)r^\alpha).$$
For r in [theta l_i,l_i] the cutoff pressure is supported on radii >=l_i, so (78.5) applies at every source point, including coincidence. Since N_i>=eta, by shrinking the fixed cutoff after the sequence limit we have limsup M_i/N_i<=1 (in the estimates below this means an arbitrarily small positive error). Thus
$$-(2+o(1))N_i\le r C_i'(r)\le-(c_*-o(1))N_i.$$
Precisely, fix an arbitrary positive error, choose chi so that its limiting hard mass divided by eta is below that error, then let i grow; the derivative remainder divided by N_i vanishes uniformly on the indicated interval. Send the error to zero at the end. There is no assumption of uniform pressure convergence on shrinking disks.

The nearest zero has vanishing spatial derivative because the finite gap is C¹ and nonnegative. Its value and radial derivative give B_i l_i=-2A_i+l_i³ C_i'(l_i). Nonnegativity at theta l_i then implies
$$0\le (1-\theta)^2 A_i+\theta(1-\theta)l_i^3 C_i'(l_i)
+\theta^2 l_i^2[C_i(\theta l_i)-C_i(l_i)].$$
The last difference is at most (2+o(1))N_i log(1/theta) by integration. Divide by N_i>0, insert A_i/N_i=8pi D_r/n_i and pass to the upper limit to obtain (78.1). The denominator defining K_* is strictly positive (e.g. c_*>0.64 and log 16<2.8 suffice). The formula allows optimizing theta in the range of positive denominator if desired, but the stated fixed rational theta is used for simplicity.

## 4. Consequences for stress and force selection

The actual finite winner is a hard feasible trial at the displaced normal pin s+l_i e_i with the *same* shear patch. Therefore (60.7) and (78.2) give
$$0\le n_i\delta_i+N_i^2\le (C+o(1)) n_i l_i^2.$$
If N_i were unbounded, compactness of the original normalized finite fields (Stage 55) gives a subsequential finite-force hard limit V. The unbounded forces form an excess subsequence, and (78.1) contradicts the preceding inequality. Thus all forces are bounded.

Take any convergent subsequence of fields and forces, with limit V and N. Cutoff testing gives N>=F_N(V) (Stage 60). If equality holds, N<=F_*. If the inequality is strict and F_N(V)>0, the logarithmic nearest-contact estimate (60.6) for bounded forces gives n_i l_i² log(1/l_i)<=constant, hence n_i l_i²->0, contradicting N>0 and the curvature comparison. The only possible excess limits are therefore over V with zero force. For those limits, (78.1), (50.2) and the displaced-pin comparison give
$$N^2+F_*^2\le C K_*D_r.$$
It follows that limsup over all N_i² is at most the rightmost bound in (78.3). The lower stress bound is (50.2). For the upper, lambda_n is concave, locally absolutely continuous and tends to H; at differentiability its derivative equals g_n(s)^2 for every active mode. Integrating from n to infinity bounds n delta_n by the eventual supremum of N_i². This proves (78.3), even if all hard forces vanish. Under (78.4) the bounds coincide. Concavity secants at (1+/-tau)n then give convergence of all normalized forces to F_*, as in Stage 76. If F_*>0 and the inequality is strict, excess limits over a zero-force V cannot reach F_*, hence each cluster mode has force F_*. If every hard force is positive there is no excess case and no smallness threshold is needed.

This is a quantitative curvature criterion for mixed modes and a finite bound on the inverse coefficient under (78.2); it is not an unconditional uniqueness theorem at arbitrary degenerate sites. It also does not prove finite exact saturation from a zero inverse coefficient. All estimates retain the full field, normal pin and physical shear, with no numerical choice of geometry. No new reference value is claimed.
