# 214 — Optimal density at equal thickness with no prescribed grid

[Dense patch estimates](212_SHRINKING_PATCHES.md) · [Unequal optimum and detailing notation](213_COUNT_CERTIFICATES.md)

## 1. The limiting design problem

Use precisely the setting of Section 3 of Stage 213 with **equal** thicknesses and basic pitch (overlap of footprints allowed). Retain $K=\min(n,p^{-2})$. The geometric and shear conditions are
$$
 e\to0,\quad K\to\infty,\quad K\min(\beta_X,\beta_Y)\to\infty,\quad
 \log^+(1/a)=o(K). \tag{214.1}
$$
Let $P(L)$ be the largest number of unit-separated centers in a closed square of side L. Define $\sigma=\lim_{L\to\infty}P(L)/L^2$. This constant needs no assumed packing theorem. For each fixed l, cover the large square by $\lceil L/l\rceil^2$ squares and, in the reverse direction, repeat l-square packings with unit corridors in $\lfloor L/(l+1)\rfloor^2$ blocks. These give
$$
 P(l)/(l+1)^2\le\liminf P(L)/L^2\le\limsup P(L)/L^2\le P(l)/l^2 .
$$
The difference goes to zero by the disk bound. Thus either endpoint sequence evaluates $\sigma$ by finite polynomial packing tests and a limit.

For every joint cluster triple in the extended nonnegative reals
$$
 (A,M,D)=\lim (K\alpha,\ n/K,\ 1/(Kp^2)),
$$
one has $\min(M,D)=1$. Use finite positive measures (including zero) on the closed plate with
$$
 \mathcal M(M,D)=\{\mu:\mu(\bar\Omega)\le M,\quad \mu\le\sigma D\,dx\}.
$$
An infinite bound removes its constraint, allowing atoms when D is infinite. At least one finite bound keeps total mass bounded. Define
$$
 R(A,M,D)=\max_{\mu\in\mathcal M(M,D)}
 \min_{g\ge0,\ m[g]=1}\left(A_g[g]+A\int g^2\,d\mu\right)
 \qquad (A<\infty)
$$
with Stage 212's gap forms. Set R to infinity for infinite A.

**Theorem.** Under (214.1) the optimal stress through the cap tends along each such subsequence to
$$
 \boxed{\min(\Lambda_B,R(A,M,D)).} \tag{214.2}
$$
Hence convergence to perfect bonded stress is equivalent to (214.1) and $R\ge\Lambda_B$ at every cluster triple. Necessity of (214.1) even before assuming it follows from the shear and strip tests of Stages 212–213. Equal thickness permits a finite limiting total normal stiffness. The optimization in R retains the true unilateral gap and can choose singular distributions when pitch permits them.

## 2. Why precisely these measures occur

For any layouts the measures $K^{-1}\sum_j\delta_{s_j}$ have bounded mass by the count and disk bounds. Any weak cluster point obeys the mass constraint. For finite D each open square of side l in the plane has limiting measure at most $\sigma D l^2$ by the open-set inequality for weak limits and $P(l/p)/K$. Covering by open squares gives the area domination, including zero mass on the plate boundary. The set of allowed measures is weakly compact by closedness on a compact domain and bounded mass.

Conversely fix any allowed measure. Partition the closed rectangle into finitely many small rectangles assigning interfaces to just one piece. Use an interior inset of each piece by at least $e+2a+p$ so that distinct pieces cannot conflict. For a fixed positive-area piece Q, the packing capacity divided by K has lower limit at least $\sigma D|Q|$ (infinite if D is infinite). Indeed tile the inset with blocks of side $(l+1)p$, putting a scaled l-square pattern inside each, then take the limit at fixed l and finally $l\to\infty$. Thus for fixed $0<\eta<1$ one can place $\lfloor (1-\eta)K\mu(Q)\rfloor$ points per piece eventually. These choices respect the cap with spare room, also for a measure saturating the mass bound. Refining the partitions and decreasing $\eta$ sufficiently slowly realizes weak convergence by uniform continuity of test functions. Boundary atoms are approached from the interior.

## 3. A vanishing fraction of the sites can enforce the entire shear limit

Choose integers $m\to\infty$ with
$$
 1+\log^+(1/a)+1/\min(\beta_X,\beta_Y)=o(m^2),\qquad m^2=o(K).
$$
Use reciprocal zero for hard weights. Such a choice follows by rounding the square root of a geometric mean of the left expression and K. Reserve $m^2$ slots in the preceding construction (for each fixed $\eta$ this is eventually possible). Place the inset grid of Stage 213. Delete every earlier center at distance less than p from a grid point. At most nine centers are lost per grid point by comparing disjoint radius $p/2$ disks with a radius $3p/2$ disk. Insert the grid. Both changes have vanishing normalized mass, so the limiting measure is unchanged. A diagonal choice of partition and slack preserves all claims.

In the common sector the grid alone forces vanishing slip by Section 3 of Stage 213, which uses only the shear totals in this sector. The common stress is squeezed between that grid stress and the bonded stress. This is why no unknown shear term appears in R despite both shear components being essential.

## 4. Passing to the limit and evaluating the density optimum

For finite A the gap minimum varies continuously under joint convergence of bounded coefficients and weak convergence of bounded positive measures. A fixed trial proves the upper bound and gives uniform energy control of minimizers. A subsequence converges uniformly in gap, strongly in first derivatives and weakly in bending, proving the lower bound. Thus R is attained. Apply this argument to optimal arrays for the upper bound and the construction for a maximizing measure for the lower bound. Use the exact sector minimum of Stage 202. For infinite A use the full grid of Stage 213, which then enforces the gap as well. This proves (214.2).

For an ordered scalar evaluation at finite A take finer rectangular partitions and optimize nonnegative piece masses with total at most M and individual upper bounds $\sigma D|Q|$ when finite. Spread each mass uniformly on its piece. These classes approximate every allowed measure weakly by assigning its actual masses. For a nested refining family the optimal values increase to R by continuity. At fixed partition replace the gap minimum by the first d normalized nonnegative polynomial gap trials from a dense sequence (Stage 168, no pins). Maximize the minimum of their affine functions of the masses by linear programming. Let d increase **first**. The decreasing continuous minima converge uniformly on the compact mass polytope by continuity of the limit. Thus the result uses two ordered limits of finite linear programs, with no unknown density or mode as an input. Threshold equality is included. For variable A the same construction evaluates the least total scale by taking the infimum of nonnegative rational scales reaching target, with empty infimum infinity. Continuity follows by the preceding compactness argument.
