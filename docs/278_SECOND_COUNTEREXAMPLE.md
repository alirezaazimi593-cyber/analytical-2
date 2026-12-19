# 278 — Distinct second endpoints despite quadratic growth

[Supported plates](274_TRACE_PLATES.md) · [Endpoint framework](272_SECOND_ENVELOPES.md) · [Summary](279_LIMIT_MAP.md)

Make a new fixed support using [275](275_GAP_CONSTRUCTION.md) with

$$
M(l)=M_0+M_1\sin(\log l),\qquad 0<M_0-M_1<M_0+M_1<1,
\qquad B(l)=a(1/M(l)-1).
$$

All coefficients refer to this new realization. Write $\sigma=1/n$, $J=F^2/G_0$, and define a constant by a coercive linear problem on the clamped remainders,

$$
E=\min_{h'(0)=F,\ R',h'\ \mathrm{clamped}}
\left(Q_g[h']+Q_c[R']+2J G(U,(R',h'))\right).
$$

Primes label rescaled fields. The constraint is continuous and admits a bump lift. Equivalently, with $Q_b$ the remainder form, let e represent evaluation and d represent $G(U,\cdot)$ in that metric. Completing the square gives
$E=(F+J Q_b(e,d))^2/Q_b[e]-J^2Q_b[d]$.

Then

$$
\boxed{\frac{\lambda_n-H+\sigma J}{\sigma^2}
=\frac{1}{G_0}\left(E-\frac{(J G_{01})^2}{B(\log n)}\right)+o(1).} \tag{278.1}
$$

The first coefficient equals the squared least force. Both second endpoints are finite and different, since $G_{01}>0$. The lower endpoint uses $M_0+M_1$, the upper uses $M_0-M_1$. For the deficit reverse the signs and order.

## Growth and localization

The rigid proof of [277](277_FIRST_COUNTEREXAMPLE.md) applies with the small-tilt bound replaced by

$$
-a t^2+4a z=(B(L_t)+o(1))t^2+4a(z-W_*(t)).
$$

At zero tilt use $4az$. Since B is bounded away from zero and $W_*(t)=O(t^2)$, this controls $t^2+z$ for feasible fields. Hence in the $\alpha=1$ chart

$$
Q+2Fq\ge c(t^2+z+\|R\|^2+\|h\|^2)
$$

locally, with remainder energy norms. This implies the growth condition (272.1) after normalization. Indeed in the work-orthogonal chart around $U/\sqrt{G_0}$, the coefficient $\alpha$ stays bounded away from zero and its change is a bounded linear combination of t, z and the remainders by work orthogonality. Multiplication of the chart estimate by $\alpha^2$ replaces $2Fq$ by $2\alpha Fq$. The resulting difference from the normalized linear term is absorbed by Young's inequality at cost $O(q^2)$.

Use $\alpha=1$ for soft winners by strong convergence as in 277. A trial with $h=\sigma F\psi$, $\psi(0)=1$ a nonnegative smooth clamped bump and $t=z=R=0$, gives $\lambda_n\le H-\sigma J+O(\sigma^2)$. Completing the square yields

$$
c(t^2+z+\|R\|^2+\|h\|^2)+(q-\sigma F)^2/\sigma
\le O(\sigma^2)+\sigma J|G-G_0|.
$$

The last absolute difference is bounded by a constant times $|t|+z+\|R\|+\|h\|$. Absorption gives $t,R,h=O(\sigma)$, $z=O(\sigma^2)$ and $q=\sigma F+O(\sigma^{3/2})$.

## Exact second comparison

Multiply the left side of (278.1) by the actual work G. Its numerator before division by $\sigma^2$ is exactly

$$
-a t^2+4az+Kz^2+Q_g[h]+Q_c[R]+(q-\sigma F)^2/\sigma
+\sigma J(G-G_0).
$$

Take any subsequence with convergent phase and $t/\sigma\to u$. For $u\ne0$, $B(L_t)-B(\log n)\to0$. For $u=0$ the bounded coefficient times $(t/\sigma)^2$ vanishes. The work term after division equals

$$
2J\left(G_{01}t/\sigma+G(U,(R/\sigma,h/\sigma))\right)+o(1).
$$

Weak compactness, continuity of evaluation and lower semicontinuity bound the remainder contribution below in the limit by E. Drop the nonnegative square and minimize $B u^2+2JG_{01}u$ at the limiting B. This gives the lower side of (278.1).

For the upper side take this minimizing u, $t=\sigma u$, $z=W_*(t)$ and $(R,h)=\sigma(R',h')$ with fixed compact smooth competitors for E. Such competitors are dense by the definition of clamping and a bump correction for evaluation. Each $h'$ is positive near the pin, so $h'+ux$ stays positive on a smaller disk. The top neighborhood is free of the compact perturbation, and the remaining compact region has a positive gap margin. Thus the fields are feasible for sufficiently small $\sigma$, with zero row square. First pass to the phase limit, then approximate E. Division by $G\to G_0$ finishes the proof.
