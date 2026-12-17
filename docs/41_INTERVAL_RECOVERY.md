# Stage 41 — Independent stiffness and thickness parameters, transverse selection and recovery of all optimal intervals

[Uniform contact theorem](40_UNIFORM_RELEASE.md) · [Transport](37_QUADRATIC_PLACEMENT.md) · [Rational moment code](../verification/locations41.py)

## 1. Scope

Stage 40 Section 5 varied two stiffnesses and the thickness ratio along one path. Here they are independent. In the full region of Stage 40 (40.1) the two-dimensional placement problem has a finite reduction given exact response functions and real moments. It includes mode switches, ties, equal thickness, arbitrary contrast and zero stiffnesses. An additional uniform smallness condition puts all maximizers on the transverse clearance edges for strictly positive springs. Neither reduction requires a prescribed number of stationary points or a simple stationary root.

The mathematical inputs are restricted analytic geometry and a rational moment reconstruction. For context see [Binyamini, Novikov and Zack, Sharply o-minimal structures and sharp cellular decomposition](https://arxiv.org/abs/2209.10972) and [Generalized rational Prony and Bernoulli methods (2025)](https://arxiv.org/abs/2510.03510). We use ordinary o-minimality, not a sharp complexity bound. The exponential transform, positivity argument and application below are given explicitly. No priority claim is made.

Use Stage 40 notation. The plan dimensions $L,b$, thin thickness $t$, common material and positive rectangular footprint are arbitrary within the model. Let $S=[x_-,x_+]\times[-y_b,y_b]$ have positive area and strictly interior footprints. The thickness ratio is $r\ge1$, the normal stiffness is $n$, the physical axial shear stiffness is $s_h$. The gap is nonnegative. The normal term is $n g(s)^2$. Both physical shear rows are present before the independent transverse translation cancels the sole transverse average. Axial condensation gives $k=s_h/(1+s_h M_x)$, with hard shear $1/M_x$. We require (40.1) using a valid uniform upper bound $K$ on $k$. This excludes hard normal restraint. No extra circle condition of Stage 40 is needed.

## 2. A real integral for stress, including a double first mode

Let $\xi=r^{-1/2}$ and set $Z=[\lambda_0,\lambda_0+\gamma]$ with the thin scalar free stress and gap constant of Stage 40. Scale the second carrier coordinate of (40.3) by $1/r$ through congruence. With $d w=w(s)$ and $h w=\overline{w_X}$ define

$$J=\begin{pmatrix}
d\phi/\sqrt t&-\xi^3 d\phi/\sqrt t\\
\sqrt t\,h\phi/2&\xi\sqrt t\,h\phi/2
\end{pmatrix},\qquad W=\operatorname{diag}(n,k).$$

Use the complementary compliance $R$ of (40.3) unchanged. The reduced matrix is

$$S_z=\operatorname{diag}(\lambda_0-z,\lambda_0-\xi^4 z)+J^T(I+WR)^{-1}WJ.$$

Set $\mathcal I(S)=1$ when $S_{11}>0$ and $\det S>0$, zero otherwise. Then

$$\boxed{\lambda(s)=\lambda_0+\int_Z \mathcal I(S_z)\,dz.}\tag{41.1}$$

Indeed the complement stays strictly positive and the congruence is invertible for every finite $r$. Strict positivity of the full bilateral pencil is equivalent to $z$ below its first stress. The bilateral first stress is the actual one by (40.1) and belongs to $Z$. This proves the integral formula, including the case $\lambda=\lambda_0$. An exact integral of an indicator still requires resolving its sign.

At $z=\lambda(s)$ take the nullspace of $S_z$. For a vector $(v_1,v_2)$ the first gap coefficient is $(v_1-\xi^3 v_2)/\sqrt t$. Reverse sign when negative. A positive coefficient gives strict opening at every $0<X<L$, including the free long edges. The contact set consists of the two supported ends. A zero coefficient gives complete contact and occurs only at equal thickness for a nonzero null vector. These statements follow from Stage 40 Section 3 and hold for every oriented null ray. The internal free boundary is empty in either case. The relative boundary on the closed plate is the two ends in the opening case and empty in full contact.

## 3. Why the number of longitudinal or transverse pieces is finite

For fixed geometry $S_z$ is real analytic locally in $(x,y,z,\xi)$ up to $\xi=0$ on this compact box, for fixed stiffnesses. To check the infinite-contrast endpoint write the thick complementary inverse as

$$\frac{\xi^6}{t}(a-\xi^4 z m)^{-1}_{\perp}.$$

Each thick shear observation costs a factor $r=\xi^{-2}$ and there are at most two, leaving a nonnegative power. The thick membrane contribution is proportional to $\xi^2$. The thin complementary inverse remains uniformly separated from its poles. For the position variables use the local change of variables in Stage 37 translating the entire footprint. The two evaluation rows then stay fixed, and the geometric projector off the transported scalar first shape is analytic as in Stage 40 Section 5. On each small chart the inverses are analytic by the norm Neumann series. The same holds for the membrane compliance after fixing translations. At hard shear $M_x$ is bounded below by the positive hinge-side bound of Stage 12. The two-by-two inverse is nonsingular by positivity. These arguments also allow bounded varying $n$ and the physical shear parameter compactified as $s_h/(s_{\rm ref}+s_h)$ for any positive reference stiffness.

Cover the compact domain by finitely many closed boxes of analyticity. Restricted analytic functions on these boxes are definable in $\mathbb R_{\rm an}$. The first stress is definable **without integrating** by the least $z\in Z$ for which strict positivity fails, a quantified sign test. The uniform smallness condition can also be expressed by inequalities using a bounded auxiliary $K$. For fixed geometry (40.1) bounds both $n$ and $K$. Extension to $\xi=0$ is only for compactification and uniform finiteness. The physical result uses $\xi>0$.

By the monotonicity and cell decomposition theorems each one-dimensional slice has finitely many strictly monotone and constant pieces, uniformly in the remaining parameters for fixed geometry. The same is true of $x\mapsto\max_y\lambda(x,y)$ since its graph is definable by quantifying over the compact transverse interval. Continuity follows from continuity of the stress and compactness. This is a qualitative theorem. It does not give a computable format bound for the analytic charts.

## 4. A single-edge reduction uniform in $r$

There is a positive stiffness box, independent of $r$, in which both positive physical springs force every maximizer onto $y=\pm y_b$. Here is a sufficient condition and proof. This section is optional for the general two-coordinate rule of Section 6.

Factor $J=D_y J_x$ with $D_y=\operatorname{diag}(\Phi(y),\bar\Phi(y))$, where $\bar\Phi$ is the transverse footprint average. In $J_x$ the two longitudinal factors are $\sin(qx)$ and $q\operatorname{sinc}(qh_x)\cos(qx)$. Put
$$V=D_y^{-1}[R+\operatorname{diag}(0,M_x)]D_y^{-1},\qquad
B=\operatorname{diag}(1/(n\Phi^2),1/(s_h\bar\Phi^2))+V.$$

For positive finite stiffnesses the connector contribution to $S_z$ is $J_x^TB^{-1}J_x$. By transverse reflection $V$ is even in $y$. Set
$$C_y=\max_{S\times Z\times[0,1]}\|\partial_{yy}V\|_{\rm op},\qquad
c_y=\min_{f\in\{\Phi,\bar\Phi\},\ 0\le y\le y_b}\frac{2f'(y)}{y f(y)^3}.$$
Use the continuous limit at zero. The first constant is finite by Section 3. The second is positive by the positive hyperbolic cosine representation of Stage 1 and its transverse average. If
$$\boxed{\max(n,s_h)C_y<c_y,}\tag{41.2}$$
then for $y>0$, $\partial_y B\preceq-y[c_y/\max(n,s_h)-C_y]I$. Hence $B^{-1}$ strictly increases in positive definite order as $|y|$ increases from zero. Condition (41.2) is sufficient and involves a response derivative bound. It is not asserted for all of (40.1).

At a site off mid-length $J_x$ is invertible for all finite $r$. Evaluate at the smaller-width-position critical stress. The new Schur matrix is positive definite, proving a strict stress increase. At mid-length the update has a common null line $v_1=\xi^3 v_2$. A nonzero vector on that line can be in the old critical kernel only if both free diagonal entries vanish, which requires $r=1$. At equal thickness the midpoint stress is exactly $\lambda_0$, strictly beaten at every off-midpoint site by the full rank test at $\lambda_0$. This proves the edge assertion without a prescribed ratio $s_h/n$ or a prescribed rate for $r-1$. Existence of a uniform positive box follows from (40.1) and finiteness of $C_y$.

## 5. All maxima of a tame interval profile by real moments

Let $f$ be a continuous definable profile on $[a,b]$ of positive length. For each of the two signs use $I_\pm(x)=\mathbf1_{\{\pm f'(x)>0\}}$, setting it to zero where the derivative does not exist. Compute

$$m_j=\int_a^b x^j I_\pm(x)\,dx,\qquad
c_0=1,\quad c_k=\frac1k\sum_{j=0}^{k-1}(j+1)m_j c_{k-1-j}.$$

This recurrence is applied separately for the signs. The indicator is a union of finitely many intervals up to null sets. Merge intervals separated only by isolated missing points. Write those intervals as $(a_i,b_i)$ in increasing order for the proof, with strict gaps. Their endpoints are **not inputs** to the moment rule. For sufficiently large real $z$,

$$F(z)=\exp\left(\int_a^b\frac{I_\pm(x)}{z-x}\,dx\right)
=\prod_{i=1}^N\frac{z-a_i}{z-b_i}
=1+\sum_{k\ge1}c_k z^{-k}.$$

The recurrence follows by differentiating the exponential in $1/z$. Each residue
$$w_i=(b_i-a_i)\prod_{j\ne i}\frac{b_i-a_j}{b_i-b_j}$$
is strictly positive by the ordering. Therefore $c_{j+1}=\sum_i w_i b_i^j$. This positivity is what prevents premature termination of a signed jump calculation.

Form $H_k=(c_{i+j+1})_{0\le i,j<k}$. Stop at the **first** singular matrix. Its size is $N+1$ since $H_k$ is a Vandermonde Gram matrix of rank $\min(k,N)$. Zero mass $m_0=0$ gives no intervals. Otherwise solve
$$H_N(d_0,\dots,d_{N-1})^T=-(c_{N+1},\dots,c_{2N})^T.$$
Then $D(z)=z^N+\sum_{i<N}d_i z^i$ has roots precisely $b_i$, by testing the recurrence against the invertible Vandermonde system. The polynomial part of $D(z)(1+\sum_{k=1}^N c_k z^{-k})$ has roots precisely $a_i$. Order the roots to pair the intervals. Only $m_0,\ldots,m_{2N}$ are needed including the stop test. This is exact arithmetic with given integrals. Testing a nearly singular floating matrix for exact zero is not a certificate.

Collect both signs' endpoints and $a,b$. Evaluate $f$ there. Keep all endpoints with the largest value and include every closed consecutive span whose two endpoint values both equal that value. Indeed each intervening open span has a single monotonicity type up to finitely many points. Continuity and finite piecewise differentiability imply strict monotonicity or constancy there. A constant maximum, an isolated cusp, a boundary winner and disjoint tied intervals are all covered. A maximum at a derivative zero with no sign change would require a flat piece, already included.

## 6. Stress, every site, and the associated contact sets

Under (40.1) use the following nested formula. Denote the pair returned by Section 5 by $\mathcal M(f)=(\text{value},\text{winning set})$. For each requested $x$ use
$$ (v(x),Y(x))=\mathcal M(y\mapsto\lambda(x,y)),\qquad
(\lambda_*,X_*)=\mathcal M(v),\qquad
\boxed{S_*=\{(x,y):x\in X_*,\ y\in Y(x)\}.}$$

Here $\lambda$ is (41.1). At each winning site use the nullspace rule of Section 2 for the complete ray-specific contact classification. With (41.2) and positive stiffnesses only one profile $f(x)=\lambda(x,y_b)$ is necessary. Then $S_*=X_*\times\{-y_b,y_b\}$. In the general nested formula a winning interval of $x$ carries a family of transverse sets. It must not be replaced by the Cartesian product of their individual projections.

The outer moments may require evaluating a whole continuum of inner profiles. The definable derivative of the maximum profile is meant almost everywhere, including when a maximizing transverse branch switches. In particular these are finite moment identities **conditional on the functions and their exact integrals**. The first singular size is not furnished in advance. The method is not a finite expression in the physical inputs or a proof that every response integral is elementary. Outside (40.1), in particular for hard normal contact, no definability of the unilateral value is inferred from the bilateral determinant.

## 7. Extension by upper profiles to active contact and both hard rows

When (40.1) fails the two-mode determinant cannot be presumed to give the unilateral stress. There is a second application of Sections 5–6 which does not use this determinant. Take the first $j$ admissible trial families of [Stage 34](34_JOINT_SOLUTION_TEST.md), including a fixed nonzero common bending field from the start. Use the hard-pin squared distance construction if required and correct hard axial slip by the axial affine membrane field there. Drop trials with identically zero bending. The common and gap trial polynomials may be selected so each remaining family has nonzero bending at every site. A nonzero common polynomial stays nonzero and a nonzero gap polynomial multiplied by squared distance cannot vanish identically at a site. Hence $G>0$ by the two end traces. Put

$q_j(s)=\min_{i\le j}\mathcal A_s[Y_i(s)]/G[Y_i(s)],\qquad b_j=\max_S q_j.$

Each $q_j$ is continuous semialgebraic for fixed physical data, including the affine correction with denominator $x>0$. The inner maximum profile is also continuous semialgebraic by real quantifier elimination. Thus both moment rules apply at every finite stage. In this application each derivative-sign set is semialgebraic and its moments reduce to endpoint powers. For algebraic inputs those endpoints can alternatively be isolated by real algebraic elimination. This alternative can cost more than a grid search.

By density, $q_j\downarrow\lambda$ pointwise and hence uniformly on the compact site rectangle by Dini's theorem and Stage 37 continuity. Let $L_j$ be increasing certified global lower bounds tending to $\lambda_*$ as in Stage 31. Then
$\boxed{\lambda_*=\lim b_j,\qquad
S_*=\bigcap_j\{s:q_j(s)\ge L_j\}.}$
Each retained set contains the full true maximizing set. Every site with a strict stress deficit eventually fails the test. The retained compact sets decrease to the correct set even when maximizers tie. Taking only the winning sites of each finite approximation could lose ties. For any limiting winner retain its critical directions by Stage 34 AB4 and reconstruct each internal boundary by Stage 39 (39.4). This construction covers hard rows and active contact with limits. There is no bound here on the number of monotone pieces as $j$ grows, and the zero sets of the polynomial trial gaps are not a substitute for the limiting free boundary.

## 8. Verification

The [exact rational calculator](../verification/locations41.py) reconstructs the numerator and denominator from moment lists, checks the first singular stop, and assembles tied maxima from supplied real breakpoints and values. Its examples generate moments from known test intervals to verify inversion. The physical response integrals are not evaluated. Independent matrix checks exercise the transverse congruence and contrast scaling. No new numerical exclusion is asserted for the strong reference case.
