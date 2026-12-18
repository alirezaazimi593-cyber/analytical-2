# 209 — An exact count-switch region at arbitrary n despite overlapping older brackets

[Free shape](01_ZERO_CONNECTORS.md) · [Packing functions](187_DIMENSIONLESS_ATLAS.md) · [Finite separation](206_ROOT_FREE_GAP.md) · [Shared work](207_SHARED_WORK.md)

This result locates genuine changes of **winning count** when packing loses a count. It does not assert a crossing of stresses between two still feasible classes. Use unequal thicknesses, identical finite bolts with $\alpha>0$ and common rectangular patches. Both shear weights are allowed to be positive. The integer cap $n\ge2$ is an input, not an unknown stopping index. Let the allowed center box be nonempty and lie in
$$
|x-1/2|\le d<1/2,\qquad |y-B/2|\le h.
$$
Check the patch interior setbacks as usual. The following sufficient test works for asymmetric boxes as well.

## 1. A finite certificate for an exact boundary

Use $c,N_-,N_+,L_c,\gamma,K_{\max}$ of Stages 206–207. Define
$$
J=\alpha+\frac{r_1^2}{4}
\left[\beta_X\pi^2\sin^2(\pi d)+4\beta_Y\pi^4 h^2\right],
\qquad U=N_+^2 J .
$$
The key improvement over the transverse upper estimate in Stage 204 uses the **mean** slope. In centered transverse coordinates $\Phi$ is even with $0\le\Phi''\le 2\pi^2$ by the positive two-cosh representation normalized to maximum one. Hence the mean of $\Phi'$ on a translated transverse patch is zero at the middle and is $2\pi^2$-Lipschitz as a function of its center. Its magnitude is at most $2\pi^2 h$. The free trial at any k sites therefore costs at most $kU$ above $\lambda_T$, including the transverse term. This does not delete that term in the true minimum.

Set
$$
R=\sqrt{nU/\gamma},\quad q_*=\sqrt{[1-R^2/L_c]_+},\quad
l=[q_* N_- c\cos(\pi d)-K_{\max}R]_+.
$$
Every winner through n has opening at least l at every allowed site by Stage 207. Dropping nonnegative shear and using the free lower bound then gives, for **every** feasible P of count k,
$$
\lambda_T+k\alpha l^2\le\lambda(P)\le\lambda_T+kU .
$$
Consequently the single strict test
$$
\boxed{n\alpha l^2>(n-1)U} \tag{209.1}
$$
makes every feasible array strictly better than every array with fewer bolts through n, even if none of its sites is shared. This follows from $(k-1)/k\le(n-1)/n$. The unknown free stress cancels. All quantities in (209.1) have finite explicit elementary formulas, including the hyperbolic calls in Stage 206.

Let $w,H$ be the actual available center width and height. With only the basic pitch rule and $w>0$, put $p_1=\infty$ and $p_k=wD_k(H/w)$ from Stage 187. For $w=0$ use $H/(k-1)$ for $k\ge2$. Under (209.1) the complete optimal count is
$$
\boxed{k_{\rm opt}(p)=1+\sum_{k=2}^n\mathbf1_{\{p\le p_k\}}.} \tag{209.2}
$$
For every fixed k the threshold is real algebraic over the geometry inputs by finite real quantifier elimination of the squared-distance packing inequalities. It uses no plate projection. The positive thresholds are the exact switch positions in p, with equality assigned to the higher feasible count. Repeated thresholds give a jump across multiple counts. In particular $p_2=\sqrt{w^2+H^2}$ and on a segment $p_k=w/(k-1)$ for $H=0$. At a fixed count (209.2) gives no coordinate preference within the winning class.

## 2. This region exists for every prescribed n and unequal thickness ratio

Fix the material and thickness fractions and finite positive ratios $\beta_X/\alpha$ and $\beta_Y/\alpha$. As B and d shrink with $0<h<B/2$, $c\to1$ and $J/\alpha\to1$. First choose a small **positive** B and narrow positive center box so that
$$
c^4\cos^2(\pi d)\,\alpha/J>(n-1)/n .
$$
Use compatible positive patch sizes and setbacks. Hold geometry fixed. As the stiffness scale decreases at fixed ratios, $R\to0$ and $\alpha l^2/U$ tends to the left side. Thus (209.1) holds for a nonempty interval of positive stiffness. No smallness search is required to check given data. More explicitly define
$$
A=N_- c\cos(\pi d),\qquad T=\sqrt{(n-1)U/(n\alpha)} .
$$
If $A>T$, it suffices to impose
$$
nU/\gamma<\left(\frac{A-T}{K_{\max}+A/\sqrt{L_c}}\right)^2 .
$$
Indeed $\sqrt{1-x^2}\ge1-x$ on $[0,1]$ and the test enforces $R<\sqrt{L_c}$. This is an explicit intensity range since $U/\alpha$ is fixed.

## 3. Overlap is possible at every count cap

Choose a finite ratio $r_1^2\pi^2\beta_Y/(2\alpha)>4$ and perform the choices in Section 2 with the center box entirely where $\sin^2(\pi x)>1/2$. For any $k\ge2$ the old k-site upper increment exceeds $2k\alpha N_+^2$; the old lower increment never exceeds $k\alpha c^2 N_-^2$. Thus the old intervals at k and $k-1$ overlap whenever both are feasible and $k\ge3$. For $k=2$ one can retain the old unshifted singleton bound including transverse work, but the sharper singleton test drops it. In that case overlap is not guaranteed by this construction. Stage 208 supplies an independent example with overlap even for that sharper singleton comparison.

The exact conclusion in (209.2) relies on (209.1). Outside the certificate region there can be mechanical count switches before packing loss. Neither (209.2) nor the overlap argument excludes those.
