# Stage 107 — Global force, tail and circle balances of the unrestricted release cell

[Slit](11_EXACT_SLIT_CELL_AND_RELEASE.md) · [Physical transfer](71_DISK_LAW.md) · [Uniqueness](86_DISK_UNIQUENESS.md) · [Shape derivative](108_RELEASE_SHAPE.md)

Use the actual exterior obstacle, not its ray relaxation. Put $S=r^{3/2}|\sin(\theta/2)|^3$, $U=S+w$ for the unique optimal gap, and $C=C_{\rm disk}=J(w)$ in Stage 71. Stage 86 gives
$$
\Delta^2U=\mu-F\delta_0
$$
with $\mu$ positive, nonatomic, supported on $|z|\ge1,\ U=0$. No sign or normalization of $F$ is required initially. We obtain
$$
\boxed{0<F=\mu(\mathbb R^2)<\infty,\qquad
\mu\{|z|>R\}\sim3R^{-1/2}.} \tag{107.1}
$$
Moreover with $E_w=\|\Delta w\|_2^2$,
$$
\boxed{C=E_w+2\int S\,d\mu
=2\int_{|z|=1}\partial_r U\,d\mu.} \tag{107.2}
$$
The last equality uses Stage 108 below. In particular a strictly positive part of the reaction is on the circle, and a strictly positive part is off the original ray. No density with respect to angle is presumed.

## 1. Infinity and the reaction at the origin

Take a radial nonincreasing smooth compact cutoff $\chi$ equal to one on the unit disk, and $\chi_R(z)=\chi(z/R)$. Testing gives
$$
\int\chi_R\,d\mu-F=R^{-1/2}\langle\Delta^2 S,\chi\rangle+O(R^{-1}).
$$
Indeed $S$ is homogeneous and $\|\Delta\chi_R\|_2=R^{-1}\|\Delta\chi\|_2$. Monotone convergence gives the total mass identity. For every smooth test $\phi$ on a compact annulus the same scaling gives
$$
\sqrt R\int \phi(z/R)\,d\mu(z)
=\frac32\int_0^\infty \phi(t,0)t^{-3/2}\,dt+O_\phi(R^{-1/2}).
$$
This uses only the ordinary slit pressure away from the origin. Positivity gives $F>0$ and annular weak convergence by cutoff domination. To control infinity choose a nonnegative test majorizing the shell $1\le |z|\le2$ and supported away from zero. The shell at radius $T\ge1$ then has mass at most $c/\sqrt T$. Sum shells beyond $MR$ to get a scaled bound $c'/\sqrt M$. The limiting ray measure gives no mass to any fixed positive radius, so the annular limit followed by this tail bound proves (107.1). Equivalently the rescaled pressure conditional on radius exceeding $R$ has a limiting angular point mass in the ray direction and radial tail $t^{-1/2}$ for $t\ge1$.

## 2. Energy partition

Test the residual with $w$ multiplied by the expanding logarithmic cutoffs of Stage 10. The origin term vanishes. The compact $H^2$ tests are legitimate by smooth approximation and local measure finiteness. On pressure support $w=-S$, so monotone convergence applies on the right. On the left the Hessians converge strongly and the compensated slit pairing converges by $w(0)=0$, local Hölder exponent above $1/2$ and finite trace work at infinity. Therefore
$$
E_w+\frac32\int_0^\infty w(t,0)t^{-3/2}\,dt=-\int S\,d\mu.
$$
This proves finiteness of the moment and the first equality of (107.2). The moment is strictly positive by Stage 86. For example, with $|\theta|\le\pi$,
$$
\mu\{r>R,\ |\theta|\ge\alpha\}
\le\frac{C-E_w}{2R^{3/2}\sin^3(\alpha/2)},\qquad 0<\alpha\le\pi .
$$
Thus the off-axis mass obeys a stronger decay estimate than total mass. These identities leave the numerical values of $F,C$ and the reaction distribution undetermined.
