# Stage 57 — One real parameter for the general finite-stiffness response

[Supports and shear](04_ONE_CONNECTOR_SHEAR.md) · [Density](24_ONE_BOLT_SERIES.md) · [Earlier representation](45_DIRECT_INTEGRAL_RECONSTRUCTION.md) · [Pressure](58_PRESSURE_MEASURE.md) · [Checks](../verification/universal57_59.py)

## 1. What is evaluated

This replaces the increasing polynomial list in (45.1) by **one continuously parameterized trial**. Stress, placement and the linear observations needed for contact admit a finite nesting of definite integrals of specified functions. There is no unknown eigenvalue, contact set, variational solve, degree parameter, infinite sum or limit on the right. One standard special function, the Riemann zeta function, is sufficient in addition to elementary functions and indicators. The outer integrals use exact zero comparisons. This is a quadrature representation, not a finite composition of elementary or named special functions without quadrature. It can be far less efficient than certified finite bounds.

Use arbitrary dimensions, thicknesses, material parameters and compact site rectangle from Stage 33. The axial end restraint, free relative transverse translation, finite-area rectangular footprint, prescribed common stress and linear plate model are unchanged. Fix consistent units throughout.

## 2. A dense analytic family on a rectangle

Use $x=X/L$, $y=Y/b$ on the unit square. For $j=0,\ldots,5$, $T\ge0$, let
$$
Z_j(T,u)=\Re\zeta\left(0.68+0.02j+0.01u+iT\right),\quad
R_j(T;x,y)=\int_0^1 Z_j(T,u)\exp(ux+u^{\sqrt2}y)\,du . \tag{57.1}
$$
The six functions at the **same** $T$ are jointly dense for approximating six polynomials in the uniform norm of all derivatives through order two. Every open approximation tolerance holds on a set of positive length. The following two steps explain why a one-dimensional integration variable suffices even for two spatial coordinates.

**Controlling six coefficients at once.** The six disjoint real segments in (57.1) lie inside the complex disk centered at $3/4$ of radius $1/10$. For prescribed continuous real coefficients of $u$ on those segments, interpolate continuously over the gaps and approximate by a real polynomial in the real coordinate (Weierstrass). Regard the polynomial as a holomorphic polynomial $P$ on the disk. Use $P+iM$ with $M$ larger than the maximum modulus of $P$ there. This is zero-free and has unchanged real part on the segments. Apply [Lee and Pańkowski, Theorem 1.2, Ramanujan Journal 68 (2025)](https://doi.org/10.1007/s11139-025-01144-0) with $B=16>4/(2(3/4-1/10)-1)$. Unconditionally, on arbitrarily late blocks $[T_0,T_0+(\log T_0)^{16}]$ a positive fraction of shifts approximate this target to the chosen tolerance (a limsup assertion). Thus the six coefficients can be prescribed jointly to arbitrary uniform accuracy. The zero-free choice also allows classical Voronin universality on long intervals. No Riemann hypothesis is invoked. The short-block statement gives no usable first hit or guarantee on every late block.

**Completeness of the irrational frequency curve.** Put $K_u=\exp(ux+u^{\sqrt2}y)$. The closure in $C^2$ of the linear range $c\mapsto\int_0^1 c(u)K_u\,du$ for continuous real $c$ contains every $K_v$ by continuous unit-mass bumps at $v$. It contains every monomial. Indeed
$$
K_u=\sum_{p,q\ge0}\frac{x^p y^q}{p!q!}u^{p+\sqrt2 q}.
$$
The exponents are distinct and only finitely many lie below any bound. In increasing order subtract the previously obtained terms, divide by the next power of $u$ and send $u$ to zero from above. The limit in $C^2$ is the next monomial divided by its factorials. Dominated convergence follows from summability of $(1+p+q)^2/(p!q!)$. Induction proves the claim. This series proves density only and is absent from the evaluation formula. Uniform coefficient errors control the resulting $C^2$ errors by bounded kernel derivatives. Combining the two steps gives simultaneous approximation, including on the short blocks. In physical coordinates the derivative multipliers in (57.1) are simply $u/L$ and $u^{\sqrt2}/b$.

## 3. Enforcing the full contact and bolt constraints

Let $s=(s_X,s_Y)$ and $d=X(L-X)$. For normal stiffness $n$ put $h_s=1$ if finite, otherwise $h_s=|(X,Y)-s|^2$. Define a trial $Y_T$ by
$$
w_2=dR_0,\qquad w_1=w_2+d h_s R_1^2,\qquad
(u_1,v_1,u_2,v_2)=(X R_2,R_3,X R_4,R_5).
$$
Use the membrane translations to impose zero mean common transverse displacement and zero relative average transverse slip. With $S_X$ the average of $u_1-u_2+(t_1 w_{1,X}+t_2 w_{2,X})/2$, for hard axial shear only replace $u_1$ by $u_1-X S_X/s_X$. The average of $X$ is $s_X>0$. These are continuous linear corrections, identical on already corrected fields.

The square imposes nonnegativity exactly. To approximate any positive Bernstein factor $p_+$ of Stage 24, first add $\delta>0$ and approximate $\sqrt{p_++\delta}$ in $C^2$ by polynomials. For example approximate the scalar square root and its first two derivatives on the positive compact range by integrating a polynomial approximation to its second derivative twice and matching initial data. Compose with $p_++\delta$. Squaring and then removing $\delta$ in the density argument approximates $p_+$ in $C^2$. All other factors are approximated jointly by Section 2. By Stage 24 density (including the logarithmic cutoff at a hard pin), $Y_T$ is therefore dense in the full feasible cone in bending and membrane energy. The image of a single shift need not be a minimizer.

## 4. Direct finite-stiffness stress and coordinates

Use the full work
$$
A_s[Y]=\sum_i(D_i B[w_i]+m_i[\mathbf u_i])+n g(s)^2+k_{sX} S_X^2,\qquad
G[Y]=\sum_i t_i\int_\Omega w_{i,X}^2 .
$$
Here $B[w]=\int_\Omega((1-\nu)|D^2w|^2+\nu(\Delta w)^2)$, $m_i$ is Stage 4 and hard terms are omitted after imposing their constraints. Do not condense the shear twice. Both shear components entered the kinematics. The transverse force vanishes under the specified translations. Take $U$ from Stage 33, and define $b_+(z)=[z]_+/(1+[z]_+)$ using fixed numerical units. Write $\langle f\rangle=\int_0^1 f(v/(1-v))\,dv$ (endpoint irrelevant). Then
$$
D(s,\tau)=\left\langle b_+\big(\tau G[Y_T]-A_s[Y_T]\big)\right\rangle,\qquad
\boxed{\lambda(s)=\int_0^U {\bf1}_{D(s,\tau)=0}\,d\tau .} \tag{57.2}
$$
A strict violation at any field persists on a nonempty open shift interval by density and continuity. Conversely zero violation is exactly stability, including at the stress itself. No division by a possibly zero trial denominator is involved.

For any relatively open part $A$ of the allowed site rectangle, with area or intrinsic length/counting measure as appropriate, put
$$
P(A)=\int_0^U {\bf1}_{\int_A{\bf1}_{D(s,\tau)=0}\,ds>0}\,d\tau,\qquad \Lambda=P(S).
$$
Use $P(\varnothing)=0$. Continuity gives the supremum on every nonempty such part, including isolated maximizing sites by strict sublevels in $\tau$. For $S=[a,b_x]\times[c,d_y]$ a selected pair and the full winning set are
$$
X_* =a+\int_a^{b_x}{\bf1}_{P(S\cap\{X<r\})<\Lambda}\,dr,\qquad
Y_* =c+\int_c^{d_y}{\bf1}_{P_{\rm slice}([c,r))<\Lambda}\,dr,
\qquad S_*=\{s:\lambda(s)=\Lambda\}. \tag{57.3}
$$
The slice uses $X=X_*$ and intrinsic measure, not a second independent coordinate minimum. Compactness proves the selection by testing radii below and above the leftmost maximizer and then the lowest one on that slice. The distance formula (45.3) applies with this $P$. The number of scalar integration variables needed for (57.2)–(57.3) is independent of aspect ratio and spectral index.

## 5. All mode probes without an inner series

For the grid $C$, $B=A_s-\tau(G-\|C\cdot\|^2)$ and $J=\sqrt\tau C$ of Stage 33, insert $Y_T$ directly. At $0\le\tau\le U$ and for a bounded linear observation $L$, put
$$
q_T=2\theta^T JY_T+2t L(Y_T)-B[Y_T],\qquad
\boxed{F(t)=\int_0^1
\frac{{\bf1}_{\langle b_+(q_T-z/(1-z))\rangle>0}}{(1-z)^2}\,dz .} \tag{57.4}
$$
This computes (45.1) by the strict-superlevel identity and density, including the zero field by closure. Coercivity bounds the score, so the apparent singular endpoint has a neighborhood with zero integrand for each fixed input. At $\tau=\lambda(s)$, $\|\theta\|=1$, all and only critical directions satisfy $F(0)=1$. For each one, (45.6) with (57.4) recovers the observation on its unique $B$-unit critical representative. Thus (45.5)–(45.7) now involve finite quadratures throughout. The finite direction dimension depends on geometry for mode resolution, unlike the stress formula.

The expressions use exact indicators of integrals that can be arbitrarily small. No finite precision stopping test follows from universality. The older certified bounds remain preferable for numerical work. Historical priority for the application of these tools to plates has not been established.

## 6. Optional elementary integrands

Even the zeta evaluation in (57.1) can be replaced by fixed quadratures. For $w$ on the translated segments use [DLMF 25.5.4](https://dlmf.nist.gov/25.5.E4) and [Euler's integral](https://dlmf.nist.gov/5.2.E1):
$$
\zeta(w)=\frac{\int_0^\infty e^{-v}v^w/(1+e^{-v})^2\,dv}
{(1-2^{1-w})\int_0^\infty e^{-v}v^w\,dv}.
$$
The denominator is nonzero since $\Re w<1$ and gamma has no zeros. Both integrals converge absolutely. Use $v^w=v^{\Re w}(\cos(\Im w\log v)+i\sin(\Im w\log v))$ and $v=z/(1-z)$ if bounded intervals are preferred. This removes special-function calls without removing quadrature. Cancellation at large imaginary argument makes this substitution unsuitable for naive floating-point evaluation.
