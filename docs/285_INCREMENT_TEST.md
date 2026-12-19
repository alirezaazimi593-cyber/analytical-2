# 285 — Higher coefficients from finite stiffness increases without computing H

[General domains](210_GENERAL_DOMAIN.md) · [Conventional brackets](283_BLOCK_LIMITS.md) · [Scalar slope tests](284_GENERAL_RAYS.md)

Use any fixed geometry in 210 or the optimal value on a compact feasible family including a finite union of counts. Write $V(t)$ for critical stress with normal and both shear stiffnesses increasing along a prescribed path. All components can have different positive rates. Require $V(t)$ continuous, increasing in the weak sense, and converging to H. This holds for continuous nondecreasing positive hardware tending to the selected hard values. Continuity follows from comparison by the largest multiplicative change in hardware, uniformly over layouts. The supremum over layouts commutes with the increasing limit. Fixed zero or background channels are permitted.

## A necessary and sufficient test at every order

Let $P(t)\to0$ contain previously determined terms and define $D(t)=H-V(t)-P(t)$. Choose any $b>1$ and any $p>0$. Use just the increment

$$
S(t)=t^p\{V(bt)-V(t)-P(t)+P(bt)\}.
$$

Then for any finite K

$$
\boxed{t^pD(t)\to K\quad\Longleftrightarrow\quad
S(t)\to(1-b^{-p})K.}
$$

The forward implication follows by subtraction. For the converse the exact finite telescoping identity and $D(\infty)=0$ give

$$
t^pD(t)=\sum_{j=0}^{\infty} b^{-jp}S(b^jt).
$$

If the deviation of S from the proposed constant is bounded by e on the entire tail, the error in the coefficient is at most $e/(1-b^{-p})$. This proves sufficiency without regularity of any contact set. The test works for real p, including a half power and a first inverse power after a half power. For a strict finite plateau S vanishes eventually when $P=0$. Sampling only one geometric progression of starting values is insufficient.

For $b=2$ and $P=J/t$ the second deficit coefficient is exactly

$$
K=\frac43\lim_{t\to\infty}\left[t^2(V(2t)-V(t))-\frac12 Jt\right]
$$

whenever either side exists as a finite coefficient. For a fixed proportional ray with stiffness vector $t x$, concavity also gives the exact representation $V(2t)-V(t)=\int_t^{2t}x\cdot b(W_s)\,ds$ with b here denoting the squared reading vector of 284. At differentiability points every normalized winning mode gives the same integrand. This integral identity is for fixed layouts. Optimization over layout need not preserve concavity.

## Exact endpoints and dependence between scales

If $|S|\le M$ eventually, form $T_k(t)=\sum_{j=0}^{k-1}b^{-jp}S(b^jt)$. For either endpoint operator E (liminf or limsup as t tends to infinity)

$$
\left|\mathrm E(t^pD)-\mathrm E(T_k)\right|
\le M b^{-kp}/(1-b^{-p}).
$$

The same starting t must be used in every term. Taking independent extrema at each scale can combine incompatible phases. If S is unbounded on every tail then $t^pD$ cannot be bounded there, by the forward difference identity.

These formulas use only finite-stiffness work values. For general supported domains each fixed value is given by the ordered linear moment limits of 210. For continuous P and V use positive rational starting t on each tail to evaluate endpoint suprema and infima by density. For optimal layouts use dense points in the feasible layout space with its relative topology, or 283 for the conventional semialgebraic setting. At $b=2$ both terms can be enclosed by the finite tests of 283 on adjacent blocks without computing any rigid eigenvalue. The outer tail comparisons remain infinite in general.

## Verification against the joint counterexamples

In 281 each oscillatory coefficient $A(t)$ satisfies $A(bt)-A(t)\to0$ for every fixed b by the derivative bounds in 279. Thus if $D(t)=t^{-p}(A(t)+o(1))$, the increment is $(1-b^{-p})A(t)+o(1)$. The unequal endpoints persist in a test using only finite hardware. For the common branch of 282 the same test returns $J=\mu$ and $K=-\nu$ in the strict common regime.
