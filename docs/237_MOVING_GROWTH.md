# 237 — A second-order test along the whole set of hard modes

[Definitions](236_ARRAY_REACTIONS.md) · [Stress and force law](238_ARRAY_INVERSE.md)

Assume the finite support vectors $r(U)=(F(U),f(U))$ in Stage 236 are bounded on E. They need not be assumed continuous. The purpose is to treat nonisolated winners, arbitrary contact including area contact, and multiple independent normal and shear channels together. This use of weak second-order costs is motivated by [Wachsmuth and Walter](https://arxiv.org/abs/2403.12001). We prove the needed equivalence directly for the plate space.

## 1. A test using the unpenalized feasible cone

For each $W\in K$ with $G[W]=1$ let $\Pi W$ be the set of closest normalized hard winners in the X norm. It is nonempty by compactness. For $U\in E$ and $Z\in X$ define $\mathcal D(U,Z)$ as the infimum of
$$
 \liminf_i 2\Lambda_{U_i}(Z_i)/h_i
$$
over sequences satisfying
$$
 W_i=U_i+h_i Z_i\in K,\quad G[W_i]=1,\quad
 U_i\in\Pi W_i,\quad U_i\to U,\quad
 h_i\downarrow0,\quad\|Z_i\|=1,\quad
 Z_i\rightharpoonup Z,\quad RZ_i\to0 .
$$
Use infinity on an empty family. This cost is nonnegative by support. It measures the second-order pressure work of perturbations whose first-order readings vanish. The nearest-mode condition removes motion within a continuum of tied modes. There are no soft spring constants in the definition.

Condition 1 implies condition 2. Section 2 gives an exact equivalence.

1. For every $U\in E$ and nonzero Z with finite cost, $Q[Z]+\mathcal D(U,Z)>0$.
2. For some $c>0$, $C\ge0$ and a neighborhood of E on the normalized cone, for every $V\in\Pi W$,
$$
 \boxed{Q[W]+2r(V)\cdot RW\ \ge\
 c\,\mathrm{dist}(W,E)^2-C|RW|^2.} \tag{237.1}
$$

For sufficiency work first with $\|RZ_i\|\to0$. Failure of a uniform positive bound for $(Q[W]+2r(V)\cdot RW)/h^2$ when $h=\mathrm{dist}(W,E)$ and $|RW|/h$ are sufficiently small gives a sequence with limsup at most zero. Extract a convergent nearest mode and weakly converging unit directions. The exact quotient is
$$
 Q[Z_i]+2\Lambda_{U_i}(Z_i)/h_i .
$$
Compact G and weak lower semicontinuity of A exclude a nonzero weak limit by condition 1. For a zero weak limit coercivity of $A+|R|^2$ bounds $Q[Z_i]$ below by a positive constant eventually. Thus there is a uniform positive bound for $|RW|\le\eta h$ near E, with some $\eta>0$. Elsewhere use $Q[Z_i]\ge-\|Q\|$ and the nonnegative pressure work, increasing C by at most $(c+\|Q\|)/\eta^2$. At $h=0$ both sides vanish.

For the converse weak convergence alone can lose quadratic energy. We give the precise correction needed for a two-way statement below.

## 2. The exact version with weak energy loss

Replace $\mathcal D$ by $\mathcal D_{\mathrm{full}}$ using the same sequences and including $A[Z_i-Z]$ **inside** the liminf. Then conditions 1 and 2 are equivalent with this replacement. Indeed
$$
 Q[Z_i]=Q[Z]+A[Z_i-Z]+o(1)
$$
by polarization and compact G. The preceding contradiction proof applies with equality for the limiting quotient. Conversely (237.1) bounds that quotient below by $c-o(1)$, hence $Q[Z]+\mathcal D_{\mathrm{full}}(U,Z)\ge c$. The test with $\mathcal D$ alone is sufficient. No strong approximation of arbitrary weakly converging obstacle perturbations is presumed.

## 3. Simpler tests on the hard problem

One can bypass the second-order infimum if Q is strictly positive on the following nonzero directions for each U:
$$
 RZ=0,\qquad G(U,Z)=0,\qquad Q(U,Z)=0,\qquad
 \langle Z,T\rangle_X=0\quad (T\in\mathcal T_U).
$$
Here $\mathcal T_U$ may be zero. It can include the values at U of any continuous vector fields on E near U which at each nearby V are derivatives of two-sided differentiable paths in E through V. Indeed normalization gives the G constraint and bounded second cost along a subsequence gives $\Lambda_{U_i}(Z_i)\to0$, so bounded reactions and $RZ_i\to0$ give the Q constraint. Differentiating the squared distance to each path gives the last orthogonality. This is a linear subspace test. Since $A$ is coercive on $\ker R$ and G compact, it reduces to comparing H to the lowest bilateral stress on the indicated subspace, taking infinity if G vanishes there. It uses no assumption about the number of contact components.

For an isolated U one can further intersect with the closed tangent cone $\overline{\mathbb R_+(K-U)}$, since eventually $U_i=U$ and this cone is convex and weakly closed. Where the pressure and trace estimates of [Stage 164](164_PRESSURE_CURVATURE.md) hold, its interior cost is also a lower bound for $\mathcal D$ at an isolated U. Indeed the argument there uses feasibility at translated pressure points away from the pins and the positive residual, here $\Lambda_U$ instead of $Q(U,\cdot)$. The readings need not vanish exactly for that argument. For arbitrary domains one may always retain just the nonnegative lower bound.
