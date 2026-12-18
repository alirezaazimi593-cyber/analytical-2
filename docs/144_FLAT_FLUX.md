# Stage 144 — A logarithmic strip and a conserved flat-direction flux

[Cell](132_BALANCED_SPRING_CELL.md) · [Power estimate](133_PRESSURE_TAIL.md) · [Localized identities](141_LOCAL_VIRIAL.md) · [Large-radius theorem](145_SINGULAR_TAIL.md)

Throughout, $(u,\nu)$ is any balanced unit-opening cell from Stages 132–133, $A=A_\infty$ is singular, $b=\nabla u(0)$, $T(r)=\nu\{|w|>r\}$ and $\Pi$ denotes orthogonal projection on $\ker A$. Use $z=(x,y)$, $w=(\xi,\zeta)$ and $r=|z|, s=|w|$. The normalized source is $\Delta^2u=\nu-\delta_0$. Put $v=u-z^TAz$. The measure has mass one, stays away from zero and has some positive moment by (133.1). No first moment is assumed.

## 1. Rank one confines all distant zeros

Choose principal axes $A=\operatorname{diag}(\kappa,0)$ with $\kappa>0$. Then, on **every zero** of $u$,

$$
|x|\le C(1+\log^+ r),\qquad
b_x=-2\kappa\int \xi\,d\nu,\qquad
x=\frac{\int \xi\,d\nu}{8\pi\kappa}\log r+O(1)\quad(r\to\infty).
\tag{144.1}
$$

The middle identity concerns the whole cell. In particular all powers of the confined coordinate are integrable. The result applies also to nonsymmetric pressure.

Proof. From the compensated kernel $P$ in Stage 141,

$$
4\pi P_x=(x-\xi)\log(|z-w|/r)+\xi\log(s/r).
$$

At coincidence the first product is zero. At a zero use $0=b_x+2\kappa x+\int P_x\,d\nu$. For $r\ge 2$ split the integral as follows.

* For $s<r/2$, the first term costs at most $C(|x|+|\xi|)s/r$. Keep the second term in absolute value.
* For $r/2\le s\le2r$, the total costs at most $C[1+(|x|+|\xi|)(1+\log r)]$. For separation below one use $t|\log t|\le1/e$.
* For $s>2r$, rewrite as $x\log(s/r)+(x-\xi)\log(|z-w|/s)$. The second term costs at most $C(|x|+|\xi|)r/s$.

The coefficient multiplying $|x|$ after integration is $O(r^{-d}(1+\log r))$ for any small $d>0$ strictly below the available moment exponent and below one. Absorb it for large $r$. Suppose on the support that $|\xi|\le C(1+s)^\beta$, initially true for $\beta=1$. The remaining terms are bounded by

$$
C(1+\log r)(1+r^{\max(\beta-d,0)}).
$$

Indeed use the $d$ moment inside $2r$, the positive lower bound on $s$, and $rs^{\beta-1}\le C r^{\beta-d}s^d$ outside. For $\beta>d$ this improves the exponent by $d/2$ after absorbing the logarithm. Once $\beta\le d$ the displayed logarithmic bound follows. All bounded radii can be included by increasing the constant.

On the pressure product the expression for $P_x$ is now absolutely integrable. In fact it is bounded by $C(1+\log^+ r+\log^+s)^2$ by the same splitting. Antisymmetry and the contact equation give the middle identity of (144.1). To obtain the last one, the first term on $s<r/2$ is $o(1)$ after integration, and the whole middle and exterior regions cost $o(1)$ by the power tail. Extending the inner integral of $\xi\log(s/r)$ to all sources costs $o(1)$ as well. Thus $4\pi\int P_x\,d\nu=-\log r\int \xi\,d\nu+\int\xi\log s\,d\nu+o(1)$, proving the claim.

## 2. Flat translations

Let $\chi$ be smooth, compactly supported and one near zero. Use the vector flux $J_\chi(v)$ of (49.3) with rigidity one. For any $d\in\ker A$,

$$
d\cdot J_\chi(v)=-2\int\chi\,\partial_d v\,d(\nu-\delta_0)=2d\cdot b .
\tag{144.2}
$$

To justify this even for a merely finite measure, mollify $v$ in physical coordinates. For smooth fields integrate by parts twice to obtain the first equality with the mollified source. Pass on the annulus by strong local $H^2$ convergence and on the right by uniform local gradient convergence and bounded variation of the mollified measures. On the support $\partial_d v=\partial_d u=0$ by nonnegativity and $Ad=0$. In particular no differentiability of the pressure curve is used. For $V(z)=v(Rz)/(R m)$ the projected flux is $2R\Pi b/m^2$ with the corresponding scaled cutoff, by direct change of variables.

## 3. Annular estimate with the affine term exposed

Let $R_j=e^j$ and $m_j=R_j\nu\{R_j\le s<R_{j+1}\}$ for all integers $j$. Define

$$
c_j=b-\frac1{4\pi}\int_{s<R_j}w\log(R_j/s)\,d\nu,\qquad
E_j=\sum_{k\in\mathbb Z}(1+|k-j|)e^{-|k-j|}m_k.
$$

On the fixed annulus $1/2<|Z|<4$ the sum of the $H^2$ and $C^1$ norms satisfies

$$
\left\|\frac{v(R_jZ)-1}{R_j}-c_j\cdot Z\right\|\le C E_j.
\tag{144.3}
$$

Indeed $P$ is jointly homogeneous of order two. For $|W|\ll1$ the kernel $P(Z,W)+(Z\cdot W)\log(1/|W|)/(4\pi)$ has both norms bounded by $C|W|^2(1+|\log |W||)$ by Taylor expansion at $Z$. For $|W|\gg1$ the kernel $P(Z,W)$ has norms at most $C(1+\log |W|)$ by Taylor expansion at $-W$. Comparable radii use continuity of translations of the locally $H^2$, $C^1$ kernel, including coincidence. Integrating by shells gives (144.3). Evaluation at the two opposite unit points on each flat axis gives

$$
|\Pi c_j|\le C(E_j+R_j^{-1}),
$$

because $v=u\ge0$ on the flat subspace. In rank one the remaining component satisfies $|(c_j)_x|\le C(1+j)$ for $j\ge0$ by (144.1). In particular an uncontrolled affine term in the confined coordinate must be removed when studying borderline growth. These estimates are for the exact local equation. No uniformity as $\kappa$ tends to zero is required.
