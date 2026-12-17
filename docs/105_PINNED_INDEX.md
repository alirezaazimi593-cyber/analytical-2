# Stage 105 — Comparison after removing the normal observation

[Lower price](50_HARD_NORMAL_MODE_SELECTION.md) · [Local release](70_LOCAL_RELEASE.md) · [Shear index](79_SHEAR_SHIFTED_INDEX.md) · [Neutral modes](84_NEUTRAL_SPECTRAL_ORIGIN.md) · [Checks](../verification/pinned105_106.py)

## 1. Count negative directions on the pinned space

Use the original continuum model, $A_0=A_b+k\ell_s^2$, $k=k_{sX}/(1+M_x k_{sX})$ including the hard limit, with free relative transverse translation. Let $G$ be geometric work, $H$ the first hard cone stress, $Q=A_0-HG$, $K=\{g\ge0\}$, $a(W)=g_W(s)$, $P=\ker a$. Work on the bilateral space $P$ before enforcing contact. Define
$$
m=\operatorname{ind}_-(Q|_P),\qquad
\mathcal Z=\{Z\in K\cap P:Q(Z,T)=0\ \forall T\}.
$$
The last tests range over the **full** bending space. By codimension one, the full index is $m$ or $m+1$. The restriction has a discrete generalized spectrum by coercivity and compactness. Take $U$ a fixed smooth nonnegative gap lift with $a(U)=1$ supported inside the footprint. Its averaged derivative vanishes. Write $Y(W)=W-a(W)U$. It is pinned but need not be feasible.

**Theorem.** Assume every hard reaction finite. The inverse law
$$
n(H-\lambda_n)\to F_*^2,\qquad n a(W_n)\to F_*,
\qquad F_*=\max_{V\in E}F_N(V)
$$
holds for all normalized finite winners if $m=0$, or if $m=1$ and $\mathcal Z=\{0\}$. In the latter test one can also allow nonzero $\mathcal Z$ if each sign occurring along unsaturated sequences approaching $\mathcal Z$ has a hard critical mode with that nonzero pinned carrier sign. An alternative sufficient condition at any index is given below. The statement covers arbitrary multiplicity of the pinned zero eigenvalue. In particular it allows a second full negative direction removed by pinning. This is a sufficient spectral region, without a claim that every rectangle belongs to it.

## 2. Proof and additional neutral cases

If $m=0$, Stage 70 gives exact local release. Suppose $m=1$. Let $c$ be the $G$-coordinate along the unique negative direction in $P$. For a hard critical mode $V$ with $c(V)\ne0$ and $t=c(Y(W))/c(V)\ge0$, let $D=Y(W)-tV$. Then $Q[D]\ge0$. Since $Q[V]=0$, the support inequality gives
$$
Q[W]\ge-2t F_N(V)a(W)+Q[D]+2a(W)Q(D,U)+a(W)^2 Q[U].
$$
In contrast to an unpinned spectral comparison, the cross term must be retained. Write $N=n a(W)$, $\delta=H-\lambda_n$. For a normalized finite winner this implies
$$
n\delta+N^2+nQ[D]\le 2N\{t F_N(V)-Q(D,U)-a(W)Q[U]/2\}. \tag{105.1}
$$
Consider a strong limit $Z$ of unsaturated winners, available by Stage 55. If $c(Z)\ne0$, use $V=Z$. Then $t\to1$, $D\to0$, and completing the square with the whole brace yields $\limsup n\delta\le F_N(Z)^2$. This works even if no finite rank-one normal shift makes the carrier complement nonnegative.

If $c(Z)=0$, then $Q[Z]=0$ on the nonnegative spectral complement implies $Q(Z,T)=0$ for every $T\in P$. Therefore $Q(Z,\cdot)=q a$ with $q=Q(Z,U)$. The local gap equation is $D_r\Delta^2 g_Z=q\delta_s+$ an $L^2$ term. Its fundamental solution gives
$$
D_r g_Z(s+z)=q|z|^2\log|z|/(8\pi)+O(|z|^2).
$$
Indeed the regular part is locally $W^{4,2}$, and the constant and linear terms vanish by the nonnegative pinned gap. Thus $q\le0$. If $q<0$ the pin is isolated, so Stage 70 Section 4 proves the full law immediately. Only $q=0$, namely $Z\in\mathcal Z$, remains.

In this last case if $c(Y(W))=0$ set $t=0,D=Y(W)$ in (105.1), omitting the $V$ term. Otherwise pass to a fixed sign and use its assumed covering mode. Then $t\to0$, $D\to Z$, and $Q(D,U)\to0$. The right brace tends to zero, forcing $n\delta,N\to0$. These alternatives and the unconditional lower bound (50.2) give the theorem, including force convergence by the square in (105.1) or the secant argument of Stage 60. Saturated subsequences have $\delta=N=0$. No finite saturation assertion follows from the vanishing of the brace alone.

**Additional case.** If the full bilateral kernel has no nonzero feasible pinned vector, the sign test is unnecessary. For unequal plates this includes zero physical shear and the symmetric midlength patch of Stage 84. The theorem uses the actual pinned index in each such case. It does not infer a small index merely from symmetry.

## 3. A finite sign calculation away from full poles

If $Q$ is invertible as a bending-space operator to its dual, solve $Q(B,T)=a(T)$ and set $\xi=a(B)$. For $\xi\ne0$ split the space into $P$ and its $Q$-orthogonal line spanned by $B$. The pinned index equals the full index minus $\mathbf1_{\xi<0}$. For $\xi=0$, $B$ belongs to $P$. The plane spanned by $B,U$ has Gram matrix
$$
\begin{pmatrix}0&1\\1&Q[U]\end{pmatrix}
$$
of inertia $(1,1)$, and $P$ is the direct sum of its orthogonal complement and the null line spanned by $B$. Thus the index drops by one also at $\xi=0$. In particular, with two full negative directions and no full kernel, $\xi\le0$ suffices for the inverse law at zero flux. At $\xi=0$ no finite addition $n a^2$ eliminates the negative direction on the displayed plane, whose determinant remains $-1$. The calculation uses an inverse operator as input.

## 4. A higher-index error term

For arbitrary $m$, let $x$ contain the negative coordinates on $P$ multiplied by the square roots of their absolute spectral weights. Then $Q[D]\ge-|x(D)|^2$. For any convergent subsequence $W\to Z\in E$ use $V=Z,t=1$ in the expansion, regardless of its carrier. This yields
$$
n\delta+N^2\le2N(F_N(Z)+o(1))+n|x(Y(W)-Z)|^2 .
$$
More generally one may use $V_i\in E,t_i\ge0$ with $t_i V_i\to Z$, $t_i\to1$, by Stage 72 force continuity. Thus it suffices that the distance of $x(Y(W))$ to such scaled critical coordinates be $o(n^{-1/2})$ along a further subsequence of each unsaturated sequence. There is no required rate in the positive spectral subspace. This directional estimate has not been proved for all higher-index plates. The nonzero-flux case follows separately from Stage 55 and has divergent inverse scaling.
