# Stage 38 — Quadratic placement accuracy with interval values and a three-trial dual

[Transport constants](37_QUADRATIC_PLACEMENT.md) · [Site stress intervals](31_STRAIN_CERTIFICATES.md) · [Rational implementation](../verification/envelope38.py)

## 1. What is being approximated

The error here is in optimizing the **continuum** critical stress over bolt positions. The resolution parameter is a site-box size, independent of the number of contact samples, deflection modes or bolts. Use Stage 37's positive constants $\beta,D$, so $\lambda(s)-\beta|s|^2$ is concave and $\lambda$ is $D$-Lipschitz on the compact clearance rectangle $S$. Larger certified constants work. No assumption on the number of negative free modes, finiteness of the hard reaction or contact topology enters.

This uses the entire rectangular family of Stage 37 with arbitrary positive dimensions and thicknesses. At every site the energy includes bending, membrane, unilateral opening $g=w_1-w_2\ge0$, the normal term $n g(s)^2$ and both physical shear terms with averaged slips

$$S_j=\overline{u_1^j-u_2^j+(t_1 w_{1,j}+t_2 w_{2,j})/2},\qquad j=X,Y.$$

A hard row imposes zero slip or zero pin opening. Free transverse translation cancels $S_Y$ for the single connector. The axial row remains coupled. No contact nodes are imposed in the placement proof.

The input from modern optimization is the weakly convex Moreau envelope as discussed by Renaud, Leclaire and Papadakis in [On the Moreau envelope properties of weakly convex functions (2025)](https://arxiv.org/abs/2509.13960). We apply it to minus the site stress with a box constraint. The endpoint parameter, finite trial dual and interval estimates below are derived directly. We make no priority claim for the method.

## 2. A smooth objective with the same optimal sites

For any closed subrectangle $B\subseteq S$ and $\alpha\ge\beta$ define

$$E_B(y)=\max_{s\in B}\{\lambda(s)-\alpha|s-y|^2\},\qquad y\in\mathbb R^2.$$

Throughout a calculation keep $\alpha$ fixed. The maximand is concave in $s$. For $\alpha>\beta$ its maximizer $P_B(y)$ is unique. For $p=P_B(y)$ and every $s\in B$,

$$E_B(y)-[\lambda(s)-\alpha|s-y|^2]\ge(\alpha-\beta)|s-p|^2.\tag{38.1}$$

This follows by comparing $p$ with $(1-t)p+ts$ using concavity after removal of the quadratic and sending $t$ down to zero. Apply it in both directions for $y,z$ to get

$$(\alpha-\beta)|P_B(y)-P_B(z)|^2
\le\alpha(y-z)\cdot(P_B(y)-P_B(z)).$$

Thus the map is Lipschitz. Evaluating each maximum at the other's optimizer sandwiches the difference quotient and yields $\nabla E_B(y)=2\alpha(P_B(y)-y)$. At $\alpha=2\beta$ the last inequality gives $|(P_B(y)-y)-(P_B(z)-z)|\le|y-z|$, so the gradient has Lipschitz constant $4\beta$. This holds even at transitions of the critical plate mode.

For every $\alpha\ge\beta$, $\max_{y\in B} E_B(y)=\max_B\lambda$, and their maximizing sets coincide. The penalty is nonnegative and equality at the global value forces $s=y$. A fixed point of $P_B$ alone need not be a global optimizer. At $\alpha=\beta$ the inner problem can have ties. We do not differentiate that endpoint envelope.

## 3. Exact endpoint dual with at most three trial cuts

Take $\alpha=\beta$. Use the Stage 37 cuts $q_i$ from normalized feasible trials at arbitrary base sites with energy at most $2U$. For fixed $y$ each

$$l_i(s)=q_i(s)-\beta|s-y|^2$$

is affine and majorizes the penalized stress. With $V(B)$ the corners,

$$\boxed{E_B(y)=\min_{i_1,i_2,i_3,\ \omega\in\Delta_3}
\max_{v\in V(B)}\sum_{j=1}^3\omega_j l_{i_j}(v).}\tag{38.2}$$

Here $\Delta_3$ means three nonnegative weights summing to one. The indices range over the continuum trial family. To prove attainment, select a maximizer $s_0$ of the penalized stress. Its directional derivative is the minimum over the active material slopes at $s_0$ shifted by $-2\beta(s_0-y)$, by the compactness argument of Stage 37. The convex hull of these shifted slopes must meet the outward normal cone of $B$ at $s_0$. Otherwise separation supplies a feasible direction of strict improvement. Three slopes suffice by planar Carathéodory. Their touching affine combination has maximum at $s_0$ and hence the same value at some corner. Every other combination is an upper bound. This proves equality even on a box boundary.

For a **supplied finite list** the same argument applies to the minimum of the affine cuts. Its maximum is found by enumerating intersections of three independent planes in $(s_x,s_y,t)$ bounding $s\in B,\ t\le l_i(s)$. Equivalently minimize the corner bound over triples of that list. A feasible site lower stress minus the penalty reaching this upper value certifies the inner answer exactly. Unknown active continuum trials are not eliminated by (38.2).

## 4. A guaranteed stress and location bound on each box

Let $y_B$ be its center and $r_B$ its half diagonal. Suppose a witness $s_B\in B$ gives a certified lower value $L_B$ for the penalized objective there, and $E_B(y_B)\le L_B+\epsilon_B$. Then

$$\boxed{L_B+\alpha|s_B-y_B|^2\le\max_B\lambda
\le L_B+\epsilon_B+\alpha r_B^2.}\tag{38.3}$$

The upper bound follows by reinstating the largest possible penalty. On a partition take the largest left side $L$ and the largest right side $U_*$, retaining the best actual witness. Its stress loss is at most

$$U_*-L\le\max_B(\epsilon_B+\alpha r_B^2).$$

On an $m$ by $m$ equal partition of a site rectangle of side lengths $a,b_s$, the geometric part is exactly $\alpha(a^2+b_s^2)/(4m^2)$. This is a quadratic **stress** bound in the box width with controlled inner error. There are $m^2$ boxes. It is not a quadratic rate in total work.

Discard boxes with upper value below $L$. For $\alpha>\beta$ every global optimizer in a surviving box also satisfies

$$|s_*-s_B|\le
\sqrt{\epsilon_B/(\alpha-\beta)}
+\sqrt{(L_B+\epsilon_B+\alpha r_B^2-L)/(\alpha-\beta)}.\tag{38.4}$$

Indeed (38.1) bounds the distance of each point from the same inner maximizer. For a partition with vanishing maximum radius and inner error the surviving union converges in Hausdorff distance to the full maximizing set. Every winner stays covered. Each surviving box contains a witness within $\epsilon_B+\alpha r_B^2$ in stress of the incumbent or better, so no sequence of those boxes can accumulate outside the maximizing set by compactness. This is not a universal coordinate error rate for a single chosen winner.

## 5. Obtaining the inner interval from stress evaluations only

A finite plan for the inner problem avoids guessing active slopes. Assume a point oracle returns $[l,u]$ enclosing $\lambda$ with width at most $\tau$. The Stage 31 lower and upper hierarchies can be refined at each queried point for any positive $\tau$. Their internal cost is separate. Subtract the known penalty from both endpoints. A Lipschitz bound in either axis is $K=D+2\alpha r_B$. A rational upper bound on the radius may be substituted.

For concave $f$ on an interval of length $w$, evaluate lower values at the trisection points $a<b$. If the first lower value is at least the second, discard the right third. Otherwise discard the left third. With lower errors bounded by $\delta$, the lost maximum is at most $\delta$ in a single step. For example in the first case $f(b)-f(a)\le\delta$ and for $x>b$ concavity gives $f(x)\le f(b)+(x-b)(f(b)-f(a))/(b-a)\le f(b)+\delta$. The retained interval includes $b$. The other case is symmetric.

After $k$ steps the midpoint lower witness has error at most

$$T(w,k,\delta)=(k+1)\delta+\tfrac12 K w(2/3)^k.$$

Run this on the transverse interval at each queried longitudinal coordinate. The exact transverse maximum is concave in the longitudinal coordinate by joint concavity and convexity of the box, and is $K$-Lipschitz by using the same transverse competitor. With widths $w_x,w_y$ the total inner bound is

$$\epsilon_B=T(w_x,k_x,T(w_y,k_y,\tau)).\tag{38.5}$$

At most $(2k_x+1)(2k_y+1)$ site intervals are needed. A safe explicit choice for tolerance $\epsilon>0$ uses the least nonnegative integers satisfying

$$K w_x(2/3)^{k_x}\le 2\epsilon/3,\quad
(k_x+1)K w_y(2/3)^{k_y}\le 2\epsilon/3,\quad
\tau=\epsilon/[3(k_x+1)(k_y+1)].$$

These integers equal the positive parts of the ceilings of the corresponding base-$3/2$ log ratios, with zero used for a zero width. The code uses rational comparisons. Thus $\epsilon_B\le\epsilon$. For fixed positive geometry and $\epsilon$ proportional to $m^{-2}$ this gives $O(m^2\log^2(2m))$ interval queries, without a bound on the cost of each interval. The rate needs no regularity of the pressure.

## 6. Limits

The [calculator](../verification/envelope38.py) takes an interval oracle and certified constants. It returns bounds and boxes, not an elasticity oracle. Its tests use analytical functions with known maxima, including a cusp and multiple winners. They test the outer optimization and do not compute the reference plate. Neither the finite endpoint dual nor the convergence rate is a closed expression for the exact stress, site or free boundary for arbitrary inputs.

## 7. Separate interval refinement of the Stage 23 plate

To provide a physical benchmark independent of the envelope tests, we also strengthened the [Stage 23](23_ONE_BOLT_COMMON_POLE.md) admissible fields. This calculation uses the same reference dimensions 1000 by 150 mm, thicknesses 1 and 2 mm, $E=200000$ MPa, $\nu=0.3$, 4 by 4 mm patch, hinge origin and **centered** transverse coordinate. For $n\ge100000$ and $k_{sX}\ge500000$ N/mm including hard limits we obtain

$$\boxed{0.523<\lambda_*<0.582\ {\rm MPa},\qquad 196<x_*<388,\quad |y_*|<60\ {\rm mm}.}$$

| Absolute transverse coordinate (mm) | Necessary longitudinal range (mm) |
|---|---|
| $[0,30)$ | $(196,388)$ |
| $[30,50)$ | $(207,370)$ |
| $[50,60)$ | $(233,333)$ |

The upper stress alone extends to all nonnegative stiffnesses by comparison with the double-hard optimum. The other conclusions use the existing lower witness. These are strict exclusions, not an optimality claim for any point inside.

In the Stage 22 O7 gap use $z=\cos(\pi X/L)$ and $c_x=\cos(\pi x/L)$. The trial gap is proportional with nonnegative scale to

$$\sin(\pi X/L)(z-c_x)^2
\sum_{j=0}^{22} w_j {22\choose j}((1+z)/2)^j((1-z)/2)^{22-j},\qquad w_j\ge0.$$

It is pinned, nonnegative, and ends at sine harmonic 25 by the product-to-sum identity. Thus in Stage 23 Q5 move the low block endpoint from 17 to 25 and the periodic block start from 18 to 26, with 50 transverse pairs retained. The bound on harmonics 41 through 400 is unchanged. The parity and modal orthogonality arguments are unchanged. The odd common contribution grows with $|y|^2$, as does the membrane lower compliance. A strict negative trial sign at a transverse threshold therefore suffices for all larger distances from the center. Candidates use floating arithmetic only to select nonnegative coefficients. Rounded rational weights and outward intervals decide the sign.

The [reference checker](../verification/refine38.py) with `--upper` certified all 193 unit intervals from 195 through 388 at 0.582 MPa, threshold zero. Without that flag it certified the following additional exclusions at 0.523 MPa (51 unit intervals). In each case start from the necessary ranges of Stage 23.

| Threshold (mm) | Closed intervals excluded (mm) |
|---|---|
| 0 | [195,196] |
| 30 | [205,207], [370,373] |
| 50 | [228,233], [333,336] |
| 60 | [265,300] |

Run from the repository root with Python, NumPy and SciPy, leaving assertions enabled.

```sh
python verification/envelope38.py
python verification/refine38.py --upper
python verification/refine38.py
```

The earlier M7, M8, O1, Stage 23 localization and lower witness are reused. The historical suite was not rerun. The physical refinement uses the trial argument, independently of the Moreau placement rate.
