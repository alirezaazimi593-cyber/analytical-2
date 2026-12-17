# Stage 68 — Exact opening-cap criterion for the next coefficient at arbitrary degeneracy

[Force bounds](50_HARD_NORMAL_MODE_SELECTION.md) · [Cluster example](62_CLUSTER_OBSTRUCTION.md) · [Slope test](65_FORCE_SLOPE.md) · [Checks](../verification/liouville66_68.py)

## 1. A two-way result

Keep the physical bolt at one site, with $A_0$ bending plus the condensed axial term $(1/k_{sX}+M_x)^{-1}\ell_s^2$ and both shear rows before the free-translation reduction. Zero shear uses zero effective stiffness. Write $a(W)=g_W(s)$, $K=\{g_W\ge0\}$, $G$ geometric work, $H$ the hard-normal stress, $Q=A_0-HG$, and $\delta(n)=H-\lambda_n$.

Define the **opening-cap gain** without a normal spring:
$$
B(r)=\max\{-Q[W]:W\in K,\ G[W]\le1,\ a(W)\le r\},\qquad r\ge0 .
$$
It is nonnegative, nondecreasing, at most $H$, and $B(0)=0$. Maximizers exist: retain only $Q\le0$, which bounds bending, and use weak compactness with compact geometric work and point observation. For $r>0$ the lower semicontinuity under changing caps follows by scaling a maximizer down if necessary, and the reverse semicontinuity follows by compactness. At zero use the same compactness.

For **each finite** $c\ge0$, at every index and with arbitrary ties or degenerate modes,
$$
\boxed{n\delta(n)\to c^2\quad\Longleftrightarrow\quad B(r)=2cr+o(r)\quad(r\downarrow0).} \tag{68.1}
$$
This equivalence does not assume quadratic growth, smoothness of a contact boundary, a regular force branch or absence of shear. It does not assert existence of either limit. The cap formulation permits convex scalar feasibility tests after a finite-dimensional projection in Section 3.

The proof is related to [regular variation and convex conjugacy](https://www.ma.ic.ac.uk/~bin06/Papers/Scaling_templatised.pdf). Here $B$ need not be concave. Direct comparison is needed to recover the original cap curve, not just its concave envelope in squared opening.

## 2. Proof and general exponent

Homogeneity in $W$ and the zero field imply
$$
\delta(n)=\max_{r\ge0}\{B(r)-nr^2\}.
$$
Indeed $-Q-na^2$ maximized on the unit ball gives the same nonnegative value as on the unit sphere; each cap costs at least the penalty of its winning field, and taking a field's own opening gives the reverse bound. If $B(r)=2cr+o(r)$ the maximum is squeezed between the two elementary quadratic maxima with $c\pm\epsilon$ truncated below by zero. Large caps cannot win because $B\le H$. This proves sufficiency.

Suppose $n\delta(n)\to c^2$. For any $d>0$, set $n=d/r$. Then
$$
B(r)/r\le\delta(d/r)/r+d\quad\Longrightarrow\quad
\limsup B(r)/r\le c^2/d+d.
$$
Taking the infimum proves the upper bound including $c=0$. For $c>0$ concavity of $\lambda_n$ sandwiches the squared opening of **any** active unit mode between the two secants to $(1\pm h)n$. Multiplication by $n^2$, then $n\to\infty$ and $h\downarrow0$ give $n a(W_n)\to c$. Take $n=(c+\epsilon)/r$. Its winning opening is eventually below the cap. Hence
$$
B(r)\ge\delta(n)+n a(W_n)^2,\qquad
\liminf B(r)/r\ge2c^2/(c+\epsilon).
$$
Send $\epsilon$ to zero. This also proves selection of the actual normal force even if the hard critical manifold is not isolated.

More generally for $D>0$, $p>0$, put $q=2p/(p+1)$ and $A=(p+1)D(pD)^{-p/(p+1)}$. Then
$$
\boxed{\delta(n)\sim D n^{-p}\quad\Longleftrightarrow\quad B(r)\sim A r^q .} \tag{68.2}
$$
For the forward implication the same secants give $a(W_n)^2\sim pD n^{-p-1}$. The upper bound uses $n=(pD/r^2)^{1/(p+1)}$ in $B(r)\le\delta(n)+nr^2$. For the lower bound increase this $n$ by a factor $1+\epsilon$, making the winning opening admissible, and let $\epsilon$ decrease to zero. The reverse implication maximizes $(A\pm\epsilon)r^q-nr^2$ at $r=(q(A\pm\epsilon)/(2n))^{1/(2-q)}$. In particular Stage 55 with positive square-root coefficient $D$ gives $B(r)\sim3(D/2)^{2/3}r^{2/3}$ without any spectral gap. The case $p=1$ gives (68.1) for positive $c$.

## 3. Exact nonoscillation condition using a fixed number of coordinates

Use the cell map $C$ of Stage 33 with condensed work; $R=G-\|C\cdot\|^2$, $P=A_0-HR\ge A_0/2$. For $c>0$ introduce the set of positive radii
$$
I_c=\{r>0:\ \exists y,\ \|y\|\le1,\ \exists W\in K:
 CW=y,\ G[W]\le1,\ a(W)\le r,\ P[W]+2cr<H\|y\|^2\}.
$$
At a fixed $y$ these are convex inequalities in $(r,W)$ and one affine equality. In particular every fiber in $r$ at fixed $y$ is an interval. Their union is exactly $\{r:B(r)>2cr\}$. The dimension of $y$ is fixed from the physical inputs and does not increase as $r$ decreases. The inner field still lives in the continuum.

Here is a precise dichotomy for the bounded case. Let $L=\limsup_{r\downarrow0}B(r)/(2r)$. Then
$$
\limsup_{n\to\infty} n\delta(n)=L^2
$$
in extended units. The upper bound for finite $L$ uses the upper quadratic comparison of Section 2. For the lower bound use a sequence with $B(r)/(2r)\to L>0$ and choose $n=B(r)/(2r^2)$, so $n\delta(n)\ge[B(r)/(2r)]^2$. The zero case is immediate.

If $L<\infty$, a unique coefficient exists **if and only if** the following property holds for every rational $0<c<L$:
$$
I_c\text{ contains an interval }(0,\epsilon_c).
$$
Indeed this gives the lower limit $L$ for $B(r)/(2r)$ by rational approximation, and (68.1) gives both implications. At $L=0$ the condition is vacuous. In particular a finite number of connected components near zero for each such $I_c$ suffices, even at a flat hard minimum. If the projected feasible family is definable in an o-minimal structure this interval property holds by one-dimensional tameness. For $L=\infty$ that same property for every finite positive rational $c$ implies divergence by the lower quadratic comparison. This last assertion is sufficient only.

A finite-dimensional coordinate space alone does not give definability of its projected feasible set. An infinite union of intervals can have gaps at every scale. The Stage 62 example has this defect for intermediate thresholds by (68.1) and the two distinct cluster endpoints. There is no inference here from the polynomial trial enumeration to o-minimality of the continuum graph.

## 4. A genuinely unconditional case at any multiplicity, and the continuum obstruction

Keep the **full continuum displacements** but enforce contact at an arbitrary finite list of points including the bolt. Denote the resulting hard stress and target by $H_Z,Q_Z$ and their normalized critical set by $E_Z$. Use the actual condensed shear and the same hard point. Choose a smooth compact gap lift $U$ supported in a disk about $s$ disjoint from all other test points and inside the footprint, with $a(U)=1$. For example take a nonnegative circular bump equal to one at its center, lifted in the relative bending proportions. This adds exactly zero average slope. For every nodally feasible field $W$,
$$
V=W-a(W)U
$$
is hard feasible in this model, and every such $V$ can also be increased by any nonnegative multiple of $U$. Therefore without any growth, index, mode-count or nondegeneracy assumption,
$$
\boxed{\lim_{n\to\infty}n(H_Z-\lambda_{n,Z})
=\max_{V\in E_Z}[-Q_Z(V,U)]_+^2 .} \tag{68.3}
$$
To prove it take normalized finite winners $W_n$, with $a_n\to0$, and pass to strongly convergent subsequences as in Stage 55. The repaired $V_n$ tends to the same hard critical field $V$. Then
$$
H_Z-\lambda_{n,Z}\le -2a_n Q_Z(V_n,U)-(n+Q_Z[U])a_n^2 .
$$
Completing the square gives the upper coefficient. Conversely use the trial $V+[-Q_Z(V,U)]_+ U/n$ and expand its quotient. The result is independent of the lift since differences of lifts are reversible hard perturbations at every hard field. In the case $Q_Z(V,U)>0$ the positive part is essential.

Exactly the same proof works with arbitrary additional contact restrictions outside a fixed neighborhood of the pin, provided the two lift operations preserve those restrictions. The unrestricted continuum obstacle has no such isolated row. In fact no fixed continuous linear gap lift with value one at $s$ can repair every nonnegative field by this subtraction: a nonnegative smooth bump of value one at $s$ can have support strictly smaller than the neighborhood where the lift is positive. Its repaired gap is negative just outside that bump. Also, a lift supported in a shrinking disk of radius $l$ has Hessian norm at least a constant times $1/l$ by rescaling the clamped point estimate. Thus (68.3) cannot simply be passed through grid refinement. This distinguishes unconditional uniqueness for every finite contact grid from the requested unconditional statement for every continuum geometry.
