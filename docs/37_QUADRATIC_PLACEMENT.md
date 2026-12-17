# Stage 37 — Transport of a hard or elastic bolt and finite quadratic bounds for placement

[Physical conditions](04_ONE_CONNECTOR_SHEAR.md) · [Trial and stress bounds](31_STRAIN_CERTIFICATES.md) · [Pressure quadrature](36_POSITIVE_CONTACT_QUADRATURE.md) · [Rational tests](../verification/placement37.py)

## 1. Result and method

For every compact rectangular site set $S$ with positive footprint clearance, the **actual continuum critical stress** is semiconcave in the two coordinates, with an explicit constant independent of both connector stiffnesses. This includes both hard limits, mode ties, contact changes and arbitrary positive dimensions of the rectangular plates. At a given site each normalized feasible trial of sufficiently low energy gives an upper quadratic valid on all of $S$. A finite set of such cuts gives a global upper stress by intersections of straight lines alone. A matching lower certificate can come from independent trials in the dual problem.

The methodological input is the quadratic outer approximation of weakly convex problems in [Outer Approximation Scheme for Weakly Convex Constrained Optimization Problems](https://arxiv.org/abs/2409.14895). Here the weakly convex objective is minus the critical stress. We establish its curvature bound directly and exploit a common quadratic coefficient in dimension two. No algorithmic convergence theorem from that work is assumed. The transport, constants and proofs below are specific to this model. We do not assert first use in mechanics.

## 2. Simultaneous transport of the membrane and plate

Use Stage 31 coordinates and twice-stored work. For a symmetric matrix $Z$ write $q(Z)=(1-\nu)|Z|_F^2+\nu(\operatorname{tr}Z)^2$. The local terms per plate are $D_i q(\nabla^2 w_i)$ and $Et_i q(\operatorname{sym}\nabla u_i)/(1-\nu^2)$ integrated over the plate, with vector membrane displacement $u_i$. Set $G=\sum t_i\int w_{i,X}^2=1$. The opening is $g=w_1-w_2\ge0$. Use $n g(s)^2$ and both components of the patch average of

$$u_1-u_2+(t_1\nabla w_1+t_2\nabla w_2)/2$$

with the corresponding shear stiffnesses. A hard term means a zero constraint. Free transverse translations cancel transverse slip for a single connector. We work with this cancellation already imposed. Use $u_{i,X}^{\rm component}=0$ at the hinge $X=0$. Let $U$ be the [Stage 33](33_CRITICAL_FIELD_COORDINATES.md) bound

$$U=\frac{D_1+D_2}{t_1+t_2}\min(40/L^2,10/L^2+24(1-\nu)/b^2).$$

Take the minimum distance $c>0$ from all footprints to the four plate edges. For each of the four distances $d$ of a material point to an edge, multiply the factors $p(d/c)$ to obtain $\chi$, where $p(t)=10t^3-15t^4+6t^5$ on $[0,1]$ and $p=1$ above it. Since the opposite transition strips do not overlap, $|p'|\le2$, $|p''|\le15$ give

$$\|\nabla\chi\|_\infty\le a=4/c,\qquad \|\nabla^2\chi\|_{{\rm op},\infty}\le b_0=25/c^2.$$

In estimates multiplying the Hessian by a scalar we use the Frobenius bound as well, valid since $\sqrt{2(15^2+4^2)}<25$.

For displacement $h$ with $a|h|<1$ put $T(z)=z+h\chi(z)$, $J=I+h\otimes\nabla\chi$, $P=J^{-T}$ and $j=\det J=1+h\cdot\nabla\chi$. This is a bijection of the plate fixing the boundary. Indeed extend $\chi$ by zero and solve the inverse by contraction, with the exterior fixed. It is translation on every original footprint. Set

$$w'_i(Tz)=w_i(z),\qquad u'_i(Tz)=P(z)u_i(z).$$

Choose the transverse constants of $u_i$ as specified below before transport, then adjust by new constant translations to cancel transverse slip. Such adjustments cost no work and preserve axial slip. Since $J=I$ on the boundary and footprint, end traces, normal opening at the moving pin and axial slip are preserved. The entire contact set of the trial is carried by $T$. The trial need not remain critical.

For either $v=\nabla w_i$ or $v=u_i$, write $Z=\operatorname{sym}\nabla v$. Differentiating $J^T v'(Tz)=v(z)$ before any constant adjustment gives the exact transported strain

$$Z'=P[Z-(h\cdot Pv)\nabla^2\chi]P^T.\tag{37.1}$$

This covector transformation eliminates the uncontrolled skew gradient from the formula. The identity follows first for smooth fields and extends by Sobolev continuity. The transported numerator $A(h)$ uses $j q(Z')$ in the original integrals plus unchanged connector work. Its denominator $G(h)$ uses $j[(P\nabla w_i)_X]^2$ with weights $t_i$. Denote their ratio by $F(h)$.

## 3. Explicit constants

We need $\|v\|_2\le H\|Z\|_2$. For bending take $H=L$ by the zero mean of $w_X$ along each longitudinal line and the zero end traces of $w_Y$. For membrane write $u=(u^x,u^y)$ and $\rho(Y)=6Y(b-Y)/b^3$. Let $m(X)=\int\rho u^y\,dY$ have zero longitudinal mean by choice of translation. Then

$$\|u^x\|_2\le L\|Z\|_2,\quad
m'=\int(2\rho Z_{12}+\rho' u^x)\,dY,\quad
\|u^y-m\|_2\le b\|Z\|_2.$$

The last inequality follows by integrating the transverse derivative between two points and averaging with $\rho$. Since $\|\rho\|_2^2=6/(5b)$ and $\|\rho'\|_2^2=12/b^3$, longitudinal Poincaré gives the common safe choice

$$H=L+b+L(2+4L/b).$$

For normalized trials with $A(0)\le2U$ put

$$K=1+L\sqrt{2U\max_i(t_i/D_i)/(1-\nu)},\qquad
R=\frac{1}{16a(1+K)}.$$

Thus $(\sum t_i\|\nabla w_i\|_2^2)^{1/2}\le K$. Write $z=aR$ and set

$$V=(1+z)(1+zK/(1-z))^2,\quad
W=\frac{1+\nu}{1-\nu}\frac{1+z}{(1-z)^4}
\left(1+\frac{R b_0 H}{1-z}\right)^2,\quad
M=\frac{2UW}{2-V}.$$

Here $V<3/2$ by $z\le1/16$, $zK\le1/16$. For any unit vector $e$ the Taylor coefficients of $F(te)$ satisfy

$$\sum_{k\ge0}|F_k| R^k\le M.\tag{37.2}$$

To see this, take the sum of coefficient norms weighted by $R^k$. This norm is submultiplicative for products with compatible operator norms. The Neumann series for $P$ costs at most $1/(1-z)$ and its nonconstant part at most $z/(1-z)$. The Jacobian costs $1+z$. In the denominator the constant longitudinal vector has weighted spatial norm one, so the nonconstant scalar series costs at most $V-1$ by Cauchy–Schwarz. The reciprocal therefore costs at most $1/(2-V)$. In (37.1) the two outside factors and the correction cost at most $(1+Rb_0H/(1-z))/(1-z)^2$ times the original strain norm. The bilinear form of $q$ is bounded by $1+\nu$ and $q(Z)\ge(1-\nu)|Z|^2$. This gives the numerator bound $2UW$, including unchanged nonnegative connector contributions. No smoothness of contact pressure enters.

## 4. Global quadratic support and tied modes

Set $D=M/R$ and $\beta=2M/R^2$. With $a_s=F(0)$ and $p_s=\nabla_h F(0)$ each trial above gives

$$\boxed{\lambda(t)\le q_s(t)=a_s+p_s\cdot(t-s)+\beta|t-s|^2,\quad t\in S.}\tag{37.3}$$

For distances at most $R$ this follows from (37.2) with even half the stated curvature. Beyond $R$, $|p_s|\le D$ and $2M r^2/R^2-Dr\ge M\ge U$ for $r\ge R$. This supplies the global extension without transporting far.

For direct evaluation in direction $e$ set $B_e=\nabla\chi\otimes e$. Replace $Z'$ by its derivative $-B_e Z-Z B_e^T-(e\cdot v)\nabla^2\chi$ in the bilinear first variation of $q$ with factor two, and add $(e\cdot\nabla\chi)q(Z)$. For $G$ use $\dot v=-B_e v$ and the same Jacobian correction. Then $p_s\cdot e=\dot A-a_s\dot G$. The springs have zero material derivative. Their effects are retained through the fields and $a_s$.

Taking one exact critical trial at every site makes the infimum of (37.3) equal to $\lambda$ by touching at $t=s$. Consequently $\lambda(t)-\beta|t|^2$ is concave as an infimum of affine functions. Subdividing any segment into equal parts, using touching cuts in both directions and passing to the limit also gives $|\lambda(t)-\lambda(s)|\le D|t-s|$.

At any maximizer $s$ there exist at most three active critical trials and nonnegative weights summing to one such that

$$\sum_j \omega_j p_s^{(j)}\in N_S(s),\qquad N_S(s)=\{v:v\cdot(t-s)\le0\ \forall t\in S\}.\tag{37.4}$$

Indeed the one-sided derivative along an admissible direction is the minimum active slope. The upper inequality follows from the cuts. For the lower one take minimizers at approaching sites, transport them back and use (37.2) in reverse. More explicitly, on the whole swept footprint strip $\chi=1$, so reverse translation on the patch is exact. Normalized minimizers have a strongly convergent subsequence in the energy space after gauge fixing. Boundedness gives weak compactness by the plate estimates and Korn's inequality modulo translations (the hinge excludes rotations). Compact embedding preserves $G$, point gaps and moving patch averages. Weak lower semicontinuity and the Lipschitz value give equality of limiting energies, hence strong convergence by positive definiteness on the fixed gauge space. The slope formula then passes to the limit. The active slope set is compact by the same reasoning. If its convex hull missed the normal cone, strict separation would yield a feasible tangent direction with all slopes positive, contradicting maximality. Planar Carathéodory gives three. For an interior optimum with only one critical ray the slope must vanish. This is a necessary test, not a sufficient one.

## 5. Closed finite upper bound and location exclusions

For any finite nonempty trial list write $q_i(t)=\beta|t|^2+l_i(t)$ with affine $l_i$. Intersect the lines $l_i=l_j$ and the four rectangle boundary lines pairwise, retaining all intersections inside $S$ and all corners. Ignore degenerate or parallel pairs. Let this finite set be $V_S$. Then

$$\boxed{\max_i L_i\le\lambda_*=\max_{t\in S}\lambda(t)
\le B_S=\max_{t\in V_S}\min_i q_i(t)}\tag{37.5}$$

for any certified site lower values $L_i$, for example (36.3) with verified response data or Stage 31. On each polygon where one cut is least it is convex, hence bounded above by its largest vertex value. Every such vertex is in the list. The argument includes strips, segments and ties. Apply the same formula on subrectangles to exclude any box with upper value below the incumbent lower bound.

Equivalently, every optimizer lies outside the union of open disks centered at $s_i-p_i/(2\beta)$ with positive squared radii

$$r_i^2=(\max_j L_j-a_i)/\beta+|p_i|^2/(4\beta^2).$$

If the two bounds coincide the maximizing sites are exactly the vertices with envelope equal to that common value. Strict convexity on each nontrivial segment of each cell excludes all nonvertices. This is a finite sufficient certificate, with no assertion that equality must occur at finite resolution.

For sites of covering radius $\delta$ with $0\le a_i-L_i\le\epsilon$ the elementary estimate

$$0\le B_S-\max_i L_i\le\epsilon+D\delta+\beta\delta^2$$

follows by using the nearest site. The outer sets $\{t:\min_i q_i(t)\ge\max_i L_i\}$ contain all true optimizers and converge to them in Hausdorff distance as both errors vanish. Indeed the envelope exceeds $\lambda(t)$ by at most $\epsilon+2D\delta+\beta\delta^2$ by Lipschitz continuity, and compactness excludes persistent extraneous limit points. No coordinate rate follows without a growth condition. The constants are conservative and hold even at hard normal restraint. For rounded trial data one must bound intercept and slope errors outward, for instance by increasing the intercept by the absolute value error plus the slope error norm times the site-set diameter.

## 6. Direct stress consequence of contact compression

Let $\lambda_Z(s)$ be the critical quotient with contact required only at the nodes in $Z$, retaining all connector rows. It is a relaxation. Apply Stage 36 at the **actual** critical stress. Equation (36.3) also holds for this relaxed cone with the same $h_Z$, by the same norm inequality. Thus

$$0\le\lambda(s)-\lambda_Z(s)\le \lambda(s)(1-1/h_Z),\qquad h_Z\ge1.$$

A useful sharper budget applies when the free stress has just one mode below $\lambda(s)$ and none equal to it. Use [Stage 27](27_GENERAL_PROJECTION_AND_WIDTH.md) with that single mode, auxiliary stress $\delta_0>0$ and $\lambda_1^0$ its free stress. Then $B=Q+J^*J$, $\|JW\|^2=(\lambda(s)-\lambda_1^0+\delta_0)|G(W,e_1)|^2$. If $\mu$ is the next free stress, replace the Stage 36 strain constant by

$$d'=\frac{(1-\nu)\min_iD_i}{2}\min(\delta_0/\lambda_1^0,1-\lambda(s)/\mu).$$

This follows by comparing each modal coefficient with free bending work. Under the finite positive mass hypothesis of Stage 36 for the two projections, let $M_*$ bound both masses. Unite their compressed supports, at most $66N$ nodes. Put $\eta=704 l_{\rm eff}^2 M_*^2/(d' N^2)$. Then $1\le h_Z\le1+\eta$. Since $B\ge\|JW\|^2/h_Z$ on the relaxed cone and $|G(W,e_1)|^2\le G[W]$,

$$\boxed{0\le\lambda(s)-\lambda_Z(s)
\le(\lambda(s)-\lambda_1^0+\delta_0)\frac{\eta}{1+\eta}.}\tag{37.6}$$

This is a direct one-sided **stress** rate, distinct from a field error. At an optimal site satisfying these hypotheses the identical upper error holds for $\lambda_*-\sup_t\lambda_Z(t)$ using that site's dictionary throughout, since relaxation never raises stress. It also bounds the loss of any attained relaxed maximizer evaluated with full contact. No uniform pressure assumption on other sites is needed for this existence result. The optimal dictionary depends on unknown continuum data. This does not imply the same rate for a predetermined mesh or a multi-mode optimum.

## 7. What is finite

The cuts and vertex operations are finite given trial data. Polynomial feasible trials admit piecewise polynomial integrals for the slopes with this cutoff. The [rational implementation](../verification/placement37.py) computes vertex bounds and checks the transport algebra, including ties. It is not a full continuum solver. The general stress, coordinates and free boundary still require limits unless a separate exact certificate succeeds. The model covers arbitrary rectangular proportions with the stated supports, not arbitrary boundary shapes.
