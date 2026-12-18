# 189 — Explicit layout transitions and a finite-stiffness error band

[Full map](187_DIMENSIONLESS_ATLAS.md) · [Boundary tests](188_TRANSITION_SETS.md) · [Uniform estimate](185_PLACEMENT_CONFLICT.md) · [Free shape](01_ZERO_CONNECTORS.md)

Use dimensionless variables and $(\alpha,\beta_X,\beta_Y)=t(a,c,b)$ for identical bolts. Here b is a transverse stiffness weight, not plate width. Sections 1 and 4 apply to general admissible rectangles and pitch constraints. Sections 2 and 3 exhibit explicit cuts through the map. The explicit switches concern the first-order design as $t\downarrow0$; the full finite-stiffness boundaries are (187.2) and (188.1)–(188.2).

## 1. A support function for every count at unequal thickness

For unequal sheets normalize the free gap to $\phi=\sin(\pi \xi)\Phi(\eta)$ by $G_*=1$. Write $r_m$ for the thinner fraction. From the free mode and patch averaging define
$$
H_x=\frac{\sin(\pi h_x)}{\pi h_x},\qquad
P(y)=\fint_{y-h_y}^{y+h_y}\Phi,\qquad
D(y)=\frac{\Phi(y+h_y)-\Phi(y-h_y)}{2h_y},
$$
$$
l(x,y)=\tfrac12 r_m\pi H_x P(y)\cos(\pi x),\qquad
u(x,y)=\tfrac12 r_m H_x D(y)\sin(\pi x).
$$
Both slip signs reverse if the lower sheet alone bends, leaving all formulas unchanged. Define the three-coordinate image
$$
z(s)=\left(\sum_i\phi_i^2,\ \sum_i l_i^2,\ \frac1k\sum_{i<j}(u_i-u_j)^2\right),\qquad
K_k=\operatorname{conv}\{z(s):s\in P_k\}.
$$
This compact body depends on geometry, material and detailing but **not** stiffness. For $w=(a,c,b)\ge0$ the first-order optimum is $m_k^*=\max_{z\in K_k}w\cdot z$. All optimal layouts are the inverse image of the exposed face, by (178.3) and (180.2). The complete set of weights supporting a particular feasible layout s is
$$
\{w\ge0:\ w\cdot(z(s)-z(q))\ge0\ \forall q\in P_k\}.
$$
Normalize $a+c+b=1$ if desired. For the best count through n use the convex hull of the union of all images, retaining count labels. Convexification is a calculation of a support value only. Bolts are not fractionally installed. A tie between distinct images requires $w\cdot(z(s)-z(q))=0$ **and** both global support conditions. Exposed points can move continuously, so this is not in general a polygonal diagram. Equal thickness uses the smaller eigenvalue of the two-dimensional form of Stage 185, not the single free shape rule.

## 2. Single site in a general allowed rectangle

Let $y_*$ be an allowed ordinate farthest from $B/2$. Both $\Phi$ and P increase with absolute transverse offset, since the free shape is positive, even about the middle and strictly increasing outwards (Stage 1). For P differentiate its integral. Hence $y_*$ maximizes both contributions at any x. Write
$$
A=a\Phi(y_*)^2,\qquad C=c(r_m\pi H_x P(y_*)/2)^2 .
$$
The score is $C+(A-C)\sin^2(\pi x)$. For $A>C$ take the allowed abscissa nearest $1/2$, for $A<C$ the farthest, and at equality every allowed abscissa is optimal at $y_*$. Retain both equidistant ends. If the maximum score is zero every site ties. Otherwise strict transverse monotonicity restricts the ordinate to the farthest set. The positive-weight transition in physical inputs is
$$
\boxed{\frac{k_N L^2}{k_X T^2}=
\left[\frac{r_m\pi H_x P(y_*)}{2\Phi(y_*)}\right]^2.}
$$
There is no axial pattern change if the allowed interval is a singleton. Transverse shear is released exactly at one site.

## 3. Closed first-order sections from one to n on a central row

For this section alone restrict the centers to $\eta=B/2$, with allowed axial interval $[l,r]$ and $(k-1)p\le r-l$. Set A,C as above at that ordinate. Here $D=0$ by symmetry. The score is $kC+(A-C)\sum_i\sin^2(\pi x_i)$. For $k=1$ use Section 2. For $k\ge2$, $0<p<1$.

**Normal-dominant side, $A>C$.** Every optimum has all adjacent gaps equal to p. If a gap exceeds p, move the left block slightly right if its last point is strictly left of the center. Otherwise move the right block slightly left. Every moved point strictly improves. Thus with $m$ the train midpoint,
$$
m\in[l+(k-1)p/2,r-(k-1)p/2],\quad x_i=m+(i-(k+1)/2)p,
$$
$$
\sum_i\sin^2(\pi x_i)=\frac k2-\frac{\sin(k\pi p)}{2\sin(\pi p)}\cos(2\pi m).
$$
Choose m nearest $1/2$ for $kp<1$, farthest for $kp>1$, and arbitrary at $kp=1$. Indeed feasibility implies $kp<2$. This reveals a pitch transition within a single stiffness regime when the permitted interval spans that threshold with nonzero midpoint freedom.

**Shear-dominant side, $A<C$.** Enumerate $j=0,\ldots,k$. Place j points at $l+i p$ for $i=0,\ldots,j-1$ and the other $k-j$ points at $r-i p$ for $i=0,\ldots,k-j-1$. Keep the feasible candidates with the left group at or left of the center and the right group at or right of it. Every sorted layout can be split by side of center, assigning a possible central point to either side. Pushing each side outward to its listed positions weakly decreases the sum, strictly if any point moved, and cannot close the central gap. Thus this enumeration is exact. Minimize
$$
F_j=J(j,l,p)+J(k-j,r,-p),\quad
J(h,x,d)=\frac h2-\frac{\sin(h\pi d)}{2\sin(\pi d)}
\cos(2\pi x+(h-1)\pi d),
$$
with $J(0,x,d)=0$. Split transitions occur at feasible lower-envelope ties $F_i=F_j=\min F$ or feasibility changes. Test for actual sign exchange as in Stage 188. At $A=C$ every feasible row layout has identical first-order score. These conclusions do not set the transverse stiffness to zero in the full model.

## 4. Positive-stiffness certificates for the full plate

For either thickness case use Stage 185 with $\lambda_0$ the free stress, $\delta=1-\lambda_0/\lambda_+$ and $C_0$ a common energy bound for unit-pattern spring work. If $tC_0\le\delta/2$, put $\varepsilon_t=2t C_0^2\lambda_0/\delta$. For any two nonempty compact layout classes, including different counts, write $\Delta m=m_C^*-m_D^*$. Then
$$
\boxed{\left|(V_C(t)-V_D(t))/t-\Delta m\right|\le\varepsilon_t,\qquad t>0.}
$$
This follows because both affine approximation errors belong to the same one-sided interval. A finite-stiffness tie therefore requires $|\Delta m|\le\varepsilon_t$. Strictly outside the band the sign is certified. Inside, use Stage 188. In particular the true optimizers are contained in $\{s:m(s)\ge m^*-\varepsilon_t\}$. For the row with $A\ne C$ this restricts the loss of the optimal sine-square sum to at most $\varepsilon_t/|A-C|$. It need not preserve the exact active pitch equalities.

For a one-dimensional weight path with a first-order class crossing at $u_0$ and $|\Delta m(u)|\ge\gamma |u-u_0|$ on the interval, every finite-stiffness tie there lies within $\varepsilon_t/\gamma$ of $u_0$ for a uniform $C_0$. Opposite certified signs at the two ends imply at least one equality by continuity when both classes persist continuously. A global exchange still requires exclusion of other competitors. This estimate supplies a computable exclusion band, without a claim of a universal finite-stiffness straight line.
