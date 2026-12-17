# Stage 112 — Two convergent families of finite bounds for the unrestricted disk

[Completion](10_GLOBAL_SLIT_TRANSFER_AND_SELECTION.md) · [Uniqueness](86_DISK_UNIQUENESS.md) · [Polynomial trial](110_EXTERIOR_POLYNOMIAL.md) · [Ten-pair bound](111_TEN_PAIR_BOUND.md) · [Checks](../verification/disk112.py)

The fixed witnesses of Stages 110–111 give a short certified interval. Here is a different result: one can in principle make the enclosure arbitrarily narrow without postulating the exterior free boundary. Every individual bound requires only finite quadratic optimization, elementary constants and arithmetic. Taking the exact common value still involves a limit.

## 1. Completeness from below

In Stage 110 allow any finite cosine degree and any finite number of columns starting at $j=2$ (set column one to zero). The exterior correction is then a polynomial $v(u,\theta)$ in $u=r^{-1/2}$ with cosine-polynomial coefficients. Require **the correction itself** to have a strictly positive constant term in $u$ independent of angle. The sign condition is
$$
s^3+u^3 v(u,\theta)\ge0,\qquad s=|\sin(\theta/2)|.
$$
Allow arbitrary rational coefficients and finite midpoint Bernstein subdivisions.

These certified trials have supremum $C_{\rm disk}$. To see this take a compact near-maximizer by Stage 10 cutoffs as in Stage 71, averaged with its reflection about the ray. Add a smooth radial margin equal to $\delta>0$ throughout the exterior, zero near the pin. This has finite Hessian cost and finite ray work, with objective change tending to zero. Smooth the compact part by convolution, correcting its pin by a small smooth interior bump. Uniform approximation preserves half the exterior margin and strong $H^2$ approximation preserves the objective by the local Hölder estimate and compact support.

On the exterior the resulting correction equals $\delta$ for small $u$. Approximate it in $C^2([0,1]\times\mathbb S^1)$ by rational cosine polynomials in the angle with polynomial dependence in $u$ and constant trace at $u=0$. Indeed truncate the smooth even angular Fourier expansion, divide the nonconstant-in-$u$ remainder after subtracting the constant by $u$, approximate the finitely many smooth coefficients with their first two derivatives by polynomials, and multiply back by $u$. Rational perturbations preserve the strict margin. This approximation gives convergence of exterior Hessian energy because a uniform $C^2$ error $\epsilon$ bounds the physical Hessian error by $C\epsilon/r^2$. The exterior ray error is integrable. The two trace errors can be extended into a fixed interior collar by a smooth cutoff times the same polynomial approximation error reflected in the radial coordinate using a bounded $C^2$ extension. Explicitly extend a radial error $e$ to $1-t$ by $3e(1+t)-2e(1+2t)$ for small $t>0$, then cut off. Value and first derivatives match, which suffices for $H^2$. Thus the objective loses arbitrarily little before replacing the interior by its optimum. The Stage 110 replacement can only improve it because the clamped pin-zero residual of $S+w_{\rm cl}+v$ annihilates all clamped pinned differences.

While the sign polynomial vanishes at the origin of the square, on a sufficiently thin strip near $u=0$ the correction polynomial itself has strictly positive Bernstein coefficients on fine boxes. Multiplication by $u^3$ and addition of $s^3$ preserve nonnegative coefficients by the Bernstein product identity and degree elevation. Away from this strip the sign polynomial is strictly positive. Fine subdivision detects strict positivity since on shrinking boxes all coefficients approach the constant value at a corner uniformly by finite Taylor expansion. This proves finite certifiability of the approximants. Taking running maxima over increasing finite lists gives monotone lower bounds.

## 2. A homogeneous interpolation error

Write $E=\|D^2w\|_2^2$. For a segment on the positive ray from $a$ to $a+h$, let $I_hw$ linearly interpolate the endpoint values. At $a+\theta h$, $0\le\theta\le1$, the interpolation error annihilates affine functions. Its squared dual norm in the Hessian seminorm is
$$
\frac{h^2}{4\pi}\left[-(1-\theta)\theta^2\log\theta
-\theta(1-\theta)^2\log(1-\theta)\right] .
$$
Use the three weights $(-(1-\theta),1,-\theta)$ in the Stage 98 fundamental-solution Gram formula, with coincident values by continuity. Since $-\log(1-\theta)\le\theta/(1-\theta)$, this is at most $h^2\theta^2(1+\log(1/\theta))/(4\pi)\le h^2\theta^{3/2}$. The first interval therefore gives error at most $4\sqrt{h E}$ in the weighted integral with weight $t^{-3/2}$. The rest costs at most $h\sqrt E\int_h^\infty t^{-3/2}dt=2\sqrt{h E}$. Uniformly for every integer multiple $R$ of $h$,
$$
3\left|\int_0^R(w-I_hw)t^{-3/2}dt\right|
\le18\sqrt{h E}\le9\sqrt h(1+E). \tag{112.1}
$$
This bound needs only $w(0)=0$ and finite Hessian norm.

## 3. Upper programs with only point observations

Let $h=2^{-j}$ with $j\ge10$, $R=j$ and $\epsilon=9\sqrt h$. Impose $w(0)=0$, even reflection symmetry and $w+S\ge0$ at the mesh points of the ray from 1 to $R$ plus an increasing finite dense-in-the-limit list of exterior sites (for instance rational coordinates in the open exterior). Include $(0,\pm 2)$ to control the affine slope if symmetry is omitted. Maximize
$$
B_j=\max_w\left\{-3\int_0^R(I_hw)t^{-3/2}dt-(1-\epsilon)E+\epsilon\right\}
$$
over these sampled constraints. The integral is a finite linear combination of nodal values: on each piece $a+bt$ use the primitive $-2a/\sqrt t+2b\sqrt t$ with $a=0$ on the first piece. The true even optimizer is admissible and its omitted tail has nonpositive objective contribution, so (112.1) proves $B_j\ge C_{\rm disk}$.

For explicit elimination put $p=w(1,0)\ge0$. At each sample $z=(x,y)$ use the linear observation
$$
M_z(w)=\tfrac12[w(x,y)+w(x,-y)]-xw(1,0)-(1-x)w(0,0).
$$
It annihilates affine fields. Remove repeated reflected rows and the zero rows at the pin and anchor. Their Gram matrix $Z$ is given by the finite Stage 98 formula using these weights. The remaining matrix is positive definite since each distinct non-anchor point or pair has its own mass and a nonzero such distribution cannot have zero energy. With variables $p$ and $l_z=M_z(w)$ the sampled value is $xp+l_z$ and the minimum energy is $l^T Z^{-1}l$. Indeed the sum of the representing potentials with coefficients $Z^{-1}l$ attains the observations, after affine adjustment of the pin and anchor. Orthogonal residuals increase the energy. Thus this is a finite concave quadratic program with only point inequalities. At fixed $j$ the objective is coercive in $l$ and decreases linearly in $p$ at fixed $l$ since the affine ray term is $-6\sqrt R\,p$. The maximum exists. The cost of this construction can be very high.

## 4. No relaxation gap in the limit

Choose the minimum-energy maximizing fields $w_j$. The interpolated ray trace is nonnegative from 1 to $R$. On $[0,1]$ the exact linear work is $L_1(w_j)-6p$ using Stage 10, with $|L_1|\le c\sqrt E$. By (112.1) on this first unit interval,
$$
B_j\le c\sqrt E-6p-(1-2\epsilon)E+2\epsilon .
$$
Thus the energies and anchor values are uniformly bounded. Evenness, pin and anchor control the affine part on every fixed ball by second-order Poincaré. Along a subsequence realizing the upper limit take weak local $H^2$ and locally uniform limits. The dense tests give the entire exterior obstacle by continuity. On every fixed interval $[0,M]$ with integer $M>1$ the weighted work converges by uniform Hölder control at the pin and (112.1). The remaining interpolated work is nonpositive. Weak lower semicontinuity then bounds the upper limit by the limiting field's objective with trace truncated at $M$. Increase $M$ to infinity. Its nonnegative tail has finite integral, since otherwise the positive lower bound on $B_j$ would be contradicted. Hence $\limsup B_j\le C_{\rm disk}$. Running minima give monotone upper bounds. The limiting field is the unique even optimizer of Stage 86.

This construction concerns the universal cell in the physical normal release law. It does not by itself give the geometry-dependent hard flux, the unequal-plate zero-flux inverse law or the optimal bolt location.
