# Stage 118 — A quantitative hard repair at the logarithmic scale

[Hard growth](59_INVERSE_CLUSTER.md) · [Lower bound](50_HARD_NORMAL_MODE_SELECTION.md) · [Force continuity](72_PRESSURE_TIGHTNESS.md) · [Exact cluster interval](117_EVALUATION.md)

Use fixed numerical units and the condensed model of Stage 59. In particular
$Q=A_b+k\ell_s^2-HG$, $k=k_{sX}/(1+M_x k_{sX})$ including both endpoints. Free relative transverse translation cancels the second shear row. Keep the patch fixed and choose a disk strictly inside it about the normal pin. Assume zero maximal normal translation flux, so every normalized hard winner has finite supporting force by Stage 54. Write $E$ for their compact set, $F_*=\max_E F_N$, $d(W)=\operatorname{dist}_{H^2}(W,E)$ and $a=g_W(s)$. No index, simplicity, contact topology or thickness ratio enters the estimates below.

## 1. An unconditional estimate on this branch

For every normalized finite winner $W$ at large $n$, put $N=na$, $\delta=H-\lambda_n$, choose any nearest $V\in E$, and write $d=d(W)$. There exists a hard feasible $Y$ with
$$
n\delta+(N-F_N(V))^2+nQ[Y]+cn\|W-Y\|_{H^2}^2
\le F_N(V)^2+o(1)N^2+Cnd^2/\log n. \tag{118.1}
$$
Constants may depend on the fixed plate data. The little-oh multiplier is uniform in winners. In particular the inverse and force limits hold if even one selection has $d=o(\sqrt{\log n/n})$ along a sequence with consecutive ratios tending to one. This follows by absorption, the Stage 50 lower bound, monotonicity of the deficit and the Stage 76 secants.

A different sufficient test uses **only hard fields**. For normalized hard feasible $Z$ require
$$
\frac{Q[Z]\log(1/d(Z))}{d(Z)^2}\longrightarrow+\infty
\quad(0<d(Z)\to0). \tag{118.2}
$$
This allows growth as weak as $c d^2/(\log(1/d))^\beta$ for any $0<\beta<1$. Under (118.2),
$$
n(H-\lambda_n)\to F_*^2,\qquad n g_W(s)\to F_* .
$$
Every limit mode maximizes the hard force. The proof does not give finite saturation when $F_*=0$.

## 2. Cylinder estimate

Let $h=W-V$, $P h=(D_2,-D_1)g_h/(D_1+D_2)$. Put $t=\log(R/r)$ in the chosen disk and define
$m=(1-\tau(t)/T)_+^3$, $\chi=1-m$.
Here $\tau$ is smooth, nonnegative, zero for $t\le1$, equal to $t$ for $t\ge2$ (multiply $t$ by a smooth step). Take $T>4$. Extend $\chi$ by zero outside. For any pair $z$ with pinned gap,
$$
Q[z]-Q[z-\chi Pz]\ge c\|\chi Pz\|_{H^2}^2-C\|z\|_{H^2}^2/T. \tag{118.3}
$$

Indeed the weighted common bending is unchanged. The relative bending difference equals $D_r$ times the difference of squared Laplacian integrals since the change is compactly supported (twice integrate by parts in the polarized form). The shear average of the change vanishes. Also
$\|\chi Pz\|_{H^1}\le C\|z\|_{H^2}/T$.
To see this use $\chi\le C(1+t)/T$, $|\nabla\chi|\le C/(Tr)$, the $L^4$ bound on first derivatives, and $|g_z|\le C r^{1/2}\|z\|_{H^2}$ by the pinned trace. Thus geometric work costs at most the stated error.

For a smooth pinned gap expand $g_z=r\sum_j u_j(t)e^{ij\theta}/\sqrt{2\pi}$. The Laplacian integral per mode is
$\int |u''-2u'+(1-j^2)u|^2\,dt$.
Upon integration by parts this becomes
$$
\int (|u''|^2+(2+2j^2)|u'|^2+(1-j^2)^2|u|^2)\,dt
$$
up to end terms. Those at zero cancel in differences or vanish for $\chi u$. At infinity only the first harmonics can have nonzero constant limits and their undifferentiated boundary coefficient vanishes. One may first use angular truncations. Smooth pinned functions are dense by smooth approximation and subtraction of the point error times a fixed lift.

Denote $B=2+2j^2$. The zeroth-order difference dominates the corresponding cost for $\chi u$. For the first derivative the exact integrated difference is
$$
\int ((1-m^2)|u'|^2+mm''|u|^2)\,dt .
$$
On $2<t<T$, $mm''=2(m')^2/3$, and beyond $T$ both derivatives vanish. Thus after multiplication by $B$ it controls a fixed positive fraction of $B\int|(\chi u)'|^2$ and retains half the weighted derivative term, up to $O(\|z\|^2/T)$ summed over modes on the fixed transition annulus. There all coefficient derivatives through order two are $O(1/T)$ and the cylinder $H^2$ norm is bounded by the physical norm times a fixed constant.

For the second derivative on $2<t<T$, expand $(mu)''=mu''+2m'u'+m''u$. Young's inequality leaves at least
$$
\tfrac12(1-m^2)|u''|^2-
C\frac{|m'|^2|u'|^2+|m''|^2|u|^2}{1-m^2}
$$
in the difference. Since $1-m^2\ge t/T$, the negative terms cost at most $C\|z\|^2/T$ after summation. Indeed $\sum\int |u'|^2\le C\|z\|^2$ on the tail by the integrated formula (start at a slice in $[1,2]$ with bounded summed boundary terms by averaging), and $\sum|u(t)|^2\le C(1+t)\|z\|^2$ by integration from that slice. The boundary terms involve only $u',u$ with coefficients at most quadratic in $j$, controlled there by the annular $H^2$ norm. These same estimates control the derivative-of-cutoff terms in $|(\chi u)''|^2$. On the transition annulus expand directly, and beyond $T$ the full cost is retained. Summing proves (118.3) since the squared Laplacian controls the full norm of a compactly supported change. Density applies for each fixed $T$.

## 3. Restoring the point value and proving the alternative

Use $Y=W-\chi Ph$. Its gap is the convex mixture of the two gaps and vanishes at the pin. The support inequality in Stage 59 (59.3) gives
$$
Q[W]+2F_N(V)a\ge Q[Y]+Q[h]-Q[h-\chi Ph].
$$
Apply (118.3) to $z=h-aU$ with a fixed smooth unit gap lift constant in gap near the pin. Direct differentiation gives $\|\chi PU\|_{H^2}\le Ce^T$ since second derivatives are bounded by $C/r^2$ down to $Re^{-T}$ and the cutoff is constant inside. Equation (118.3) also bounds $\|\chi Pz\|\le C\|z\|$ by moving the compact geometric term to the right and using the first-order estimate. Therefore restoring $aU$ costs at most $C(ae^T d+a^2e^{2T})$ including the change in the squared norm. Take $T=(\log n)/8$. Young's inequality bounds this by $Cd^2/T+O(Te^{2T}/n)na^2$. Substitute $Q[W]=-\delta-na^2$ and complete the square to obtain (118.1).

More precisely, if either the scaled deficit or the force fails to converge to the stated value, there must exist a sequence of normalized hard fields $Z_i$ with
$$
d_i=d(Z_i)\to0,\quad d_i\ge c_0\sqrt{\log n_i/n_i},
\qquad 0\le Q[Z_i]\le C_0 d_i^2/\log n_i . \tag{118.4}
$$
Indeed select a sequence separated from a claimed limit. Stage 50 gives $\liminf n\delta\ge F_*^2$. If $nd^2/\log n$ has a subsequence tending to zero, (118.1) first bounds $N$ and then forces both limits there, a contradiction. Hence the ratio is bounded below. Absorb the small multiple of $N^2$ using bounded hard forces. Then $Q[Y]+\|W-Y\|^2\le C d^2/\log n$. Normalize $Z=Y/\sqrt{G[Y]}$ since $d\to0$ by compactness. This changes $Y$ by $O(d/\sqrt{\log n})$, so $d(Z)/d\to1$. This proves (118.4), incompatible with (118.2) since $\log(1/d_i)\le C\log n_i$. The same contradiction for a sequence whose nearest forces stay below $F_*-\epsilon$ proves mode selection by Stage 72.

The estimate is inspired by the logarithmic radial variable in [critical Hardy inequalities](https://arxiv.org/abs/1602.04809). The plate comparison is derived above. There is no proof here excluding (118.4) for all unequal plates. In particular hard growth of order $d^4$ would pass neither growth test. Such a rate is not asserted to occur in this model. The exact cluster interval in Stage 117 remains applicable in the unresolved cases.
