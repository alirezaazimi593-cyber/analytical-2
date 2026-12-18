# Stage 149 — Exact hard-pin repair energy on every comparable spring scale

[Cutoff lemma T4](10_GLOBAL_SLIT_TRANSFER_AND_SELECTION.md) · [Exact slit](11_EXACT_SLIT_CELL_AND_RELEASE.md) · [Projection](119_HARD_ENVELOPE.md) · [Energy identity](127_LOG_TILT_ENERGY.md) · [Flux](129_HARD_FLUX_THRESHOLD.md) · [Slope matching](146_BOLT_SLOPE_MATCH.md) · [Classification](148_ALL_BALANCED_CELLS.md)

## 1. Physical setting and statement

Retain the general fully overlapping Kirchhoff–Love rectangles, prescribed common axial stress, simply supported ends, free longitudinal edges, unilateral gap $g=w_1-w_2$ and a fixed interior point with its positive-area patch. In the convention of Stage 26 put
$$
D_r=D_1D_2/(D_1+D_2),\quad
Q=A_b+k\ell_s^2-HG,\qquad k=(M_x+1/k_{sX})^{-1}.
$$
The axial force is $F_X=k\ell_s$ including $k=0$ and $k=1/M_x$ at the two endpoints. The transverse translation releases the other shear force. The normal force is $N_i=n_i a_i$, $a_i=g_{W_i}(s)$. The proof keeps the patch fixed and does not remove its contribution from $Q$.

Consider actual $G$-unit winners on the zero maximal hard flux branch with $n_i\to\infty$, excess $N_i\to f>F$ including infinity, and nearest-zero distances comparable to $\rho_i=\sqrt{D_r/n_i}$. Use any Stage 132 extraction $u_i=g_{W_i}(s+\rho_i\,\cdot)/a_i\to u$ locally strongly in $H^2$ and $C^1$ with scaled pressure $\nu$. Write
$$
t_i=N_i a_i=D_r a_i^2/\rho_i^2,\quad
\delta_i=H-\lambda_{n_i},\quad x_i=BW_i,\quad V_i=V_{x_i},\quad p_i=p(x_i),\quad h_i=V_i-W_i .
$$
Use $\mathcal A=Q+|B|^2+Ma^2$ for the coercive form of Stage 119, to distinguish it from the cell matrix $A$. The following minimum involves only the classified cell:
$$
C(u)=\min\left\{\int_{\mathbb R^2}|D^2 h|^2+2\int (u+h)\,d\nu:
h\in H^2_{\rm loc},\ D^2 h\in L^2,\ h(0)=-1,\ u+h\ge0\right\}.
\tag{149.1}
$$
Let $h_*$ be its unique minimizer and $v=u+h_*$. Then
$$
\boxed{
\frac{p_i+\delta_i}{t_i}\longrightarrow1+C(u),\qquad
\frac{\mathcal A[h_i]}{t_i}\longrightarrow\int|D^2h_*|^2,\qquad
\frac{\mathcal L_i(V_i)}{t_i}\longrightarrow\int v\,d\nu .
}
\tag{149.2}
$$
Here $\mathcal L_i=Q(W_i,\cdot)+\delta_i G(W_i,\cdot)+N_i a$ is the nonnegative finite residual on the gap cone. The repaired gap $g_{V_i}(s+\rho_i\,\cdot)/a_i$ tends to $v$ strongly in local $H^2$. Moreover
$$
\boxed{\frac{\sqrt{D_r n_i}}{N_i^2}P(x_i)\ \longrightarrow\ 2\nabla u(0).}
\tag{149.3}
$$
This last matching of the projected hard-source flux holds also for **bounded** excess, where a Lipschitz estimate alone need not make its error negligible.

## 2. The local minimization

A compact trial is $h=-\chi u$ with $0\le\chi\le1$ equal to one near zero. Both terms of the objective are nonnegative. Bounded objective bounds the Hessian. On each fixed ball approximation by an affine function, the fixed value at zero and the lower bound $h\ge-u$ evaluated on opposite coordinate points control the full $H^2$ norm. Weak compactness, local uniform convergence and Fatou give attainment. Strict convexity in the Hessian leaves at most a linear difference. To remove it, test the minimum by compact changes of $v$ away from zero. On such changes $\Delta^2u=\nu$ cancels the pressure term in first variation. Hence $\Delta^2 v$ is a positive measure supported on its zeros off the origin (use both signs on strictly positive patches). Stage 54 Sections 1–3 apply locally with zero volume forcing to the pinned nonnegative $v$. They give $v=O(|z|^{3/2})$ near zero by the annular bound and embedding. Two such fields cannot differ by a nonzero linear function. This proves uniqueness. Multiplying $h_*$ by the logarithmic cutoffs of T4 preserves feasibility, converges in the Hessian seminorm and converges in the pressure term by $u\nu=0$ and dominated convergence. Thus compact repairs suffice.

For a countable evaluation one may use corrections of the form $h=\chi_R(P-u)$, where $\chi_R$ is a fixed smooth cutoff equal to one on the square of radius $R$, supported in the square of radius $2R$, $0\le\chi_R\le1$. Use integer $R$ and polynomials $P$ pinned at zero and nonnegative on the outer square, with rational coefficients. Indeed for any compact repair choose the inner square to contain its support. Approximate the pinned nonnegative $u+h$ on the outer square in $H^2$ by first cutting it to zero near the pin as in Stage 59, then applying positive smoothing on a slightly larger square. Approximate the resulting smooth function in $C^2$ by polynomials, subtract their affine jets at zero and add a vanishing positive multiple of $|z|^2$ dominating the Taylor error. Rational approximation of the degree-two and higher coefficients with another such margin preserves the inequalities on this bounded square. Multiplication by the fixed cutoff gives convergence of the energy and of the compact pressure work. Running finite minima therefore converge to (149.1). This uses the local cell supplied by Stage 148.

## 3. From finite winners to the repair cost

For every hard feasible $Y$, $h=Y-W_i$, the expansion of Stage 127 reads
$$
Q[Y]+|BY-x_i|^2-J_i(W_i)
=\mathcal A[h]+2\mathcal L_i(Y)-2\delta_i G(W_i,h),
\qquad J_i(W_i)=-\delta_i+(n_i-M)a_i^2 .
\tag{149.4}
$$
Its left side is minimized at $V_i$. Since $N_i$ stays away from zero, $\delta_i=o(n_i^{-1/2})=o(\sqrt{t_i})$ by Stage 55. Also $t_i\to0$ by strong convergence and the vanishing spring energy.

For a fixed compact repair $h$ of (149.1), choose a compact cutoff $\chi=1$ on a neighborhood of its support. In scaled coordinates use
$$
h^{(i)}=h+\chi(u-u_i).
$$
This gives $u+h$ on the support and a convex combination of $u_i,u$ elsewhere, hence a feasible pinned gap. Lift $a_i h^{(i)}((\,\cdot-s)/\rho_i)$ in proportions $(D_2,-D_1)/(D_1+D_2)$ to produce $Y-W_i$. Its support is inside the patch eventually, its shear observation is zero and $h^{(i)}\to h$ strongly on the fixed disk. After division by $t_i$ the bending term tends to $\int|D^2 h|^2$ by compact support and the plate null-Lagrangian identity. All lower-order terms vanish by scaling and compactness of $B$ and the point row (the normalized lifted changes are bounded in $H^2$ and weakly zero). The pressure work divided by $t_i$ tends to $\int h\,d\nu=\int(u+h)d\nu$ by local uniform convergence, the local pressure representation and $\mathcal L_i(W_i)=0$. This gives the upper bound $C(u)$ for $(p_i-J_i(W_i))/t_i$ and, by (149.4), positivity and coercivity, $h_i=O(\sqrt{t_i})$ in the bending space.

For the reverse bound extract $h_i/\sqrt{t_i}\rightharpoonup Z$. The scaled gap differences $w_i=g_{h_i}(s+\rho_i\,\cdot)/a_i$ have bounded Hessian norm on expanding disks. As in Section 2, $w_i(0)=-1$ and $w_i\ge-u_i$ give weak local $H^2$ and strong local uniform compactness with limit $w$. Split off the weak limit $Z$ in the form $\mathcal A$. The compact terms on the remainder vanish. In the bending term retain the nonnegative relative bending density in any fixed scaled ball, discarding the common part. The contribution of $Z$ on that shrinking physical ball tends to zero by absolute continuity of its Hessian integral. Weak lower semicontinuity, exhaustion and the T4 whole-plane identity give
$$
\liminf \mathcal A[h_i]/t_i\ge \mathcal A[Z]+\int|D^2w|^2.
$$
For the pressure term test the local relative lift of a scaled cutoff times the nonnegative gap of $V_i$. The complementary field stays feasible so the discarded work is nonnegative. Passing on fixed disks then exhausting gives $\liminf\mathcal L_i(V_i)/t_i\ge\int(u+w)d\nu$. The last term in (149.4) is $o(t_i)$. Matching the upper bound forces $Z=0$, $w=h_*$ and equality separately for each term. Since $J_i(W_i)/t_i=1-M/n_i-\delta_i/t_i$, this proves (149.2). Strong local convergence follows also by comparing with the compact recovery trials: the excess of their hard objective above $p_i$ bounds $\mathcal A[Y-V_i]$ by convex stationarity, and compact cutoffs of $h_*$ have cost tending to $C(u)$ and agree with $h_*$ on any prescribed ball eventually. This gives strong local Hessian convergence and local uniform convergence fixes the affine part.

For (149.3) take the fixed translation cutoff of Stage 129. The derivative of $Q$ is a bounded quadratic form in the fields. Its difference at $V_i,W_i$ is $o(\sqrt{t_i})$ by strong convergence of $W_i$ and weak convergence $h_i/\sqrt{t_i}\rightharpoonup0$. The derivative of $|BV_i-x_i|^2$ is of the same small order since $Bh_i=o(\sqrt{t_i})$ and the transported rows have bounded derivatives. At $W_i$ the translation slope is $2N_i\nabla g_{W_i}(s)$ up to $O(\delta_i)$ as in Stage 131. Multiplication by $\sqrt{D_r n_i}/N_i^2=\sqrt{D_r}/(N_i\sqrt{t_i})$ proves the assertion.

## 4. Closed evaluation for the slit family

When $A=0$ or $A\nabla u(0)=0$, Stage 148 gives $u=U+z^TAz$ with the normalized explicit slit $U$. Write $G_0=a_* G_e$ for its leading slit. Then
$$
v=G_0+z^TAz,\quad h_*=G_0-U,\quad C(u)=1,\quad \int v\,d\nu=0.
$$
Indeed $v$ is pinned and nonnegative and vanishes on the full pressure ray. The energy of $U-G_0$ is one by Stage 11 Section 4, since the unscaled value $F_0$ is divided by $F_0$ under the normalization of Stage 136. For a competitor put $d=h-h_*$. The objective difference is $\int|D^2d|^2+2\langle\Delta^2G_0,d\rangle$ by (U8) and $d(0)=0$. The latter pairing is nonnegative since $d\ge0$ on the ray. To justify it, use T4 cutoffs first: the finite part is ordinary on pinned tests by local Hölder continuity of exponent above one half. The tail is integrable for finite cost because $\nu$ has density comparable to $r^{-3/2}$ there and $v=0$ there. This proves minimality.

Consequently on every such extracted sequence
$$
p_i+\delta_i\sim2N_i^2/n_i,\qquad
\frac{\sqrt{D_r n_i}}{N_i^2}P(x_i)\to-\frac{\sqrt{6\pi}}{\pi}e,\qquad
l_i/\rho_i\to\sqrt{6\pi}.
$$
For the distance use positivity on compact subballs before the tip and positive limiting pressure immediately beyond it. In particular the scalar equivalents apply on the entire comparable-scale branch $N_i/\log n_i\to\infty$ by Stage 133 and subsequence compactness, even when the ray direction varies. At an interior optimum with one active slope the shear derivative of Stage 146 must balance this normal derivative. Tied slopes require the convex combination there.

These identities do not prove that every physical sequence is of this type or identify the global inverse endpoints in all geometries.
