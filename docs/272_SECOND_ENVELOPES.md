# 272 — Second-order endpoints from a finite number of source coordinates

[Positive tests](271_PRESSURE_DUAL.md) · [Layout derivatives](250_SECOND_TRANSPORT.md) · [Regular profile](256_SECOND_COEFFICIENT.md) · [Degenerate extension](273_DEGENERATE_CHART.md)

## 1. Hypotheses without a contact stratification

Use Stage 271 and assume a finite-support rigid winner U. At fixed positions take $v=0$. For a displacement $hv$ assume the three material differentiability conditions of Stage 250. Take compliances $h\beta_j$ and set $J=r^TD^{-1}r$. Positive normal reactions must have pressure-free punctured neighborhoods as ensured by Stage 258 under its hypotheses. This gives a fixed first-order feasible lift of z with no pressure work by choosing compact positive bumps at the positive normal rows, then correcting shear by membranes and subtracting a multiple of U for G-orthogonality. This lift, denoted L, satisfies $RL=z$, $\Lambda(L)=0$, $U+hL\in K$ for small h. No lift is required at an attached zero-force point.

The only local field growth assumption in this stage is that for sufficiently small $Y\in X_U$ with $U+Y\in K$,
$$
 Q[U+Y]+2r\cdot RY\ge c\|Y\|^2-C|RY|^2,\qquad c>0. \tag{272.1}
$$
This has a sufficient test independent of the contact geometry: Q is positive on every nonzero vector in
$$
 X_U\cap\ker R\cap\ker\Lambda\cap
 \overline{\mathbb R_+(K-U)}.
$$
Indeed if $Y_i\to0$, $\|RY_i\|=o(\|Y_i\|)$ and the quotient of the left side by $\|Y_i\|^2$ has nonpositive limsup, divide by the norm and take a weak limit. The bounded scaled pressure work forces $\Lambda$ of the limit to vanish. The tangent cone is convex closed, and compact G gives a contradiction for a nonzero limit. For a zero limit use coercivity with R. Outside this small-reading regime the boundedness of Q on unit directions and $\Lambda\ge0$ suffice after increasing C. The sharper pressure tests in Stages 259–260 also imply (272.1) when applicable.

## 2. A finite source reduction

Select a finite list B of continuous linear observations such that
$$
 M=Q+|B|^2+|R|^2
$$
is coercive on $X_U$. For instance in the $A+|R|^2$ metric the operator representing HG is compact self-adjoint. Add the weighted eigen-coordinates corresponding to eigenvalues at least $1/2$ with weights making the corrected form positive there. Write $c_v=Q'_v[U]$, $l_v=Q'_v(U,\cdot)$ and
$$
 D_v=\tfrac12Q''_{vv}[U]-(c_v-J)G'_v[U].
$$
For a fixed sufficiently large radius L in direction space (distinct from the lift in Section 1) define on the finite ball $|p|\le\|B\|L$
$$
 F_h(p)=|p|^2+\mathcal P_h(M,l_v-B^*p,L).
$$
All the field dependence in these functions is given by (271.1). On a fixed small projective chart $\|Y\|\le\delta$ let $\lambda_U(h)$ be the minimum quotient at $U+Y$, with the transported work and normalized by $G_{hv}[U+Y]$. Then
$$
 \boxed{\frac{\lambda_U(h)-H-h(c_v-J)}{h^2}
 =D_v-|z|^2+\min_{|p|\le\|B\|L}F_h(p)+o(1).} \tag{272.2}
$$

To see the bound on directions, test with $U+hL$ using the lift from Section 1, giving stress at most $H+h(c_v-J)+O(h^2)$. Subtract this leading stress times $G_{hv}[U+Y]$ from the transported work including penalties. The material estimates and (272.1) give a lower bound
$$
 c\|Y\|^2-O(h\|Y\|+h^2)+
 \frac1{2h}(RY-hz)^TD(RY-hz).
$$
Here $G[U+Y]=1+G[Y]$, and the $O(h\|Y\|^2)$ terms are absorbed by reducing c. The estimate follows by completing the square and absorbing $C|RY|^2$. Therefore minimizing directions $Z=Y/h$ are uniformly bounded. Choose the fixed direction radius larger than this bound and the lift norm, or use successive integer radii, taking the h limits first.

On bounded directions satisfying contact the quotient numerator after subtracting the leading stress times its denominator, divided by $h^2$, is
$$
 D_v+Q[Z]+2l_v(Z)+\mathcal C_h(Z)+o(1).
$$
The denominator tends uniformly to one; only bounded values of the last expression matter because the lift supplies an upper bound and the negative terms are bounded. The nonnegative cost forces $RZ=z+O(\sqrt h)$ on all competing directions. Thus $|RZ|^2$ may be added and $|z|^2$ subtracted to error $o(1)$, also in the reverse comparison because the added term is bounded. Complete the other negative square by
$$
 -|BZ|^2=\min_{|p|\le\|B\|L}\{|p|^2-2p\cdot BZ\}.
$$
Both operations are minima, so no interchange of a minimum and a maximum is required. This proves (272.2).

## 3. Recover both endpoints and detect uniqueness

The $F_h$ are uniformly bounded on the finite ball by the lift above and nonnegativity of the cost below. They are uniformly Lipschitz there, with bound $4\|B\|L$ by testing the same direction. If B has no rows use a single point. Let $\mathcal F$ contain all uniform cluster functions as $h\downarrow0$. This compact nonempty family is determined by the joint cluster lists of values on any countable dense source set: use a common h sequence, then extend by the Lipschitz bound. Equivalently a finite $\delta$-net approximates each minimum with error at most $4\|B\|L\delta$, uniformly before the h limit. Therefore the exact lower and upper endpoints in (272.2) are
$$
 D_v-|z|^2+\min_{F\in\mathcal F}\min_p F(p),\qquad
 D_v-|z|^2+\max_{F\in\mathcal F}\min_p F(p).
$$
The coefficient exists exactly when all these cluster functions have the same minimum. Pointwise convergence at a dense set suffices but is stronger than needed. One must not independently choose the worst subsequence at each p. These formulas require no explicit contact-set regularity or trace of a gradient against the pressure. When every hard winner satisfies (272.1), isolation and compactness give finitely many modes. Compare first the smallest leading slope $c_v-J$, and then take the minimum over those tied modes **on common subsequences** before the endpoint operations. At fixed v the local chart minima describe the global stress for small h by convergence of winners into the rigid set.

This construction gives bounded two-sided limits and an analytical equality test. It does not assert automatic coincidence of the limits for every pressure measure.
