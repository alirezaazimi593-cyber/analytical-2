# Stage 115 — An analytical solution by polynomial moments

[Field, placement, reactions and free boundary](116_FIELD_AND_CONTACT.md) · [Evaluation and scope](117_EVALUATION.md) · [Finite solver](../verification/one_bolt_ritz.py)

## 1. Problem and convention

This is a forward solution by convergent expressions. The inputs are $L,b,E,t_1,t_2>0$, $0<\nu<1/2$, the bolt location $s=(x,y)$, rectangular footprint half widths $h_x,h_y>0$, and normal and two shear stiffnesses in $[0,\infty]$. Coordinates here start at the lower left. The translated footprint lies strictly inside $\Omega=(0,L)\times(0,b)$. For placement use a specified compact rectangle of admissible centers, possibly degenerate. There is no restriction on aspect ratio, thickness ratio, modal index, contact cardinality or symmetry.

The physical model is the one in [Stage 4](04_ONE_CONNECTOR_SHEAR.md). Two coincident Kirchhoff–Love plates carry the same prescribed longitudinal compressive stress. This computes linear bifurcation, with no nonlinear deformation amplitude or material resistance inferred. Denote the field by $W=(w_i,u_i,v_i)_{i=1,2}$ with $w_i\in H^2$, $u_i,v_i\in H^1$, $w_i=0$ at $X=0,L$ and $u_i=0$ at $X=0$. All other unspecified conditions are natural. Write
$$
g=w_1-w_2\ge0,\quad a=g(s),\quad
(S_X,S_Y)=\overline{(u_1-u_2,v_1-v_2)+\tfrac12(t_1\nabla w_1+t_2\nabla w_2)} .
$$
The bar is the footprint mean. Contact is frictionless. The transverse translations are free. Fix them by imposing $S_Y=0$ and zero plate mean of $v_1+v_2$. The first condition is an exact energy minimization for a positive transverse spring and a mandatory constraint at infinite stiffness. At zero transverse stiffness it selects a representative of the free translations.

With $D_i=Et_i^3/[12(1-\nu^2)]$ put
$$
\begin{aligned}
B[w]&=\int_\Omega \big[(1-\nu)|D^2w|^2+\nu(\Delta w)^2\big]\,dX\,dY,\\
m_i[u,v]&=\frac{Et_i}{1-\nu^2}\int_\Omega
\big[u_X^2+2\nu u_Xv_Y+v_Y^2+\tfrac{1-\nu}{2}(u_Y+v_X)^2\big]\,dX\,dY,\\
\mathcal E[W]&=\sum_i(D_i B[w_i]+m_i[u_i,v_i]),\\
A[W]&=\mathcal E[W]+n a^2+k_{sX} S_X^2+k_{sY} S_Y^2,\qquad
G[W]=\sum_i t_i\int_\Omega w_{i,X}^2 .
\end{aligned}
$$
Here $n=k_n$. For an infinite stiffness impose its observation as zero and omit the penalty. Use twice energy throughout. These are **physical** shear stiffnesses because the membrane fields are present. Let $K_s$ impose all the stated conditions. The critical stress $\lambda=\inf_{K_s,G>0} A/G$ corresponds to total longitudinal load $b(t_1+t_2)\lambda$. If a different normalization of load is required, use the stress itself.

Korn's inequality with the translation convention and the supported-end bending estimate make $A^{1/2}$ a norm controlling the fields on the linear constraint space. In detail the membrane strain controls displacements modulo transverse constants because the axial end trace excludes both axial translation and rigid rotation. The mean condition and transverse slip fix those constants by bounded observations of the representatives and bending fields. Compact embedding preserves $G$ on weakly convergent bounded sequences. This gives a positive attained first stress and strong compactness of normalized minimizers by equality of the limiting norms.

## 2. A quartic that fixes amplitude as well as stress

Work in fixed numerical units after any consistent nondimensionalization. For each polynomial target field $T$ obeying the same linear constraints and each $h\ge0$, use
$$
J_{h,T}(W)=2G[W]-A[W]^2-hA[W-T].
$$
The square of $A$ here is a scalar square of the quadratic work. This auxiliary expression is not an additional physical potential. At $h=0$ write $J_0$ and omit the target. For every feasible $W$,
$$
\lambda^{-2}-J_0(W)
=(A[W]-\lambda^{-1})^2+2(A[W]/\lambda-G[W])\ge0. \tag{115.1}
$$
Equality is attained precisely by the set $\mathcal M_s$ of critical fields with $A=\lambda^{-1}$ and $G=\lambda^{-2}$. Multiplication by $\lambda$ gives the $G$-unit fields. All maximizing sequences are precompact in the $A$ norm: (115.1) fixes the two limiting works, compactness preserves $G$ and weak lower semicontinuity forces equality for $A$. This is important at a tie, where averaging critical fields can destroy criticality.

## 3. Polynomial input data for the moments

At degree $d=1,2,\ldots$ use tensor Bernstein polynomials on $(X/L,Y/b)$ of degree $d$ in each variable for each of $p,q,r_i,z_i$. Set
$$
D(X)=X(L-X),\quad
w_2=D p,\qquad w_1=w_2+D\,H_s q,\qquad u_i=Xr_i,\qquad v_i=z_i,
$$
with $H_s=1$ at finite normal stiffness and $H_s=((X-x)/L)^2+((Y-y)/b)^2$ at hard normal. The coefficients of $q$ range independently over $[0,d]$, all the others over $[-d,d]$. Parameterize each interval affinely by $[0,1]$. If axial shear is hard first correct $u_1\leftarrow u_1-X S_X/x$. Then impose the two transverse translation conditions by constant shifts. These operations are affine in the cube coordinates. Redundant coefficients do no harm. Denote the resulting map by $Y_{s,d}(z)$, $z\in[0,1]^N$, $N=6(d+1)^2$.

The image is feasible on the **entire** plate. Degree elevation forms convex combinations of coefficients, so the images are nested. Their union is dense in $K_s$. The positive approximation and borderline pin cutoff are proved in [Stage 5](05_ONE_CONNECTOR_PLACEMENT.md) and [Stage 59](59_INVERSE_CLUSTER.md). Briefly, smooth the end-odd extension with a sign-preserving kernel, divide a smooth vanishing trace by $D$ and approximate the nonnegative quotient in $C^2$ by Bernstein polynomials. For hard normal first cut out a neighborhood of the pin by the logarithmic cutoff and smooth on a smaller scale, so division by $H_s$ is smooth. The cutoff tends strongly to the identity on the zero-point subspace even for signed fields. Smooth approximations of $u_i$ with zero axial trace have a factor $X$. All slip corrections are continuous at a fixed site and are the identity on already corrected fields. Any finite polynomial coefficient size is eventually allowed by the expanding boxes.

Form the polynomial $P(z)=J_{h,T}(Y_{s,d}(z))$ of total degree at most four. Each input integral is explicit. On a rectangle use
$$
\int_{[a,b']\times[c,e]}X^iY^j=
\frac{(b'^{i+1}-a^{i+1})(e^{j+1}-c^{j+1})}{(i+1)(j+1)}
$$
and divide by area for a mean. Thus the following formula needs no unknown load, shape, membrane compliance, eigenvalue, pressure support or contact boundary.

## 4. Explicit moment formula without an optimization inside a summand

Write $P=\sum p_\alpha z^\alpha$, set $C=1+\sum |p_\alpha|$, and choose the positive integer $r=\lceil 32 d^2 C^2 N\rceil$. For the finite coefficient array
$$
(C+P)^r=\sum_\alpha b_\alpha z^\alpha
$$
define
$$
\boxed{M_d(h,T)=
\left(\sum_\alpha b_\alpha \prod_{\ell=1}^N(1+\alpha_\ell)^{-1}\right)^{1/r}-C.}
$$
At $h=0$ write $M_d^0(s)$. The solution is
$$
\boxed{\lambda(s)=\left(\lim_{d\to\infty}M_d^0(s)\right)^{-1/2}.} \tag{115.2}
$$
Equivalently take a running maximum with zero, $m_d=\max(0,M_1^0,\ldots,M_d^0)$, $m_0=0$. Then $\lambda(s)=[\sum_{d\ge1}(m_d-m_{d-1})]^{-1/2}$ with nonnegative summands. Invert only after a positive partial sum is reached.

**Proof.** The radical is the $L^r$ norm of $C+P$ on the unit cube of volume one. This polynomial is positive, bounded by $2C$, and is $4C$-Lipschitz in the maximum norm by the total degree bound. A cube of radius $\delta=1/(8dC)$ about a maximizer intersects the domain in volume at least $\delta^N$. Its values are within $1/(2d)$ of the maximum. Using $1-\exp(-t)\le t$ gives
$$
0\le \max_z P(z)-M_d(h,T)
\le \frac1{2d}+\frac{2CN\log(8dC)}{r}\le\frac1d .
$$
Nested density proves $M_d(h,T)\to M(h,T)=\sup_{W\in K_s}J_{h,T}(W)$, and (115.1) proves (115.2). The bound $1/d$ controls only moment extraction at fixed polynomial degree. It does **not** bound the missing continuum approximation error. The high powers can be very expensive and ill-conditioned. [Stage 117](117_EVALUATION.md) gives a different evaluation of the same degree spaces, as well as a lower stress certificate.

The unperturbed convergence is uniform on every compact admissible site rectangle. Indeed the exact cube maxima are continuous by compactness, monotone and tend to the continuous $\lambda(s)^{-2}$ by [Stage 24](24_ONE_BOLT_SERIES.md). Dini's theorem and the site-independent $1/d$ estimate suffice. The moment order may jump with the data without affecting this conclusion.
