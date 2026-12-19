# 281 — Exact cluster intervals under simultaneous three-channel hardening

[Construction](280_HARD_PATCH.md) · [First profile](277_FIRST_COUNTEREXAMPLE.md) · [Second profile](278_SECOND_COUNTEREXAMPLE.md)

Use the fixed positive footprint and stiffness ratios of 280. Set $\sigma=1/n$. In the following formulas n is stiffness in fixed units, not fastener count.

## Elimination with unchanged geometric work

Choose a bounded clamped **membrane-only** right inverse B of L, for example the two annular tests in 280. Unlike the lift used to design the traces, this lift preserves G exactly. Decompose a field as $Y+Bz_s$ with $LY=0$. Define

$$
C_s=B^*AB,\quad f(Y)=-B^*AY,\quad
J(Y,Z)=f(Y)^TD_s^{-1}f(Z),\quad
I[Y]=f(Y)^TD_s^{-1} C_s D_s^{-1} f(Y).
$$

A denotes spring-free energy. The values of f on U and the tilt T are exactly $f_0,f_1$ by clamped stationarity and $G(Bz_s,\cdot)=0$. Minimizing over the two signed slips as in [226](226_SHEAR_INVERSE.md) leaves the numerator relative to H

$$
Q[Y]+q^2/\sigma
-\sigma f(Y)^T(D_s+\sigma C_s)^{-1}f(Y)
=Q[Y]+q^2/\sigma-\sigma J[Y]+\sigma^2 I[Y]+O(\sigma^3\|Y\|^2).
$$

Here $J[Y]=J(Y,Y)$ and $q=g_Y(0)$. The expansion follows by the resolvent identity twice. Optimal slips are $\sigma(D_s+\sigma C_s)^{-1}f(Y)$. Coercivity, the rigid trial and compact G give strong convergence of unit-work winners to the unique normalized rigid field exactly as in 277, now with all three readings tending to zero. The lifted part tends to zero as well. Hence we may rescale Y to $\alpha=1$ in the trace chart. The signed shear spring forces converge in unit-work normalization to $f_0/\sqrt{G_0}$.

## First profile

Take the data of 277 with $C=4\pi D$ and $l_n=(\log n)/2$. The answer is

$$
\boxed{n(H-\lambda_n)=
\frac{J_{00}+F^2(C/(C-a d(l_n)))^2}{G_0}+o(1).}
$$

To prove this let $\lambda_n^N$ retain hard shear with the same soft normal spring. The proof of 277 holds on the clamped shear kernel because all its recovery fields change only the gap. In the exact elimination above compare the joint and normal-only winners in both directions. On either sequence the removed energy divided by $\sigma G$ tends to $J_{00}/G_0$ by strong convergence. Thus $(\lambda_n^N-\lambda_n)/\sigma$ tends to precisely that constant. Substitution proves the formula. Its cluster interval uses $d_-,d_+$ in that order. In particular the extra gain cannot be inferred by summing the three squared weighted rigid forces.

## Second profile

Use the data of 278 with $B_*(l)=a(1/M(l)-1)$. Write $Y=U+tT+z Z+V$ with $V=(R,h)$ clamped, $LR=0$, and Z the boundary slack field of 274. Define the linear functional

$$
\ell(V)=J_*G(U,V)-J(U,V)
$$

and the constant

$$
E_s=I[U]+\min_{V=(R,h),\ LR=0,\ h(0)=F}
\{Q[V]+2\ell(V)\}.
$$

The minimum uses only clamped fields and is a coercive linear solve with one evaluation constraint. With e and d representing evaluation and $\ell$ in this kernel's Q metric the value is $I[U]+(F+Q(e,d))^2/Q[e]-Q[d]$. Then

$$
\boxed{\frac{\lambda_n-H+\sigma J_*}{\sigma^2}
=\frac{E_s-p^2/B_*(\log n)}{G_0}+o(1).}
$$

Indeed the positive bump trial of 278 with optimal shear gives $\lambda_n\le H-\sigma J_*+O(\sigma^2)$. Multiply the centered quotient by G and use (274.1). The resulting numerator is

$$
-a t^2+4az+Kz^2+Q[V]+(q-\sigma F)^2/\sigma
+\sigma\{J_*(G[Y]-G_0)-(J[Y]-J_{00})\}
+\sigma^2 I[Y]+O(\sigma^3).
$$

The first four terms control $t^2+z+\|V\|^2$ by 278. The braces are bounded by a constant times $|t|+z+\|V\|$. Young's inequality thus yields $t,V=O(\sigma)$, $z=O(\sigma^2)$ and $q=\sigma F+O(\sigma^{3/2})$. On any converging phase subsequence extract $t/\sigma\to u$ and $V/\sigma$ weakly convergent. The braces divided by $\sigma$ give $2pu+2\ell(V/\sigma)+o(1)$. The limiting evaluation equals F. Weak lower semicontinuity and the top bound in 275 give the lower estimate by minimizing $B_*u^2+2pu$ at the limiting phase and using the definition of $E_s$. When $u=0$ boundedness of $B_*$ suffices.

Conversely choose the optimizing u, set $t=\sigma u$, $z=W_*(t)$ and take $\sigma$ times a competitor for the clamped minimum. Keep its common and membrane fields exactly, approximating only its gap by smooth compact fields with evaluation F. This preserves $LR=0$. Feasibility follows from strict positivity of the scaled gap correction plus $ux$ near the pin, compact support away from the top and the exterior margin as in 278. Restore the optimal signed slips. Passing first to the phase limit then to the clamped minimum attains the bound. Division by $G\to G_0$ proves the assertion.

The lower and upper endpoints use $M_0+M_1$ and $M_0-M_1$ respectively. They differ because $p>0$ by 280. The growth estimate also persists for the full cone with the supporting shear terms restored. In the decomposition above their additional cross term is $-2(f(Y)-f_0)^T z_s$ in the unit trace chart, bounded below by minus half the kernel growth and a constant times $-|z_s|^2$. The work normalization argument of 278 then applies. The two convergence criteria of 279 carry over since the displayed phase functions remain strictly monotone.
