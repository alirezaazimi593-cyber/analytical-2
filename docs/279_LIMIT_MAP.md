# 279 — What determines uniqueness of the saturation coefficients?

[First example](277_FIRST_COUNTEREXAMPLE.md) · [Second example](278_SECOND_COUNTEREXAMPLE.md) · [General endpoint tests](272_SECOND_ENVELOPES.md)

## A criterion for whole profile classes

For [277](277_FIRST_COUNTEREXAMPLE.md) replace the sine profile by any twice continuously differentiable d confined to a compact subinterval of $(0,C/b)$ with $d'=O(1/l)$ and bounded second derivative. Formula (277.1) still holds. Indeed the only comparison of different large arguments uses $L_t/L_n^*\to1$ and the derivative bound controls the difference by a constant times $|\log(L_t/L_n^*)|$. The coefficient exists exactly when d converges.

For [278](278_SECOND_COUNTEREXAMPLE.md) take any M as in [275](275_GAP_CONSTRUCTION.md) confined to a compact subinterval of $(0,1)$. Formula (278.1) still holds since the only required phase comparison is over bounded additive shifts. The second coefficient exists exactly when M converges. In both tests the scalar functions in the formulas are strictly monotone and continuous on the respective compact ranges. Continuity gives the full interval between liminf and limsup by intermediate values. The logarithmic sampling meshes tend to zero, so bounded derivatives give the same cluster sets for integer n. These equivalences concern the constructed families.

## Why ordinary first-order contact information misses the effect

A useful modern comparison is the framework of strict twice epi-differentiability and partial smoothness studied by [Hang and Sarabi](https://arxiv.org/abs/2411.00655). Here one can compute the ordinary second epi-limits directly, without assuming partial smoothness or extending a finite-dimensional chain rule to plate fields.

In the trace plane set $D_*=\{(t,z):z\ge W_*(t)\}$ and use its convex indicator I (zero on the set, positive infinity outside). At the origin the vector $(0,-2a)$ is normal. Its second difference quotient at scale $\sigma$ is

$$
\frac{I(\sigma u,\sigma v)+2a\sigma v}{\sigma^2/2}.
$$

Along $M(\log(1/\sigma))\to m_0$ this epi-converges to $a u^2/m_0$ on $v=0$ and positive infinity elsewhere. Indeed negative limiting v is infeasible and positive limiting v gives divergence. At zero limiting v the bound $v_\sigma\ge W_*(\sigma u_\sigma)/\sigma$ on feasible sequences gives the liminf by 275, including $u=0$ by nonnegativity. Equality is recovered with $u_\sigma=u$ and the least feasible $v_\sigma$. Distinct phases thus give distinct second epi-limits in 278. In 277 all phases have $m_0=1$, and this limit cancels the negative tilt energy exactly. The next logarithmic scale then competes with the interior correction. The full-field recovery proofs in 276–278 are needed to pass from this trace observation to the physical quotient.

## Scope of the negative results

* General homogeneous supports and allowed finite positive background shear admit failure of both universal assertions. A single separated interior pin suffices to refute a claim for all counts. Both shear readings of the hard winner are nonzero.
* In 277 the tilt is a critical direction with negative Q. Indeed the feasible corrections at $q=0$ in 276 have norm $o(|t|)$ and $z=O(t^2)$. This excludes a positive quadratic growth hypothesis there. In 278 growth holds and the pressure is just a boundary evaluation. A complicated pressure support is unnecessary.
* The examples in 277–278 keep the shear hardware fixed. [Stage 281](281_JOINT_PHASES.md) treats simultaneous hardening with a new support. The cases of independent conventional end supports and strictly interior residual pressure alone remain separate questions. They do not invalidate results with stronger regularity or stability assumptions.
* For every finite n the general variational characterization remains available. A specified accuracy should use the exact saturation test or verified bounds when a coefficient lacks a limit. The examples determine no universal numerical stiffness, bolt count or coordinates independent of geometry, admissible layout, hardware and target accuracy. No claim of historical priority is needed.
