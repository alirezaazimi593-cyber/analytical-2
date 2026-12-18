# Stage 160 — One stiffness-independent set for joint force selection and both inverse limits

[Polynomial fields](115_ANALYTICAL_SOLUTION.md) · [Contact and reactions](116_FIELD_AND_CONTACT.md) · [Earlier force bounds](130_FORCE_ENVELOPE.md)

Use arbitrary admissible dimensions, thicknesses, interior bolt and footprint of the original plates. This section needs neither the local singularity classification nor a positive hard reaction. Use $G=1$, $a=g(s)$, $b=\ell_s$ (signed), $d=H-A_b$ where $A_b$ here denotes bending energy. The effective shear is $k=(M_x+1/k_{sX})^{-1}$, with endpoints $0,1/M_x$. Freeze the baseline $H$ at the selected shear. All forces are modal.

## 1. Three scalar coordinates, with signs retained

Choose any finite cap $T>H$. Form the compact set
$$
\mathcal B=\{(a,b,d): W\in K,\ G[W]=1,\ A_b[W]\le T,\
 a=g_W(s),\ b=\ell_s(W),\ H-T\le d\le H-A_b[W]\}.
$$
Weak compactness follows from coercivity, compactness for $G$, weak continuity of the two linear observations and lower semicontinuity of bending energy. One direct construction takes the normalized bending polynomials of Stage 115 **without a pin**, rational coefficients in its feasible parameterization, the vertical segments above, and closure. To avoid a threshold equality use caps $T+1/j$ throughout each closure and intersect over $j$. Density supplies inclusion of every trial even at the cap, and the preceding compactness proves the converse. The resulting set is independent of normal stiffness. Changing effective shear to $k'$ is also possible wherever the new minimum stays below $T$.

At the chosen shear define $q=d-kb^2$ and $\delta(n)=H-\lambda_n$. Then
$$
\delta(n)=\max_{\mathcal B}(q-na^2),\quad
\boxed{\mathcal F(n)=\{(na,kb,0):(a,b,d)\in\mathcal B,\ q-na^2=\delta(n)\}.} \tag{160.1}
$$
Indeed a hard winner guarantees a nonnegative score, all omitted fields have negative score, and slack in $d$ cannot win. These are **all simultaneous** $(F_N,F_X,F_Y)$, with no Cartesian product of independent extrema. At hard axial shear the axial slip is zero and force is $b/M_x$. At zero shear the force is zero. The transverse row minimizes by free translation even at hard transverse shear. For hard normal use the cutoff in Stage 116, since taking a limit of spring forces can select only part of the hard set or include excess pressure.

Here is a formula for all joint clusters without taking limits of maximizing eigenspaces. Write $u=a^2$. Retain points of $\mathcal B$ with maximal $q$ at that $u$. Compute
$$
l=\max(0,\sup_{u'>u}(q'-q)/(u'-u)),\qquad
r=\inf_{u'<u}(q-q')/(u-u')
$$
over all points of $\mathcal B$, with empty bounds $-\infty,+\infty$ before clipping. For each integer $j\ge1$ take the union over retained points of
$$
\{(ta,kb,0,\ t(q-tu)): \max(j,l)\le t\le r,\quad t<\infty\}.
$$
Intersect the closures of these unions over $j$, allowing $+\infty$ for force magnitude and scaled deficit. This gives exactly the joint cluster set of $(F_N,F_X,F_Y,c)$, $c=n\delta(n)$. Indeed comparison with every point is exactly the indicated interval. Diagonal approximation proves sufficiency even at infinity using the compactifying coordinate $v/(1+v)$ for nonnegative entries. This construction keeps gaps at mode switches that taking a convex hull of **forces** could fill incorrectly.

## 2. A single scalar germ for existence, including infinity

Project to $(u,q)$, take the closed convex hull and allow downward slack and rightward slack (increase $u$). Write $B(u)$ for its upper boundary for $u\ge0$. Equivalently use convex mixtures of at most three original points with mean squared opening at most $u$ and maximize mean $q$. The finite mixture bound follows by eliminating affine dependence of four points in the plane. Compactness gives attainment. $B$ is nondecreasing, bounded, concave, $B(0)=0$, continuous at zero by compactness. Convexification preserves all support **values** in (160.1). Therefore
$$
\delta(n)=\sup_{u\ge0}(B(u)-nu),\qquad B(u)=\inf_{n\ge0}(\delta(n)+nu).
$$
For $u>0$ use a nonnegative supporting slope and at zero take $n\to\infty$. Define $R(u)=B(u)/(2\sqrt u)$. In extended nonnegative values,
$$
\boxed{C_-=\liminf_{u\downarrow0}R(u)^2,\quad C_+=\limsup_{u\downarrow0}R(u)^2,\qquad
c(n)\to C\ \Longleftrightarrow\ R(u)\to\sqrt C.} \tag{160.2}
$$
For the upper endpoint, a bound $R\le b$ near zero gives $c(n)\le b^2$ eventually by maximizing $2b\sqrt u-nu$ and boundedness away from zero. Conversely at $n=B(u)/(2u)$ the support gives $c(n)\ge R(u)^2$, and $n\to\infty$ along any sequence with $R$ bounded away from zero. For the lower endpoint, $R\ge b>0$ near zero gives $c(n)\ge b^2$ by $u=b^2/n^2$, proving one inequality.

For the reverse inequality, if $B(u)/u$ is bounded near zero, concavity bounds it globally and gives exact saturation for all sufficiently large $n$. Both lower limits are zero. Otherwise $B(u)/u\to\infty$ by concavity. At each $u>0$ choose any supporting slope $n_u$. Necessarily $n_u\to\infty$ as $u\downarrow0$, since a bounded subsequence of supporting lines would limit to a finite linear majorant through the origin. At these stiffnesses there is an exact identity
$$
c(n_u)=n_u(B(u)-n_u u)
=R(u)^2-\big(R(u)-n_u\sqrt u\big)^2.
$$
Thus along a sequence realizing the lower limit of $R^2$ the scaled deficit is no greater. This proves (160.2), even for infinite endpoints. No mixture in the convex hull has to be an actual mode for this argument.

There is a force consequence. If $C_-<\infty$ and $B(u)/u\to\infty$, at **every** such minimizing sequence $u_i$ all supporting slopes obey $n_{u_i}\sqrt{u_i}\to\sqrt{C_-}$. At a point of the boundary generated by a single actual trial with squared opening $u_i$, this is its force at that slope. On a straight segment the value may instead be the root mean square of forces at a tie, since the two endpoint trials are active at the same slope and their mean squared opening with the interpolation weights is $u_i$. Indeed a maximizing mixture must use only active points by equality of the support values, and positive slope rules out slack in $u$. This explains why (160.1) retains the original signed observations.

## 3. Exact force extrema from hard profile data

For $t>1$ define
$$
S_t(n)=\frac{c(n)-c(tn)/t}{t-1}.
$$
Let $N_-,N_+$ denote liminf and limsup of the actual normal forces at infinity allowing **all** winners. For either sign, using superscripts for liminf and limsup respectively,
$$
\boxed{N_\pm^2/t^2\le \lim_{\!n\to\infty}^{\pm} S_t(n)\le N_\pm^2.} \tag{160.3}
$$
Indeed comparison of the two winning fields gives $N(tn)^2/t^2\le S_t(n)\le N(n)^2$ for every pair. Take the indicated limits, using that multiplication by $t$ covers the whole tail and allowing arbitrary choices at ties. Sending $t\downarrow1$ recovers the exact extrema. Thus the absolute $o(1)$ formula of [Stage 159](159_HARD_PROFILE.md) can be substituted for both $c$ values **before** this last limit. This computes both force extrema from displaced hard data under its hypotheses without differentiating an asymptotic error.

## 4. Second epi-derivative of the inverse opening cost

Use the second difference quotient framework of [Twice epi-differentiability of extended-real-valued functions](https://arxiv.org/abs/1911.05236). We prove the specialization here without assuming any composite-function regularity theorem for plate contact.

Let $J(q)=\min\{u\ge0:B(u)\ge q\}$, with empty value $+\infty$. It is convex, nondecreasing and zero on the negative half-line. Thus zero is a subgradient at zero. For $\tau\downarrow0$ consider
$$
E_\tau(z)=2J(\tau z)/\tau^2 .
$$
Then the lower second subderivative at direction $1$ equals $1/(2C_+)$. The ordinary upper limit of $E_\tau(1)$ is $1/(2C_-)$ by the second endpoint in (160.2) and inversion. Moreover
$$
\boxed{J\text{ is twice epi-differentiable at }(0,0)
\iff C_-=C_+.} \tag{160.4}
$$
The epi-limit when it exists is zero for $z\le0$ and $z^2/(2C_+)$ for $z>0$, with reciprocal endpoints interchanged.

Indeed if $B$ vanishes identically the assertion is immediate. Otherwise concavity gives strict increase until the maximum is reached (a flat segment would persist forever), hence $J$ and $B$ invert each other near zero on the positive side. At $q=B(u)$ one has $2J(q)/q^2=1/(2R(u)^2)$. This proves the lower subderivative assertion also for moving directions $z\to1$ by extracting the factor $z^2$. For general positive $z$ the lower epi-limit scales by $z^2$. If (160.2) gives convergence, every moving positive direction gives that limit, and at zero nonnegativity and the constant recovery sequence suffice. Conversely suppose epi-convergence holds. Along any $\tau_i\downarrow0$ take recovery directions tending to $1+\epsilon$. By monotonicity the limsup at the fixed direction 1 is at most $(1+\epsilon)^2/(2C_+)$. When this bound is infinite the lower limit itself is infinite. Otherwise send $\epsilon$ to zero. Thus the ordinary ratio converges, proving (160.4) by inversion.

These are exact analytical representations for the model. Convexity alone cannot supply the missing recovery property at every plate geometry. No claim of historical priority for applying epi-differentiation is required.

## 5. Check on a boundary with oscillating ratios

As a scalar test only, join $(a_i^2,2a_i)$ with $a_i=\rho^i$, $0<\rho<1$, $i=0,1,\ldots$, include the origin and extend constantly above $u=1$. Consecutive slopes are $2/(a_i+a_{i+1})$, so the boundary is concave. On each segment $R^2=1$ at both ends and its minimum is $4\rho/(1+\rho)^2$ at $u=a_i a_{i+1}$ by differentiating the squared affine numerator divided by $4u$. Thus the endpoints in (160.2) differ. With just the vertices as original observations, the two forces at that supporting slope are $2/(1+\rho)$ and $2\rho/(1+\rho)$. Their individual squares differ from the lower endpoint. This example tests the distinction between support and selection. It is not a realization by plates.
