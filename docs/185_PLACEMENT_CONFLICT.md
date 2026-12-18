# 185 — A finite-stiffness placement bound and a strict loss from one bolt to two

[Ordered design](184_ORDERED_PLACEMENT.md) · [Free modes](01_ZERO_CONNECTORS.md) · [Weak arrays](180_COOPERATION.md)

## 1. A uniform error bound usable at positive stiffness

Let $A$ be free plate work on fixed membrane translation gauges, $G$ geometric work and $\alpha$ the first free stress. At each layout $P$ multiply all three finite stiffness weights by $t\ge0$. Write $b_P$ for the nonnegative quadratic work at unit intensity after eliminating just the free relative transverse constant. Thus with full membrane and bending readings $l_j,u_j$ before that translation,
$$
b_P=\sum_j(a_jg_j^2+c_j l_j^2)+
\frac{\sum_{i<j} b_i b_j (u_i-u_j)^2}{\sum_j b_j}.
$$
Use zero for the last term if its denominator vanishes. This identity retains membrane interaction through the unknown fields. Let $V$ be the entire first free eigenspace and let $\alpha_+$ be the next distinct free stress. Set
$$
\delta=1-\alpha/\alpha_+,\qquad
m(P)=\min_{v\in V,\ G[v]=1} b_P[v],\qquad b_P[W]\le C A[W].
$$
Use a common $C>0$ for all prefixes through $n$. For example sum, over the $n$ rows of each type, the weights times the suprema over sites of the squared dual $A$ norms of the corresponding readings at zero translation. Minimizing the translation can only reduce that bound. Finiteness follows from bending embedding, the fixed positive patch area and membrane Korn coercivity. These constants can be defined analytically by suprema on the nested dense **signed** polynomial spaces of the free problem, taking the increasing limit. No contact constraint is used for these dual norms.

The first mode of each sheet is the same positive shape up to scaling. Every first-space vector has gap of a single sign, so it or its negative is admissible. This remains true for equal thicknesses. Therefore $m$ is an ordinary smallest eigenvalue of order one or two in a $G$-orthonormal basis. For two dimensions use $(\operatorname{tr}B-\sqrt{(B_{11}-B_{22})^2+4B_{12}^2})/2$ for the matrix of $b_P$.

For any $t$ with $t m(P)<\alpha\delta$,
$$
\boxed{
\alpha+t m(P)-\frac{t^2 C m(P)}{\delta-t m(P)/\alpha}
\le \lambda(P,t)\le\alpha+t m(P).} \tag{185.1}
$$
The upper bound holds for every $t$. For the lower, write a normalized competitor as $v+h$ with $v$ its first-space projection, $r^2=A[h]$. Then $A[v+h]\ge\alpha+\delta r^2$, $G[v]\ge1-r^2/\alpha$ and
$$
b_P[v+h]\ge
\left[\sqrt{m(P)}\sqrt{G[v]}-\sqrt C r\right]_+^2
\ge m(P)(1-r^2/\alpha)-2\sqrt{C m(P)}r.
$$
Minimize the resulting quadratic in $r$. This proves the estimate without assuming the winning mode is differentiable or isolated. Since $m\le C\alpha$, $t C\le\delta/2$ gives a uniform error at most $2t^2C^2\alpha/\delta$. In particular, for $t>0$, sites with $m(P)<\max m-2t C^2\alpha/\delta$ cannot be optimal. Use the full Stage 184 hierarchy outside this range.

## 2. The cost of committing to an order

Let $m_k^*=\max_{P_k}m$ and
$$
D_n=\min_{P_n}\max_{k\le n}\{m_k^*-m(s_{1:k})\}.
$$
With $E_t=2t^2 C^2\alpha/\delta$ and $t C\le\delta/2$, the exact minimum worst absolute shortfall $R_n$ satisfies
$$
|R_n-tD_n|\le E_t,\qquad
\frac{[tD_n-E_t]_+}{\alpha(1+t C)}
\le 1-\rho_n\le \frac{tD_n+E_t}{\alpha}.
$$
Indeed both an individual stress and its independent optimum differ from their affine predictions by errors in the same interval $[-E_t,0]$. Taking a difference, then extrema, proves the first estimate. The independent denominators lie between $\alpha$ and $\alpha(1+t C)$. This supplies a low-dimensional first screening calculation for **integer** counts, unlike a divisible stiffness budget.

## 3. A family where two optimally relocated bolts lose to one

Use unequal sheets, identical bolts and the basic spacing rules. Write the normalized free gap as $\sin(\pi X/L)\Phi(Y)$, $\Phi>0$. Let the permitted rectangle have symmetric axial margins $e$, width $W=L-2e$, and transverse span $h<p$. Assume $p\le W$, so two sites fit. Put
$$
q=\sqrt{p^2-h^2},\qquad r=e+W-q<L/2 .
$$
Every feasible pair must have one site in each end strip of axial width $r$ measured from the actual plate ends, since its axial separation is at least $q$. Let $M_\Phi$ be the maximum of $\Phi$ over the allowed transverse interval. Let $M_X,M_Y$ bound the absolute free bending slip averages there and throughout the permitted axial range. For common positive normal, axial and transverse weights $a,c,b$ set
$$
A_1=a M_\Phi^2,\qquad
A_2=2aM_\Phi^2\sin^2(\pi r/L)+2cM_X^2+2bM_Y^2.
$$
The central axial site at any transverse maximizer has $m\ge A_1$. Every pair has $m\le A_2$ by the free trial and the zero translation upper bound. A single site that admits a second has $m\le A_2/2$. If $A_2<A_1$, then for
$$
0<t<\min\{\delta/(2C),\ \delta(A_1-A_2)/(2C^2\alpha)\}
$$
equation (185.1) yields $\Lambda_1>\Lambda_2$ and every optimal first site is blocked. Moreover $\rho_2\le(\alpha+t A_2/2)/(\alpha+t A_1-E_t)<1$.

These inequalities define a nonempty family. Choose $0<e<L/4$, interior patch half-width below $e$, $p$ just below $W$ and a sufficiently small positive transverse span around an interior line. Then $r<L/4$ is possible. Both shear weights can be strictly positive and sufficiently small relative to $a$. The proof applies to a range of geometries and positive finite stiffnesses. There is no decrease when adding a feasible bolt at fixed previous sites. The decrease comes from losing the best single site under the spacing restriction.
