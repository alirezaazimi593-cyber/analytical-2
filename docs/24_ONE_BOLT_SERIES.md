# Stage 24 — Explicit series for one-bolt locations, loads and contact fields

[Stage 23](23_ONE_BOLT_COMMON_POLE.md) · [Density lemma](05_ONE_CONNECTOR_PLACEMENT.md) · [Model](04_ONE_CONNECTOR_SHEAR.md)

## 1. What the formulas evaluate

The formulas below assign a stress to any closed site rectangle, recover a particular maximizing point by two scalar perturbations, preserve all other maximizing points, and recover the critical fields for the reference. They do not require supplying a trial contact boundary, a root of a secular equation or an unknown optimal coordinate. They use **infinite series**. Their finite partial sums and the inner finite contact formulas in Stage 23 are algebraic. A finite closed form for the general optimum remains unproved. The envelope construction is mainly a representation theorem; its full enumeration is expensive.

Use Stage 23 notation and supports. Let $S$ be the full clearance rectangle, $B_0\subset S$ any nonempty closed rectangle, including a line or point. Use normalized site coordinates $\xi,\zeta\in[0,1]$ obtained by affine rescaling of $S$. To pick the positive transverse representative one may instead start with $y\ge0$ by reflection. The compactness and density arguments use the actual full fields and the finite patch. The value formulas work independently of the number of free negative modes. The reconstruction in Section 5 uses the reference spectral bound.

## 2. A concrete list of quotient polynomials

Let $X,Y$ be physical plate coordinates, $d(X)=X(L-X)$, and $s=(x,y)$. Enumerate

$$
 w_2=d\,p,\quad w_1=w_2+g,\qquad
 g=d\,p_+\begin{cases}
 1 & k_n<\infty,\\
 (X-x)^2+(Y-y)^2 & k_n=\infty .
 \end{cases}
$$

Use ordinary rational polynomials $p$ and tensor Bernstein polynomials $p_+$ with nonnegative rational coefficients on the rescaled plate. Skip simultaneous zero. Include polynomial membrane fields whose axial components have factor $X$; transverse components are unrestricted. For example list all degrees, absolute numerators and positive denominators bounded by $j$ at pass $j=1,2,\ldots$, in lexicographic order, removing repeats. Use compatible fixed units. Start with the common trial $w_1=w_2=d$ with membrane corrections as follows.

* Cancel the transverse average by a constant relative transverse shift.
* For hard axial shear let $s_x^0$ be the current average axial slip including both bending and membrane parts. Add $-Xs_x^0/x$ to the first axial displacement. The patch average of $X$ is $x>0$. This preserves the hinge condition and enforces the hard shear exactly. Finite axial springs use the actual slip penalty with no hard correction.

For each trial integrate the full bending, membrane and finite connector work and divide by geometric work. Write $q_i=N_i/D_i$, clearing $x^2$ when needed. These are polynomials in the site in numerator and denominator, $N_i\ge0$, $D_i>0$ throughout $S$. No condensed compliance function is an input. For example the patch average of $X^p$ is

$$\frac{(x+h_x)^{p+1}-(x-h_x)^{p+1}}{2h_x(p+1)}.$$

The corresponding $Y$ factor multiplies it. Plate integrals are ordinary endpoint powers. Any identically zero bending trial has already been excluded, and the moving hard factor cannot annihilate a nonzero polynomial on the plate.

The Stage 5 positive-gap approximation, including the logarithmic cutoff at a hard pin, gives bending density. The unconstrained common field follows by odd smoothing at the ends, division by $d$ and polynomial approximation. For membrane fields use odd smoothing at the axial Dirichlet edge for the axial component, free extension at the other edges, then divide the smooth axial field by $X$ before polynomial approximation. The slip corrections are continuous at a fixed site and reproduce the hard constraints in the limit. Thus $\inf_i q_i(s)=\lambda(s)$. Continuity of $\lambda$ follows also by moving-site compactness for the lower limit and these continuous trials for the upper limit. In the compactness argument fix the arbitrary common transverse translation and cancel the relative transverse average; Korn's inequality then controls the membrane representatives, and moving averages are continuous under strong first-derivative convergence of bending fields and strong membrane displacement convergence.

## 3. Stress without a spectral root

For any **nonnegative affine** penalty $p(s)$ to be added to the stress, replace $N_i$ by $N_i+pD_i$. At level $j=0,1,\ldots$ divide each nondegenerate axis of $B_0$ into $2^j$ equal parts. On each closed cell $B$ form Bernstein coefficient arrays on the local unit square. Explicitly, if the locally rescaled polynomial is $\sum a_{kl}u^kv^l$ of bidegree $(n,m)$, its coefficient at $(i,h)$ is

$$
\mathcal B_{ih}=\sum_{k\le i,l\le h} a_{kl}
\frac{\binom ik\binom hl}{\binom nk\binom ml}.
$$

Zero-width coordinates may be substituted as constants. Put

$$
U_j(B_0,p)=\max_{B}\ \min_{1\le i\le j+1}
\frac{\max\mathcal B_B(N_i+pD_i)}{\min\mathcal B_B(D_i)} .
$$

Omit a quotient if the denominator coefficient minimum is nonpositive. The initial common trial has constant positive denominator or a positive multiple of $x^2$ with strictly positive Bernstein coefficients on the permitted interval. All extrema here are over finite lists and can be evaluated by pairwise $(a+b\pm |a-b|)/2$. The exact answer is

$$
\boxed{F(B_0,p)=U_0-\sum_{j=0}^{\infty}(U_j-U_{j+1})
=\max_{s\in B_0}[\lambda(s)+p(s)].}\tag{R1}
$$

**Proof.** Bernstein subdivision takes convex combinations. Positive denominator lower bounds persist and the ratios cannot increase under subdivision since the polynomials are nonnegative on the cell. Adding trials also decreases the bound. Every $U_j$ bounds the desired maximum from above. For any fixed first $m$ trials the coefficient hulls converge uniformly on shrinking cells to the local values by the displayed finite transform, and the denominators are bounded away from zero. The limiting upper bound is at most the maximum of the first-$m$ lower envelope. Those envelopes decrease uniformly to continuous $\lambda$ by compactness and monotonicity (Dini). Taking $m$ large proves R1. The series is absolutely convergent since the decrements are nonnegative. It does not provide a uniform computable tail from the last decrement.

Consequently $F(S,0)$ is the optimal stress and $F(\{s\},0)$ is the stress at any site. The same formula applies at zero, finite and hard stiffness. In the reference strong regime one may use the restricted box $[195,388]\times[0,61]$ to recover positive-side optima. The qualification on the stiffness range in Q1 is essential.

## 4. Actual coordinates and ties

For $u=\xi$ or $\zeta$, put $\rho_j=\rho_0 2^{-j}$ for any fixed positive stress $\rho_0$, and define

$$
b_j(B_0,u)=1-\frac{F(B_0,\rho_j(1-u))-F(B_0,0)}{\rho_j},
\qquad
\boxed{L(B_0,u)=b_0-\sum_{j\ge0}(b_j-b_{j+1}).}\tag{R2}
$$

Then $L$ is the **smallest** $u$ among exact maximizing sites on the box. To see this, $b_j$ equals the minimum of $u(s)+[F(B_0,0)-\lambda(s)]/\rho_j$. It is nondecreasing and bounded above by the smallest maximizing coordinate. Compactness gives a cluster point of minimizing sites. Their stress deficits are at most $\rho_j$, hence each cluster point maximizes and the limit is at least that smallest coordinate. This proves equality and absolute convergence. The order of evaluation matters: the inner sums in R1 are taken first. Arbitrary simultaneous truncations can amplify stress errors by $1/\rho_j$.

In normalized coordinates one exact lexicographic selection is

$$
\boxed{\xi_*=L(S,\xi),\qquad
\zeta_*=L(S\cap\{\xi=\xi_*\},\zeta).}\tag{R3}
$$

Undo the affine scaling. In the positive half of the reference strong box with normalization local to that box, the formula reads $x_*=195+193\xi_*$, $y_*=61\zeta_*$. The second selection must use the first coordinate's slice; independently minimizing both coordinates on the original box can give an impossible pair. Use $1-u$ for the opposite extreme. Entire optimizer set:

$$
\boxed{\mathcal S_*=\bigcap_{j\ge0}\ \bigcup_{B\ {\rm level}\ j:\ F(B,0)=F(S,0)} B.}\tag{R4}
$$

Each retained box contains an optimizer by compactness. Conversely the diameter tends to zero, proving the intersection claim. This is an exact equality of real values, not a floating-point equality test. A singleton occurs exactly if the widths from R2 in both coordinates vanish. For the zero-bolt limit R2 returns the lower-left corner and R4 returns the whole rectangle.

**Weak first jump.** The same slope selection works for the Stage 20 limiting jump set by using objective $-\mathcal B(x)$ from H3 on $[21,39.75]$ mm with $y=70$. For this analytic function use maxima of its values plus the affine penalty on the nested dyadic grids, starting with both endpoints, and **add** the successive nonnegative increments to the starting maximum. Continuity proves convergence and boundedness gives absolute convergence. This avoids finding all stationary roots, but does not certify their count. The coefficient uses the regular Green kernels and membrane compliance of H3. This limiting problem must not be substituted for an actual finite-small stiffness pair.

## 5. Contact fields, including at the common stress

At the exact site stress $\lambda>\lambda_1$, Q1 and monotonicity give $\lambda<\sigma_{\rm next}$ for the entire reference. For each sign take the trial list of Section 2, retaining fields with $\epsilon G(e,W)>0$. Scale **all** components by $1/|G(e,W)|$ and write $E_i$ for full target work at $\lambda$ on that normalized trial. Start each list with a suitably signed common field. Set $m_i=\min_{k\le i} E_k$ and let $Z_i$ be the earliest field attaining it. With arbitrary rigid translations fixed as in Section 2,

$$
m_\infty=m_1-\sum_{i\ge1}(m_i-m_{i+1}),\qquad
Z_\infty=Z_1+\sum_{i\ge1}(Z_{i+1}-Z_i).\tag{R5}
$$

The energy sum is absolutely convergent. The field series converges strongly in bending and membrane energy, with no assertion of absolute summability of the field increments. Indeed the feasible section is convex, the free bending work is coercive on differences, and membrane strain controls its quotient. At its unique minimizer, the first variation toward any feasible trial is nonnegative. Hence $E(Z_i)-m_\infty$ bounds the squared error in these norms from above with the coercivity factor. Density survives scaling because the required carrier is nonzero. The gap converges uniformly by the two-dimensional Sobolev embedding. Precisely the signs with $m_\infty=0$ give the critical rays. At the first free stress use the free carrier directly. For the reference at or below $C$ only the positive sign is needed by Stage 23.

The contact set for each ray is the zero set of the limit gap; equivalently, inside the plate it is the intersection over integers $j\ge1$ of the union over $N$ of the intersections over $i\ge N$ of $\{g_{Z_i}\le1/j\}$. This uses the limiting displacement and never treats the zeros of one trial as the actual contact boundary. At a hard normal pin, isolation is equivalent to strictly positive minimum gap on each closed annulus with rational positive radii inside some sufficiently small disk. Stage 7 relates isolation to the finite-reaction question under its local hypotheses. This criterion does not establish a uniform topology or pin isolation for the reference.

For Q2 at fixed $C$, normalize the trial bending fields by $a>0$, subtract their common component, and retain their higher parts $h_i$. Evaluate $A[h_i]+N(h_i)+2f\ell(h_i)$ and use the running-minimum series of R5, adding $P-C$. Subtracting the common component leaves all gap restrictions intact. The same density and strict convexity prove the result. Here evaluate $M_x$ independently, for instance by the ascending running maximum of $2F(U)-m[U]$ over dense polynomial membrane fields, where $F$ is the unit relative axial average. Completing the square gives the compliance and the increments form a nonnegative summable series starting from zero.

## 6. Scope of the checks

Run **python verification/series24.py** with assertions enabled. It tests the exact rational cell calculation on four boxes including a line and a point, a quotient with an initially negative denominator coefficient despite a positive polynomial, two separated tied maximizers and eight tilted slopes. It does not numerically sum the full plate series. The strong-reference interval computations are in Stage 23. The results here remove unknown optimizations from the value series but have nested limits. Exact elementary coordinates, an evaluated reference free boundary, and a finite closed classification of the weak transition remain unresolved.
