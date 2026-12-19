# 282 — Conventional end supports and the convergent shear branch

[Array mechanics](166_TWO_TO_MANY.md) · [Sector decomposition](202_ARRAY_PLATEAU.md) · [All thickness ratios](283_BLOCK_LIMITS.md)

Keep the manuscript supports, arbitrary positive dimensions, and any fixed nonempty admissible array with independent patch means. Set physical normal and shear stiffnesses to $n a_j,n d_{jX},n d_{jY}$ with positive fixed weights. All limits below are along this simultaneous path. The present section assumes equal thickness. Section 283 removes that restriction for the endpoint tests.

## Exact selection at a tie

Write $\sigma=1/n$. By 202 the stress is the lesser of the scalar opening stress $r(n)$ and the common stress $c(\sigma)$. Let $r_\infty=r(\infty)$, $c_0=c(0)$ and $H=\min(r_\infty,c_0)$. Write $D_r=r_\infty-r(n)$, $D_c=c_0-c(\sigma)$. Then

$$
H-\lambda_n=
\max\{D_r-(r_\infty-H),D_c-(c_0-H)\}.
$$

With strict ordering only the lower rigid sector survives for all sufficiently large n. At equality the two gains compete at every scale. In particular for any positive scale w and common centering polynomial P in $\sigma$, if $(D_c-P)/w$ has an extended limit L, each endpoint of $(H-\lambda_n-P)/w$ at a rigid tie is the maximum of L and the corresponding endpoint of $(D_r-P)/w$. This follows by subsequence extraction in the extended real line and also covers infinite endpoints. Thus shear can remove an oscillation by dominance. Two independent sector gains must never be added here.

## A convergent series, including a multiple common mode

Use the common bending space with the end traces of 166. Denote the common geometric form by G. In (166.2) write $M=Z^TCZ>0$, $N=Z^T\operatorname{diag}(1/d)Z>0$ and $l=Z^T\ell$ as a linear map on bending fields. The single transverse balance is already imposed in Z. The common form is

$$
A(\sigma)=2D B+l^*(M+\sigma N)^{-1}l
=A_0-\sigma A_1+\sigma^2 A_2-\cdots,\qquad
A_j=l^*M^{-1}(NM^{-1})^j l\quad(j\ge1).
$$

The form series converges for $|\sigma|\|M^{-1/2}NM^{-1/2}\|<1$. This bound concerns the form. Eigenvalue crossings may reduce the interval for a selected branch.

Here is a local analytic construction. In the $A_0$ metric let $T(\sigma)$ represent $A(\sigma)$ and K represent G. The binomial series about identity defines $T^{-1/2}$ locally. The compact self-adjoint operator $T^{-1/2}KT^{-1/2}$ for real $\sigma$ has an isolated positive top eigenvalue at zero. Integrate its resolvent around a small separating circle with factor $1/(2\pi i)$ to obtain the analytic cluster projection (use $(zI-\cdot)^{-1}$ and positive orientation). Project a basis at zero and orthonormalize by its analytic Gram inverse square root. This gives a finite real symmetric analytic matrix. To split a repeated scalar block subtract its analytic scalar part (equivalently subtract $\operatorname{tr}(B)I/\dim B$ for block B), then divide by the first nonzero power of $\sigma$. If the remainder vanishes identically all branches coincide. Otherwise its leading symmetric matrix has at least two distinct eigenvalues. Repeat the circle projection in each smaller block. Dimension drops at each split. Undoing the scalings gives convergent branches, ordered on the positive side by their first different coefficient. The reciprocal of the largest branch gives $c(\sigma)$.

For explicit coefficients let $E=\ker(A_0-c_0G)$, using G as metric there, and take

$$
\mu=\max_{u\in E,\ G[u]=1} A_1[u],\qquad
E_1=\ker((A_1-\mu G)|_{E\times E}).
$$

For $u\in E_1$ solve on the G-orthogonal complement of E

$$
(A_0-c_0G)(v_u,w)=A_1(u,w).
$$

The spectral gap gives coercivity there. The second coefficient is

$$
c(\sigma)=c_0-\mu\sigma+\nu\sigma^2+O(\sigma^3),\qquad
\nu=\min_{u\in E_1,\ G[u]=1}
\{A_2[u]-(A_0-c_0G)[v_u]\}.
$$

Indeed the order-one eigenvector correction off E is $v_u$. Testing the order-two equation on $E_1$ cancels the undetermined E component by the definition of $E_1$. Polarization gives the displayed reduced quadratic form. The analytic branches span the cluster, hence the least second coefficient wins. If $\mu=0$, l annihilates E by strict positivity of the middle matrix in $A_1$. Every vector in E then stays an exact eigenvector and the gap excludes other winners locally. Thus on the strictly common side either the stress is eventually constant or its leading deficit is strictly linear in compliance.

## A nonempty conventional regime

For a single bolt and no transverse background the free relative translation cancels the transverse mean identically. For a centered axial location and a symmetric rectangular patch the free first common mode proportional to $\sin(\pi X/L)$ times its positive transverse factor has zero mean axial slope there. Thus $c_0=\lambda_0$ while $r_\infty>\lambda_0$ by the strict scalar ordering of 202. Continuity under translation gives an open strip of admissible positions around this center line with $c_0<r_\infty$, whenever the clearances leave room. Slightly off center the free first slope mean is nonzero. The common eigenvalue remains simple by the free spectral gap at the center and continuity of the condensed forms. Its hard winner cannot have zero axial reading l there, since it would then be a free eigenvector near the isolated first eigenvalue. Hence $\mu>0$ off center sufficiently close to it. This proves an actual convergent nonconstant regime with the original supports.

For one bolt with unequal thickness the transverse cancellation still holds by the same translation, while the separation into two sectors need not hold. For several bolts the transverse differences remain in l. Neither the linked supports nor the disk construction of 280 is used here.
