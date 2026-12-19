# 250 — Differentiating a layout twice without point slopes

[Exact transport](241_UNIFORM_TRANSPORT.md) · [Local data](249_CONTACT_COST.md) · [Relaxed stress](251_LOCAL_EXPANSION.md)

## 1. Three different differentiability requirements

At a fixed rigid array P use the exact reading-preserving change $\mathcal U_d$ of Stage 241 to move by vector d. In this note d denotes displacement, not compliance. Write
$$
 A_d[W]=A[\mathcal U_d W],\quad G_d[W]=G[\mathcal U_d W],\quad Q_d=A_d-HG_d.
$$
Normalize on the old section $G[W]=1$. Use $Q'_v,G'_v$ for first derivatives in direction v, $Q''_{vv}[U]$ for the second derivative on the **single fixed** hard mode U. The results needed below are

* $Q_d,G_d$ are differentiable at zero in bounded bilinear form norm.
* $Q_d[U]$ has an ordinary second-order Taylor expansion with remainder $o(|d|^2)$.
* The map preserves all readings exactly, including those at rigid pins.

The first assertion uses only the footprint hypotheses in Stage 241. For the second we give sufficient interior assumptions in Section 3. No second derivative on all bending fields is required.

## 2. First derivative in operator norm

Transport both deflections by the same smooth map $T_d=I+\xi_d$ and correct the membranes using $J_{P+d}$ from Stage 241. Choose the cutoffs once so $\xi_d$ is linear in d. In the bending and geometric integrals after change of variables, all derivatives fall on fixed fields or on smooth coefficients depending analytically on d with denominators bounded away from zero. The only other dependence is through the finite membrane correction
$$
 M_d(W)=J_{P+d}(L_P W-L_{P+d}D_{T_d}W).
$$
For each patch integral, after translating the integration variable back to the old patch, the dependence takes the form of integrals of $C_d(x)u(F_d(x))$ on the old patch. Here u is a membrane component or a deflection derivative in $H^1$, $F_d$ is a smooth near-identity change, and $C_d$ is smooth. Differentiate first on smooth fields. Each derivative is a pairing with u or $\nabla u$ against an $L^2$ density obtained by transporting the fixed indicator times smooth factors. These densities depend continuously on d in $L^2$ by smooth approximation, the uniformly bounded Jacobians and the fixed compact interior margin. Hence the derivative is continuous in operator norm on $H^1$. Integrate that derivative on the parameter segment and use density to obtain Fréchet differentiability for the original mean. The smooth membrane right inverse preserves it. This proves the first assertion and recovers (241.2) on U.

## 3. A sufficient condition for the second derivative on U

Suppose that every footprint has bounded Lipschitz boundary and that center cutoffs can be supported away from all footprint boundaries. This holds when no center lies on any patch boundary, including those of other bolts. Patches can overlap. Assume the local elastic equations of Stage 210 with constant plate coefficients and the finite pressure representation of Stage 249. For small d each transported deflection differs from its original value only on balls wholly inside or outside each moved footprint. The mean of the gradient of every such compactly supported difference vanishes. Thus exactly
$$
 L_{P+d}D_{T_d}U=L_{P+d}U .
$$
For the fixed mode the full slip S belongs locally to $H^{2-\epsilon}$ for $0<\epsilon<1/2$ on the footprint neighborhoods. Indeed the membrane equations have $L^2$ right sides from the patch indicators, giving local $H^2$. The plate equations tested on compact variations have biharmonic principal part. They have second derivatives of deflections in $L^2$, finite contact measures and point loads, and first derivatives of indicators from the slips. In two dimensions each compact finite measure is in $H^{-1-\epsilon}$ by point embedding, and indicator derivatives are in $H^{-1}$. Local constant-coefficient elliptic regularity therefore gives $H^{3-\epsilon}$ for the deflections. Equivalently localize with smooth cutoffs, use the Fourier multiplier for the principal operator away from frequency zero and control lower commutators with the initial $H^2$ bending and $H^1$ membrane bounds.

In particular for a patch E and direction v the second derivative of its mean slip under translation is
$$
 \frac1{|E|}\int_{\partial E} (\nu\cdot v)\,(\nabla S\,v)\,ds .
$$
The first derivative is the boundary integral with S in place of $\nabla S\,v$. Both follow for smooth fields by divergence and extend by approximation, since $H^{1-\epsilon}$ has a bounded trace on the Lipschitz boundary. Translations are continuous in that local norm. These derivatives give an ordinary $C^2$ map on the finite translation variables even at corners of the patch. In particular with $L'_v,L''_{vv}$ denoting these derivatives on U,
$$
 M'_v(U)=-J_P L'_v U,\qquad
 M''_{vv}(U)=-J_P L''_{vv}U-2J'_v L'_v U.
$$
The second derivative of the membrane energy is $2A[M'_v(U)]+2A(U,M''_{vv}(U))$ because only membranes change in this part.

## 4. Explicit coefficient extraction for bending

For $d=h v$ write $K=(I+hD\xi_v)^{-1}$ and $J=\det(I+hD\xi_v)$. At original coordinates use $p=K^T\nabla w$ and
$$
 M=K^T\left(\nabla^2 w-h\sum_j p_j\nabla^2(\xi_v)_j\right)K .
$$
These are the transported physical gradient and Hessian. In each sheet integrate $J D_i Q_{\nu_i}(M)$ and $J t_i p_X^2$ for the bending and geometric work. Take twice the coefficient of $h^2$, using $K=I-hD\xi_v+h^2(D\xi_v)^2+O(h^3)$ and $J=1+h\operatorname{div}\xi_v+h^2\det D\xi_v$. Combine with Section 3 for $Q''_{vv}[U]$. Mixed derivatives follow by polarization. All variations here are on a fixed reference overlap, with equality of every moving reading. The relaxed coefficient in Stage 251 is invariant under the choice of cutoffs by its characterization as a constrained value. Individual transported derivatives need not be invariant.

Where a center touches a patch boundary, the simplified equality in Section 3 need not hold. The results requiring a second derivative may instead use the three differentiability requirements directly if independently verified. Stage 241 and the first-order argument here do not require that separation.
