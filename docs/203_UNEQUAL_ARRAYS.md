# 203 — Unequal sheets: a strict growth region and an entry rule at any count

[Physical array](166_TWO_TO_MANY.md) · [One-site split](26_GENERAL_ONE_BOLT.md) · [Equal sheets](202_ARRAY_PLATEAU.md) · [Dimensionless inputs](178_SIMILARITY.md)

## 1. A forbidden stress interval for finite saturation

Use the normalized plate of Stage 178, with $r_1<r_2$ (interchange the sheets and reverse the displacements if necessary). Let $d_i=r_i^3/[12(1-\nu^2)]$, $a_i=d_i/r_i$, $C=d_1+d_2$, and $\mu$ the first scalar eigenvalue of the unweighted bending form $\mathcal B$ against $G(w)=\int w_\xi^2$. Here $G$ is a scalar form. The two free stresses and the unreinforced common-field stress obey
$$
\lambda_T=a_1\mu<C\mu< a_2\mu=\lambda_B^{\rm thick}.
$$
The last symbol denotes the thick sheet alone. Use the center setbacks and all pair distances of Stage 187, with k between one and n. Scale the physical dimensionless rows of each bolt simultaneously by s, with fixed nonnegative weights $(A_j,X_j,Y_j)$ and at least one $A_j>0$. No other nonzero connector rows are fixed in this test. Any finite stiffness triple with a positive normal can be placed on such a ray. The endpoint imposes all designated positive rows as constraints. Separate fixed-shear sweeps are addressed in Section 4.

**Claim.** For any feasible layout P and $0\le s_1<s_2\le\infty$,
$$
\lambda_P(s_1)\le C\mu\quad\Longrightarrow\quad
\lambda_P(s_2)>\lambda_P(s_1). \tag{203.1}
$$
In fact any positive finite saturation stress must lie in $(C\mu,a_2\mu]$.

Suppose the two stresses agree at $\lambda$. A normalized minimizer at the higher stiffness tests the lower one, so every designated reading vanishes (at the hard endpoint by definition). It is a lower-stiffness winner. Testing membrane stationarity at the lower finite intensity against the membranes leaves only their free membrane energy, so the membrane strains vanish. Also $\lambda>\lambda_T$ since the sole oriented free winner opens at every interior point and the higher intensity has a positive normal row.

This winner cannot have identically zero gap. If $W_1=W_2=w$, both signs are critical. Vary the first sheet toward any smooth nonnegative interior bump and apply the inequalities at both signs. Vanishing connector readings leave $d_1\mathcal B(w,\psi)=\lambda r_1G(w,\psi)$ on all such tests. The second sheet gives the analogous equality using negative bumps. Since $a_1\ne a_2$ and $\lambda>0$, $w_{\xi\xi}=0$ distributionally. The two end traces imply zero, contradicting normalization.

Let $\phi=\sin(\pi\xi)\Phi(\eta)$ be the positive free shape. Put $m_i=G(W_i,\phi)$. Then $m_1-m_2=\pi^2\int(W_1-W_2)\phi>0$. The first-sheet positive variation and reversible common variation yield
$$
r_1(\lambda_T-\lambda)m_1\ge0,\qquad
r_1(\lambda_T-\lambda)m_1+r_2(a_2\mu-\lambda)m_2=0 .
$$
Hence $m_2<m_1\le0$, and the equality excludes $\lambda>a_2\mu$. Writing it as
$$
(C\mu-\lambda)m_2=r_1(\lambda-\lambda_T)(m_1-m_2)>0
$$
forces $\lambda>C\mu$. This proves the claim, including the case of tied critical modes. The argument uses unequal thickness essentially.

The same strict comparison holds for the maximum over any fixed compact feasible family, even the disjoint union of feasible counts through n, by holding a lower-intensity maximizer fixed for the upper trial of performance. Thus a target at or below $C\mu$ cannot occupy a nontrivial interval of intensities on this ray.

## 2. A finite geometry-dependent test with no dispersion root

The following explicit sufficient inequality avoids computing $\mu$ or a Green matrix. Use $B=b/L$ and normalize $\Phi$ to maximum one. By Stage 1 it is a positive combination of two centered hyperbolic cosines of rates at most $\sqrt2\pi$. Therefore
$$
c=\operatorname{sech}(\pi B/\sqrt2)\le\Phi\le1,\qquad
|\Phi'|\le\sqrt2\pi,\qquad
G(\phi)\ge\pi^2 B c^2/2.
$$
For a site with normalized axial coordinate x put
$$
J_j(x)=A_j\sin^2(\pi x)+
\frac{r_1^2\pi^2}{4}\big[X_j\cos^2(\pi x)+2Y_j\sin^2(\pi x)\big].
$$
Testing the thin sheet alone with zero membranes gives
$$
\lambda_P(s)\le a_1\mu+
\frac{2s}{r_1\pi^2 B c^2}\sum_j J_j(x_j).
$$
Indeed a centered rectangular mean of either longitudinal sine or cosine multiplies its center value by a sinc factor of magnitude at most one. The transverse derivative bound handles the second shear. If there is just one transverse row drop its Y term by free translation. For an interval $[e_L,1-e_R]$ the maximum $J_j^*$ is obtained at an endpoint or at $1/2$ if included, since J is affine in the squared sine. Stage 1 gives $\mu\ge(1-\nu^2)\pi^2$. Thus
$$
\boxed{2s\sum_j J_j^*\le
r_1 B c^2\pi^4(1-\nu^2)(C-a_1)} \tag{203.2}
$$
certifies strict improvement at **every** greater intensity, including the hard endpoint. The test uses finitely many elementary calls for every positive aspect ratio. It can be conservative for large B. Failure of the test implies no reverse inequality. For a fixed family take the largest sum across its counts. Pitch restrictions can only reduce the set used for this upper bound.

## 3. A necessary displacement of plateau modes

At a finite positive intensity with the same stress at a strictly lower intensity, $m_2<m_1\le0$ is mandatory in the gap orientation. Moreover
$$
\frac{m_1}{m_2}=\frac{r_2(a_2\mu-\lambda)}{r_1(\lambda-\lambda_T)}\in[0,1).
$$
Thus a computed plateau attributed to a mode with positive first thin-sheet coefficient contradicts this model on the stated scaling ray. At the first point of the plateau the argument guarantees at least one such winner by carrying a later winner back. For a claim about every tied winner there, check the left derivative as in [Stage 211](211_SATURATION_PROFILE.md). This provides a mechanical check independent of the small-stiffness estimate.

## 4. Final winning sets also nest for unequal sheets

On a fixed feasible family X let $A_P$ now denote **all** fixed work, including any fixed shear or hard rows, and let $b_P$ be the sum of the designated finite increment works before eliminating the free translation. Use full fields with unit geometric work. For each P let $H_P$ be its hard increment stress and let $H=\max_X H_P$, $A_H=\{P:H_P=H\}$. With $[\,]_+$ denoting positive part define
$$
t_P=\sup_{b_P(W)>0}\frac{[H-A_P(W)]_+}{b_P(W)}\quad(P\in A_H).
$$
Empty supremum is zero. By Stage 175 this is the first intensity reaching H, possibly infinity. Then
$$
s_*=\min_{P\in A_H}t_P,\qquad O(s)=\{P\in A_H:t_P\le s\}\quad(s\ge s_*).
$$
Indeed outside $A_H$ the hard ceiling is too low. Inside, the zero-reading competitors already meet H, and every other trial meets H exactly when its inequality in the supremum holds. Finite sublevel sets are closed by continuity of the placement stress, giving attainment on compact $A_H$. This argument needs no equal-thickness sector decomposition. It proves absence of a direct exchange of separated strict winners after final attainment, also for fixed shear and increasing normal intensity. If $s_*=\infty$ there is no finite interval in this conclusion.

The supremum defining $t_P$ still uses continuum fields. The finite test (203.2) excludes a plateau in its range but does **not** exclude a switch between increasing competitors.
