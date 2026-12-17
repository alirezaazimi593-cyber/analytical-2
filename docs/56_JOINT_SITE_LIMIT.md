# Stage 56 — Joint normal, shear and site limit

[Separate slopes](49_SPLIT_SITE_FORCE.md) · [Moving comparison](55_MOVING_HARD_COMPARISON.md) · [Checks](../verification/pin54_55.py)

## 1. Local formula including moving ties

Use the original compact rectangular site set $S$ with footprint clearance. Let $\epsilon=n^{-1/2}$ and use physical axial compliance $c=1/k_{sX}\ge0$, including hard shear $c=0$. Consider $c_\epsilon=c+\epsilon b+o(\epsilon)$ with feasible compliance, and $s_\epsilon=s+\epsilon d+o(\epsilon)$ in $S$. Fixed zero shear can also be used by taking $k=F_X=b=0$. Let $H(s)$ denote hard-normal stress at the base shear. For each normalized hard critical field at $s$, set
$$
p_W=\mathbf P_N(W)+2F_X\nabla_s\ell_s(W)-F_X^2\nabla_s M_x,\qquad
a_W=\sqrt{2\pi D_r/3}\,|\mathbf P_N(W)|+bF_X^2 .
$$
Here $F_X=\ell_s(W)/(M_x+c)$. Then
$$
\boxed{\lambda_{n,c_\epsilon}(s_\epsilon)
=H(s)+\epsilon\min_{W\in\mathcal E_s}(p_W\cdot d-a_W)+o(\epsilon).} \tag{56.1}
$$
This distinguishes the **total** slope in the site term from the **normal** slope in the release term. For example, approaching double hard with $k_{sX}=\sqrt n/b$, $b>0$, includes a shear loss even at a finite-reaction pin.

Use Stage 49's local transport carrying the pin, with support inside both footprints. On pullback the cone is fixed and the penalty is exactly unchanged. Differentiating $1/(M_x+c)$ gives the compliance term $-b F_X^2$. The pulled-back numerator minus $H(s)$ times denominator has a first-order form expansion uniform on bounded bending sets: smooth compact transport gives bounded coefficient derivatives in the bending and geometric integrals, and the averaged derivative is operator-norm differentiable as in Stage 49. On a convergent sequence with normalized hard critical limit $W$, its change divided by $\epsilon$ tends to $p_W\cdot d-b F_X^2$.

For the upper bound transport each recovery sequence at the base site from (49.7), using the field itself for zero flux. The recoveries tend strongly to the chosen field (first fix a compact cell and margin, then exhaust and remove the margin). Conversely pull actual finite minimizers back and normalize at the base by $G=1$. Compactness and equality of limiting energies give subsequential strong convergence to a base hard critical field as in Stage 55. The base target work including penalty is bounded above by $O(\epsilon)$ by the hard trial and the form expansion. The Stage 55 comparison applies to these fields without criticality at the base: the bound on $X_n^2+x_n^2$ acquires only an additive constant since $\epsilon/r=1/\sqrt{D_r}$. Thus the base deficit divided by $\epsilon$ is at most the normal term of $a_W$ in the limit. The transformed denominator tends to one. This proves the reverse bound and (56.1), also for any convergent sequence of scaled directions. Consequently the expansion is uniform over bounded feasible scaled directions.

## 2. Global placement at sharp maxima

Suppose the hard maximizers are finitely many $s_j$, with $H_*=\max H$. Let $T_j$ be the feasible tangent cone of the rectangle there and $N_j=\{p:p\cdot d\le0\ \forall d\in T_j\}$. Assume at each such site
$$
\min_{W\in\mathcal E_j}p_W\cdot d\le-\gamma |d|\quad(d\in T_j),\qquad \gamma>0 .
$$
Then the reoptimized loss is
$$
\boxed{H_*-\max_{s\in S}\lambda_{n,c_\epsilon}(s)
=\epsilon\min_j L_j+o(\epsilon),\quad
L_j=\min_{d\in T_j}\max_{W\in\mathcal E_j}(a_W-p_W\cdot d).} \tag{56.2}
$$
The slope hypothesis gives $H(s)\le H_*-(\gamma/2)|s-s_j|$ locally by transporting hard modes and taking a converging subsequence of unit directions. Actual maximizing sites approach the hard maximizer set by compactness, continuity and the fixed-site lower trial value from (56.1), since $\lambda_{n,c_\epsilon}(s)\le H(s)+O(\epsilon)$ uniformly by bounded hard-mode energies and the positive minimum membrane compliance. Thus their distances are $O(\epsilon)$. Apply (56.1) along convergent scaled displacements. Every fixed tangent direction is realizable for small $\epsilon$ in the rectangle, giving the opposite inequality. The inner maximum is coercive by sharpness. Every cluster displacement minimizes the local problem at a site attaining the best $L_j$.

The following dual has at most three active modes:
$$
L_j=\max\left\{\sum_{i=1}^3\omega_i a_{W_i}:
W_i\in\mathcal E_j,\ \omega_i\ge0,\ \sum_i\omega_i=1,\
\sum_i\omega_i p_{W_i}\in N_j\right\}. \tag{56.3}
$$
Every such combination gives a lower bound. At a minimizing $d$ the convex hull of active slopes $p_W$ meets the normal cone to $T_j$ at $d$ by the subgradient rule for a maximum of affine functions. This normal cone is $N_j\cap d^\perp$. Carathéodory in two dimensions gives three active slopes, whose weighted loss is exactly the optimum. For an interior three-mode balance with independent slope differences, the candidate displacement solves the two linear rows $(p_i-p_1)\cdot d=a_i-a_1$ for $i=2,3$ and must satisfy the remaining envelope inequalities.

## 3. Smooth or flat optima with equal mode losses

There is another case requiring neither sharpness nor finitely many sites. Suppose at each hard maximizing site all its active modes share the same $a_W=a(s)$, including the unique-mode case. Then
$$
H_*-\max_S\lambda_{n,c_\epsilon}=\epsilon\min_{\{H=H_*\}}a(s)+o(\epsilon).
$$
To justify the reverse bound even for slowly moving sites, take finite optimal sites $s_n\to s$ along a subsequence and normalized **hard** modes there at base compliance. By transport compactness they approach a hard mode $W$ at $s$ along a further subsequence. On a fixed disk in coordinates translated to each pin the gaps converge strongly in $H^2$ and the local forcings converge in $L^2$. Stage 54 gives the moving slit limit at every shrinking scale when $\mathbf P_N(W)\ne0$. Thus the compact recovery of (49.7) works along this sequence with the limiting amplitude and direction, and the shear perturbation contributes $-bF_X(W)^2$ to the first-order stress change. For zero flux use the hard mode itself. Hence the finite value is at most $H(s_n)-\epsilon a(s)+o(\epsilon)$. Equal losses ensure independence of the hard subsequence and continuity of $a$ on the compact maximizer set. Fixed-site (56.1) gives the other bound.

These results describe leading losses and, under sharpness, the scaled optimum displacement. They do not locate the base hard sites. Nonsharp ties with unequal losses may require higher-order site variations. Zero leading loss gives no positive next coefficient.
