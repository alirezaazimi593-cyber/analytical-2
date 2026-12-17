# Stage 109 — Physical release slopes, including mode ties

[Disk transfer](71_DISK_LAW.md) · [Inverse test](72_PRESSURE_TIGHTNESS.md) · [Cell shape](108_RELEASE_SHAPE.md)

Use the original Stage 70 signed-disk comparison with radius $\rho$ strictly inside the shear footprint. Keep the point pinned, with all geometry, shear and end conditions fixed. Write $d(\rho)=H-H_\rho$. For a $G$-unit minimizing pair $W$ at radius $\rho$ let $\mu_W$ be the ordinary relative pressure in an annulus about the release circle. Define
$$
I_\rho(W)=2\int_{|x-s|=\rho}\partial_r g_W\,d\mu_W .
$$
Here positive radial direction points from the signed disk into the constrained part. Then
$$
\boxed{d'_+(\rho)=\max_W I_\rho(W),\qquad d'_-(\rho)=\min_W I_\rho(W),}
$$
where both derivatives use increasing radius as the positive coordinate. More strongly,
$$
\boxed{\lim_{\rho\downarrow0}\sup_W
\left|I_\rho(W)-\frac{4C_{\rm disk}}{9\pi}P_*\right|=0.} \tag{109.1}
$$
A linear expansion of a monotone function alone would not justify this derivative limit.

## 1. Fixed positive radius

Transport both plates by a radial velocity equal to the unit radial vector on the circle, smooth and supported in the annulus avoiding the pin and patch sides. For sufficiently small time it maps the actual cone bijectively to the cone at radius $\rho+t$. The average axial derivative is unchanged by compact support. Thus the original axial shear force $k\ell_s$, including the membrane compliance, is retained, and the transverse translation still releases the transverse row. Normal opening remains zero.

Positive gap variations on the annulus give a positive distribution, hence a Radon measure $\mu_W$ supported on exterior contact, because signed variations are permitted inside the disk and on strictly open neighborhoods. In the annulus the individual equations are
$$
D_i\Delta^2 w_i+H_\rho t_i w_{i,XX}=(-1)^{i+1}\mu_W .
$$
Consequently both fields are locally $C^1$ by the plate potential. The transported derivative of $A_0-H_\rho G$ is $-2\int X\cdot\nabla g_W\,d\mu_W$. For smooth fields this is integration by parts against the material variation $-X\cdot\nabla w_i$. For the given fields mollify the equations locally. The transported derivative of each quadratic form is continuous in strong local $H^2$ by change of variables, the gradients converge uniformly on the velocity support, and the mollified measures converge weakly with bounded mass. This justifies the formula including prestress. As in Stage 108 the only surviving part is the circle, giving $-I_\rho(W)$. Since $G[W]=1$ this is also the quotient derivative.

The normalized winning set is strongly compact by coercivity, compact geometric work and equality of limiting energies. For nearby radii transport gives a locally uniform Taylor remainder of order $t^2$ on bounded normalized winners. Pullback of nearby winners gives bounded fields with quotients approaching $H_\rho$ by the two transport comparisons, hence strong subsequential convergence after normalization. Comparing each fixed winner forward and nearby winners backward now gives the minimum derivative for $H_\rho$ on the right and maximum on the left. This proves the claimed formulas for $d$, as well as local Lipschitz continuity.

## 2. Passing the circle work through the small-scale limit

Take any sequence of radii tending to zero and arbitrary winners. Use Stage 71 Section 3, passing to a subsequence and rotating to the limiting slit when its amplitude is positive. Write
$$
u_j(z)=\rho_j^{-3/2}g_{W_j}(s+\rho_j z).
$$
That proof gives bounded local $H^2$ norms and local uniform convergence to $A S+w_0$ with $A^2=4|\mathbf P_N(W_0)|/(9\pi D_r)$ for a hard limit $W_0$. When $P_*>0$ equality in the upper and lower transfer forces maximal flux and $w_0=A w$ by Stage 86 uniqueness. If $P_*=0$, the limiting residual pairing is zero, so the upper comparison forces zero Hessian for $w_0$. The pin and exterior nonnegativity force that affine limit to vanish. Thus in either case the total limit is $A U$, with $A^2=4P_* /(9\pi D_r)$.

On an annulus containing the unit circle let $\nu_j$ be the pushforward of physical pressure under the rescaling, multiplied by $\sqrt{\rho_j}/D_r$. The local equation is
$$
\Delta^2 u_j=\nu_j+f_j,\qquad \|f_j\|_{L^2}=O(\rho_j^{3/2}).
$$
Indeed the unscaled relative prestress density is bounded in $L^2$ and the derivative scaling contributes $\rho_j^{5/2}$ before the area norm change. Testing against a larger compact cutoff bounds the positive masses on smaller annuli. Therefore $\nu_j\to A\mu$ locally weakly by distributional convergence.

In fact gradients converge uniformly on compact subannuli. Subtract the convolution of the fundamental solution with a fixed smooth localization of $\nu_j+f_j$. The potentials and first derivatives converge uniformly on compact sets by continuity of the kernel and its gradient, uniform boundedness of the masses and a finite net of translated kernels. The remaining biharmonic functions converge locally uniformly, hence in first derivatives by interior estimates.

Weak convergence alone would not permit restricting to the circle. Instead choose a fixed smooth radial velocity $X=e_r$ on the unit circle supported in the annulus. At pressure points off the circle the gradient vanishes for every scaled gap and for the limit. Consequently
$$
I_{\rho_j}(W_j)=2D_r\int X\cdot\nabla u_j\,d\nu_j
\longrightarrow 2D_r A^2\int_{\partial B}\partial_r U\,d\mu
=D_r A^2 C_{\rm disk}.
$$
Every sequence has this same further limit, proving (109.1) uniformly in the choice of winner.

## 3. What remains at zero flux

At zero flux this proves uniform $o(1)$ circle work. A check of $\sup_W I_\rho(W)=o(\rho)$ would imply $d(\rho)=o(\rho^2)$ by integration and hence the Stage 72 inverse law. More precisely, since $d(0)=0$ and the slopes are bounded near zero by (109.1), the necessary and sufficient condition for that disk rate is
$$
\int_0^1\frac{d'_+(\rho t)}{\rho}\,dt\to0 .
$$
This is a condition for the disk test, not a necessity claim for inverse uniqueness. The extra order of decay is not established by convergence of the rescaled pressure alone.
