# 242 — Coordinates, count and independent purchases from one scalar transform

[Uniform geometry estimate](241_UNIFORM_TRANSPORT.md) · [Trial fields](210_GENERAL_DOMAIN.md) · [Budget at fixed sites](228_ADAPTIVE_BUDGET.md)

## 1. What data identify the optimum?

Specify the supported overlap, material, load, positive center and footprint clearances, minimum pitch p and any closed exclusions. State whether the objective is largest first stress at given cost, least cost at given stress, or least count at given stress and cost. The three answers can differ. Use fixed physical units or normalize positions by a positive reference length and stresses by a positive reference stress. Keep the same convention throughout. An unspecified distance or target remains a parameter.

All centers lie in a bounded set D. The integer cap $\lfloor |D+B_{p/2}|/(\pi p^2/4)\rfloor$ with D taken compact follows from disjoint open disks. Here + means Minkowski sum. A containing rectangle also works. Include zero bolts and omit impossible counts. Attach fixed hardware or independent finite stiffnesses $k_{iN},k_{iX},k_{iY}$ at each count. For the purchase problem choose continuous nonnegative cost C, for example
$$
 C=c_0 n+\sum_{i,\alpha}c_{i\alpha} k_{i\alpha},\qquad c_{i\alpha}>0 .
$$
A fee or positive minimum purchase is optional. Empty seats with zero purchases must not be reported as active hardware. For literal installed counts prescribe minimum hardware or select the smallest count at a tie under removal-closed detailing. Catalogue choices, coupled purchases, and prescribed rigid rows can be included as closed components. Take a compact design set X by bounded cost, prescribed boxes or compactified stiffnesses when cost is continuous there. For fixed labels use the compact ordered tuples, without a discontinuous sorting convention at coincident abscissas. Embed the finite disjoint union into a fixed Euclidean space using count, padded positions, types and stiffness coordinates (use $k/(1+k)$ in fixed units for infinity). Set $V(x)=\lambda(P,k)$ by [Stage 210](210_GENERAL_DOMAIN.md). It is continuous by Stage 241.

## 2. Scalar transform and all ties

Choose any probability $\mu$ of full support on X. One explicit choice is a sum of equal masses on each finite $2^{-j}$-net, giving the j-th net total mass $2^{-j}$ for $j\ge1$. Nets can be constructed using all intersecting dyadic boxes and choosing a point of the feasible set in each closed box, including isolated designs. Only geometric feasibility and purchase constraints enter the choice. For continuous f define
$$
 \mathcal L_X(f)=\lim_{\beta\to\infty}
 \beta^{-1}\log\int_X\exp(\beta f(x))\,d\mu(x).
$$
The result equals $\max_X f$. The upper inequality uses total mass one. Every neighborhood with $f>\max f-\epsilon$ has positive mass, giving the reverse after taking the limit. This application of the Laplace principle was motivated by [Tibshirani, Fung, Heaton and Osher](https://arxiv.org/abs/2406.02003). The proof here handles thin and isolated feasible strata explicitly.

Let $M=\mathcal L_X(V)$, $O=\{x:V(x)=M\}$. For any ambient query y the exact squared distance to **all** optimal designs is
$$
 \boxed{\operatorname{dist}(y,O)^2=
 \lim_{a\to\infty}\{aM-\mathcal L_X(aV-|x-y|^2)\}.} \tag{242.1}
$$
Indeed the right side before the limit minimizes $a(M-V)+|x-y|^2$. It is increasing, bounded by the squared distance, and minimizers have all accumulation points in O. This proves equality. Its zero set gives all optima including disconnected ties. Do not replace it by the mean coordinates of tied configurations.

## 3. A single full tuple without a location maximization

Let $q_1,\ldots,q_m$ be continuous ordered priorities on X, ending with all embedding coordinates so the full list separates designs. For example use first count, then total cost, then the complete coordinate vector, then individual purchases. Recursively set
$$
 D_j(x)=M-V(x)+\sum_{i<j}(q_i(x)-z_i)^2,\qquad
 \boxed{z_j=-\lim_{a\to\infty}\mathcal L_X(-aD_j-q_j).} \tag{242.2}
$$
For $j=1$ use the empty sum. The same compactness proof gives the least $q_j$ on the common zero set of the previous errors. Induction gives nested nonempty compact sets ending in one design. In particular the position entries of z are exact parameter-dependent coordinates, using sums, continuum work evaluations and ordered scalar limits. There is no averaging of incompatible layouts. The priority order selects a representative only. It does not imply mechanical uniqueness. Use each inner Laplace limit before increasing a and use exact earlier priorities in later limits.

At target $\tau$ first check $M\ge\tau$. Replace $M-V$ in (242.2) by $[\tau-V]_+^2$ to select among **all** feasible designs meeting the target. Put count first to obtain the minimum number, or cost first for the cheapest design. For the continuous benchmark take $\tau=(1-\epsilon)H_{\mathrm{bond}}$ with specified tolerance and the bonded stress of Stage 218. If the feasible family is empty report infeasibility, even if the request is exact equality to a continuous joint. For a two-sided tolerance use the squared distance to the stress interval. Unbounded independent linear purchases with no prescribed budget can instead be exhausted by integer cost boxes. Infeasibility in every box means no finite purchase works. Once a feasible box is found for least cost, its cost minimizer is globally cheapest. For least count first test existence across all boxes separately for each count.

## 4. Explicit accuracy at fixed hardware

For $\rho$-nets of a fixed layout class in the metric of Stage 241, cardinality J and uniform masses, define $M_{\rho,\beta}$ by the finite log sum. Then
$$
 M_{\rho,\beta}\le M\le M_{\rho,\beta}+L\rho+(\log J)/\beta.
$$
Use the nearest net point to an optimum and the largest term in the sum. A uniform error e on the input stresses increases each side's error by at most e. The same bound with the corresponding Lipschitz constant applies to the distance query before the outer limit. This is a stress guarantee. Without a growth margin at a maximizer it is not a coordinate error guarantee. At finite hardware on a bounded purchase box a stiffness Lipschitz bound follows by testing a winner of the other design. Its readings are uniformly bounded by the compactness and shift choice of Stage 241. Thus a product net also works there.

The construction is analytical. It can converge slowly. For an abstract boundary it still requires access to geometric feasibility. It does not assert an elementary coordinate formula independent of supports, thickness, clearance or stiffness.
