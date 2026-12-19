# 263 — Zero directions that need not integrate to a family of modes

[Contact variations](259_JUNCTION_COST.md) · [Graph space](260_ATTACHED_RELEASE.md) · [Moving families](262_MODE_FAMILIES.md) · [Ray test](264_RAY_TEST.md)

## 1. A fixed-mode criterion using only the kernel fields

Use Stage 259 at a hard winner U of a fixed array. Write N for the kernel of $\mathcal J=Q+B$ on $Y_B$. Its dimension is finite by Stage 260. We allow extra zero directions without requiring them to be velocities of actual rigid winners. Make the following tests on a basis of N.

* The gap of each basis field is $O(y^2)$ in normal coordinates near each compact regular subarc off V, uniformly on that compact piece. The gap vanishes on D, all pressed arcs and the pins by membership in Y.
* For every $N_0\in N$ the functional $Q(N_0,\cdot)$ is a sum of row forces and a pressure functional with density bounded relative to the reference pressure. More precisely, for $d\lambda=d\mu+\rho\,ds$ on the pressure sets assume
$$
 Q(N_0,W)=l(N_0)\cdot RW+\int b(N_0)g_W\,d\lambda,\qquad
 |l(N_0)|+\|b(N_0)\|_\infty\le C\|N_0\|_X .
$$
Choose these representations linearly from the basis. It suffices that $|Q(N_0,W)|\le C\|N_0\|_X(|RW|+\Lambda(W))$ for every $W\in K$. A bilateral neutral mode with identically zero gap and $Q(N_0,\cdot)=0$ passes both tests. For area pressure alone the first test is vacuous.

Then for normalized feasible W approaching U,
$$
 Q[W]+2r(U)\cdot RW\ \ge\
 c\|Y_0\|_X^2-C_1|RW|^2-o(1)|RW|, \tag{263.1}
$$
where $W=aU+N_0+Y_0$, $a=G(U,W)$, $N_0$ the X-orthogonal projection of $W-aU$ onto N, and $G(U,Y_0)=0$. This last equality follows from $G(U,N_0)=0$. The little-oh is uniform as $W\to U$ at this fixed base. No bound of the full distance to U by the energy is claimed.

## 2. Proof

Since $B[N_0]=0$ by the first test, $Q[N_0]=0$. We also have $Q(U,N_0)=0$, $\Lambda(U)=\Lambda(N_0)=0$. Expanding gives
$$
 Q[W]+2r(U)\cdot RW
 =Q[Y_0]+2a\Lambda(W)+2(1-a)r(U)\cdot RW+2Q(N_0,W).
$$
Hence it suffices to show
$$
 Q[Y_0]+(2a-2C\|N_0\|)\Lambda(W)
 \ge c\|Y_0\|^2-C_1|RW|^2
$$
near U. As in Stage 237 the only possible obstruction has $s=\|Y_0\|\to0$ positive, $|RW|/s\to0$, and limsup of the left side divided by $s^2$ nonpositive. Then $\Lambda(W)=O(s^2)$. Extract $Y_0/s\rightharpoonup Z$. It is orthogonal to N, and its limit gap vanishes on the pressure support because both $g_U$ and $g_{N_0}$ vanish there and the scaled pressure work is bounded. We have $RZ=0$ and $G(U,Z)=0$.

On each compact subarc test feasibility at $y=s w$ for a fixed smooth bounded w. In the gap divided by $s^2$, the U term tends to $\kappa w^2/2$ since $a\to1$. The kernel contribution is $O(\|N_0\| w^2)=o(1)$ by the uniform basis estimate, **irrespective of the ratio $\|N_0\|/s$**. The remaining terms give the lower estimate of Stage 249. Exhaustion gives $\liminf 2\Lambda(W)/s^2\ge B[Z]$. Thus $Z\in N$, forcing $Z=0$ by orthogonality. Coercivity with R on the unit directions contradicts the nonpositive limsup. This proves (263.1) since $|1-a|+\|N_0\|\to0$.

## 3. Physical consequence

For a fixed positive stiffness ray with compliances $h\beta_j$ on released rows, let every hard winner pass this test or another local upper test giving the same fixed-mode bound. Assume bounded reactions. Then
$$
 \lim_{h\downarrow0}\frac{H-\lambda(h\beta)}h
 =\sup_{U\in E}\sum_j\beta_j r_j(U)^2.
$$
Indeed along any soft winning sequence extract a strong limit U. Apply (263.1) at **that** U. The penalty absorbs $C_1|RW|^2$ and the coefficient $o(1)$ adds only a vanishing amount to the supporting forces in the square completion. This proves the upper bound. The lower trial is Stage 236. Equality forces the selected U to attain the supremum and each released force to converge to its value there along this subsequence. Hard coordinates remain zero readings and are omitted. Stage 240 Section 3 gives the absolute all-path estimate by the ray comparison. The same local upper bound applies to near-winning fields tending to U, so the first-order argument of Stage 247 applies at sharp rigid optima with these bounds in place of (237.1). Exact finite saturation for zero reactions does not follow from the little-oh term alone.

## 4. A separate obstruction to a finite second coefficient

Drop the two kernel tests of Section 1. Suppose the Stage 259 contact hypotheses and Stage 250 transport conditions hold. Take a fixed v and compliances $h\beta$, let $z=\beta r$ componentwise, and choose a first-order lift L in the affine space of Stage 256. If there is a kernel vector N with
$$
 \mathcal J(L,N)+Q'_v(U,N)\ne0,
$$
then
$$
 \lim_{h\downarrow0}
 \frac{\lambda(hv,h\beta)-H-h(c_Uv-J_U)}{h^2}=-\infty .
$$
Indeed for every fixed real s, the affine recovery with $Z=L+sN$ gives an upper bound on the limsup by the quadratic expression (256.1) evaluated at Z. Its slope in s is twice the displayed nonzero number, its quadratic coefficient is zero. Taking the infimum over s **after** the limsup gives the result. It also holds for a local minimum in any fixed ball about U. If the first coefficient is selected by another mode the global statement can be trivial, so apply the local comparison for diagnosing a particular branch. The obstruction is independent of the chosen lift by polarization on $Y_B$. It shows why simply replacing a singular inverse by a pseudoinverse can give an incorrect second coefficient.
