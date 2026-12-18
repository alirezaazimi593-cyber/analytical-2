# Stage 174 — Isolating local sheet flexibility under a rigid attachment

[Supported-sheet test](172_SHEET_STIFFNESS.md) · [Combined loading](173_MIXED_STIFFNESS.md) · [Buckling decision](175_UPGRADE_OR_ADD.md)

## 1. A separate measurement with a stated reference

To isolate local effects, specify a bounded connected sheet region $U$ and a rigid translating inner attachment $P\Subset U$ with positive area, both with smooth boundaries and connected intervening material $A=U\setminus\overline P$. The two sheets have the same local plan region, arbitrary thicknesses and the common material of the project. The outer boundary is fixed in displacement and clamped in bending. Each inner contour translates without rotation, has constant transverse displacement and zero slope. In-plane attachment is tied around the whole inner contour. This is a reference cell, not a literal model of one-sided bearing against a hole. It is distinct from the original point normal and average shear observations.

Let $D_r=D_1D_2/(D_1+D_2)$, $t_r=t_1t_2/(t_1+t_2)$. Let $m_{t_r}$ denote the membrane form of Stage 115 at thickness $t_r$. With $h=1,\partial_n h=0$ on the inner contour and $h=\partial_n h=0$ on the outer contour, and $u=z$ on the inner contour and zero on the outer, the local sheet stiffnesses are
$$
\boxed{
K_N^{\rm loc}=D_r\min_{h\ge0} B_A[h],\qquad
z^TK_S^{\rm loc}z=\min_u m_{t_r,A}[u].} \tag{174.1}
$$
Here $B_A$ is the bending form integrated on $A$. The normal measurement is opening. The in-plane stiffness matrix is symmetric positive definite. To prove the formulas split bending with the rigidity-weighted mean and membranes with the thickness-weighted mean. With only relative translations prescribed the means can be zero. The sign constraint acts on the relative gap alone, and vanishing attachment slopes remove the offset-slope term at the attachment. The quadratic membrane minimum depends linearly in displacement solution on $z$, so two unit solutions and polarization give the matrix. Both shear components resist because the outer membrane boundary is fixed. This differs from the free relative transverse translation in Stage 172.

For a symmetric positive definite shank shear matrix $K_b$, the local series matrix is
$$
K_{\rm series}=(K_b^{-1}+(K_S^{\rm loc})^{-1})^{-1}.
$$
Indeed the common transmitted force produces displacements equal to the two compliances times that force. The inequality $K_{\rm series}\succeq rK_S^{\rm loc}$ for **all** shear directions is equivalent by inversion to $K_b\succeq rK_S^{\rm loc}/(1-r)$. No simultaneous diagonalization is required. For normal use (172.1) with $K_N^{\rm loc}$. The two tests combine by direct sum under the stated attachment constraints.

For an analytical evaluation beyond circles, choose a smooth nonnegative cutoff equal to one near the inner contour and zero near the outer. Add compact smooth variations on $A$ for the unit gap and for the two unit vector boundary lifts. One countable dense construction uses finite rational combinations of translates and dilates of a fixed smooth mollifier with rational centers and radii, supported compactly inside $A$. Approximation follows by mollification and Riemann sums on compact supports. For the sign constraint first flatten any admissible gap to its boundary values on thin collars by smooth convex interpolation. The changes vanish in $H^2$ since the difference from the boundary constant has zero value and first traces there: along each normal the $L^2$ norms of its first derivatives and value in a collar of thickness $\delta$ are at most $C\delta$ and $C\delta^2$ times its $H^2$ norm there by integration from the boundary. These factors pay for the cutoff derivatives, and the collar norm tends to zero. Extend by constants, mollify positively on a smaller scale and subtract the lift. For subsequent smooth uniform approximation on a compact set add a vanishing positive smooth buffer covering the approximants' supports (one may use a finite sum of positive mollifier bumps covering that compact set). This keeps the sign and boundary data. Taking successive minima over dense admissible trials recovers (174.1). Exact positivity may be tested on a countable dense set. For membranes use $H^1_0$ density after subtracting a lift. Thus the circular calculation is an explicit specialization.

## 2. Exact normal stiffness on a concentric annulus

Let the attachment and outer radii be $0<a<R$, $s=a/R$, $L=\log(R/a)$ and $r$ the radius divided by $R$. Then
$$
\boxed{K_N^{\rm loc}=\frac{16\pi D_r}{R^2}
\frac{1-s^2}{(1-s^2)^2-4s^2L^2}.} \tag{174.2}
$$
The denominator is positive since $\sinh L>L$. A radial biharmonic solution has the form
$$
h=A+B\log r+C r^2+D r^2\log r,\quad
A=-C,\quad B=2D s^2L/(1-s^2),\quad 2C=-B-D .
$$
These coefficients give $h(1)=h'(1)=h'(s)=0$. The inner value is $D[(1-s^2)/2-2s^2L^2/(1-s^2)]$, fixing $D$ by unit opening. Moreover $r h'=B(1-r^2)+2D r^2\log r$ is a convex function of $r^2$ zero at both ends, so $h$ decreases from one to zero and satisfies the obstacle. The unconstrained biharmonic solution is therefore also the constrained minimizer. Extend by constants across both contours so that the Hessian determinant integrates to zero. Integration by parts of the squared Laplacian gives the unit work $8\pi D_r D/R^2$ from the inner flux, proving (174.2).

In the point limit $a/R\downarrow0$, $K_N^{\rm loc}\to16\pi D_r/R^2$. For a narrow ligament $R-a\ll a$, $K_N^{\rm loc}\sim24\pi aD_r/(R-a)^3$ by expansion. The strong dependence on $R$ rules out treating the bolt head radius alone as the support radius.

## 3. Exact in-plane stiffness on the same annulus

Write the plane-stress membrane constants and dimensionless contrast as
$$
\mu=\frac{Et_r}{2(1+\nu)},\quad \lambda=\frac{Et_r\nu}{1-\nu^2},\quad
\beta=\frac{\lambda+\mu}{\lambda+3\mu}=\frac{1+\nu}{3-\nu}.
$$
Here $\lambda$ denotes a membrane constant. For the tied translating attachment,
$$
\boxed{K_S^{\rm loc}=\frac{2\pi\mu(1+\beta)}
{L-\beta^2\tanh L}\,I_2.} \tag{174.3}
$$
For a unit translation $e$, let $n$ denote radial direction, $u=f(r)e+g(r)(e\cdot n)n$, and $H=f'+g'+g/r$. The Navier equations in dimensionless radius reduce to
$$
\begin{aligned}
0&=\mu(f''+f'/r+2g/r^2)+(\lambda+\mu)H/r,\\
0&=\mu(g''+g'/r-4g/r^2)+(\lambda+\mu)(H'-H/r).
\end{aligned}
$$
Set $c=(4\mu+2(\lambda+\mu))/(2\mu+3(\lambda+\mu))$. Substitution verifies
$$
f=A+B\log r+C/r^2+D r^2,\qquad
g=-\beta B-2C/r^2-cD r^2 .
$$
The two zero conditions for $g$ give $C=cs^2D/2$ and $D=-\beta B/[c(1+s^2)]$. Choose $A=-C-D$. Since $1/c-1/2=\beta$, the remaining condition $f(s)-f(1)=1$ gives $B=-1/(L-\beta^2\tanh L)$. This denominator is positive. The solution has the exact vector traces and hence minimizes by the elastic equilibrium identity.

Integrating the traction in the $e$ direction around a circle with increasing-radius normal gives
$$
\pi r[\mu(3f'+2g'+g/r)+\lambda H]=2\pi\mu(1+\beta)B .
$$
The physical radius in the line element cancels its inverse in the strain. The material outward normal at the hole is reversed, giving (174.3) and zero cross force by reflection. As $s\downarrow0$ the shear stiffness tends to zero like $2\pi\mu(1+\beta)/L$. This illustrates why a zero-area membrane attachment is problematic. As $L\downarrow0$ it grows like $2\pi\mu/[(1-\beta)L]$.

## 4. Scope and scale matching

Increasing both radii together at fixed ratio scales the normal stiffness by inverse length squared and leaves the in-plane stiffness unchanged. Scaling both thicknesses by $c_t$ multiplies the normal ceiling by $c_t^3$ and the shear ceiling by $c_t$. These are consequences of the linear model. The annulus excludes clearance, bolt tilting, preload, slip by friction, unilateral hole bearing, local yielding, pull-through, pull-out and fracture. A closed annulus cannot infer their stiffnesses. Such joint mechanisms are relevant in [cold-formed steel lap-joint studies](https://www.sciencedirect.com/science/article/pii/S2352012421003611).

In a reduced exterior model the region whose compliance is substituted must first be removed or condensed with its boundary degrees of freedom. Setting $R$ to half the pitch does not follow from a clamp condition. To include the original sheets in full use their unmodified spring data and Stage 172 or 175. A force–displacement curve already measured across the whole sheet fixture cannot be treated as an isolated shank law without separating the fixture work.
