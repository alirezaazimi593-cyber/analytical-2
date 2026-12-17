# Stage 62 — Why finite forces and a unique hard mode alone do not ensure an inverse coefficient

[Inverse cluster criterion](59_INVERSE_CLUSTER.md) · [Local plate test](60_PRESSURE_COLLAPSE.md) · [Checks](../verification/pressure60_61.py)

This is an abstract counterexample to a candidate argument, **not a plate counterexample**. It has a convex cone, positive elastic work, a linear normal opening, a positive rank-one shear term, one normalized hard mode and any prescribed finite positive supporting force. The scaled deficit still has the entire cluster interval $[f^2,(f+1)^2]$. It strengthens the distinction in Stage 52 between first variation and penalty asymptotics.

## 1. Cone and work

Fix $f>0$, $0<k<1$ and let $r_i=2^{-2^i}$ for $i\ge1$. In coordinates $(x,y,t,a)$ take the cone over the compact convex hull in $x=1$ of
$$
(1,u,u^2/2+u^4,0)\quad(0\le u\le1/4),\qquad
(1,r_i,r_i^2/2-r_i^4,r_i^4),\qquad (1,0,0,1).
$$
The only missing sequence limit is already on the first curve. Compactness of the hull and the base $x=1$ give a closed cone. Every nonzero ray has exactly one such base point. Put
$$
G=x^2+y^2+t^2+a^2,\quad Q=2xt-y^2-2f x a,\qquad
A_{\rm bare}=H G+Q-k t^2,\quad H=4+2f .
$$
The bare form is positive definite by $2|uv|\le u^2+v^2$. The full work is $A_{\rm bare}+k t^2+n a^2$, with fixed effective shear $k$ (for example compliance one and physical stiffness $k/(1-k)$). The shear varies with the field. Its inclusion here does not reproduce the plate differential constraints.

On the hard face $a=0$ only the first curve can enter a convex combination. By Jensen, $Q\ge2y^4$ on the base there. The sole normalized hard critical field is $V=(1,0,0,0)$ and the hard stress is $H$. Its supporting force is exactly $f$: $Q(V,W)=t-f a$, with $t\ge0$ and equality $t=0$ at the last generator. Along the first curve normalized hard growth is quartic in the distance from $V$, so (59.1) fails.

## 2. Upper and lower envelopes

Let $D_n=n(H-\lambda_n)$, with the usual minimum quotient over this cone. Regard a convex combination as a finite probability law on generators, writing $u$ for the generator's second coordinate and $y=\mathbb E u$. Label the three generator families hard, spike and axial, respectively. Define
$$
P=\mathbb E[u^4{\bf1}_{\rm spike}],\quad B=\mathbb E[u^4{\bf1}_{\rm hard}],\quad
V_u=\mathbb E[(u-y)^2].
$$
Then $a\ge P$ and on the base
$$
-Q=2fa+2P-2B-V_u.
$$
Since $G\ge1$, completing the square gives $D_n\le(f+1)^2$. Using the segment from $V$ to the axial point at $a=f/n$ gives $D_n\ge f^2/(1+f^2/n^2)$ for large $n$. On a spike at $n_i=(f+1)/r_i^4$ the value is $(f+1)^2/G_i\to(f+1)^2$. This proves the upper endpoint.

For the other endpoint use $m_i=(r_i r_{i+1})^{-2}$. At any positive-deficit base point at $n=m_i$,
$$
a<2(f+1)/n,\qquad 2B+V_u\le 2(f+1)a,\qquad
y^4\le\mathbb E u^4=B+P=O(1/n).
$$
Thus $y=O(\sqrt{r_i r_{i+1}})=o(r_i)$ uniformly. On every spike $u\ge r_i$ we have eventually $(u-y)^2\ge u^2/4\ge 2u^4$ since $u\le1/4$. The whole positive contribution of these spikes is absorbed by the variance. The remaining spikes satisfy $u\le r_{i+1}$. Hence
$$
D_{m_i}\le f^2+2m_i r_{i+1}^4=f^2+2(r_{i+1}/r_i)^2\to f^2 .
$$
Continuity in $n$ gives every intermediate cluster value. Both endpoints persist although $D_n$ stays bounded, the hard support is finite and $H-\lambda_n=o(n^{-1/2})$.

## 3. Meaning for the original problem

This example cannot decide whether a degenerate stationary rectangular plate has a unique coefficient. It rules out deriving it solely from convex-cone compactness, finite-rank coupling, uniqueness of the normalized hard mode, a positive finite supporting force and the vanishing square-root coefficient. In particular replacing (59.1) just by a unique ray in the global cone argument would be invalid. The independent-pin estimate of Stage 60 uses additional plate structure absent here.
