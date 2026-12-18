# Stage 158 — Recovering the upper inverse coefficient from displaced hard pins

[Hard projections](119_HARD_ENVELOPE.md) · [Flux](129_HARD_FLUX_THRESHOLD.md) · [Circle response](151_HARD_RESPONSE.md) · [Threshold](152_FORCE_BOUND.md)

Use the entire Stage 151 model and fixed units. Keep the physical shear patch centered at $s$ and move only the independent hard normal pin to $s+y$. Write $H_y$ for the new hard stress, $H=H_0$, $D=D_r$, $Q=A_b+k\ell_s^2-HG$. Here $k=(M_x+1/k_{sX})^{-1}$, including zero and hard limits. Free relative transverse translation gives $F_Y=0$. All results below concern zero maximal hard flux at the original site. No aspect ratio, thickness ratio, symmetry, spectral simplicity or contact topology is prescribed.

## 1. A logarithmic second variation

Put $l(t)=\log(1/t)$ for small positive $t$. For each normalized hard winner $U$ define
$$
L_U=\limsup_{\substack{0<|y|\to0,\ W\to U\\
 W\in K,\ G[W]=1,\ g_W(s+y)=0}}
\frac{[-Q[W]]_+}{|y|^2 l(|y|)},\qquad
L=\limsup_{0<|y|\to0}\frac{[H-H_y]_+}{|y|^2 l(|y|)} .
$$
Field convergence is strong in bending space. Then
$$
\boxed{L=\sup_{U\in E}L_U,\qquad
4 L_U=\limsup_{x\to BU,\ r>0}\frac{r^2}{p(x)l(r)},\quad r=|P(x)|.} \tag{158.1}
$$
Use zero for empty nonnegative suprema. Thus a stress observation without any source coordinates suffices when the hard reaction is common. The restricted observations $L_U$ distinguish different reactions at ties.

**Transport estimate.** Use the inner diffeomorphism of Stage 129, denoting transport by $T_y$. On bounded fields and bounded sources
$$
Q[T_y V]+|BT_y V-x|^2
=Q[V]+|BV-x|^2+P_x(V)\cdot y+O(|y|^2).
$$
After the change of variables all coefficients in the bending and geometric integrals have uniformly bounded second parameter derivatives. For each $B$ row integrate by parts as in Stage 129 and differentiate the transported field twice in $L^2$, bounded by its $H^2$ norm via smooth approximation. The patch average stays fixed. In particular $P_x$ is uniformly Lipschitz on these balls.

Take any trial in the definition of $L_U$, set $V=T_y^{-1} W$, $x=BV$ and $d=\|V-V_x\|_{H^2}$. Then $V\to U$ by uniform boundedness and strong continuity. The pinned minimizing inequality gives $Q[V]\ge p(x)+c d^2$. Absorb $C|y|d$ by this square to obtain
$$
-Q[W]\le -p(x)-P(x)\cdot y+C|y|^2. \tag{158.2}
$$
Conversely for any $x\to BU$ transport $V_x$ and normalize. Dropping the nonnegative square at the transported end gives
$$
-Q[W]\ge\frac{-p(x)-P(x)\cdot y-C|y|^2}{G[T_yV_x]},\qquad G[T_yV_x]\to1. \tag{158.3}
$$
These opposite estimates use different choices of source. There is no inverse map assumption about $B$.

**Upper bound.** On sequences with strictly positive limiting drop ratio (possibly infinite), $h=|y|$ satisfies $r\ge c h l(h)$ by (158.2). Thus $l(r)\le l(h)$ eventually. Since $rh-p\le r^2h^2/(4p)$, the upper inequality follows. Here $p>0$ for $r>0$ by zero maximal flux.

**Lower bound.** On a sequence with $r^2/(p l(r))\to A\in(0,\infty)$ take $y=-2pP/r^2$. Then $h=2p/r$, $l(h)\sim l(r)$ and the quotient in (158.3) after scaling tends from below to at least $A/4$. For $A=\infty$ take $h=2r/(a l(r))$ opposite the flux for any fixed $a>0$. This gives at least $a/2$ in the limit. Finally every sequence of displaced winners has a subsequence strongly converging to some $U\in E$ by transport back, continuity of the hard minimum and compactness of minimizing sequences. This proves (158.1).

## 2. Endpoint and force

Write $F(U)=F_N(U)$ and $F_*=\max_E F$. For each zero-reaction mode set
$$
b_U^0=\limsup_{x\to BU} b(x)
$$
using [Stage 120](120_FORCE_THRESHOLD.md), equivalently the Stage 152 records at that mode including the zero baseline. Then
$$
\boxed{\sqrt{C_+}=\max\left\{F_*,\
\sup_{F(U)>0}\frac{4\pi D L_U}{F(U)},\
\sup_{F(U)=0} b_U^0\right\}.} \tag{158.4}
$$
Indeed the upper threshold of Stage 120 localizes at $BU$ by compactness. Regular supporting forces converge to $F(U)$ there, and on singular sequences with positive limiting reaction (129.4) applies. Insert (158.1). At zero reaction $L_U>0$ already implies $b_U^0=\infty$. In fact $k_i=o(l(r_i))$ for the Stage 151 means. For diverging means use $k_i\sim K_i=a_i/\ell_i^2$, $r_i\sim4fK_i\ell_i$ at fixed $f>0$ and (122.1), which gives $K_i=o(l(\ell_i))$ and hence $l(r_i)\sim l(\ell_i)$. Bounded means are immediate. Thus positive logarithmic drop gives a subsequence with $p_i(1+k_i)/r_i^2\to0$ and the infinite crossing in (152.2).

If **all** reactions are positive, continuity on the compact set gives a positive minimum. Consequently the normalized winning forces are eventually uniformly bounded **if and only if** $L<\infty$ by (152.1). The predicted limit $c(n)=n(H-\lambda_n)\to F_*^2$ holds exactly when $4\pi D L_U\le F_*F(U)$ at every mode, by the universal lower trial. In particular when $F(U)=F>0$ throughout,
$$
\boxed{\sqrt{C_+}=\max(F,4\pi D L/F).} \tag{158.5}
$$
This includes a nonzero interval of permissible logarithmic drops. At $F=0$ dividing by $F$ would lose the smaller scales in Stage 151. A vanishing $L_U$ alone is not used to discard them.
