# Stage 106 — An eight-value obstruction for deformation formulas

[Free dispersion](01_ZERO_CONNECTORS.md) · [Width obstruction](69_SPECIAL_FUNCTIONS.md) · [Enclosures](103_DUAL_FIELD.md) · [Checks](../verification/pinned105_106.py)

## 1. What is excluded

Assume a proposed universal formula returns a nonzero critical displacement pair at arbitrary points, in one consistent normalization per input. Even if it never outputs a stress, its values cannot all be obtained by the finite mixed differential towers of Stage 69 as functions of width. These towers allow algebraic extensions, scalar first-order algebraic differential steps and fundamental matrices of finite linear systems over previous fields, with no new differential constants. The argument uses only eight point values, with no derivatives of the proposed formula, no integrals, and no refinement limit. It applies on any open width interval on which the eight evaluated expressions belong to this class. It does not exclude arbitrary higher nonlinear special functions, nor prove an impossibility for a boundary-only output.

## 2. A physical subfamily with a unique ray

Take equal thickness $t$ and rigidity $D$, a strictly positive finite normal stiffness and a strictly positive finite physical axial shear stiffness. Use a midlength bolt and a rectangular footprint symmetric about midlength, with positive interior clearance. Width varies with length fixed, and the footprint width can be a fixed fraction of plate width. The free lowest bound is attained by the common first shape: the gap vanishes and the average axial slope is zero. The transverse row is released as in Stage 4. Every winner must attain equality in each nonnegative term, so by Stage 1 each plate is a multiple of the simple first shape. Positive normal stiffness and the strictly positive interior shape force equal amplitudes. Both spring forces vanish on this ray. The contact set is the whole plate and the relative free boundary is empty. This subfamily suffices to test a formula claimed for all data. No conclusion that the same proof works with both forces nonzero is required.

## 3. Exact recovery by a four-exponential recurrence

Let $q=\pi/L$, $z=qb/2$ and let $y=\eta_1$ be the physical width root. Sample the first plate at $X=L/2$ and transverse coordinates $Y_j=(j-7/2)b/8$, $0\le j\le7$, centered at zero in the width direction. Denote the outputs by $s_j$. The two hyperbolic cosines of Stage 1 give
$$
s_j=\sum_{\rho\in\{A,A^{-1},B,B^{-1}\}}c_\rho\rho^j,\qquad
A=\exp((z/4)\sqrt{1-y}),\quad B=\exp((z/4)\sqrt{1+y}).
$$
All four weights are nonzero, including the shift of the sample origin, since the width coefficient of the second cosine is strictly positive. The nodes are distinct because $0<y<1$. The Hankel matrix $M=(s_{i+j})_{i,j=0}^3$ is a Vandermonde matrix times the diagonal weights times its transpose. Thus its determinant is the product of the weights times the squared Vandermonde determinant, nonzero even for negative common amplitude.

Compute the four coefficients by
$$
(d_0,d_1,d_2,d_3)^T=-M^{-1}(s_4,s_5,s_6,s_7)^T .
$$
The monic polynomial $P(X)=X^4+\sum_{j=0}^3d_jX^j$ annihilates all four nodes by the recurrence and invertibility. In fact $d_0=1$, $d_1=d_3$ and the two roots of
$$
T^2+d_3 T+d_2-2=0
$$
are $A+A^{-1}$ and $B+B^{-1}$. With the larger one denoted by $T_+$, set
$$
\boxed{B=(T_++\sqrt{T_+^2-4})/2,\qquad
y=16(\log B)^2/z^2-1,\qquad
\lambda=Dq^2 y^2/t.}
$$
This is a finite inverse formula from exact samples, independent of normalization. It is not a stable numerical recommendation near coincident nodes. If all samples belonged to the indicated towers, their finite compositum could be built by concatenating the steps in a common field of germs. Algebraic operations and the scalar logarithm step then give the forbidden width root by Stage 69. In particular supplying only the deformation and suppressing the stress cannot remove the obstruction in this class.

The forward problem still requires determining the samples. In the general continuous obstacle the two-cosine representation need not hold. No finite universal forward formula or unrestricted special-function nonexistence theorem is asserted.
