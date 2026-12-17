# Stage 33 — Finite coordinates for every critical ray and pointwise gap error

[Stage 31 strain kernels](31_STRAIN_CERTIFICATES.md) · [Stage 27 projection](27_GENERAL_PROJECTION_AND_WIDTH.md) · [Parameter calculator](../verification/cells33.py)

## 1. Scope and main distinction

Use the whole Stage 31 family of two coincident rectangles, arbitrary $L,b,E,t_1,t_2>0$, $0<\nu<1/2$, simple transverse ends and free longitudinal edges, common prescribed compressive stress and the Stage 4 membrane restraints. Positions are measured from the lower left. Keep the point normal bolt and positive-area shear patch in the interior. The following finite grid is fixed from geometry and material data before solving anything. It works simultaneously for every permitted location, including ties, equal thickness, arbitrary aspect ratios, active contact and both hard limits.

The cell data **distinguish** the exact critical fields. They do not imply that these fields are piecewise constant. The reconstruction from the coordinates remains an infinite-dimensional convex problem. The explicit estimates below avoid a free spectral basis and give a way to bound the reconstruction error without evaluating the exact inverse of a plate operator.

## 2. A priori grid and a uniform target interval

Let $\mathcal A$ denote the full twice-stored elastic work, with local part $\mathcal E$ as in Stage 31. The displacement gap is $g=w_1-w_2\ge0$. Use

$$
\mathcal A=\mathcal E+n g(s)^2+k_{sX} S_X^2,\qquad
S_j=\overline{u_{1j}-u_{2j}}+\tfrac12\overline{t_1 w_{1,j}+t_2 w_{2,j}}.
$$

The physical transverse spring is included before minimization. A free relative transverse translation sets $S_Y=0$ at the sole patch. Work with strain representatives, discarding arbitrary rigid translations. Hard rows have zero observation and no penalty. For finite stiffness the force observations are $n g(s)$ and $k_{sX}S_X$. No second membrane condensation is applied. Write $G=\sum_i t_i\int w_{i,X}^2$ and $\lambda=\inf\mathcal A/G$ on this cone.

Set $D_i=Et_i^3/[12(1-\nu^2)]$ and

$$
U=\frac{D_1+D_2}{t_1+t_2}
\min\left(\frac{40}{L^2},\frac{10}{L^2}+\frac{24(1-\nu)}{b^2}\right).
$$

Then $\lambda<U$ at every site. In each of the two common-field spans of T2 one linear combination cancels the sole axial slope average. The normal row vanishes identically; choose zero axial membrane field and cancel the transverse average by translation. The two span bounds with $\pi^2<10$ give the claim also at equal thickness.

With $K=\max_i t_i/D_i$, take

$$
a=\frac{KL^2}{9(1-\nu^2)},\quad c=\frac{Kb^2}{18(1-\nu)},\qquad
m=\max(2,\lceil\sqrt{2Ua}\rceil),\quad n_y=\max(1,\lceil\sqrt{2Uc}\rceil),
\quad e=\max(a/m^2,c/n_y^2).
$$

Divide into $m$ by $n_y$ equal cells. Define a finite vector for any field by
$C_{i,B}W=\sqrt{t_i|B|}\,\operatorname{avg}_B w_{i,X}$. Orthogonal averaging and the rectangular Poincaré estimate in Stage 31 give

$$
0\le R[W]:=G[W]-\|CW\|^2\le e\mathcal E[W],\qquad Ue\le1/2.\tag{AA1}
$$

There are $2mn_y$ entries and at least $2n_y$ linear dependencies since the longitudinal integral in every transverse strip vanishes for each plate. Redundant entries can be retained. No unknown eigenvalue occurs in this choice.

## 3. Exact injectivity and stability of critical fields

Write $Q=\mathcal A-\lambda G$. For two critical fields $V,W$ in the same model, with any nonnegative scales, the cone contains $V+W$. Thus $Q(V,W)\ge0$ by expansion, and $Q[V-W]\le0$. Combining with AA1 gives

$$
\boxed{(1-Ue)\mathcal A[V-W]\le U\|CV-CW\|^2.}\tag{AA2}
$$

In particular no nonzero critical field has zero cell vector. Two oriented rays agree exactly if their cell vectors are positively proportional. All rays may be normalized by $\|CW\|=1$. The inverse map on the realized directions is Lipschitz, even when the first critical value is multiple. The result holds for the entire strain and displacement solution modulo the specified rigid translations; it is not a bound for arbitrary unrelated noncritical fields.

A useful computable version takes any feasible trial $Y$, any certified lower bound $l\le\lambda$, and $\delta=\mathcal A[Y]-l G[Y]$. From $Q[V+Y]\ge0$ one has $Q[V-Y]\le2Q[Y]\le2\delta$. Hence

$$
\boxed{\mathcal A[V-Y]\le
\frac{U\|CV-CY\|^2+2\delta}{1-Ue}.}\tag{AA3}
$$

This does not require the sign of a modal coefficient, a separation between eigenvalues, or a prescribed active set.

## 4. Explicit pointwise contact and force tests

For $z=(x,y)\in[0,L]\times[0,b]$, define

$$
B_z=\sum_{i=1}^2\frac1{D_i}
\left[
\frac{x^2(L-x)^2}{3Lb(1-\nu^2)}
+\frac{x(L-x)[y^3+(b-y)^3]}{6Lb^2(1-\nu)}
\right].
$$

Indeed the squared integrals of the kernels $H_x,K_x,J_y$ of A31.1 are respectively $x^2(L-x)^2/(3L)$, $x(L-x)/L$, and $[y^3+(b-y)^3]/(3b^2)$. Cauchy–Schwarz in the local energy metric gives $|g_W(z)|^2\le B_z\mathcal E[W]$. For any class of critical fields with $\|CV-CY\|\le r$,

$$
\boxed{|g_V(z)-g_Y(z)|\le
\sqrt{B_z\,\frac{Ur^2+2\delta}{1-Ue}}.}\tag{AA4}
$$

If the trial gap exceeds this right side, the whole class is open there. To cover a direction ball of radius $\rho$ centred at $\theta$, one may take $r=\rho+\|\theta-CY\|$. The normal force error at finite $n$ is bounded by $n$ times AA4 at the bolt. The axial force error at finite $k_{sX}$ is at most $\sqrt{k_{sX}(Ur^2+2\delta)/(1-Ue)}$ by the shear penalty itself. Neither expression is a hard reaction estimate.

For a fixed realized unit direction $\theta$ the exact zero set is the intersection of the non-excluded sets from AA4 along any feasible sequence with $CY\to\theta$ and $\delta\to0$. Such sequences exist by Stage 24 density and Stage 31 stress convergence. For a fixed normalization, the two extrema of $B_z$ needed for a cell enclosure are bounded directly by the individual polynomial factors. A test failure at one finite level is not evidence of contact.

## 5. How to identify the realized directions without free modes

At any target $0<\sigma\le U$ put $A_\sigma=\mathcal A-\sigma R$. This is coercive by AA1. For each unit vector $\theta$ in the cell space define

$$
V_\sigma(\theta)=\max_{W\ {\rm feasible}}
\big(2\theta^TCW-A_\sigma[W]\big),\qquad p_\sigma(\theta)=\operatorname{argmax}.
$$

Coercivity and strict concavity on the convex cone give a unique maximizer. Optimization along each ray yields the square of the positive support on the $A_\sigma$ unit ball. As a result,

$$
\boxed{\lambda\ge\sigma\ \Longleftrightarrow\
\sigma\max_{\|\theta\|=1}V_\sigma(\theta)\le1.}\tag{AA5}
$$

Indeed $\sigma\|CW\|^2\le A_\sigma[W]$ is exactly the original stability inequality. At $\sigma=\lambda$ the realized unit directions are exactly those with $\lambda V_\lambda(\theta)=1$. For each of them the critical field with cell vector $\theta$ is $\lambda p_\lambda(\theta)$: testing the optimal ray gives $A_\lambda[p]=\theta^TCp=1/\lambda$, and equality in the support inequality forces $Cp=\theta/\lambda$. Every critical ray is recovered this way. In contrast with a free-mode split, the sphere and the conditioning bound are fixed once for the full site and stiffness domain.

The square root of $V_\sigma$ is Lipschitz on the sphere with constant at most
$\sqrt{2K L^2/[9(1-\nu^2)]}$: apply the longitudinal mean-zero inequality to $w_{i,X}$ on each longitudinal fibre, then AA1. A finite direction net therefore bounds the missing angular contribution. A sphere maximum at the critical stress is required only for a site already under consideration. The global location comparison can use the enclosing boxes of Stage 24 with the finite lower tests of Stage 31.

## 6. Finite upper bounds on the convex support calculation

This section explains how to evaluate AA5 by finite relaxations without treating a continuum Riesz kernel as supplied data. Use the independent strains and integral rows of Stage 31. Keep the coarse averages $C$ computed from the longitudinal reconstruction $p_i$ in that stage. Within each coarse cell form successive binary subdivisions, alternating longitudinal and transverse splits. For a parent rectangle $B$ of split length $d$ and tent function $\psi$ on that interval, define its weighted detail coefficient by

$$
b_{i,B}=-\sqrt{t_i/|B|}\int_B \psi\, h_i ,
$$

where $h_i=w_{i,XX}$ for a longitudinal split and $h_i=w_{i,XY}$ for a transverse split. The tent is zero at the interval ends, has slope $+1$ on the first half and $-1$ on the second. For compatible fields integration by parts identifies $b_{i,B}$ with the weighted Haar coefficient of $w_{i,X}$. Consequently $R=\sum b_{i,B}^2$ on the actual space.

Crucially the tail estimate holds also on **independent** strains for the tent definition. Each squared detail is bounded by $t_i d^2\int_B h_i^2/12$. Summing over the disjoint parents at each level, then summing the geometric series of squared lengths, gives a factor $1/9$ for each split direction. After $j$ complete pairs of splits the remaining sum is at most $e_j\mathcal E$, where $e_j=4^{-j}e$. The two directional constants combine by their maximum because the bending density controls $(1-\nu^2)w_{XX}^2+2(1-\nu)w_{XY}^2$ simultaneously. Thus $R_j=\sum_{\text{first }j\text{ pairs}} b_{i,B}^2$ satisfies $R_j+e_j\mathcal E\le e\mathcal E$ for all independent fields.

For a finite relaxation retain the first $j$ compatibility tests and growing dense point-gap tests of Stage 31, plus all actual bolt rows and hard equalities. Use the form

$$A_{\sigma,j}=\mathcal A-\sigma(R_j+e_j\mathcal E).$$

It is at least $\mathcal A/2$ on the relaxed space and at most $A_\sigma$ on actual fields. The corresponding relaxed maximum is an upper bound on $V_\sigma$. Its calculation requires only the Gram matrix of a finite list of polynomial or piecewise polynomial rows in the local strain norm. The orthogonal remainder raises cost and changes none of the rows. A strictly convex quadratic minimization with linear constraints remains, solvable by testing faces and linear systems. A feasible polynomial trial gives a lower support bound directly. No rank decision on an unknown free spectrum is needed.

For convergence take a weakly converging subsequence of relaxed maximizing fields; the uniform coercivity and bounded coarse rows bound their norms. The compatibility and dense gap rows pass to the limit as in Stage 31. Every fixed finite group of tent coefficients converges, and the remaining squared sum is uniformly small by the independent-strain tail bound. Thus $R_j$ converges to the residual geometric work of the limit. Weak lower semicontinuity of the positive work and the vanishing tail allowance give the reverse limit inequality. This proves convergence of the upper bounds; feasible lower trials converge by density. The error radii and direction criteria still involve limits for exact equality.

## 7. Verification and status

Run **python verification/cells33.py** with assertions enabled. It provides exact rational grid counts, the squared trace factor and the squared radius in AA4. The tests cover 270 grid and point combinations and 360 tied-ray cases in an auxiliary cone. These check arithmetic and the distance inequality, not the entire continuum solution. The full direction search and strain face hierarchy are described analytically, not implemented in the calculator.

Stages 27, 30 and 32 exclude specific classes of formulas for stress and longitudinal selection. The finite coordinates here are injective measurements on the unknown critical set. They do not determine their own realized values by a finite closed formula. Exact general optimizing sites and the complete spatial free boundary remain unresolved in the broader sense requested.
