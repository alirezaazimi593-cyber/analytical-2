# Stage 173 — One stiffness threshold for all combinations of opening and shear

[Directional sheet tests](172_SHEET_STIFFNESS.md) · [Local comparison](174_LOCAL_REGION.md) · [Buckling](175_UPGRADE_OR_ADD.md)

## 1. A two-dimensional convex energy

Retain the exact sheet energy $J(a,b)$ of (172.3) at zero prestress. Use $x=(a,b)$ for the achieved relative reading and $d=(d_N,d_X)$ for the imposed mismatch. The free transverse translation is already minimized. Let $K_0$ be any prescribed symmetric positive definite matrix of stiffnesses in these coordinates and multiply it by $k>0$. For independent rows use a diagonal matrix. Write $\|v\|_0^2=v^TK_0v$ and $\|p\|_*^2=p^TK_0^{-1}p$. The factor $k$ is dimensionless when $K_0$ carries units. Use half energy $j=J/2$ for gradients. The exact work and reactions are
$$
\boxed{E_k(d)=\min_x\{J(x)+k\|d-x\|_0^2\},\quad
x_k=\arg\min,\quad p_k=kK_0(d-x_k)=\tfrac12\nabla E_k(d).} \tag{173.1}
$$
This is a weighted Moreau envelope on the physical reading space. The simultaneous normal and shear stiffnesses scale together. The reference configuration is stress-free, with the gap constraint retained.

Indeed $J$ is closed and convex by weak compactness, linear readings and convex work. It is positive homogeneous of degree two for nonnegative scaling and bounded above and below by positive multiples of $|x|^2$ on $a\ge0$, by independent smooth lifts and bounded observations. It is continuous even from within the half-plane at $a=0$: for $a_i\downarrow0$, add a nonnegative gap lift of size $a_i$ to an optimal zero-gap-at-site field and correct the axial reading by a membrane lift. At $a>0$ rescale the gap and correct the axial reading. Lower semicontinuity supplies the reverse inequalities. Strict convexity of the added term gives a unique $x_k$; comparing nearby minimizers proves the derivative. Equivalently $p_k\in\partial j(x_k)$. Homogeneity gives $p_k\cdot d=E_k(d)$, so the directional stiffness along $d$ per squared Euclidean amplitude is $E_k(d)/|d|^2$. Individual components of $p_k$ need not increase monotonically.

The full hard ceiling is $J(d)$ for $d_N\ge0$ by testing $x=d$ and compactness. At $d_N<0$ hard matching is infeasible. This distinction is needed when describing stiffness in contact.

## 2. Exact least multiplier for every mixed direction

Fix a desired fraction $0<r<1$ of hard directional work. Restrict $d,u$ to the compact half-ellipse $\mathcal S=\{z:z_N\ge0,\ \|z\|_0=1\}$. Set
$$
P=rJ(d),\qquad A=J(u),\qquad c=[d^TK_0u]_+.
$$
Define
$$
b(P,A,c)=
\begin{cases}
\dfrac{P-A+\sqrt{(A-P)^2+4(1-c^2)PA}}{2(1-c^2)},& c<1,\\[6pt]
\dfrac{PA}{A-P},&c=1 .
\end{cases}
$$
Then
$$
\boxed{k_r(d)=\max_{u\in\mathcal S} b(P,A,c),\qquad
k_r^{\rm all}=\max_{d\in\mathcal S}k_r(d).} \tag{173.2}
$$
These are the **least** stiffness factors for the specified direction and for all feasible directions, respectively. Testing only the two coordinate axes can miss a governing mixed direction.

To prove the formula put $x=t u$, $t\ge0$. Minimization gives $t=kc/(A+k)$ and least cost $k-k^2c^2/(A+k)$. Requiring this to be at least $P$ for each $u$ gives
$$
(1-c^2)k^2+(A-P)k-PA\ge0 .
$$
The positive root is the displayed value. At $c=1$ necessarily $u=d$ and $A>P$. Rationalization near that diagonal shows continuity. Thus both maxima are finite and attained. The same calculation gives $E_k$ and the full force vector by selecting an active ray and using (173.1). Compact angle maxima can be taken by increasing finite dense angle lists with exact values of $J$. Those values are the ordered polynomial limits in Stage 172. This is a general analytical evaluation in two angular parameters, including switches of the contact region.

For unequal independent physical stiffnesses $n,k_X$ the complete region at a fixed desired fraction is the intersection, over all nonzero feasible $d$ and all feasible $x$, of the half-planes
$$
n(d_N-x_N)^2+k_X(d_X-x_X)^2\ge rJ(d)-J(x).
$$
One may fix $|d|=1$ and use dense samples by continuity. This description includes zero stiffnesses. Hard rows impose $x_i=d_i$ before testing. It permits independent specification of a ceiling tolerance for combined loading.

## 3. A hard work ceiling need not imply a bounded reaction

Use the convex subdifferential of $j$. If $\partial j(d)\ne\varnothing$, let $p_*$ be the member of smallest dual norm. Then
$$
\boxed{p_k\longrightarrow p_*,\qquad k[J(d)-E_k(d)]\longrightarrow\|p_*\|_*^2.} \tag{173.3}
$$
If the subdifferential is empty at a feasible $d$, both $\|p_k\|_*$ and $k[J(d)-E_k(d)]$ tend to infinity. This conclusion concerns the **static mismatch test**, independently of the one-bolt buckling conjectures.

Indeed $x_k\to d$. Monotonicity against any $p\in\partial j(d)$ gives $\|p_k\|_*^2\le p_k^TK_0^{-1}p$. Hence every limit is the least-norm member by closedness of the subgradient graph. An empty subdifferential excludes any bounded subsequence. Supporting inequalities at $x_k$ and $d$ give
$$
\|p_k\|_*^2\le k[J(d)-E_k(d)]\le
2p_*^TK_0^{-1}p_k-\|p_k\|_*^2 .
$$
Only the left inequality needs the finite-$k$ support. The subdifferential exists at every interior direction. At a boundary point $(0,b)$ it is nonempty exactly when the inward right slope of $j$ in the first coordinate is finite. To see sufficiency, $j(0,b)$ is differentiable in $b$ by the unique gap minimizer in (172.3). The directional derivative function is subadditive, and its values on the two opposite axial directions are negatives of one another. Adding an axial direction therefore changes the derivative by exactly this linear term. The right slope and axial derivative form a supporting vector by convexity. Necessity follows by testing a supporting vector. The right slope is an ordered limit of scalar differences of (172.3).

## 4. Incremental stiffness at contact changes

The secant ratio is different from the incremental response about a general command. The following calculation uses second epi-derivatives, as in modern sensitivity analysis of contact with proximal maps (see [Bourdin, Caubet and Jacob de Cordemoy, 2024](https://www.unilim.fr/pages_perso/loic.bourdin/Documents/Articles/2024-BourdinCaubetJDC-AMOP.pdf)). We establish the finite observation-space version here. No twice differentiability of the plate obstacle is assumed.

Fix $k,d$, put $x=x_k,p=p_k$ and define the nonnegative convex functions
$$
Q_t(v)=\frac{2}{t^2}\{j(x+tv)-j(x)-t p\cdot v\},\qquad t>0 .
$$
For any perturbation $h$,
$$
\frac{x_k(d+th)-x_k(d)}t=\arg\min_v\{Q_t(v)+k\|v-h\|_0^2\}. \tag{173.4}
$$
Here $x_k(d)$ denotes the minimizing reading. The equality follows by expanding (173.1); linear terms in $v$ cancel. If $Q_t$ epi-converges to $Q$ as $t\downarrow0$, the one-sided force derivative is $kK_0(h-v_*)$ where $v_*$ minimizes the limiting expression. Indeed comparison with zero bounds the minimizers uniformly. The epi lower inequality and recovery sequences identify every cluster point, and strong convexity gives uniqueness. If there is no unique epi-limit, the force difference quotient is still given exactly by (173.4). Its whole cluster set is obtained by taking all subsequential epi-limits in that formula: the epigraphs are closed convex sets containing $(0,0)$ in a common upper half-space. Their distance functions are uniformly bounded on compact sets and 1-Lipschitz. Diagonal compactness and bounded nearest points give a subsequential distance limit equal to distance to a closed limiting epigraph, yielding the two epi inequalities. This gives a set-valued result without guessing an active contact branch.

When the half energy is smooth with Hessian $H$ in a neighborhood of $x$, this reduces to the matrix $kK_0-k^2K_0(H+kK_0)^{-1}K_0$. In the original sheet model the Hessian need not describe all directions at a contact change.
