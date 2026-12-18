# Stage 169 — A sufficient array, a uniform response metric and two distinct continuous limits

[Exact minimum](168_MINIMUM_COUNT.md) · [Bonded stress](167_CONTINUOUS_BOND.md)

## 1. A modern operator comparison adapted to the contact cone

An operator comparison in a common observation space is motivated by [Post and Zimmer, Distances between operators acting on different Hilbert spaces](https://arxiv.org/abs/2412.13165) and [Post and Simmer, Quasi-unitary equivalence and generalised norm resolvent convergence](https://arxiv.org/abs/2503.22611). We construct our own maps for the plate fields. The one-sided contact response is generally nonlinear. The linear operator argument below applies to an enclosing bilateral problem, and the cone comparison is proved by inclusion. No priority claim is made.

Let $\mathcal H=L^2(\Omega)^2$ and $J W=(\sqrt{t_1}w_{1,X},\sqrt{t_2}w_{2,X})$, so $\|JW\|^2=G[W]$. For a full-area penalty $\alpha>0$ define
$$
A_\alpha=\mathcal E+\alpha(\|g\|_2^2+\|S\|_2^2).
$$
Use fixed consistent units for $\alpha$ (stiffness per area), and remove common transverse translation. For this auxiliary quadratic form **drop the gap sign**. Let $R_\alpha f$ be the unique field solving $A_\alpha(R_\alpha f,V)=\langle f,JV\rangle$ on the linear space. Define $R_B$ likewise with elastic energy on the exactly bonded subspace. Put
$$
K_\alpha=JR_\alpha,\quad K_B=JR_B,\quad
\lambda_\alpha^{\rm lin}=1/\|K_\alpha\|,\qquad
\omega(\alpha)=\|K_\alpha-K_B\|.
$$
These are compact positive self-adjoint operators on the same space. $K_B$ has norm $1/\lambda_B$. The variational identity
$$
\langle f,K_\alpha f\rangle=\max_W\{2\langle f,JW\rangle-A_\alpha[W]\}
$$
gives $K_\alpha\ge K_B$ in quadratic form order and monotone decrease with $\alpha$. Also $\omega(\alpha)\to0$. Indeed for any bounded $f_i\rightharpoonup f$ and $\alpha_i\to\infty$, testing the solutions by themselves gives bounded $A_{\alpha_i}$ by coercivity at one fixed positive penalty. Both defects vanish in $L^2$. Weak field limits are bonded and testing against bonded variations identifies them with $R_B f$. Compactness of $J$ gives $K_{\alpha_i}f_i\to K_B f$, while $K_B f_i\to K_B f$. A contradicting sequence of unit right sides would therefore be impossible. In particular $\lambda_\alpha^{\rm lin}\uparrow\lambda_B$.

All these benchmark numbers admit polynomial evaluation. For $K_\alpha$ use the unrestricted displacement polynomials of Stage 168 without contact factors or gap sign. For $K_B$ use (167.1). Restrict the defining variational problems to successive polynomial spaces. Each resulting operator is finite rank with matrix assembled by monomial integrals. Energy projections converge strongly to the identity on their field spaces, hence uniformly after composition with the compact adjoint of $J$ (approximate its unit-ball image by a finite net). Thus even the operator norms of the differences converge. A lower certificate for $\lambda_\alpha^{\rm lin}$ uses Stage 168 Section 4 replacing point and patch penalties by $\alpha$ times the squared norms of finitely many orthonormal polynomial moments of $g,S_X,S_Y$, without sign tests. Retain the constant transverse moment. Nested complete moments and weak lower semicontinuity recover the entire penalty, with the same tent control of $G$.

## 2. A checkable sufficient condition for any rectangular partition

Tile $\Omega$ by rectangles $C_j$ up to boundaries, one site inside each and one footprint $A_j\subseteq C_j$. This is a construction for sufficiency only. The exact optimization in Stage 168 permits irregular arrays. Write
$$
a_{\max}=\max_j |C_j|,\quad h=\max_j\operatorname{diam}(C_j),\quad
\theta=\min_j |A_j|/|C_j|>0,\quad
k_0=\min_j\{n_j,k_{jX},k_{jY}\}>0.
$$
Use $1/k_0=0$ if all are hard. For the point gap let $\mathcal O_z$ be the gap row of (A31.1) on the independent strains in the local elastic norm. Define
$$
M_g(h)^2=\max_{z,z'\in\overline\Omega,\ |z-z'|\le h}
\|\mathcal O_z-\mathcal O_{z'}\|_{\mathcal E^*}^2,\qquad
K_S=\sup_{\mathcal E>0}\|\nabla S\|_2^2/\mathcal E.
$$
The first uses the inverse local strain matrix, so it is an upper modulus on compatible fields. It is a finite piecewise polynomial integration and maximization, and tends to zero by continuity in $L^2$ of the indicator kernels. The second is finite by Korn after removing rigid translations and by bending coercivity. Its exact value is the increasing supremum of unrestricted polynomial generalized eigenvalues by density. Any rigorous upper bound can replace it. The criterion using this limit is analytical; the two-sided count test of Stage 168 avoids needing a separately certified Korn constant.

Let $A_P$ denote total physical work and set
$$
\boxed{D_P=\frac{2a_{\max}}{k_0}
+2|\Omega|M_g(h)^2+
\frac{2(1+\theta^{-1})h^2 K_S}{\pi^2}.} \tag{169.1}
$$
Every admissible field satisfies
$$
\|g\|_2^2+\|S\|_2^2\le D_P A_P.
$$
For the gap, compare with the site value on each cell and square with factor two. For slip subtract the cell mean first. Orthogonality gives
$\int_C|S-\bar S_A|^2=\int_C|S-\bar S_C|^2+|C||\bar S_C-\bar S_A|^2$.
By Jensen the second term is bounded by $\theta^{-1}$ times the first. For the full slip use
$\int_C |S|^2=\int_C|S-\bar S_C|^2+|C||\bar S_C|^2$
and $|\bar S_C|^2\le2|\bar S_A|^2+2|\bar S_C-\bar S_A|^2$. Combining these two bounds costs at most $2(1+\theta^{-1})$ times the cell variance in addition to the sampled term. Rectangle Poincaré bounds the cell variance by $h^2\|\nabla S\|_{L^2(C)}^2/\pi^2$. Both observation sums with their cell areas together cost at most $2a_{\max}A_P/k_0$.

Consequently for every $\alpha>0$,
$$
\boxed{\frac{\lambda_\alpha^{\rm lin}}{1+\alpha D_P}\le\lambda(P)\le\lambda_B.} \tag{169.2}
$$
For target $\tau<\lambda_B$, take any $\alpha$ with $\lambda_\alpha^{\rm lin}>\tau$. A sufficient test is $D_P\le(\lambda_\alpha^{\rm lin}/\tau-1)/\alpha$. Unlike a necessary rank count this proves attainment by the chosen feasible layout.

For an operator version, drop only the gap sign from the discrete problem, keep its hard rows and set $K_P^{\rm lin}=JR_P^{\rm lin}$ by the same variational definition as above. The bonded subspace embeds isometrically in this discrete energy space. The identity from the latter space into the $A_\alpha$ space has norm at most $\sqrt{1+\alpha D_P}$ by (169.1), which used no gap sign. The variational identity on their common observation space now gives
$$
K_B\preceq K_P^{\rm lin}\preceq(1+\alpha D_P)K_\alpha,\qquad
\|K_P^{\rm lin}-K_B\|\le\omega(\alpha)+\alpha D_P\|K_\alpha\|.
$$
Thus the comparison is uniform over right sides and, by the min-max principle, controls every ordered eigenvalue of these compact positive operators in absolute error with the same bound. These eigenvalues are reciprocal stresses in the bilateral problems. We do not apply a linear min-max principle to the cone.

For an additional uniform response guarantee use
$$
H_P(f)=\max_{g\ge0,\ A_P\le1}\langle f,JW\rangle,\quad
H_B(f)^2=\langle f,K_B f\rangle .
$$
These support functions include zero in the maximizing sets. Bonded trials are feasible and the enclosing bilateral penalty obeys $A_\alpha\le(1+\alpha D_P)A_P$. Thus
$$
0\le H_P(f)^2-H_B(f)^2\le
[\omega(\alpha)+\alpha D_P\|K_\alpha\|]\,\|f\|^2 .
$$
This controls all projected unit-energy responses, including at multiple critical modes. The support function difference on the unit ball also bounds the Hausdorff distance of the compact convex slope images by the square root of the bracket, by separation using nearest-point projections. Maximizing the squared supports over unit $f$ gives the reciprocal stresses. Small stress error alone need not imply small response error.

## 3. An explicit family and a finite sufficient count

Use $m$ columns and $l$ rows of equal cells with $\Delta X=L/m,\ \Delta Y=b/l$, centers at $((i-1/2)\Delta X,(j-1/2)\Delta Y)$. Require
$$
\Delta X/2\ge\max(e_L,e_R),\qquad
\Delta Y/2\ge\max(e_B,e_T),\qquad
\Delta X\ge p\ (m>1),\quad\Delta Y\ge p\ (l>1).
$$
Take $a_{\max}=Lb/(ml)$, $h^2=\Delta X^2+\Delta Y^2$ and $\theta=4h_xh_y/(\Delta X\Delta Y)$. The least product $ml\ge N_0$ among pairs meeting the geometry and (169.2)'s sufficient test is an upper bound on the exact minimum whenever this list is nonempty. The actual optimum may use staggered rows or no grid. Failure of this construction does not prove infeasibility.

Along refinements with $h\to0$, $a_{\max}/k_0\to0$ and $h^2/\theta\to0$, the defect tends to zero. First fix $\alpha$, then increase it in (169.2). Both the stress and uniform support responses converge to the perfectly bonded ones. For example use fixed positive fractions of the cell sizes for the footprints, positive fixed bolt stiffnesses and admissible clearances and pitch shrinking with the cells. Normalized winning fields then converge subsequentially, modulo gauges, strongly in elastic energy to bonded winners: the defect forces a bonded weak limit, $G$ passes by compactness, and equality of the limiting energies gives strong convergence and vanishing spring work. No individual force limit is inferred.

This refinement changes the admissible hardware or length scales. With fixed positive separation in a bounded plate there are only finitely many sites, and with a fixed uncovered edge strip (167.2) supplies another obstruction. A refinement with vanishing footprints at arbitrary rates is not justified by the stated estimate.

## 4. Continuous elastic layer

For prescribed positive finite stiffnesses per area $\beta_N,\beta_X,\beta_Y$ a different benchmark minimizes
$$
\mathcal E+\int_\Omega(\beta_N g^2+\beta_X S_X^2+\beta_Y S_Y^2)
$$
at $G=1$, $g\ge0$. On refining cells put $n_j=\beta_N|C_j|$ and $k_{j\alpha}=\beta_\alpha|C_j|$. The discrete minima converge to this layer under $h\to0$ and $h^2/\theta\to0$. Indeed the piecewise constant gap samples and averaged slip samples differ from the actual fields in squared $L^2$ norm by at most $[|\Omega|M_g(h)^2+(1+\theta^{-1})h^2K_S/\pi^2]\mathcal E$. Bounded energy controls the relative translation by the sampled slip norm and this estimate. For minimizing sequences weak compactness and compact embedding pass the actual gap and slip strongly in $L^2$. The samples have the same limits. This gives the lower inequality, while each fixed admissible field supplies recovery. These weak lower and strong recovery arguments are the two parts of Mosco convergence for the convex energies before $G$ normalization.

For this alternative comparison the stress may err in either direction. To request a tolerance relative to the layer stress $\lambda_{\rm layer}$, at each feasible count use the interval $[\min_P\lambda(P),\max_P\lambda(P)]$ **on each connected component** of the placement set. Its image is that entire interval by continuity. The components of a compact semialgebraic set are finite in number and compact. Use the polynomial upper sequence of Stage 168 for both endpoints by uniform convergence. For prescribed fixed bolt data the first count whose union meets $[(1-\epsilon)\lambda_{\rm layer},(1+\epsilon)\lambda_{\rm layer}]$ is exact. Compute the layer stress by the same polynomial upper and moment lower constructions with the gap sign retained. The cell-weight scaling above is a separate refinement result, not a prescription to change a given physical bolt when testing fixed counts.
