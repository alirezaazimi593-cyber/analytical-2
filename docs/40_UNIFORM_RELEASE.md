# Stage 40 — Uniform release of contact, two spectral moments and exact placement in the split-mode regime

[Mode shape](01_ZERO_CONNECTORS.md) · [Double scaling](05_ONE_CONNECTOR_PLACEMENT.md) · [Earlier contact bound](12_DIRECT_ONE_CONNECTOR_OPTIMUM.md) · [Material transport](37_QUADRATIC_PLACEMENT.md) · [Checks](../verification/split40.py)

## 1. What changes at small thickness contrast

Retaining **both** free first modes removes division by the separation of the two first stresses. We obtain a nonzero rectangle of normal and shear stiffnesses valid simultaneously for **every** thickness ratio $1\le r<\infty$ at fixed thin thickness. In that rectangle the lateral contact problem is solved by orientation of the linear modes. Two contour moments recover the stress even at a double root. Section 5 resolves finite small-stiffness placement along the Stage 5 split-mode scaling, including the two clipping equalities. These are parameter regimes, not restrictions to a numerical aspect ratio.

The mathematical inputs include the [Feshbach–Schur perturbation framework](https://arxiv.org/abs/2105.02058) and the recent use of contour partitioning for nonlinear spectra by [Liu, Roman and Shao (2025)](https://arxiv.org/abs/2503.12038). We use a priori partitions from min–max bounds and scalar logarithmic derivatives. We do not claim priority, or that numerical contour integration evaluates a finite closed form.

Use arbitrary $L,b,t,E>0$, $0<\nu<1/2$, thicknesses $t,rt$ and the original rectangular plate supports. Reversing the plate labels and the signs of both deflections preserves the oriented gap. Let $D=Et^3/[12(1-\nu^2)]$, $a=DB/t$ for the scalar bending form $B$, and $m[w]=\int w_X^2$. The scalar free stresses of $(a,m)$ start at $\lambda_0<\lambda_2$, with $\lambda_2$ the next distinct level. Use $m[\phi]=1$, $\phi=\sin(qX)\Phi(Y)$, $q=\pi/L$, centered $Y$, $P=\max\Phi$, $p=\min\Phi>0$.

Write $d w=w(s)$ and $h w=\overline{w_X}$ on the interior footprint with half-length $h_x>0$ and half-width $h_y>0$. Thus $h$ is a difference of two transverse averages divided by $2h_x$. The full model uses normal stiffness $n$ on $g=w_1-w_2\ge0$ and physical shear stiffnesses on both averaged interface slips. The independent transverse translation cancels transverse slip. With the axial hinge restraint the remaining shear coefficient is $k=k_{sX}/(1+k_{sX}M_x(s))$. In particular $0\le k\le k_{sX}$. The condensed work and geometric form are

$$A=t a[w_1]+r^3t a[w_2]+n(dg)^2+k\ell^2,\quad
\ell=t h(w_1+rw_2)/2,\quad G=t m[w_1]+rt m[w_2].$$

## 2. Thickness-independent sufficient test

Define
$$H=1/h_x,\quad \gamma=(\lambda_2-\lambda_0)/4,\quad
\zeta=1-(\lambda_0+\gamma)/\lambda_2,\quad
C=\frac{8t\max(1,1/(qb))}{LD(1-\nu^2)\zeta q^3}.$$

Use a finite upper bound $K$ on the condensed coefficient at all considered sites. One can take $K=k_{sX}$ for finite stiffness or use the Stage 12 D14 lower bound on $M_x$ at hard shear. Put

$$u=nP^2/t+KtH^2P^2/4,\qquad
A_0=\frac{KtHP}{2}(1+2u/\lambda_0),$$
$$A_1=KnH(2P^2/\lambda_0+C/(2\zeta)),\qquad
B_0=CHA_0/(2\zeta),\quad B_1=2Cn/t+CHA_1/(2\zeta).$$

The test is
$$\boxed{u<\gamma,\quad B_1<1,\quad
(B_0+P B_1)/(1-B_1)<p.}\tag{40.1}$$

All three hold on a positive neighborhood of zero independent of $r$. For $r>1$ the first stress equals the simple first bilateral eigenvalue. Its physical orientation has strictly positive gap at every $0<X<L$, including the free long edges. The contact set is precisely the two supported ends and the internal free boundary is empty. For $r=1$ the same conclusion holds for every ray with nonzero gap. The other rays have full contact. Section 4 specifies how to distinguish them. No assertion for a hard normal pin follows from this test.

## 3. Proof of the uniform estimate

Take any first bilateral eigenfield at stress $\lambda$. By a thin-only trial, $\lambda_0\le\lambda\le\lambda_0+u$. Write $w_i=a_i\phi+z_i$ with $m(z_i,\phi)=0$, $a_g=a_1-a_2$, $N=n\,dg$, $F=k\ell$. Let $R_j$ denote the inverse of $j^2a-\lambda m$ on the scalar complement for $j=1,r$. Evaluation functionals on the right are denoted by $d^*,h^*$. Put $\eta=1-r^{-2}$. The complementary equations give

$$z_1=-N R_1d^*/t-F R_1h^*/2,\qquad
z_2=N R_rd^*/(rt)-F R_rh^*/2.\tag{40.2}$$

The kernels of $R_1,R_r$ are bounded by $C\sin(qX)$ at the output point. For $R_1-R_r$ the corresponding bound is $\eta C\sin(qX)/\zeta$. To verify the first estimate use the transverse square completion in Stage 39 Section 3 with scalar coefficient $D/t$ in place of $D/2$. In longitudinal harmonic $j$ the diagonal kernel with the sine removed is bounded by $4t\max(1,1/(qb))/(LD(1-\nu^2)\zeta(jq)^3)$. For the difference, on any complementary free level $\mu$ the coefficient relative to $R_1$ is
$$\frac{(r^2-1)\mu}{r^2\mu-\lambda}\le \eta/\zeta.$$
Apply Cauchy–Schwarz on each positive harmonic kernel and use $|\sin(jqX)|\le j\sin(qX)$ and $\sum j^{-2}<2$. A source or test $h$ costs at most an extra factor $H$.

Subtracting the two first-mode equations cancels the shear force exactly.
$$(r^2-1)\lambda_0 a_2=(\lambda_0-\lambda)a_g+
(n/t)(1+1/r)(dg)\phi(s).$$
In particular
$$\eta|a_1+ra_2|\le(1+2u/\lambda_0)|a_g|+
4nP|dg|/(t\lambda_0),$$
since $(1+r)/r^2\le2$. Substituting (40.2) in the shear row yields
$$[1+kt\,h(R_1+rR_r)h^*/4]F
=k[t(a_1+ra_2)h\phi/2-Nh(R_1-R_r)d^*/2].$$

The bracket is at least one. Therefore $\eta|F|\le A_0|a_g|+A_1|dg|$. By (40.2),
$$Z:=\sup_{0<X<L}\frac{|g-a_g\phi|}{\sin(qX)}
\le B_0 |a_g|+B_1|dg|\le(B_0+PB_1)|a_g|+B_1 Z.$$

If $a_g\ne0$, (40.1) fixes the gap sign everywhere. If $a_g=0$, then $g=0$. For $r>1$ the subtracted first equation forces $a_2=a_1=0$ and the positive complementary energy excludes a nonzero field. Thus the linear map to $a_g$ is injective on the first eigenspace, proving simplicity. Orientation gives a feasible unilateral minimum. At equality of thickness a zero-gap ray is already feasible. Since the two infima coincide, every unilateral minimizer also minimizes the bilateral quotient. This proof divides neither by $r-1$ nor by the difference of the two free first stresses.

## 4. Stress from a prescribed circle

For complex $z$ below the next free pole in real part let $T$ map the two fields to $(dg,\ell)$ and let $T_c$ be its restriction to the two scalar complements. Write $L_c(z)$ for the free pencil on those complements, i.e. diagonal blocks $t(a-zm)$ and $rt(r^2a-zm)$. Set

$$W=\operatorname{diag}(n,k),\quad
J=\begin{pmatrix}
\phi(s)/\sqrt t & -\phi(s)/\sqrt{rt}\\
\sqrt t\,h\phi/2 & \sqrt{rt}\,h\phi/2
\end{pmatrix},\qquad R=T_cL_c(z)^{-1}T_c^*.$$

Use analytic continuation of the real forms, with ordinary transpose on the fixed real observation matrices. Elimination of the complement gives

$$f_s(z)=\det\left[
\operatorname{diag}(\lambda_0-z,r^2\lambda_0-z)
+J^T(I+WR)^{-1}WJ\right].\tag{40.3}$$

The complementary connected pencil has positive real part for $\Re z<\lambda_2$, hence the middle inverse is regular even for zero rows. The Schur determinant has only real zeros there. Their orders are the eigenvalue multiplicities since the derivative of the Schur form on a null vector is minus the geometric norm squared of its lifted field (differentiate at the stationary complement).

For a simple fixed choice of circle add the smallness condition
$$u(1+\sqrt{1+2\gamma/\lambda_0})<\gamma.$$
If $r^2\lambda_0\ge\lambda_0+2\gamma$ use radius $3\gamma/2$ about $\lambda_0$. The trial bound and monotonicity of the second eigenvalue enclose exactly one root. Otherwise use radius $3\gamma$. On the two carriers the added positive matrix has trace at most $(1+r)u$, so both roots are strictly within this circle by min–max. The third is at least $\lambda_2$. With counterclockwise orientation set

$$m_j=\frac1{2\pi i}\oint z^j\frac{f_s'(z)}{f_s(z)}\,dz,\quad j=0,1,2,\qquad
\boxed{\lambda(s)=
\begin{cases}
m_1 & m_0=1,\\
(m_1-\sqrt{2m_2-m_1^2})/2 & m_0=2.
\end{cases}}\tag{40.4}$$

At equal thickness the null vector of (40.3) recovers the first amplitudes after division by $\sqrt t,\sqrt{rt}$. Equal amplitudes mean full contact by Section 3. At a double root all combinations occur subject to the gap orientation. The formula requires continuum response entries and contour integrals. It removes scalar root selection, not the cost of evaluating those functions.

## 5. Placement at finite positive splitting, including the clipping transitions

Take a symmetric clearance rectangle $[\epsilon,L-\epsilon]\times[-y_b,y_b]$ with $0<\epsilon<L/2$ and $0<y_b<b/2$, footprint strictly interior throughout. Fix $d_t,n_0,k_0>0$ and use
$$r=1+\tau d_t,\quad n=\tau n_0,\quad k_{sX}=\tau k_0,\qquad \tau>0.$$
The following holds for all sufficiently small positive $\tau$ along **each** such path. The sufficiency tests in Sections 2 and 4 alone do not quantify the placement neighborhood.

Set $v=\sin^2(qx)$, $v_e=\sin^2(q\epsilon)$, $d_0=\lambda_0d_t$,
$$a_y=n_0\Phi(y)^2/t,\qquad b_y=k_0t q^2\operatorname{sinc}^2(qh_x)\bar\Phi(y)^2/4,$$
where $\bar\Phi$ is the transverse patch average and $\operatorname{sinc}z=\sin(z)/z$. With $a=a_{y_b},b'=b_{y_b}$ put
$$v_0=\frac{b'-(b'-a)d_0/(2\sqrt{ab'})}{a+b'}.$$

**Finite candidate rule.** All maximizing sites lie on $y=\pm y_b$. In the following comparisons evaluate actual stresses by (40.4) and keep all ties.

* If $v_0>1$, take only $x=L/2$.
* If $v_0<v_e$, compare only $x=\epsilon,L-\epsilon$.
* If $v_e<v_0<1$, use one stationary point near each of $q^{-1}\arcsin\sqrt{v_0}$ and its reflection.
* If $v_0=v_e$, also include both endpoints. Keep each continued stationary point only when it belongs to its allowed half.
* If $v_0=1$, include the midpoint and the candidates from the quadratic formula below, retaining real admissible points.

The internal free boundary is empty and the only contact is at the two supported ends for all these cases, by Section 3. For the stationary points the following residue formulas replace a search along an edge.

**Justification.** The scaled stress $F_\tau=(\lambda-\lambda_0)/\tau$ extends jointly real analytically to $\tau=0$ locally in position. To see the required regularity, use the Stage 37 fixed-domain transformation in each neighborhood. The two observations become fixed rows because the transformation translates the whole footprint. The free plate and membrane forms are analytic in displacement in operator norm by the inverse Jacobian series, with a fixed translation gauge for the axial membrane response. Inverting the coercive membrane block gives analytic $M_x$. On the bending side split at the two analytically transported first carriers, using the geometric orthogonal projector. The scalar first shape is a finite combination of sines and hyperbolic functions, so composition with this translation cutoff is analytic into $H^2$. The varying complement is identified with a fixed one by restricting the new complementary projection to the old complement, invertible locally by closeness of projections. Its inverse pencil is analytic by the Neumann series. Thus the entries in (40.3) extend analytically without differentiating a moving delta in the energy dual.

Insert $z=\lambda_0+\tau F$ and divide the two-by-two matrix by $\tau$. The limiting matrix is
$$\begin{pmatrix}
a_yv+b_y(1-v)& b_y(1-v)-a_yv\\
b_y(1-v)-a_yv&2d_0+a_yv+b_y(1-v)
\end{pmatrix}-FI.$$
Its two roots are separated by at least $2d_0$. The analytic implicit function theorem and a finite cover give convergence of $F_\tau$ with every fixed number of spatial derivatives to
$$F_0=d_0+a_yv+b_y(1-v)-\sqrt{d_0^2+[b_y-(a_y+b_y)v]^2}.$$

At every leading maximum the outward transverse derivative is strictly positive by the strict increase of $\Phi,\bar\Phi$ at $y_b$ and $d_0>0$. Compactness first confines maximizers to those neighborhoods, then derivative convergence forces the exact transverse edges. Reflection in $Y$ preserves the model. On the upper edge the limiting second derivative in $v$ is
$$-\frac{(a+b')^2d_0^2}{(d_0^2+[b'-(a+b')v]^2)^{3/2}}<0.$$
Thus its unconstrained maximizer is $v_0$. Strict endpoint slopes and simple interior roots persist. The midpoint is stationary for every sufficiently small $\tau$ even with asymmetric membrane compliance. In fact (40.3) as a function of $x$ and an independent scalar $k$ is even about the midpoint at fixed $k$ by reflection. On the first branch at the midpoint it is independent of $k$ because the continued first normal mode is longitudinally symmetric and has zero averaged axial slope. Simplicity and the chain rule therefore give zero total derivative. This proves the two strict clipping cases as well as persistence at the ordinary roots.

For a simple limiting root $x_i$ use $H_\tau(x)=\partial_x F_\tau(x,y_b)$. On a small fixed complex circle about $x_i$ excluding other limiting zeros and singularities the continued stationary coordinate is exactly
$$X_i=\frac1{2\pi i}\oint x\,H_\tau'(x)/H_\tau(x)\,dx.$$
At the clearance equality the footprint has an interior margin, allowing continuation slightly outside the site rectangle. When $v_0=1$, $v-1$ has a double zero at $x_c=L/2$ and strict concavity gives a cubic zero of $H_0$. Divide $H_\tau$ by $x-x_c$ with removable continuation. Call the quotient $Q_\tau$. On a small isolating circle about $x_c$, take $p_j=(2\pi i)^{-1}\oint x^j Q_\tau'/Q_\tau\,dx$ for $j=1,2$. Then the two additional candidates, with multiplicity, are
$$\boxed{X_\pm=(p_1\pm\sqrt{2p_2-p_1^2})/2.}$$
In each case the number of enclosed zeros persists by uniform holomorphic convergence and the argument principle. Compactness excludes distant winners. Complex candidates are discarded. No symmetry about the longitudinal midpoint is imposed on the final comparison.

## 6. Limits

At fixed $\tau$ the formulas give finite candidate lists in the stated local regime. They still use implicit spectral data, response operators and definite contour integrals. The small placement interval is existential. The result is not a finite closed solution for arbitrary stiffness, active contact or general planforms. No numerical reference bounds from Stage 38 are changed. The [checks](../verification/split40.py) test identities and a sufficient stiffness construction, not a discretized continuum eigenproblem.

### Reference dimensions with variable second thickness

The rational test in `verification/split40.py` uses $L=1000$, $b=150$, $t=1$ mm, $E=200000$ MPa, $\nu=0.3$, $h_x=h_y=2$ mm. It verifies (40.1) for **all** $r\ge1$ simultaneously whenever
$$0\le n\le 0.001\ {\rm N/mm},\qquad 0\le k_{sX}\le0.01\ {\rm N/mm}.$$
There is no lower cutoff on $r-1$. These bounds are sufficient, not claimed maximal. To reproduce them use $3/L<q<22/(7L)$ and
$$\frac{D}{t}(1-\nu^2)q^2\le\lambda_0\le\frac{D}{t}q^2,\quad
\lambda_2\ge\frac Dt\min\{4(1-\nu^2)q^2,(1-\nu^2)q^2+2(1-\nu)(\pi/b)^2\}$$
from Stage 3 A5 for the **scalar** plate. Stage 1's positive combination of two hyperbolic cosines gives $P/p\le\cosh(\sqrt2 qb/2)\le[1-(qb/2)^2]^{-1}$ here. The last inequality follows by comparing Taylor coefficients. The root mean square of $\Phi$ is $\sqrt{2/(Lbq^2)}$, so $P\le2$ and $p\ge4/5$ are safe. The computed upper bound for $(B_0+PB_1)/(1-B_1)$ is below $0.657$, with $u\le0.0065$ MPa. The extra circle condition is checked after rationalizing it to $u<\lambda_0(\sqrt{1+2\gamma/\lambda_0}-1)/2$, increasing in both arguments. All stiffness estimates are monotone in the upper bounds used. This check is for contact and the circle selection, not the size of the asymptotic placement neighborhood.
