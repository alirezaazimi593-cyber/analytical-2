# 196 — Eliminate the contact projection by a strict scalar certificate

[Model](178_SIMILARITY.md) · [Density](168_MINIMUM_COUNT.md) · [Fixed scalar syntax](197_SCALAR_SWITCH.md) · [Scope of the algebraic obstruction](194_ALGEBRAIC_OBSTRUCTION.md)

**Result.** There is a finite quantified real formula for the switch set, with unrestricted sine and exponential, for each maximum count n. Its variables are scalars. It contains no metric projection, inverse plate operator, Green response, unknown function or free boundary. The formula is finite in **syntax**. It has unbounded integer witnesses and is not an algorithm guaranteed to finish after finitely many arithmetic operations. This distinction matters even for one fastener.

## 1. Use strict failure of a trial stress

Fix k centers in the dimensionless rectangle of Stage 187 with positive pitch and positive setbacks larger than the respective patch half-sizes. Use the material, end traces and free longitudinal edges of Stage 178. Let z be a proposed dimensionless stress. For a concrete finite trial define
$$
D_z=A+\sum_{\text{finite rows }j} w_j L_j^2-zG .
$$
Here A and G are exactly $\mathcal E_*,G_*$ of (178.2). The rows at each bolt are the point gap and both means of the relative membrane displacement plus the thickness-weighted half-sum of slopes. Their physical weights become $k_N L^2/(ET^3), k_X/(ET), k_Y/(ET)$. Leave all transverse constants in the polynomial fields. Thus no spurious per-bolt elimination of transverse shear is made. Common rigid translations have no effect. A hard row requires $L_j=0$ and contributes no finite term.

Write $x=\xi,\ y=\eta/B$ on the unit square. Below, physical normalized derivatives are $\partial_x,B^{-1}\partial_y$, and area is $B\,dx\,dy$. Let $X=x(1-x)$ and
$$
J=\prod_{\text{hard normal }i}\big[(x-x_i)^2+(y-\eta_i/B)^2\big].
$$
For one common integer $d\ge0$ take six tensor polynomials of separate degrees at most d and form
$$
W_2=XP,\quad W_1=XP+XJQ,\qquad
U_{iX}=xR_i,\quad U_{iY}=T_i .
$$
Use ordinary powers for all but Q, whose Bernstein coefficients must be nonnegative on the unit square. These are scalar inequalities. Keep the hard shear equalities exactly. Denote existence of such data with $G>0$ and $D_z<0$ by $\mathsf{Below}(P_{\rm sites},z)$.

Then for all finite or hard stiffness patterns,
$$
\boxed{\mathsf{Below}(P_{\rm sites},z)\iff\lambda(P_{\rm sites})<z.} \tag{196.1}
$$
The forward direction follows from nonnegative gap and exact traces and rows. Conversely a strict deficit persists in an energy neighborhood of a normalized winning field. Stage 168 Section 3 gives density there: use disjoint logarithmic cutoffs at the hard normal points, sign-preserving approximation of the residual gap, Bernstein degree elevation, then the polynomial right inverse for the hard membrane readings. The patches are distinct translations of a common rectangle, so independence holds by Stage 166. The resulting single finite polynomial trial preserves the strict deficit. The use of density in the proof does not replace a non-strict inequality by a strict one. At equality no strictly failing witness exists. No polynomial minimizer at equality is assumed.

## 2. Arithmetic for a witness

Use the coefficient array $p_{ij}$ of $\sum p_{ij}x^iy^j$ and zero outside its declared range. All formulas in this section are finite instructions for the scalar expansion in Stage 197.

* To convert Q to powers use the one-dimensional matrix
$$
T_{ij}=\mathbf1_{j\le i}(-1)^{i-j}{d\choose j}{d-j\choose i-j}
$$
on indices from zero through d, with entries above the diagonal defined as zero. The bivariate coefficient array is $TQ_{\rm Bern}T^T$.
* The two derivative arrays are $(i+1)p_{i+1,j}$ and $(j+1)p_{i,j+1}/B$. Products use convolution $\sum_{a=0}^i\sum_{b=0}^j p_{ab}q_{i-a,j-b}$. Integrate an array over the plate by $\sum Bp_{ij}/[(i+1)(j+1)]$.
* At $(x_i,\eta_i)$ evaluate by ordinary powers at $(x_i,\eta_i/B)$. For a patch mapped to $[l,r]\times[b,t]$ take the sum of the coefficients times
$$
\frac{r^{i+1}-l^{i+1}}{(i+1)(r-l)}
\frac{t^{j+1}-b^{j+1}}{(j+1)(t-b)} .
$$
No unknown integrals remain. In particular a translation constant has patch mean equal to itself.
* For clarity let $Q_\nu(H)=H_{11}^2+H_{22}^2+2\nu H_{11}H_{22}+2(1-\nu)H_{12}^2$ for symmetric H. With $\nabla=(\partial_x,B^{-1}\partial_y)$ integrate the array
$$
\sum_{i=1}^2\frac{r_i^3Q_\nu(\nabla^2 W_i)/12+r_i Q_\nu(\operatorname{sym}\nabla U_i)}{1-\nu^2}
$$
for A, and $\sum_i r_i(\partial_x W_i)^2$ for G. Compute the hard conditions and finite row contributions from Section 1. A uniform separate degree bound for intermediate field products in these integrands is $2(d+2+2k)$. Use larger temporary ranges for scalar powers when required.

## 3. Why a strict witness is preferable to encoding the contact set

The contact set of the actual winner need not equal that of any polynomial trial. The proof uses trial work only. In particular pressure continuity, point reaction finiteness, contact topology and the unsettled inverse coefficient play no part. The quantifier over d is essential to the present construction. Stage 197 converts all variable-length coefficient and calculation arrays into a fixed number of scalar variables. It does not bound the size of a witness.
