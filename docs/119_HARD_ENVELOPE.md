# Stage 119 — Which logarithmically flat hard sequences matter?

[Logarithmic repair](118_LOG_REPAIR.md) · [Local reaction dichotomy](54_PIN_DICHOTOMY.md) · [Pressure compactness](72_PRESSURE_TIGHTNESS.md) · [Moving comparison](76_MOVING_PROJECTION_FORCE.md)

Use Stage 118 notation at zero maximal independent normal flux, with the original continuum obstacle. In particular $Q=A_b+k\ell_s^2-HG$ includes the condensed axial shear with both physical endpoints and the free transverse translation. The normal stiffness is $n$. All distances in field space use the pair $H^2$ norm. This note distinguishes failure of a growth test from failure of the inverse law.

## 1. Exact reduction of (118.4)

On $P=\ker a$ take the finitely many $G$-orthonormal bilateral modes $e_j$ at stresses $\alpha_j\le H$. Set
$$
B_j W=\sqrt{H-\alpha_j+1}\,G(W,e_j),\qquad
A=Q+|B|^2+M a^2 .
$$
Here the unit shift is in fixed numerical units. $A$ is coercive for sufficiently large fixed $M>0$. Indeed on $P$ this follows from the positive spectral gap above $H$ and bending coercivity. Split off a fixed unit lift and absorb its cross term by Young's inequality. If there are no such modes the hard minimum cannot be attained. Let $K_0=K\cap P$ and put
$$
V_x=\arg\min_{Z\in K_0}\{Q[Z]+|BZ-x|^2\},\quad
p(x)=Q[V_x]+|BV_x-x|^2,\quad S=B(E).
$$
These are continuum convex minimizations with finitely many source coordinates. In the $A$ metric, $V_x$ is the projection onto $K_0$ of the Riesz representative of $x\cdot B$. Testing the two variational inequalities against each other gives
$\|V_x-V_y\|_A^2\le(x-y)\cdot B(V_x-V_y)$.
Hence $V$ is Lipschitz and positively homogeneous. Testing the minimum at the other optimizer in both directions gives $\nabla p(x)=2(x-BV_x)$ with Lipschitz gradient. Also $p\ge0$, $V_{BU}=U$ for $U\in E$, and $p^{-1}(0)=\mathbb R_+ S$ by hard nonnegativity. The projection preserves the entire hard critical set.

Use the section $\Sigma=\{x:G[V_x]=1\}$, and $r(x)=\operatorname{dist}(x,S)$. On this section,
$$
d(V_x)\le C r(x),\qquad r(x)\le \sqrt{p(x)}+\|B\|d(V_x).
$$
**Existence of a sequence (118.4) for some $n_i\to\infty$ is equivalent to existence of**
$$
x_i\in\Sigma,\quad 0<r_i=r(x_i)\to0,\qquad
p(x_i)=O(r_i^2/\log(1/r_i)). \tag{119.1}
$$
In fact, starting from (118.4), take $y=BZ$. Strong convexity and the minimizing inequality give
$$
p(y)+\|Z-V_y\|_A^2\le Q[Z].
$$
Thus $V_y=Z+o(d(Z))$. Divide both $y,V_y$ by $\sqrt{G[V_y]}=1+o(d(Z))$. The section bounds now give $r\asymp d(Z)$, and $\log(1/d(Z))\le C\log n$ proves (119.1). Conversely take $Z=V_x$ and $n=r^{-3}$. Then $d(Z)\asymp r$, $Q[Z]\le p(x)$ and (118.4) follows. This equivalence concerns existence with a free sequence of stiffness labels. It does not assert that these fields are selected by finite springs.

## 2. Open balls of singular hard projections are required

Define $T_y=A(V_y,\cdot)-y\cdot B$. Call $y$ regular if $T_y+f a\ge0$ on $K$ for some finite $f\ge0$, with $f_y$ the least such number. Write $\mathcal R$ for this set. It contains $S$. For $y_i\in\mathcal R$ tending to $BU$, $U\in E$, one has $f_{y_i}\to F_N(U)$. Indeed $T_y$ vanishes on $V_y$ and is nonnegative on $K_0$. The local relative equation has the same principal part as Stage 76. The extra source coordinates are multiples of $G(e_j,\cdot)$, hence have locally $L^2$ densities after longitudinal integration by parts. The term $Ma(V_y)a$ vanishes, and the shear average sees no compact changes inside the patch. Strong convergence of $V_y$ gives strong convergence of these densities including the prestress term. Thus Stage 72's hard two-point argument applies exactly as in Stage 76, with limit $T_{BU}=Q(U,\cdot)$. At nonregular parameters Stage 54 gives the singular pin alternative.

For every normalized finite winner $W$, put $x=BW$, $N=na(W)$ and $\delta=H-\lambda_n$. For every regular $y$,
$$
n\delta+(N-f_y)^2+n p(y)+n\|W-V_y\|_A^2
\le f_y^2+n|x-y|^2+M N^2/n . \tag{119.2}
$$
Indeed expand $Q[W]+|BW-y|^2+Ma(W)^2$ around $V_y$. Its linear term is $2T_y(W)\ge-2f_y a(W)$. Substitute $Q[W]=-\delta-N^2/n$ and complete the square.

Suppose along a sequence either $n\delta$ or $N$ stays separated from its predicted value $F_*^2$ or $F_*$. Extract $W\to U\in E$. Then for some $\epsilon,c>0$ and all sufficiently late indices,
$$
|x-y|^2\ge p(y)+\|W-V_y\|_A^2+c/n
\qquad(y\in\mathcal R,\ |y-x|<\epsilon). \tag{119.3}
$$
Otherwise choose a subsequence with distances tending to zero and the difference of the two squared sides (before $c/n$) below $o(1/n)$. Equation (119.2) first bounds $N$, then Stage 50 gives $F_*^2\le\liminf n\delta$ while $f_y\to F_N(U)\le F_*$. Both limits are forced, a contradiction.

There is also an upper estimate at the **same** $x$. Insert the repaired $Y$ from (118.1) into the minimum at $x$. Since $|BY-x|\le C\|Y-W\|$, the minimizing inequality yields
$$
p(x)+\|Y-V_x\|_A^2\le C Q[Y]+C\|Y-W\|^2
\le C d(W)^2/\log n
$$
on the separated sequence, using the lower distance bound in the proof of (118.4). Consequently $\|W-V_x\|=O(d(W)/\sqrt{\log n})$. Normalize $x$ and $V_x$ by the same factor as in Section 1. The resulting section points satisfy (119.1) and have **entire open Euclidean balls of radius $c'/\sqrt n$ disjoint from $\mathcal R$**, by (119.3) and positive homogeneity. They also satisfy $r\ge c'\sqrt{\log n/n}$ and $p\le C r^2/\log n$. The centers before normalization must satisfy the stronger exclusion (119.3).

In particular it suffices that every sequence (119.1) have a regular subsequence. More generally it suffices that along a subsequence there be regular $y_i$ with $|x_i-y_i|\to0$ and $|x_i-y_i|^2\le p(y_i)$, since both sides scale quadratically. These tests permit logarithmically flat hard sequences. They imply the inverse and force laws at any index. In the one-coordinate case the section has at most two points by homogeneity, so (119.1) is impossible.

## 3. A mechanism for (118.4) that would be harmless

The following construction is conditional on spectral data. It does not exhibit a rectangle realizing those data. Suppose $Q|_P\ge0$, $U\in E$ and $Z\in\ker(Q|_P)$ has a nonzero gap gradient at the pin. Suppose $g_U\ge c r^q$ in a punctured disk of radius $R$, $q>1$, and $|g_Z|\le Cg_U$ outside it. Here $r$ denotes physical distance. All pinned null gaps are locally $C^1$ by the point-source representation in Stage 105, so $|g_Z|\le C r$ inside after reducing the radius if needed. Every feasible null gap has zero gradient at the pin.

Take $t\downarrow0$, $\rho=t^{1/(2(q-1))}$ in fixed units and a smooth radial cutoff $\eta$ equal to one for $r\le\rho$ and zero for $r\ge R$, obtained by a fixed smooth step in $\log(R/r)/\log(R/\rho)$. In the notation of Stage 118 let $P_g$ be the relative lift and set
$$
Y=U+t(Z-\eta P_g Z).
$$
Its gap is nonnegative since $t/\rho^{q-1}\to0$. The cutoff change has squared norm $O(1/\log(1/t))$ **before** multiplication by $t$. Indeed the derivative terms cost $C\int_\rho^R dr/(r\log^2(R/\rho))$ by the linear gap and bounded gradient. Choose the step zero through half its argument range, so the remaining Hessian is supported in $r\le\sqrt{R\rho}$. Its squared integral there is $O(\rho(1+|\log\rho|^2))$ by the $r^2\log r$ point kernel plus a local $W^{4,2}$ remainder. Thus $Q[Y]=O(t^2/\log(1/t))$ by pinned null orthogonality. After normalization the distance to $E$ is comparable to $t$. For the lower bound project onto the finite-dimensional pinned kernel, then evaluate its gap gradient. This is a bounded linear map, vanishes on $E$, and gives $t\nabla g_Z(s)+o(t)$ on the normalized trial. Taking $n=t^{-3}$ proves (118.4). Yet the inverse law holds by Stage 105 since the pinned index is zero.

The construction illustrates why a proof by excluding all slow growth can demand too much. Whether any actual unequal rectangle realizes this mechanism, or admits the much stronger singular exclusion pattern (119.3) along finite winners, remains undetermined. No universal uniqueness or physical counterexample follows from the reduction.
