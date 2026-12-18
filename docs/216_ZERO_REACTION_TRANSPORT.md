# 216 — Vanishing transport cost at a zero-reaction hard pin

[Quadratic gap](139_ZERO_FORCE_CURVATURE.md) · [Pinned sources](151_HARD_RESPONSE.md) · [Crossing](152_FORCE_BOUND.md) · [Moving pin](158_LOG_DROP.md)

## 1. The stationary problem

Retain the one-bolt hypotheses of Stages 119–158 including zero maximal hard flux. The physical shear patch stays fixed. Its interior contains the normal pin s. The transverse shift releases the single transverse reading, and axial shear enters through $k=(M_X+1/k_{sX})^{-1}$ including the endpoints. Let H be the hard stress, $H_y$ the stress with just the hard normal point moved to $s+y$, and $U$ any normalized hard winner of zero normal reaction. No positivity of the quadratic gap matrix and no restriction on its rank or contact set are needed.

For the pinned source minimizer $V_x$ use $p(x),P(x),B,Q$ of [Stage 151](151_HARD_RESPONSE.md). Write $r=|P(x)|$ and set
$$
 \mathcal D_2=\limsup_{y\to0,\ y\ne0}\frac{[H-H_y]_+}{|y|^2}.
$$
Then
$$
 \boxed{\liminf_{x\to BU,\ r>0}\frac{p(x)}{r^2}
 \ \ge\ \sup_{a>0}(a-\mathcal D_2a^2)=\frac1{4\mathcal D_2}.} \tag{216.1}
$$
At zero use infinity, at infinite drop use the trivial zero bound. In particular a flat lower support $H_y\ge H-o(|y|^2)$ removes every excess-load crossing at that mode. The logarithmic transport bound by itself did not imply this at zero reaction.

## 2. An energy estimate on shrinking annuli

Translate s to the origin. The representation and log moment in Stage 139 imply, for $g=g_U$,
$$
 \|D^2g\|_{L^2(B_R)}\le C R,\qquad
 \|\nabla g\|_{L^2(B_R)}\le C R^2 . \tag{216.2}
$$
Indeed the Hessian of $|z|^2\log |z|$ is bounded by $C(1+|\log |z||)$ near zero. For $|\xi|\le2R$ the translated kernel Hessian has disk norm at most $CR(1+|\log R|)$ by radial integration. Multiply by the mass there and use (139.1). For $|\xi|>2R$ its norm is at most $CR(1+|\log|\xi||)$ on the fixed small support. Minkowski's integral inequality and the smooth remainder prove the first bound. The second follows by scaled interpolation on the disk using $\|g\|_{L^2(B_R)}=O(R^3)$ from (139.2). This uses no uniform pointwise Hessian bound.

## 3. Move only the relative displacement

Use the bending-weighted mean $v=(D_1w_1+D_2w_2)/(D_1+D_2)$, so the bending work splits exactly into its v part and $D_r\mathcal B[g]$, $D_r=D_1D_2/(D_1+D_2)$. Keep v fixed and replace g by $g\circ T_y^{-1}$, $T_y(z)=z+\chi(z)y$. Here $\chi$ is one near the origin and supported strictly inside the shear patch. Denote the resulting pair by $S_yW$. It preserves the sign and transports the hard point. The integral of the gradient of the compactly supported change is zero, hence the shear term is unchanged. At $V_x$ the first derivative of
$$
 \Psi_x(S_yW)=Q[S_yW]+|BS_yW-x|^2
$$
is $P(x)$ from Stage 129. Indeed the difference from moving both fields is a common-field change. At $V_x$ all common variations are stationary. For clarity the common field transported by the full map is locally $H^3$ at $V_x$ by its interior biharmonic equation with $L^2$ right side (test common bumps, eliminating contact and pin terms, and integrate the source rows by parts). Hence its change is differentiable in bending norm. Pairing the change with the relative transport also gives no first-order term by strong continuity. Independence of the inner cutoff follows by comparing two moving-pin maps or by Stage 129.

Choose $\chi$ with outer radius R and inner radius $2^{-m}R$ by a smooth transition in $\log(R/|z|)/(m\log 2)$ constant outside $(0,1)$. On each of m dyadic annuli of outer radius b,
$$
 |\nabla\chi|\le C/(mb),\qquad |D^2\chi|\le C/(mb^2).
$$
For each fixed cutoff and unit direction e the second Taylor coefficient at $y=0$ of the transported relative bending work is bounded by a constant times
$$
 \int |D^2g|^2|\nabla\chi|^2+
        |\nabla g|^2|D^2\chi|^2 .
$$
To see this put $J=I+t e\otimes\nabla\chi$. The pulled-back Hessian is
$J^{-T}(D^2g-t(e\cdot J^{-T}\nabla g)D^2\chi)J^{-1}$.
Use the determinant factor $\det J=1+t e\cdot\nabla\chi$ and bound the mixed products by the sum of squares. No derivative of g of order three occurs. At U each annulus costs $O(m^{-2})$ by (216.2), giving a total $O(1/m)$.

The pure relative part of G obeys the same calculation with only $\int|\nabla g|^2|\nabla\chi|^2$. For the mixed term integrate the derivative on v by parts against the compact change of g. The $L^2$ norm of the second derivative in t of $g\circ T_{te}^{-1}$ at zero is at most
$$
 C\big(\|D^2g\|_{L^2(B_R)}+\||\nabla\chi|\nabla g\|_{L^2(B_R)}\big)=O(R)
$$
at U by (216.2) and geometric summation. The first derivative norm is $O(R^2)$. These two estimates also handle every B row after the same integration by parts. The derivatives in $L^2$ follow first for smooth functions and then by $H^2$ approximation with the cutoff fixed. All second Taylor coefficients are continuous under strong bending convergence, uniformly in directions. For the mixed and B terms this follows from continuity of composition on $L^2$ and the inverse map derivative formulas, uniformly on compact families of fields. The material bending terms have smooth bounded coefficients for each fixed cutoff.

Consequently for each $\varepsilon>0$ one can first fix m large and R small, then take $x\to BU$ and $y\to0$, to obtain
$$
 \Psi_x(S_yV_x)\le p(x)+P(x)\cdot y+\varepsilon |y|^2. \tag{216.3}
$$
Here $V_x\to U$ strongly by the projection estimate of Stage 119. No uniform Taylor expansion in a collapsing support has been assumed.

## 4. Consequences for all singular sequences

For fixed $a>0$ choose $y=-aP(x)$. The left side of (216.3) is at least $(H_y-H)G[S_yV_x]$ by the displaced hard Rayleigh test. The geometric work tends to one. Divide by $r^2$ and let $\varepsilon$ decrease to zero to prove (216.1). With $\mathcal D_2=0$, Stage 152 has $\alpha=p(1+k(x))/r^2\to\infty$ even for bounded circle means. Thus every record at U has crossing zero.

If $\mathcal D_2<\infty$ the force is locally bounded at this mode. More precisely any diverging-mean record has crossing zero and a bounded-mean record satisfies $\alpha\ge(1+k_0)/(4\mathcal D_2)$. For a uniform finite bound when $k_0$ varies, argue by contradiction using (152.1) localized to sequences approaching this mode. The ratio there is bounded by (216.1) and $1+k\ge1$.

If all hard winners have zero maximal flux, $\mathcal D_2<\infty$ also gives $L=0$ in Stage 158, controlling all positive-reaction modes. Any hypothetical unbounded sequence extracts a limiting mode by compactness, and is excluded by the positive-reaction result or (216.1). If $\mathcal D_2=0$ then
$$
 \boxed{\lim_{n\to\infty}n(H-\lambda_n)=F_*^2,\qquad
         n g_{W_n}(s)\longrightarrow F_*}
$$
for **every** choice of normalized soft winners. This follows by (158.4), the lower trial there and the force envelope of Stage 130, or by the secant inequalities of Stage 211. If there are no zero-reaction modes, finite $\mathcal D_2$ already suffices for this conclusion. The statement includes mixtures of zero and positive reactions under the flat support test.
