# Stage 1 — Zero-connector reference solution

Source: preceding Persian research conversation, 2026-12-16, “ابتدا بدون هیچگونه پیچی حل کن.” Reconstructed as technical notes; numerical values independently recomputed for this import. All equations refer to elastic bifurcation, not postbuckling amplitudes.

## 1. Model and assumptions

Two initially touching rectangular plates occupy the same plan domain $\Omega=(0,L)\times(-a,a)$, $a=b/2$. Plate 1 is above plate 2. Thicknesses $t_i>0$ may differ, while $E$ and $0<\nu<1/2$ are common. The plates are thin, isotropic, linearly elastic (Kirchhoff–Love). No screws, adhesion, friction, transverse preload or eccentric initial compression. The prescribed longitudinal prestress is common: $N_i=\sigma t_i$. This corresponds to equal imposed axial strain for the ideal uniform prestate. Other load partitions require a different geometric form. The end restraints act on both plates; hinge versus roller is an in-plane distinction, and both ends are simply supported out of plane.

$$D_i=\frac{Et_i^3}{12(1-\nu^2)},\quad D_2/D_1=(t_2/t_1)^3.$$

Let $w_i$ be transverse displacements, positive upward, and $g=w_1-w_2$. The contact cone is $g\ge0$ everywhere. The pressure is nonnegative with zero gap work (if a measure, complementarity means $\int g\,dp=0$). In weak form:
$$D_1\Delta^2w_1+\sigma t_1 w_{1,xx}=p,\qquad
D_2\Delta^2w_2+\sigma t_2 w_{2,xx}=-p.$$
At $x=0,L$:
$$w_i=0,\qquad w_{i,xx}+\nu w_{i,yy}=0.$$
At $y=\pm a$ (free longitudinal edges):
$$w_{i,yy}+\nu w_{i,xx}=0,\qquad
w_{i,yyy}+(2-\nu)w_{i,xxy}=0.$$
Use the energy space $V=\{w\in H^2(\Omega):w=0\text{ on }x=0,L\}$; moments and shears are natural boundary conditions. Reactions on the prescribed zero-gap ends are immaterial to the weak problem.

## 2. Exact Lévy solution

For the free plate, or wherever the corresponding load is zero, use the full sine expansion
$$w_i(x,y)=\sum_{m\ge1}W_{i,m}(y)\sin(q_mx),\quad q_m=m\pi/L.$$
For each $m$:
$$W^{(4)}-2q_m^2 W''+(q_m^4-\sigma t_iq_m^2/D_i)W=0.$$
Write $\eta=\sqrt{\sigma t_i/(D_iq_m^2)}$,
$r_\pm=q_m\sqrt{1\pm\eta}$. The general nondegenerate solution is a linear combination of $\cosh(r_\pm y)$ and $\sinh(r_\pm y)$. Imaginary roots use trigonometric continuation; at repeated/zero roots use the limiting independent basis. The end conditions are satisfied by the sine basis.

Put $h=1-\nu$. In the even sector
$$W=A\cosh(r_-y)+B\cosh(r_+y),\qquad
B/A=\frac{\eta-h}{\eta+h}\frac{\cosh(r_-a)}{\cosh(r_+a)}.$$
The remaining free shear condition gives
$$
(\eta-h)^2r_+\tanh(r_+a)-(\eta+h)^2r_-\tanh(r_-a)=0. \tag{Z1}
$$
Equivalently in the real-root interval,
$$
\left(\frac{\eta-h}{\eta+h}\right)^2=
\sqrt{\frac{1-\eta}{1+\eta}}\frac{\tanh(q_ma\sqrt{1-\eta})}{\tanh(q_ma\sqrt{1+\eta})}.
$$
In the odd sector $W=A\sinh(r_-y)+B\sinh(r_+y)$ and the secular equation replaces tanh by coth. At degenerate roots use the full boundary determinant and its limiting independent basis, not spurious zeros from vanishing basis functions. These equations also characterize higher free modes, with analytic continuation as appropriate.

## 3. Proof of the first free mode

Define
$$B[w]=\int_\Omega(w_{xx}^2+w_{yy}^2+2\nu w_{xx}w_{yy}+2(1-\nu)w_{xy}^2),\quad
G[w]=\int_\Omega w_x^2.$$
For one harmonic, completing the square yields the dimensionless energy numerator
$$\int_{-a}^a[(W''-\nu q_m^2 W)^2+2(1-\nu)q_m^2(W')^2+(1-\nu^2)q_m^4W^2]\,dy.$$
Thus the lowest stress in harmonic $m$ is at least $(D_i/t_i)(1-\nu^2)q_m^2$. The trial $W=1$ gives $\sigma_1\le(D_i/t_i)q_1^2$. Since $4(1-\nu^2)>1$, every $m\ge2$ lies strictly above the first harmonic. Equality at the lower bound is impossible for $\nu>0$ (it would require $W'=0$ and $W''=\nu q_1^2W$); the constant trial does not satisfy the free moment condition, so the upper bound is strict. Compactness ensures the first minimum is attained. Hence
$$\sqrt{1-\nu^2}<\eta_1<1.$$

In this interval $\eta>h$. The even right-hand side in the ratio equation decreases strictly with $\eta$, because $r\tanh(ra)$ increases strictly with $r$ and $r_-$ decreases while $r_+$ increases. The left-hand side increases strictly. The odd right-hand side is strictly larger than the even one, since $r_-<r_+$ and $\tanh(r_-a)<\tanh(r_+a)$. The even determinant changes sign between $\eta=h$ and $1$, and no odd root in the admissible lower interval precedes the even root. Thus the first mode is simple, even in $y$, with one longitudinal half-wave. This proof uses the exact energy space, not an assumed transverse shape.

## 4. Full first free field and load

Use $q=\pi/L$ and the unique physical root $\eta_1$ of (Z1). Define
$$\beta=\frac{\eta_1-h}{\eta_1+h}\frac{\cosh(r_-a)}{\cosh(r_+a)},\quad
\Phi(y)=\frac{\cosh(r_-y)+\beta\cosh(r_+y)}{\cosh(r_-a)+\beta\cosh(r_+a)},\quad
\phi(x,y)=\sin(qx)\Phi(y).$$
Here $\beta>0$, $\Phi>0$, and $\Phi'$ is strictly positive for $y>0$ and negative for $y<0$. Normalize $\Phi(\pm a)=1$. The shape is independent of thickness (same material and plan geometry), at each plate's own free critical stress:
$$
w_i=A_i\phi,\qquad
\sigma_i^0=\frac{E\pi^2t_i^2\eta_1^2}{12(1-\nu^2)L^2}.
$$
The independent plate critical forces are $P_i^0=bt_i\sigma_i^0$; ratios are $(t_2/t_1)^2$ for stress and $(t_2/t_1)^3$ for independent force. The root $\eta_1$ is transcendental; the field is elementary in that implicitly specified root, not an elementary formula for the root itself.

## 5. Theorem Z: exact first buckling with unilateral contact and no screws

For the model in §1,
$$\sigma_0=\min(\sigma_1^0,\sigma_2^0)=
\frac{\pi^2 E\eta_1^2 t_{\min}^2}{12(1-\nu^2)L^2}. \tag{Z2}$$

Proof: the total quadratic form $\sum_i(D_i B[w_i]-\sigma t_iG[w_i])$ is positive for nonzero fields below the minimum free stress. Restricting to the contact cone cannot decrease that threshold. If $t_1<t_2$, the trial $(w_1,w_2)=(A\phi,0)$ with $A>0$ is admissible and gives zero energy at the minimum. If $t_2<t_1$, take $(0,-A\phi)$. Since $\phi>0$ for all $0<x<L$, these fields open the entire interior interface and $p=0$ there. They satisfy the homogeneous equilibrium equations, so the lower bound is attained. Moreover the nullspace of the nonnegative form at onset is exactly the free first eigenspace of the thinner plate, proving the stated field characterization.

When $t_1=t_2$, all first critical cone fields are $(A_1\phi,A_2\phi)$ with $A_1\ge A_2$ and not both zero. This includes synchronous deflection, opposite-direction separation, and a single deflecting plate. Pressure is zero in the interior for these eigenfields, even for the coincident branch. Nonlinear response and imperfections determine the realized mode/amplitude.

The total applied force at first instability under the assumed common prestress is $P_0=b(t_1+t_2)\sigma_0$, not the sum of two independently attained critical forces.

## 6. Scaling and bounds

Let $\alpha=L/b$, $\rho=t_{\max}/t_{\min}$. Then
$$\sigma_0=E(t_{\min}/L)^2 F(\alpha,\nu),\qquad
F=\pi^2\eta_1(\alpha,\nu)^2/[12(1-\nu^2)].$$
The energy bounds imply
$$\pi^2Et_{\min}^2/(12L^2)<\sigma_0<
\pi^2Et_{\min}^2/[12(1-\nu^2)L^2].$$
As $b/L\to0$, replacing tanh by its small-argument equivalent in (Z1) gives $\eta_1^2\to1-\nu^2$ (or use the energy lower bound and the even secular equation). The Euler strip limit follows.

## 7. Recomputed reference example

$L=1000$ mm, $b=150$ mm, $t_1=1$ mm, $t_2=2$ mm, $E=200000$ MPa, $\nu=0.3$.

| Quantity | Value |
|---|---:|
| $\eta_1$ | 0.9551212297233042 |
| $r_-$ (1/mm) | 0.0006655341528715 |
| $r_+$ (1/mm) | 0.0043927523369228 |
| $\beta$ | 0.1463196069153314 |
| $\sigma_1^0$ (MPa) | 0.1649013075774354 |
| $\sigma_2^0$ (MPa) | 0.6596052303097417 |
| $\sigma_0$ (MPa) | 0.1649013075774354 |
| $P_0$ (N) | 74.20558840984594 |

| $y$ (mm) | $\Phi(y)$ at mid-length |
|---:|---:|
| -75 | 1 |
| -37.5 | 0.9939789369466744 |
| 0 | 0.9919875813352034 |
| 37.5 | 0.9939789369466744 |
| 75 | 1 |

Explicit mode: $w_1=A\sin(\pi x/1000)[\cosh(0.0006655341528715y)+0.1463196069153314\cosh(0.0043927523369228y)]/[\cosh(0.0006655341528715\cdot75)+0.1463196069153314\cosh(0.0043927523369228\cdot75)]$, $w_2=0$, $A>0$. Numbers are rounded for presentation. The full field uses the unrounded root.

The figures in the conversation were illustrations of this geometry and these formulas, not independent simulations. See [reproduction script](../verification/reference.py).

## 8. Scope

The exact result concerns onset, not a finite-amplitude postbuckling shape or actual joint strength. The arbitrary amplitude is not determined by a linear eigenproblem. Changes in prestate, friction, end restraints, initial gap/imperfection or transverse preload are outside this theorem. Continue with [one connector](02_ONE_CONNECTOR.md).
