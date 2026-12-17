# Stage 70 — Local removal of the obstacle and the inverse coefficient

[Force](50_HARD_NORMAL_MODE_SELECTION.md) · [Leading law](55_MOVING_HARD_COMPARISON.md) · [Cutoff lemma](59_INVERSE_CLUSTER.md) · [Opening cap](68_OPENING_CAP.md) · [Checks](../verification/special69_70.py)

## 1. A hard problem with a small disk of signed gap

Use the full pair of plate fields and the supports of Stage 55. Write $a(W)=g_W(s)$, $K=\{g_W\ge0\}$, $G[W]=\sum_i t_i\|w_{i,X}\|_2^2$ and
$$
A_0[W]=\sum_i D_i B[w_i]+k\ell_s(W)^2,\quad
k=\frac{k_{sX}}{1+M_x k_{sX}},\qquad Q=A_0-HG.
$$
Here $H$ is the hard-normal stress, $k=1/M_x$ at hard axial shear and the free transverse translation releases the other shear row. For normal stiffness $n$ minimize $(A_0+n a^2)/G$ on $K$ to get $\lambda_n$. All forces are per unit geometric work normalization. The axial force is $k\ell_s(W)$ and the normal force is $na(W)$.

Take a closed disk of radius $R$ strictly inside the patch centered at the bolt. Use fixed length and amplitude units. Keep the point pinned and shear unchanged. Remove only the gap sign condition inside the open disk of radius $r\le R$:
$$
C_r=\{Y:a(Y)=0,\ g_Y\ge0\ \text{outside } B_r(s)\},\qquad
H_r=\min_{C_r,\ G=1} A_0,\qquad d_r=H-H_r .
$$
Thus $P_r=Q+d_r G$ is nonnegative on $C_r$. As $r$ decreases, $d_r$ decreases to zero by compactness, since every weak limit of normalized minimizers has nonnegative gap off the pin and is pinned. The rate matters.

**Theorem.** For $r_j=2^{-j}R$ suppose
$$
\sum_{j\ge0}\frac{\sqrt{d_{r_j}}}{r_j}<\infty . \tag{70.1}
$$
This Dini condition holds for example for $d_r=O(r^{2+\epsilon})$, or $O(r^2/(1+\log(R/r))^{2+\epsilon})$, $\epsilon>0$. At every index, including nonisolated sets of hard minimizers and zero reactions, with $E=\{V\in K:a(V)=0,G[V]=1,Q[V]=0\}$,
$$
\boxed{n(H-\lambda_n)\to F_*^2,\quad na(W_n)\to F_*,\quad
F_*=\max_{V\in E} F(V)<\infty .} \tag{70.2}
$$
Here $F$ is the least nonnegative supporting force of (50.1), and $W_n$ is any normalized finite winner. Every cluster mode maximizes $F$. This test uses only hard problems at the original site. It needs no estimate for the distance to the set of minimizers. Section 4 gives cases where there is no series to check.

## 2. A scale comparison

Let $\chi_r=\chi((x-s)/r)$ for a smooth radial nonincreasing cutoff equal to one on the half disk and supported strictly inside the unit disk. Set
$$
U_r=(D_2,-D_1)\chi_r/(D_1+D_2),\qquad q_r(W)=-Q(W,U_r).
$$
The gap is $\chi_r$, the average axial slope contribution is zero by compact support in the averaging patch, $G[U_r]\le C$ and $\|U_r\|_{H^2}\le C/r$ by planar scaling. In particular these variations do not change the shear spring energy.

For $W\in K$, $G[W]=1$, $Q[W]\le0$, write $a=a(W)\le1$. Then $Y=W-aU_r$ belongs to $C_r$ and so does $Y+tZ$ for **every** real $t$, where $Z=U_r-U_{r/2}$. The discriminant of this quadratic gives
$$
0\le P_r[Y]\le Q[W]+2a q_r(W)+C a^2/r^2+C d_r,\qquad
|P_r(Y,Z)|^2\le P_r[Y]P_r[Z].
$$
The first bound uses $G[Y]\le C$. Since $Q(W,Z)=q_{r/2}(W)-q_r(W)$, $P_r[Z]\le C/r^2$, $|Q(U_r,Z)|\le C/r^2$ and $|G(Y,Z)|\le C$, it follows that
$$
|q_{r/2}(W)-q_r(W)|\le C\left(
\frac{\sqrt a}{r}\sqrt{[q_r(W)]_+}+\frac a{r^2}+
\frac{\sqrt{d_r}}{r}\right). \tag{70.3}
$$
The bounded term $d_r$ is absorbed by the last term. All constants are independent of $W,a,r$. The comparison uses signed variations in the auxiliary disk only. No subtraction of a fixed lift is asserted feasible in the original obstacle.

For $V\in E$, set $a=0$. Then $q_{r_j}(V)$ converges uniformly on $E$ by (70.1), to a continuous function $q(V)$. In fact $F(V)=[q(V)]_+$. Testing with each $U_{r_j}$ proves one inequality. For the other, let $T\in K$ be smooth near the pin. Denote by $P T=(D_2,-D_1)g_T/(D_1+D_2)$ its relative part. The field $T-\chi_r PT$ is hard feasible, hence
$$
Q(V,T)\ge Q(V,\chi_r PT)=-a(T)q_r(V)+o(1).
$$
Indeed the residual lift has gap $\chi_r(g_T-g_T(s))$. Its Hessian is bounded in $L^2$ by Taylor's estimate and the shrinking support gives weak convergence to zero in $H^2$. For general $T$ replace its gap locally by a mollified gap with a smooth convex blend on a fixed interior annulus. This preserves the sign, converges strongly and leaves the supports unchanged. Passing to the limit proves the claim. Compactness of $E$ gives the maximum.

## 3. Uniform control down to the opening scale

Consider any such $W_i\to V\in E$ strongly with $a_i>0$ tending to zero. Fix $L_0\ge1$ and stop at the last $J=J(i)$ with $r_J\ge L_0\sqrt{a_i}$. Then
$$
\sum_{j<J}\sqrt{a_i}/r_j\le1/L_0,\qquad
\sum_{j<J}a_i/r_j^2\le 1/(3L_0^2).
$$
In (70.3) use $\sqrt{[q]_+}\le1+|q|$ and iterate, bounding each factor $1+x$ by $\exp x$. The initial $|q_R|$ is uniformly bounded by bending coercivity. Thus $|q_{r_j}(W_i)|\le C$ through $J$ independently of $L_0,i$. Summing again from any fixed $m<J$ gives
$$
|q_{r_J}(W_i)-q_{r_m}(W_i)|\le C/L_0+C\sum_{j\ge m}\sqrt{d_{r_j}}/r_j .
$$
At the final scale $d_{r_J}/a_i\le4L_0^2 d_{r_J}/r_J^2\to0$ for fixed $L_0$. Apply the first inequality of Section 2 at $J$, divide by $2a_i$, then take the upper limit in $i$, followed by $m\to\infty$ and $L_0\to\infty$. This proves
$$
\limsup_i\frac{-Q[W_i]}{2a_i}\le q(V)\le F(V). \tag{70.4}
$$
For finite winners every subsequence has a strongly convergent further subsequence to $E$ by Stage 55. For positive openings put $b_i=-Q[W_i]/(2a_i)$ and $N_i=n_i a_i$. Exactly
$$
n_i(H-\lambda_{n_i})=b_i^2-(N_i-b_i)^2.
$$
Now $b_i\ge0$ and (50.2) supplies the lower bound $F_*^2$. This forces $b_i,N_i\to F_*=F(V)$. A subsequence with zero opening has zero deficit and forces $F_*=0$ as well. This proves (70.2), including ties. Axial force converges along each convergent mode subsequence to $k\ell_s(V)$, which need not be common to all maximizing modes.

## 4. Exact local release despite degeneracy

If $Q$ is positive semidefinite on $\ker a$, then $d_R=0$. There is another certificate that does not require checking positivity on that whole space. Suppose some $Z_0\in K$ is pinned, has $Q(Z_0,T)=0$ for all $T\in\ker a$, and $g_{Z_0}>0$ on $0<|x-s|\le R$. There is no restriction on its contact set elsewhere. Then **$d_R=0$**.

Indeed for any $Y\in C_R$ use the logarithmic cutoffs of Stage 59 Section 2 to form $Y_j=Y-\chi^{\log}_j PY\to Y$ strongly. The signed gap vanishes near the pin, and remains nonnegative outside the disk. On the remaining compact annulus a sufficiently large multiple $c_j Z_0$, $c_j\ge0$, makes the gap nonnegative. Then $0\le Q[Y_j+c_j Z_0]=Q[Y_j]$. Pass to the limit. The possibly divergent multipliers disappear exactly by orthogonality on the pinned space.

Whenever $d_R=0$, all $q_{r_j}(V)$ equal $q_R(V)$ by (70.3). Thus $F(V)=[-Q(V,U_R)]_+$ with a **single** lift.

A case with a fully evaluated maximum is $Q\ge0$ on $\ker a$ with finite-dimensional nullspace there having a $G$-orthonormal basis $e_i$. Then $E$ is its unit sphere intersected with $K$. Put $u=-\sum_i Q(e_i,U_R)e_i$. If $u\in K$ then $F_*^2=\sum_i Q(e_i,U_R)^2$ by Cauchy–Schwarz, including $u=0$. More generally $F_*^2=G[\Pi u]$ where $\Pi$ is metric projection in that finite space onto its intersection with $K$, by the orthogonal cone decomposition. This last projection may still involve continuum inequalities.

## 5. Scope

Nested disks imply $d_r=o(1)$ without any rate. This does not imply (70.1). For example a scalar sequence $d_{r_j}=r_j^2/(1+j)^2$ passes $d_r=o(r^2)$ along these scales and fails (70.1). This is a distinction between estimates, not a plate counterexample. No universal decay rate for the signed-disk relaxation is proved here. Stage 55 deals separately with nonzero leading flux. At zero leading flux unconditional uniqueness of the next coefficient for every continuous obstacle remains open. This argument also does not evaluate arbitrary finite-stiffness stresses by finitely many special-function calls.
