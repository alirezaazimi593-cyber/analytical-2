# 219 — Optimal normal distribution on partial overlaps of arbitrary shape

[Supported model](210_GENERAL_DOMAIN.md) · [Packing constant](214_EQUAL_OPTIMAL_DENSITY.md) · [Uniform tests](218_GENERAL_BOND_TEST.md)

## 1. Limit theorem

Use fixed consistent nondimensional units, the supported domains and elastic work A of Stage 210 and any bounded open overlap O with boundary of area zero. Holes, disconnected overlap regions, unequal thicknesses and different isotropic materials are allowed. No sector separation is assumed. For each design index take identical hardware, cap n, minimum center distance p, and set $K=\min(n,p^{-2})$. Require centers at distance at least e from the complement of O and footprints interior. Assume e and enclosing patch radius a tend to zero, patch area at least $c a^2$, patch overlap allowed, and
$$
 K\to\infty,\qquad \log^+(1/a)=o(K),\qquad
 K\min(\beta_X,\beta_Y)\to\infty .
$$
Weights use the same normalization as A. Call the best stress through the cap V. On any subsequence with
$$
 (K\alpha,n/K,1/(Kp^2))\longrightarrow (b,M,D)
$$
in the extended nonnegative reals define $\mathcal M=\{\mu\ge0\text{ on }\bar O:\mu(\bar O)\le M,\ \mu\le\sigma D\,dx\}$, dropping infinite bounds. Use the square packing constant of Stage 214. Put
$$
 \mathcal S=\{G=1,\quad g\ge0,\quad S_X=S_Y=0\text{ a.e. on }O\}
$$
with the one relative constant restored. At finite b the exact limit is
$$
 \boxed{\lim V=\max_{\mu\in\mathcal M}\min_{W\in\mathcal S}
 \left\{A[W]+b\int_{\bar O}g_W^2\,d\mu\right\}.} \tag{219.1}
$$
At infinite b it is $\lambda_b$ of Stage 218, hereafter written H to avoid confusion with b. This replaces the equal-plate sector formula by a constrained two-plate problem which retains coupling across the entire unconnected portions. The formula applies to all joint cluster triples individually. The full sequence reaches H exactly when every resulting limit does.

## 2. Geometric realization

The normalized empirical measures $K^{-1}\sum_j\delta_{s_j}$ have bounded mass by disk packing in a bounding box and the cap. Any weak limit is in $\mathcal M$ by the open-square test of Stage 214, applied in the entire plane. Conversely fix $\mu\in\mathcal M$. For finite D use a fine square partition of a surrounding box. In each piece Q use only its open intersection with O. Its area accounts for the full available mass bound because partition lines and $\partial O$ have measure zero. Approximate this intersection from inside by finitely many disjoint closed squares with positive mutual distances, losing arbitrarily little area (take a fine inner grid and shrink the retained squares). Their capacities divided by K have combined lower limit at least $\sigma D|Q\cap O|$ up to arbitrarily small error by the square limit. Thus for any fixed slack $0<\eta<1$ there is room for $\lfloor(1-\eta)K\mu(Q)\rfloor$ centers eventually. The compact inner squares automatically meet the diminishing clearances and footprint margins.

When D is infinite, M is one. Partition into small Borel pieces on $\bar O$, including any boundary atoms. For every piece of positive mass choose a distinct interior point arbitrarily close to the piece, then a small closed square about that point within O, with all such squares disjoint. Each has divergent normalized capacity. The same rounded masses fit. In both cases let the piece size and slack tend slowly to zero by diagonal selection. Uniform continuity on $\bar O$ proves weak recovery. There is room for any predetermined $o(K)$ additional sites by taking the slack to zero sufficiently slowly.

## 3. Enforcing shear compatibility on the whole overlap

Choose $l\to\infty$ so that $l^2=o(K)$ and $1+\log^+(1/a)+1/\min(\beta_X,\beta_Y)=o(l^2)$. Insert square-grid centers of step $h=1/l$ at distance greater than $e+2a+2h$ from the complement, deleting earlier points closer than p to an inserted center. The grid itself is admissible because $lp\to0$. The inserted and deleted populations are $O(l^2)$ by the bounding box and the nine-point disk argument of Stage 214. Every compact interior subset of O is eventually covered by the retained grid cells. The normalized measure is unchanged in the limit.

For bounded-energy normalized winners each sampled squared slip component integrated over grid cells is at most $Ch^2/\beta_i$. For $a\le h$ use the annulus proof of (212.4) and for $a>h$ the translated averaging proof of Stage 213. Both apply by extending the gauged fields from their own domains, subtracting the otherwise unknown relative constant in differences. The error tends to zero since $h^2(1+\log^+(h/a))\to0$ and $a\to0$. On one fixed interior disk this controls the relative constant. Hence weak limits satisfy S zero throughout O, using an exhaustion by compact subsets. This argument does not require any extension operator on O.

At infinite b choose $l^2$ additionally much larger than $1/\alpha$, possible since $K\alpha\to\infty$. The grid alone now forces g zero on every compact interior set by uniform convergence, giving perfect bonding. Hard rows use the same proof with zero sample errors.

## 4. Proof of the limiting value and evaluation

At finite b, testing any optimal sequence against each fixed field in $\mathcal S$ eliminates shear work exactly. Uniform continuity of g on the closure and weak convergence of measures give the upper bound in (219.1) after extraction. For the constructed arrays, normalized winners have bounded work by a bonded trial. The grid enforces the shear constraints in the limit. Compact slope convergence preserves G and uniform gap convergence passes the normal work. Weak lower semicontinuity gives the reverse inequality. The inner minimum is continuous in the measure and finite b by the same argument and fixed trials. Thus a maximizing measure exists. At infinite b use Section 3 and the bonded upper bound.

For a scalar evaluation at finite D use nested partitions with masses capped at $\sigma D |O\cap Q|$ spread uniformly over those intersections, omitting zero-area pieces. At infinite D place masses on nested finite point sets dense in $\bar O$. Use the total mass cap when finite. Both classes approximate all allowed measures weakly. At fixed partition use the first d members of a dense normalized feasible sequence in $\mathcal S$, minimize over them, and maximize the resulting minimum of affine functions of masses by linear programming. Take d to infinity first. Uniform convergence on the compact mass polytope follows from monotone continuous convergence to the continuous inner minimum. Then refine the partition. To construct the dense sequence project a countable dense subset of the gauged elastic space onto the closed cone with the gap sign and zero slips, using increasing dense point constraints and slip moments as in Stage 210. Restore the constant by the transverse mean. Normalize each positive-G projection. Nonexpansiveness and continuity of normalization near $G=1$ prove density. This gives ordered analytical limits, including the case of a nonunique minimizing mode.

## 5. A precise threshold with no assumption on reactions

For fixed M,D define
$$
 b_*=\min_{\mu\in\mathcal M}\sup_{W\in\mathcal S}
 \frac{[H-A[W]]_+}{\int g_W^2\,d\mu}.
$$
Take zero for $0/0$ and infinity for a positive numerator over zero. The quotient is lower semicontinuous in the measure with these conventions, so the extended minimum is attained. For finite b, (219.1) equals H exactly for $b\ge b_*$. This includes a zero threshold, finite positive thresholds and an infinite threshold. A nonzero reversible normal first variation at a bonded mode forces $b_*=\infty$ as proved in [Stage 220](220_COMPONENT_TESTS.md). Otherwise the full threshold still applies.
