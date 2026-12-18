# Stage 166 — Two bolts and an arbitrary finite array

[Original supports and physical springs](04_ONE_CONNECTOR_SHEAR.md) · [Full fields](115_ANALYTICAL_SOLUTION.md) · [Continuous benchmark](167_CONTINUOUS_BOND.md) · [Minimum count](168_MINIMUM_COUNT.md)

## 1. Inputs and exact continuum problem

Retain two fully overlapping Kirchhoff–Love rectangles $\Omega=(0,L)\times(0,b)$, any $L,b,t_i,E>0$, $0<\nu<1/2$, and the common prescribed compressive stress of Stage 115. Use its bending form $B$, membrane forms $m_i$, rigidities $D_i$, twice elastic energy $\mathcal E=\sum_i(D_i B[w_i]+m_i[\mathbf u_i])$ and geometric work $G=\sum_i t_i\int w_{i,X}^2$. Here $w_i\in H^2$ vanish at both transverse ends and $\mathbf u_i=(u_i,v_i)\in H^1$ have $u_i=0$ at $X=0$. The longitudinal sides are free. There is no change in prestress with count. The gap and interface slip are
$$
g=w_1-w_2\ge0,\qquad
S=\mathbf u_1-\mathbf u_2+\tfrac12(t_1\nabla w_1+t_2\nabla w_2).
$$
The inequality holds everywhere by continuity. Contact is frictionless. Let $P=(s_1,\ldots,s_N)$ be distinct interior sites and $A_j$ positive-area rectangular footprints centered there. Write $a_j=g(s_j)$ and $S_j=\fint_{A_j}S$. Use physical normal and two shear stiffnesses $n_j,k_{jX},k_{jY}\in[0,\infty]$. For every count including two,
$$
\boxed{\lambda(P)=\min_{G=1,\ g\ge0}
\left\{\mathcal E+\sum_{j=1}^N(n_j a_j^2+k_{jX}S_{jX}^2+k_{jY}S_{jY}^2)\right\}.} \tag{166.1}
$$
A zero stiffness omits a term. Infinity imposes a zero observation with no energy term. The total critical load is $b(t_1+t_2)\lambda(P)$. No assumption of symmetry, periodicity, equal spacing or modal simplicity enters. This is a bifurcation problem. Neither bolt strength nor an as-built edge distance follows from it.

Fix the common transverse constant by zero mean of $v_1+v_2$. If no transverse row is active fix both means to zero. Otherwise the remaining relative translation is a physical minimization variable. One active positive or hard transverse row controls that translation on energy sublevels via boundedness of patch means and Korn's inequality on the zero-mean representatives. All other rigid motions are removed by the axial trace. Coercivity there, compactness for $G$, weak continuity of the observations and closedness of the gap cone give attainment. A common smooth displacement supported away from the ends with the bonded membrane lift in Stage 167 gives a feasible trial at every stiffness.

## 2. Full shear condensation

For the formula below assume that the distinct footprint mean functionals are independent for each component. This includes arbitrary distinct translations of a common rectangle, even with overlap. Indeed a vanishing combination on smooth interior tests gives a vanishing combination of rectangle indicators. Fourier transformation and division near zero by the common nonvanishing transform gives a vanishing exponential sum. Restrict to a line on which all projected centers are distinct and differentiate at zero through order $N-1$ to get an invertible Vandermonde system. Disjoint interiors also suffice with different footprints. Formula (166.1) itself requires no independence.

Keep only positive or hard shear rows in a list of size $p$. For zero-mean transverse representatives let $M$ denote the membrane energy operator, $R$ the relative membrane average rows and $\ell$ the averaged bending part of $S$. Denote by $z$ the relative constant and by $d$ the vector with entries one on transverse rows and zero elsewhere. The slips are $R\mathbf u+\ell+dz$. Set
$$
C=RM^{-1}R^*,\quad H=C+\operatorname{diag}(1/k_{j\alpha}),\quad
V=\{F:d^TF=0\}.
$$
Use $1/\infty=0$. With $Z$ any matrix whose columns form a basis of $V$, the signed shear forces and minimized work are
$$
\boxed{F=Z(Z^THZ)^{-1}Z^T\ell,\qquad
\mathcal E_{\rm shear+mem}=\ell^TF,\qquad
\mathbf u^*=-M^{-1}R^*F.} \tag{166.2}
$$
Use zero for an empty basis. Restore the relative translation from $HF=\ell+dz$ when $d\ne0$. Every omitted force is zero. No diagonal approximation of interactions between bolts is made.

Indeed $Z^TCZ$ is positive definite because a row combination in $V$ annihilating the representatives also annihilates arbitrary relative constants and hence all interior tests. Independence then forces zero. Stationarity gives the displayed membrane solution and the balance $d^TF=0$. Each finite row requires slip $F_{j\alpha}/k_{j\alpha}$ and each hard row zero slip. Projection gives (166.2), and the minimized work is $F^THF=F^T\ell$. Convexity proves sufficiency. The bending-only problem appends this quadratic form and the normal observations to bending, with the full sign constraint. Entries of $C$ follow by taking the increasing polynomial membrane spaces of Stage 115 with the two means fixed, forming $R_q M_q^{-1}R_q^T$ and passing to the limit by density and energy projection.

## 3. Explicit two-bolt law

Order active rows as $1X,2X,1Y,2Y$ when all are active. Use $Z=[e_1,e_2,e_3-e_4]$. Write
$$
Z^THZ=\begin{pmatrix}A&c\\ c^T&h\end{pmatrix},\quad
Z^T\ell=(l_X,\Delta l_Y),\quad \Delta l_Y=\ell_{1Y}-\ell_{2Y}.
$$
Then
$$
\boxed{F_{1Y}=-F_{2Y}=\frac{\Delta l_Y-c^TA^{-1}l_X}{h-c^TA^{-1}c},\qquad
(F_{1X},F_{2X})^T=A^{-1}(l_X-cF_{1Y}).} \tag{166.3}
$$
The denominator is strictly positive. The work is $l_X^TA^{-1}l_X+(\Delta l_Y-c^TA^{-1}l_X)^2/(h-c^TA^{-1}c)$. In particular identical transverse bending readings do not force zero individual transverse force if the cross term survives. A single active transverse row carries zero force. At $N$ active transverse rows there are $N-1$ independent balanced transverse forces. Normal observations contribute $n_1g(s_1)^2+n_2g(s_2)^2$ with the hard convention. All rows share one winning field.

## 4. Modal reactions and pressure

At finite normal stiffness $N_j=n_ja_j$. For any interior test $\psi$ define the polarized residual
$$
\mathcal R(\psi)=D_1 B(w_1,\psi)-\lambda t_1\int w_{1,X}\psi_X
+\frac{t_1}{2}\sum_j F_j\cdot\fint_{A_j}\nabla\psi .
$$
The averaged terms include the hard shear multipliers from (166.2). Wherever all normal reactions are finite the positive pressure satisfies
$$
\int\psi\,d\mu=\mathcal R(\psi)+\sum_j N_j\psi(s_j).
$$
This follows by gap variation and common reversible variations. Pressure vanishes off contact. At an isolated **site** with hard normal choose nested smooth radial cutoffs $\chi_{j,l}$ equal to one near $s_j$ and shrinking inside a disk excluding other sites. The least nonnegative supporting reaction is
$$
N_j=\lim_l[-\mathcal R(\chi_{j,l})]_+ .
$$
Indeed away from hard sites the corrected residual is positive on nonnegative tests. Differences of two successive cutoffs measure punctured positive pressure, giving monotonicity. For finite punctured mass the residual after subtracting this measure is supported at the point and belongs locally to $H^{-2}$, so only a delta is possible (first derivatives fail the planar Fourier integrability test). The signed coefficient cannot be positive since a positive point source gives a negative leading gap $c r^2\log r$ at a nonnegative pinned zero. For this last fact the other non-atomic measure contributes $o(r^2|\log r|)$ after subtracting its affine part by the split of Stage 139, and patch edge measures have bounded local potential Hessian. Infinite punctured mass gives infinite least support and only the punctured pressure formula is used there. These are modal reactions, not strength capacities.

Adding a bolt **while retaining all earlier sites and stiffnesses** cannot lower (166.1), since one adds a nonnegative penalty or a constraint on the same physical fields. Equality holds precisely when some old normalized winner, allowing all free representatives, satisfies all new active zero readings. This follows by testing an old winner or using attainment for the enlarged array. Independently reoptimized counts need their own placement test.
