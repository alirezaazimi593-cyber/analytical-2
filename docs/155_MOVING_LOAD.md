# Stage 155 — Simultaneous high-load and hard-source limit

[Notation and fixed loads](151_HARD_RESPONSE.md) · [Local kernel](132_BALANCED_SPRING_CELL.md) · [Tail](133_PRESSURE_TAIL.md) · [Cells](148_ALL_BALANCED_CELLS.md)

Keep the model and notation of Stage 151, including its fixed units and zero maximal hard flux. Write $D=D_r$ here. For any singular $x_i\to BU$ and **any** $f_i\to\infty$ set
$$
r_i=|P(x_i)|,\quad k_i=\mathop{\mathrm{avg}}_{S^1}g_{V_{x_i}}(s+r_i e)/r_i^2\,de .
$$
Let $\sigma(v)$ be the unit-opening slope magnitude for far matrix $vI$ in Stage 148. Rotation removes the direction. Then
$$
\boxed{a_i(f_i)\sim\frac{D r_i^2}{4 f_i^3 \sigma(Dk_i/f_i)^2}.}
\tag{155.1}
$$
The observation $k_i$ is independent of the auxiliary load. It is distinct from the axial shear coefficient in $Q$. No rate of approach to $S=B(E)$ is prescribed.

## 1. Slope estimates

The function $\sigma$ is continuous and positive by Stage 148, with $\sigma(0)^2=3/(2\pi)$ by Stage 136. Also
$$
\sigma(v)^2\sim4v\quad(v\to\infty).
$$
Indeed by (133.1) the log moment is uniformly bounded for all these probability measures. Thus the unit field is $1+b\cdot z+v|z|^2+E(z)$ where the remainders are bounded in local $C^1$ and vanish at zero, by the compensated kernel. A zero exists in a uniformly bounded ball by the same tail. Subtract the radial Euler derivative at that zero $z$ to get $v|z|^2=1+E(z)-z\cdot\nabla E(z)$. Hence $z\to0$, $v|z|^2\to1$ and $b=-2vz+O(1)$. In particular $\sigma(v)^2$ is comparable to $1+v$ globally.

## 2. Local reduction for arbitrary moving loads

Suppress indices. Put $Z=Z_{x,f}$, $a=a(Z)>0$, $N=f+Ma$, $\rho^2=Da/N$, $u(z)=g_Z(s+\rho z)/a$, $b=\nabla u(0)$. Testing against the pinned minimizer bounds the coercive norm and $fa$. Every weak limit is pinned, and lower semicontinuity and the same comparison force equality of coercive norms and strong convergence to $U$. In particular $Na\to0$.

The point term in the first variation is exactly $Na(\cdot)$. On an inner disk the other volume terms are bounded in $L^2$ by strong convergence, including the fixed spectral densities multiplied by $BZ-x$. The patch derivative integrates to zero on compact variations there. Thus (132.1)–(132.3) apply with numerical stiffness $N/a$. In particular the cutoff pressure divided by $N$ in scaled coordinates has mass $1+O(1/N)$ and
$$
8\pi u(z)=8\pi+8\pi b\cdot z+c|z|^2+E(z)
$$
with $E$ precompact in local $C^1$, $E(0)=0$. The proof of (133.2) uses only these moment and remainder bounds, contact and positivity, and $Da/N=\rho^2$. In detail the differentiated radial coefficient divided by $N$ has error $O(1/N)$, the contact comparison at radius $R\rho$ uses fraction $1/R$, and the reciprocal kernel inequality and layer integration give
$$
\nu\{|\eta|\ge R\}\le C R^{-\gamma}+C/N,\qquad R\ge2,
$$
where $\gamma>0$ is the exponent in (133.1). This step needs no prior bound on nearest contact. Consequently a nearest zero $z_0$ has $d=|z_0|\le C$.

Extract either $d\to0$ or $d$ bounded below. In the former case (150.3) and the gradient equation give $cd^2\to8\pi$, $|b|d\to2$. In the latter $c,b$ are bounded by the same equations. Extract a limit $c_0$ and weak probability limit $\nu_0$. The kernel convergence of Stage 132 gives a balanced cell with far matrix $vI$ where
$$
8\pi v=c_0-\int\log^+|\eta|\,d\nu_0(\eta)
$$
by (133.4), since the regular quadratic divided by $N$ disappears. Thus $|b|\to\sigma(v)>0$. In either case $|b|\asymp1/d$.

## 3. Transfer to the pinned circle

Transport that zero to the pin by a smooth inner translation of length $\rho d$. The first derivative of $Q+|B\cdot-x|^2$ at $Z$ is $2N\nabla g_Z(s)$ by the two feasible translations and stationarity of the loaded functional. The second-order transport remainder for the unpinned part is uniformly $O(\rho^2 d^2)$ as in Stage 131. The change is therefore $O(Na)$ since $|b|d=O(1)$. The transported field has zero point work. The coercive minimizing inequality for $J_{x,f}$ gives
$$
\|V_x-Z\|_{H^2}^2\le C(p-j_f)\le C'Na .
$$
By the material derivative estimate of Stage 129,
$$
P(x)=2N(a/\rho)b+O(\sqrt{Na}),\qquad
L=r/\rho\sim 2N^2|b|/D.
$$
The relative error tends to zero since $N|b|\to\infty$. For the difference of the gaps on the disk of radius $r$, subtract an affine approximation. Scaled second-order Poincaré and embedding bound its uniform error by $Cr\sqrt{Na}$. Circle mean minus center kills the entire affine part. Thus
$$
D k_i/N=\mathop{\mathrm{avg}}_{S^1}u(Le)/L^2\,de+O(L^{-2}+L^{-1}).
$$

For clarity the large-radius evaluation here must be simultaneous. Write $m=\nu(\mathbb R^2)$. After removing constant and linear terms the radial coefficient of $8\pi u(Le)/L^2$ from (132.3) is
$$
c+(m-1)\log L+\int[K(|\eta|/L,e\cdot\hat\eta)-\log^+|\eta|]\,d\nu+O(1/N)
$$
with $K$ of Stage 133. The bracket is $-\min(\log^+|\eta|,\log L)$ plus a uniformly bounded term tending uniformly to zero on bounded source disks, by the small and large argument kernel estimates. The truncated moment equals the integral of the tail against $dt/t$ from 1 to $L$. Beyond any $R\ge2$ this costs at most $CR^{-\gamma}+C\log L/N$. For bounded $b$, $\log L=O(\log N)$, so the moment tends to the log moment of $\nu_0$ by bounded truncation. Hence $Dk_i/N\to v$. For $d\to0$ all corrections to $c$ are $O(1+\log L/N)=o(c)$ since $c\sim2\pi|b|^2$ and $L\asymp N^2|b|$. Hence $Dk_i/N\sim |b|^2/4$.

In both cases $|b|^2\sim\sigma(D k_i/f)^2$ since $N/f\to1$. Squaring the flux formula proves (155.1) on every extraction. This argument never replaces the full moving log moment by a limiting one without controlling its tail.
