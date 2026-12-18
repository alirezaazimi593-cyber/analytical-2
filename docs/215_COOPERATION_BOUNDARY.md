# 215 — Locating the first reversal when the transverse restraint is weak

[First-order interaction](180_COOPERATION.md) · [Regularity](194_ALGEBRAIC_OBSTRUCTION.md) · [General sign test](210_GENERAL_DOMAIN.md)

## 1. The term left when the first-order gain vanishes

Use the unequal sheets in the rectangular family of Stage 178, any fixed feasible array of positive-area rectangular patches and no prior springs. Split the rows by two groups P and Q of sites. Scale every normal and axial stiffness by t and every transverse stiffness by $t\eta$, with fixed nonnegative reference weights. Fix the individual translation gauges. Let $B_P(\eta), B_Q(\eta)$ denote the separately condensed quadratic forms at unit t. Their dependence on $\eta$ is affine even at zero. For positive group sums $b_P,b_Q$ of reference transverse weights put
$$
 L(W)=\bar u_P(W)-\bar u_Q(W),\qquad d=b_P b_Q/(b_P+b_Q),
 \qquad B_J=B_P+B_Q+\eta d L^2 .
$$
Here each mean uses its own reference transverse weights on the **full** slip readings. If either sum is zero omit the last term. This follows by completing the square in the single relative translation.

Write V for the free oriented winner with $G[V]=1$ and $\lambda_0$ for its stress. On the G-orthogonal complement let $R=(A-\lambda_0G)^{-1}$, with A the free work. For a quadratic form B write $f_B=B(V,\cdot)$ restricted to the complement, using its symmetric bilinear polarization. Put $q(B)=f_B R f_B$. Each of the three stresses admits
$$
 \lambda(t;B)=\lambda_0+t B[V]-t^2 q(B)+O(t^3).
$$
In fact these are convergent analytic germs, uniformly for $\eta$ near a fixed finite value. For the bilateral branch normalize the first coefficient to one. With $z=\lambda-\lambda_0$ the complement correction h solves
$$
 h=-t(A-\lambda_0G+tB-zG)_{\perp}^{-1} f_B,\qquad
 z=t B[V]+t f_B(h).
$$
Coercivity on the complement gives the inverse by a convergent Neumann series and the scalar derivative in z at the origin is one after rearrangement. For nonnegative intensities the trial V and the gap to the complementary spectrum identify the first root. The correction is $O(t)$ in bending $C^1$ by the block argument of Stage 194. In detail each normal point row and axial mean slope has block dual norm $O(j^{-3/2})$. A transverse mean slope is a difference of transverse endpoint values averaged along the longitudinal interval divided by the patch height, with the same bound. Finite row coefficients on the corrected field remain bounded. The inverse of $A-(\lambda_0+z)G$ on each complementary block therefore gives a summable $O(t j^{-2})$ derivative estimate. The correction has zero end traces, while the positive free gap bounds distance to the ends from below by a positive multiple. Thus the bilateral branch is admissible for small positive t. No inactivity assumption is made at larger t.

With $p=f_{B_P}$, $q=f_{B_Q}$, $r=\eta d L(V)L|_\perp$, expansion gives
$$
 \mathcal C(t,t;\eta)=t\eta d L(V)^2
 -t^2\{2pRq+2(p+q)Rr+rRr\}+O(t^3). \tag{215.1}
$$
If $L(V)=0$ or the transverse coupling is absent, the first nonzero test is the sign of $-pRq$ when this pairing is nonzero. Equal first transverse readings can therefore coexist with a nonzero second-order interaction. For a full degeneracy compute higher coefficients recursively. Write $h=\sum_{j\ge1}t^j h_j$, $z=\sum_{j\ge1}t^j z_j$, then
$$
 h_1=-R f_B,\quad z_1=B[V],\qquad
 z_j=f_B(h_{j-1}),\quad
 h_j=R\left(\sum_{i=1}^{j-1} z_iG h_{j-i}-B h_{j-1}\right)\quad(j\ge2).
$$
Restrict all functionals to the complement. Subtract the three series as in (215.1). The first nonzero coefficient determines the sign. If every coefficient vanishes the interaction vanishes on a neighborhood by analyticity. There is no asserted finite stopping index for this last test.

## 2. A positive, locally unique first reversal

Define $D=dL(V)^2$ and $H=f_{B_P(0)}R f_{B_Q(0)}$. If $D>0$ and $H>0$, then for all sufficiently small positive $\eta$ the first positive switch satisfies
$$
 \boxed{t_c(\eta)=\frac{D}{2H}\eta+O(\eta^2).} \tag{215.2}
$$
Indeed $\mathcal C/t$ extends analytically to t zero, with value $\eta D$ and t derivative $-2H$ at the joint origin. The implicit function theorem gives the root and the derivative remains negative on one fixed small rectangle. Thus the interaction is positive between zero and the root and negative just above it, with no earlier positive tie. If $H<0$ and $D>0$ there is no reversal in a sufficiently small positive rectangle. This result locates a mechanical reversal with both groups still feasible. Other reversals farther away are governed by the full sign test.

The conditions are nonvacuous. At coincident normal-only sites with equal positive reference normals the two functionals coincide and are nonzero on the complement, as seen by varying the otherwise stationary sheet at the site. Thus H is strictly positive. It persists by norm continuity for sufficiently close distinct sites at the same longitudinal coordinate, then for fixed interior patches and sufficiently small positive reference axial weights. Positive transverse weights and distinct transverse ordinates give $D>0$ by strict convexity of the free transverse shape. Choose pitch and clearances compatible with these distinct sites. This establishes an open family with all three channels, while the test itself uses no prescribed array shape.

## 3. Equal sheets and ties

Use the two pure sectors of Stage 202 separately for each of P, Q and J. The gap sector has a simple scalar free mode and the same positivity argument applies. The common sector has a simple free bending mode in the fixed gauges and no obstacle. Each sector therefore has the recurrence above in its own normalized coordinates. For fixed $\eta$ take the lexicographically smaller coefficient sequence at each array, retaining both if identical, before subtracting stresses. Analyticity proves this rule on some positive interval since only finitely many pairs are compared. In this case (215.2) requires a separate check of active sectors and the indicated derivatives. No differentiability through a general sector change is needed for Stage 210.
