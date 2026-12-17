# Stage 104 — Explicit contact disks and local free-boundary recovery

[Area and line pressure](101_AREA_CURVE_PRESSURE.md) · [Persistence](102_CONTACT_PERSISTENCE.md) · [Field bounds](103_DUAL_FIELD.md) · [Checks](../verification/field103_104.py)

Use the original continuous plate with arbitrary normal and physical shear stiffnesses, the notation $D_r,c,f,v,m$ of Stage 101 and any fixed positive mode normalization. Consider an interior disk $B_R$ not intersecting either vertical patch segment. It may contain the normal point. Assume
$$
f\ge\kappa>0,\qquad cR^2\le D_r .
$$
Define $K=10^{14}4^8$ and $\epsilon_*=(K^{-3/2}256^{-9/4}/\pi)^{1/2}$. Then
$$
\boxed{\sup_{B_R}g\le\epsilon_*\,\kappa R^4/D_r
\quad\Longrightarrow\quad g=0\text{ on } B_{R/2}.} \tag{104.1}
$$
This distinguishes identically closed contact from a small positive computed opening. The constants are intentionally conservative. The test is invariant under positive rescaling since $\kappa$ scales with the field.

## 1. Explicit smallness iteration

On the unit disk set $u(z)=D_r g(x_0+Rz)/(\kappa R^4)$. Its scaled bending coefficient is one, its axial second derivative coefficient is in $[0,1]$, and its volume forcing is at least one. For $1/2\le r<t\le1$ let $d=t-r$ and choose a radial cutoff $\eta$ equal to one on $B_r$, zero outside $B_t$, with $|\nabla\eta|\le4/d$, $|D^2\eta|\le32/d^2$ in Frobenius norm. The cubic transition $1-3s^2+2s^3$, $s=(|z|-r)/d$, works in $W^{2,\infty}$.

As in Stage 102, multiply the relative gap by $1\pm\delta\eta^4$ for small $\delta$. This is a reversible variation even at a hard pin because the gap stays zero there. At finite normal the extra spring term on the left is nonnegative. Compact derivative averages vanish off the patch sides. Put
$$
A=\int\eta^4|D^2u|^2,\quad B=\int\eta^2|\nabla u|^2,\quad
U=\int_{B_t}u^2,\quad L=\int\eta^4u.
$$
Expanding the Hessian of $\eta^4u$ gives
$$
A+L\le32\sqrt{AB}/d+321\sqrt{AU}/d^2,\qquad
B\le3\sqrt{AU}+64U/d^2.
$$
The second bound follows by integration by parts from $B\le\sqrt{2AU}+8\sqrt{BU}/d$. The first uses $|D^2(\eta^4)|\le320\eta^2/d^2$ and includes the axial term in 321. For $U>0$ put $X=d^2\sqrt{A/U}$. Then $X\le32\sqrt{3X+64}+321$, hence $X\le5000$ by squaring for $X>321$. Therefore
$$
L\le 25\cdot10^6 U/d^4,\qquad
\|D^2(\eta^4u)\|_2\le10^4\sqrt U/d^2 .
$$
The zero case is immediate. For a compact $H^2$ function $w$ in the plane,
$\|w\|_2^2\le2\|w\|_1^{4/3}\|D^2w\|_2^{2/3}$ by splitting Plancherel at frequency $(\|D^2w\|_2/\|w\|_1)^{1/3}$ with Fourier phase $e^{-ix\cdot\xi}$. Apply this to $w=\eta^4u$, whose integral norm is $L$. It gives
$$
\int_{B_r}u^2\le10^{14} d^{-8} U^{5/3}.
$$
With $t_j=(1+2^{-j})/2$, $U_j=\int_{B_{t_j}}u^2$, this yields $U_{j+1}\le K256^j U_j^{5/3}$. The stated threshold ensures $U_0\le K^{-3/2}256^{-9/4}$, and induction gives $U_j\le K^{-3/2}256^{-9/4-3j/2}$. Continuity proves (104.1).

## 2. A local bound for the forcing from the common field

The sign condition is a field condition. It can itself be bounded using averages without assuming pointwise convergence of trial curvatures. In a disk $B_\rho(z)$ disjoint from the vertical sides let
$$
q=-\lambda(t_1w_{1,XX}+t_2w_{2,XX})/D_C,\qquad
P_\rho(y)=\frac{4-6|y|^2/\rho^2}{\pi\rho^2}\mathbf1_{|y|<\rho}.
$$
Then $\Delta^2v=q$ including across the normal point, and
$$
|v_{XX}(z)-(P_\rho*v_{XX})(z)|\le100\rho\|q\|_{L^2(B_\rho(z))}. \tag{104.2}
$$
Indeed subtract the potential of $q$ restricted to the disk with kernel $|y|^2\log(|y|/\rho)/(8\pi)$. Its second longitudinal derivative has $L^2(B_{2\rho})$ norm at most $10\rho$ by integrating the majorant $(2|\log(|y|/\rho)|+3)/(8\pi)$. The remaining second derivative is biharmonic. Its circular mean is its center value plus radius squared times its central Laplacian divided by four, by integrating the mean-value identity for its harmonic Laplacian. The radial weight has mass one, zero second moment and integral norm at most four. This proves the bound, using continuity or smaller radii at the edge of the disk.

For a polynomial field approximation with certified curvature error $E_v$ in $L^2$, replace $v_{XX}$ in the average by the trial curvature and add $E_v\|P_\rho\|_2$ to the error. The average of a polynomial on a translated disk uses only monomial moments. A global bound for $\|q\|_2$ follows directly from $\lambda\le U$ and the bending norm. The polynomial average can be bounded throughout a test disk by polynomial range bounds, with $\rho$ chosen to keep all averaging disks interior and away from the sides. Multiplication by $\lambda m$ must use the correct sign and stress bounds. For each fixed disk where $f$ is strictly positive on its closure, sufficiently small fixed averaging radius and sufficiently accurate field and stress enclosures certify a positive lower bound.

## 3. Consequences for the free boundary

In any open subregion away from the sides where $f>0$, the union of the half disks certified by (104.1) is exactly the relative interior of the contact set there, using disks contained in the subregion. Indeed every interior contact point admits a smaller full zero disk with positive lower forcing. The positive-gap open set is certified by strict lower gap bounds. The complement of those two open sets in the subregion is precisely the relative free boundary. With convergent certified field bounds for a fixed realized mode, rational disks and strict versions of both tests exhaust the same open sets. On a compact query window, subtracting successive finite unions gives decreasing compact outer enclosures converging to the boundary in the window, eventually empty if the intersection is empty. The window must lie inside the subregion, and covering disks may extend beyond the window.

At any free-boundary point with strictly positive forcing every sufficiently small disk has supremum gap strictly greater than $\epsilon_*\kappa R^4/D_r$. For $f<0$ on an open subregion Stage 101 excludes contact interior there, so all its zeros are relative free-boundary points. At vanishing forcing, on the side segments, or for ties with no specified field these conclusions cannot simply be combined into a universal finite boundary formula. The iteration is an analytical local certificate, not an unconditional inverse-coefficient proof.
