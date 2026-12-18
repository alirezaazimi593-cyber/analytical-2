# Stage 159 — Both inverse endpoints from the hard stress profile

[Drop and transport](158_LOG_DROP.md) · [Dual minimum](153_INVERSE_SCALES.md) · [Positive reaction release](129_HARD_FLUX_THRESHOLD.md)

Keep Stage 158 assumptions. Suppose first that every normalized hard winner has the **same positive reaction** $F$ and $L<\infty$. No uniqueness of the winner is needed. With $A=\pi D/F$, define
$$
m=\tfrac12\log n,\quad h=(nm)^{-1/2},\quad
D_n(z)=n(H-H_{hz}),\qquad
J_F(z)=\max_{f\ge F}\{ f|z|^2/(4A)-f^2\}.
$$
Use fixed numerical units. The maximizing load is $\max(F,|z|^2/(8A))$. For any sufficiently small fixed radius $\rho$,
$$
\boxed{c(n)=\sup_{|hz|\le\rho}\{D_n(z)-J_F(z)\}+o(1).} \tag{159.1}
$$
In particular the liminf of the right side evaluates $C_-$ using hard stresses alone. Only a bounded set of $z$ is needed as $n$ grows. This probes a family of scales where the patch is held fixed.

## 1. Proof including different positive reactions

Here is the modification for $F(U)>0$ varying on $E$ with $L<\infty$. Retain $F_*=\max F(U)$ and $F_{\min}=\min F(U)>0$. For each normalized hard trial $W$ at $s+hz$ assign $F_W=F(U_W)$ at any nearest original winner in bending norm. Compactness gives existence. Replace the supremum in (159.1) by
$$
\sup_{|hz|\le\rho,\ W\in K,\ G[W]=1,\ g_W(s+hz)=0}
\{-nQ[W]-J_{F_W}(z)\}. \tag{159.2}
$$
In $J_b$ use $A_b'=\pi D/b$ in place of $A$. The supremum is at least $F_*^2$ at zero. It localizes uniformly since $J_b$ grows at least quartically at infinity uniformly for the indicated reactions, while for $|z|\ge1$ the drop is bounded above by $C|z|^2$ from $L<\infty$ and $l(h)=m+o(m)$. Any sequence approaching the supremum has a subsequence $W\to U\in E$ by compactness after inverse transport. Thus $F_W\to F(U)$ independently of ties.

For a sequence of sources tending to $BU$ write
$$
v=-\sqrt{n/m}\,P(x),\qquad q=np(x).
$$
When $v\to v_0$ and $q\to q_0$ are finite, the dual deficit of (153.3) satisfies
$$
n d_n(x)\longrightarrow \phi_b(v_0)-q_0,\quad
\phi_b(v)=\inf_{f\ge b}\{f^2+A_b' |v|^2/f\},\quad b=F(U). \tag{159.3}
$$
Indeed at fixed $f>b$ the scaled release $n(p-j_f)$ tends to $A_b' |v_0|^2/f$ by (129.3), since $l(r)\sim m$ for $v_0\ne0$. For $v_0=0$ use $l(r)\ge m-o(m)$ on nonzero fluxes and zero release eventually on regular indices by Stage 119. For $v_0\ne0$ all late indices are singular. Minimizers in (153.3) stay bounded by testing one fixed load and using nonnegative release. A limit below $b$ contradicts strict negativity of $j_f(BU)$ there. At $b$ bound release from below by that at $b+\epsilon$ and send $\epsilon$ to zero. Together with fixed-load upper tests this proves (159.3).

The function $\phi_b$ is finite convex by joint convexity of the quadratic perspective and partial minimization. Completing the square gives its convex conjugate $J_b$. Explicitly the minimizing load is $f_v=\max(b,(A_b'|v|^2/2)^{1/3})$, and equality in
$$
z\cdot v-J_b(z)\le\phi_b(v)
$$
holds at $z=2A_b'v/f_v$. Thus the conjugate takes account of the hard reaction floor even at the transition.

For the upper bound on (159.2) use (158.2) with its source. It gives $-nQ[W]\le z\cdot v-q+O(|z|^2/m)$. Bounded $z$ implies bounded $v$ on maximizing sequences. Indeed if $|v|\to\infty$, then $l(r)\le m$ eventually and (158.1) gives $q\ge c|v|^2$ along that extraction. Hence $q$ too is bounded. Extract limits and apply conjugacy and (159.3). The trial $Y$ in (153.3) satisfies $G[Y]\to1$ and $c(n)\ge nd_n(x)/G[Y]$, proving the bound.

Conversely take actual normalized spring winners $W_n\to U$ on extraction, $x=BW_n$. Then $c(n)\le nd_n(x)$. If $|v|\to\infty$, (158.1) gives $p\ge c r^2/l(r)$, and a sufficiently large **fixed** $f>b$ makes the release at most $p/2$ by (129.3). Formula (153.3) would imply $c(n)\le O(1)-q/2\to-\infty$. Hence $v$ is bounded and a fixed load also bounds $q$. Extract limits, use (159.3) and take $z$ giving conjugate equality for $v_0$. The trial (158.3) then achieves at least $\phi_b(v_0)-q_0-o(1)$ in (159.2). This proves both formulas.

## 2. When is the upper peak reached at every scale?

For common $F$ and $L>F^2/(4\pi D)$ finite put $R=4\sqrt{2}\,A\sqrt L$. Then for **any** sequence $n_i\to\infty$,
$$
c(n_i)\to C_+
\quad\Longleftrightarrow\quad
\exists z_i,\quad |z_i|\to R,\qquad
\frac{H-H_{h_i z_i}}{|h_i z_i|^2 l(|h_i z_i|)}\to L . \tag{159.4}
$$
Indeed on bounded sets $D_n(z)\le (L+o(1))|z|^2+o(1)$ uniformly since $t^2|\log t|$ is bounded near zero. The maximum of $L|z|^2-J_F(z)$ occurs only at the stated radius. In the inner region $|z|^2\le8AF$ it increases in squared radius. Outside, the quartic cost is $|z|^4/(64A^2)$, giving value $16A^2L^2=C_+$. Localization in (159.1) now proves both directions.

Equivalently in this regime the finite limit exists exactly when
$$
\lim_{t\downarrow0}\max_{|y|=t}\frac{H-H_y}{t^2 l(t)}=L. \tag{159.5}
$$
To justify the exact radius, the functions $D_n$ are locally uniformly Lipschitz on fixed $z$ balls for large $n$. Stage 60 semiconcavity gives convexity of $D_n+C|z|^2/m$ there. The preceding upper bound on a larger ball and the value zero at the origin bound these convex functions below by reflection and bound slopes on the smaller ball by secants. Move $z_i$ radially to $R$ at cost $o(1)$. The continuous decreasing scale $Rh(n)$ covers every sufficiently small positive radius. This proves necessity, and sufficiency follows directly from (159.4). Below or at the threshold (158.5) and the lower trial already give equality. Whenever the limit exists the normal force tends to its square root by Stage 117.

This is a radial test on the scalar hard minimum, independent of any selection of nearby eigenfields. The argument neither assumes nor proves that the radial maximum always converges.
