# 284 — Recovering the entire stiffness-ratio limit from scalar slopes

[General domains](210_GENERAL_DOMAIN.md) · [Least reactions](236_ARRAY_REACTIONS.md) · [Joint examples](281_JOINT_PHASES.md)

This argument uses the slope determination idea in [A slope generalization of Attouch theorem](https://arxiv.org/abs/2311.10849). We give a direct proof for the positive stiffness orthant. The normalization comes from uniform decay towards the rigid limit. No smoothness of contact or simplicity of the critical mode is assumed.

## Setting and a preliminary test

Take one fixed admissible layout in 210, any count and any supported geometry there. Keep all prescribed background rows. In fixed units let $x\in(0,\infty)^m$ multiply the individual squared readings $b_i$ of normal openings and signed shear means, or nonnegative quadratic packages of them. Use $G=1$. For any $p>0$ define

$$
F_n(x)=n^p(H-\lambda(nx)),\qquad
\lambda(nx)=\inf_W\{A[W]+n x\cdot b(W)\}.
$$

Here n ranges over positive reals. The all-hard trial ensures $0\le F_n$. Each function is convex and coordinatewise decreasing in the weak sense. The assertion below concerns fixed layouts. Optimizing over positions need not preserve convexity.

First test whether $F_n(\mathbf 1)$ is bounded for $n\ge1$. If unbounded, every positive ratio has infinite upper endpoint, by comparison with the largest coordinate and rescaling n. Otherwise for some finite C

$$
0\le F_n(x)\le C(\min_i x_i)^{-p}
$$

for all positive n, extending the diagonal bound down to zero by $0\le\lambda\le H$. Convex secant bounds on a slightly larger box now give equi-Lipschitz continuity on each compact interior box. Every sequence tending to infinity has a locally uniformly converging subsequence by diagonal extraction. Denote any resulting function by F. It inherits the same bound, convexity and monotonicity.

## Necessary and sufficient scalar tests

For $s=1,1/2,1/3,\ldots$ measure just the scalar

$$
a_{n,s}(x)=\|y_{n,s}(x)-x\|/s,\qquad
y_{n,s}(x)=\arg\min_{y>0}\{F_n(y)+\|y-x\|^2/(2s)\}.
$$

The minimizer is unique and satisfies $y\ge x$ since raising a deficient coordinate to x improves the penalty and cannot increase the objective. It lies within $\sqrt{2s F_n(x)}$ of x. Thus the solve is on a compact interior box and can use 210 or 283 with convergent dense ratio tests. This is a mathematical probe of the response surface. The actual hardware remains at its specified ratio.

**Theorem.** Under the diagonal bound the following are equivalent.

1. The scaled deficit has a finite limit at every positive ratio.
2. For every listed s and every positive rational vector x the scalar $a_{n,s}(x)$ has a limit.

When true the response converges locally uniformly. Its limit is homogeneous of degree $-p$ by $F_n(cx)=c^{-p}F_{cn}(x)$.

### Proof

Local uniform convergence implies convergence of the minimizers by the compact bound and strict convexity. Any two subsequential surfaces F and G (here G labels a second surface only) must therefore give the same probe values on rational points under condition 2. Denote their minimized envelopes at one s by f and g. Their gradients are $(x-y_s(x))/s$ by testing each minimizer at neighboring x in both directions. Indeed the minimizing inclusion $(x-y_s(x))/s\in\partial F(y_s(x))$ and monotonicity of the subgradient give a nonexpansive minimizer map, so this differentiation is valid and gradients are Lipschitz. Both gradients have nonpositive components. Continuity extends $\|\nabla f\|=\|\nabla g\|$ everywhere.

For any starting point x follow the differential equation

$$
X'=-\nabla f(X)+\delta\mathbf 1,\qquad X(0)=x,\qquad \delta>0 .
$$

The Lipschitz vector field and increasing coordinates give a global trajectory. Along it,

$$
\int_0^T\|\nabla f(X)\|^2\,dt\le f(x),\qquad
(g-f)'\ge-\delta\sqrt m\,\|\nabla f(X)\|.
$$

The first inequality uses the gradient signs. The second uses Cauchy–Schwarz for the drift-free term and the equal norms for the adverse drift. Hence

$$
(g-f)(x)\le(g-f)(X(T))+\delta\sqrt{mT f(x)} .
$$

Set $T=\delta^{-3/2}$. Every coordinate tends to infinity as $\delta\downarrow0$, so both envelope values vanish by the inherited bound. The error tends to zero too. Thus $g\le f$ and interchanging the surfaces proves equality. Sending the listed s to zero recovers F and G pointwise by the displacement bound and continuity. All subsequential surfaces coincide. Compactness proves the claimed convergence, and the forward implication follows by the same compactness and minimizer continuity.

## What this determines mechanically

At a differentiability point of the limiting surface every sequence of unit-work soft winners $W_n$ satisfies

$$
n^{p+1}b(W_n)\longrightarrow-\nabla F(x).
$$

Indeed the negative vectors on the left are subgradients of the scaled supremum of affine functions. Testing against both signs of small coordinate increments, passing to the limit then sending the increment to zero proves the claim. At a tie each cluster vector belongs to $-\partial F(x)$. For every ratio, differentiating just in the radial direction gives

$$
n^{p+1}x\cdot b(W_n)\longrightarrow pF(x)
$$

even at ties. For $p=1$ the componentwise result gives the limiting squared physical spring forces $-x_i^2\partial_i F(x)$ for individual readings. Signs of shear require the original signed slips. For $p=1/2$ the theorem also tests the slower scale of 267. The scalar tests cannot be applied directly to a centered second residual after subtraction of a nonaffine first surface because convexity may be lost.

For a **single** prescribed ratio the radial criterion alone has a converse. If $n^{p+1}x\cdot b(W_n)\to L$ for one choice of winner at every large n, then $F_n(x)\to L/p$. The increasing concave function $\lambda(nx)$ is locally absolutely continuous and at differentiability points its derivative is exactly $x\cdot b(W_n)$ by the two trial inequalities. Integrate the derivative from n to infinity and squeeze between $(L\pm\epsilon)t^{-p-1}$, using hard convergence. Conversely convergence at that ratio gives the radial result by the same secant argument since rescaling n covers every point on the ray. This converse does not require the global diagonal bound.
