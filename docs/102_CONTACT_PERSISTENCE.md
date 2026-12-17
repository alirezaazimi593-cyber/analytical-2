# Stage 102 — Persistence of compressed area contact and finite saturation

[Moving hard limits](55_MOVING_HARD_COMPARISON.md) · [Area law](101_AREA_CURVE_PRESSURE.md) · [Checks](../verification/contact101_102.py)

Keep Stage 101 notation, a fixed interior pin and patch, all plate dimensions and fixed physical shear including its hard limit. Let $E$ be the full set of normalized hard winners at stress $H$. For $V\in E$ define $f_V=H m v_{V,XX}$. In the interior of the patch this function is continuous.

**Theorem.** If normalized finite winners $W_i$ at $n_i\to\infty$ converge strongly to $V$, and $g_V=0$ in a neighborhood of the pin with $f_V(s)>0$, then for all large $i$ the finite gaps vanish identically on a fixed smaller disk. In particular those winners have zero normal force and $\lambda_{n_i}=H$. A single such cluster mode implies exact saturation for every sufficiently large stiffness. If every hard mode has this property, saturation follows without assuming any particular mode is selected. In that case the inverse coefficient is uniquely zero. There is no restriction on the negative spectral index.

## 1. Uniform positive forcing

On a fixed disk strictly inside the patch all compact common observations have zero average derivative. Hence
$$
D_C\Delta^2v_i=-\lambda_i(t_1 w_{i,1,XX}+t_2 w_{i,2,XX}).
$$
The point spring cancels exactly on common tests. Interior biharmonic estimates and strong bending convergence give convergence in $W^{4,2}$ on smaller disks, hence uniform convergence of the common second derivatives. Choose a disk $B_R(s)$ of radius at most one in fixed units with $g_V=0$ and $f_i\ge\kappa>0$ for large $i$. The coefficient $c_i$ in (101.1) is uniformly bounded. All constants below may depend on the fixed disk, rigidity, stress bound and $\kappa$, but not on $i$ or $n_i$.

## 2. A local energy inequality

Suppress the index. Use the scalar test $\eta^4 g$ for a smooth cutoff $0\le\eta\le1$ supported in $B_t$, one on $B_r$, $R/2\le r<t\le R$, with derivative bounds $C/d,C/d^2$, $d=t-r$. Both signs of small relative gap multiplication are admissible. Pressure does no work, the shear observation is unchanged and the point term $n\eta(s)^4g(s)^2$ is nonnegative. Compact-test bending can be written as Hessian contraction by integration by parts. With
$$
A=\int\eta^4|D^2g|^2,\quad B=\int\eta^2|\nabla g|^2,\quad U=\int_{B_t}g^2,
$$
the equation gives
$$
(D_r/2)A+\kappa\int\eta^4g\le C d^{-2}B+C d^{-4}U .
$$
Indeed the bending cross terms are bounded by $C\sqrt A(\sqrt B/d+\sqrt U/d^2)$, and the prestress term by $C\sqrt A\sqrt U$ using the strong second derivative. Integration by parts in $B$ yields $B\le C\sqrt U\sqrt A+C\sqrt U\sqrt B/d$. Thus $B\le\epsilon d^2 A+C_\epsilon d^{-2}U$. Absorb for small fixed $\epsilon$ to obtain
$$
E(r)\le C d^{-4}\int_{B_t}g^2,\qquad
E(t)=\int_{B_t}(|D^2g|^2+g).
$$
No uniform control on the spring force was used.

## 3. Extinction of small local energy

On balls with radii between $R/2$ and $R$, Sobolev embedding and second-order Poincaré give $\|g\|_\infty\le C_R(\|D^2g\|_2+\|g\|_1)$ by controlling the affine part with its integral norm. Since $g\ge0$, for $E(R)\le1$ this gives
$$
E(r)\le C_R(t-r)^{-4}E(t)^{3/2}.
$$
Set $t_j=R(1+2^{-j})/2$, $E_j=E(t_j)$. Then $E_{j+1}\le K16^j E_j^{3/2}$ with $K\ge1$ independent of the winner. If $E_0\le K^{-2}16^{-4}$, induction gives $E_j\le K^{-2}16^{-4-2j}$, forcing $E(R/2)=0$. Strong convergence to a zero gap on $B_R$ supplies this smallness. Continuity gives the claimed contact disk.

A finite winner with zero opening is hard feasible, hence its quotient equals $H$ by the opposite hard trial. Monotonicity then keeps the value fixed for all larger stiffnesses. Stage 55 supplies a convergent subsequence when all hard modes satisfy the hypothesis. Conversely, in the absence of finite saturation every cluster mode must either lack an open contact neighborhood at the pin or have $f_V(s)=0$ there by Stage 101 and continuity. This does not cover vanishing forcing, a pin on the contact boundary, or all possible curve contacts. A positive axial shear force is not required, and the axial shear row has not been dropped from the global problem.
