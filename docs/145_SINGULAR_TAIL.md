# Stage 145 — Exact tail dichotomy for every singular balanced pressure

[Annular estimates](144_FLAT_FLUX.md) · [Cylinder identity](48_LOG_CYLINDER_RIGIDITY.md) · [Slit flux](49_SPLIT_SITE_FORCE.md) · [Rank-one solutions](142_RANK_ONE_CLASSIFICATION.md)

## Theorem

Use Stage 144 notation. For any singular $A$ put $p=\Pi b$. There are two cases.

* If $p=0$, then $A$ has rank one and the cell belongs to the two reflected solutions of Stage 142. In particular $T(R)=O((1+\log R)^2/R^2)$ and all moments of positive order below two are finite.
* If $p\ne0$, set $e=-p/|p|$ and $a_*=\sqrt{8|p|/(9\pi)}$. Then

$$
\boxed{\frac{u(Rz)-R^2 z^TAz}{R^{3/2}}\longrightarrow
a_* G_e(z),\qquad
\sqrt R\,T(R)\longrightarrow 3a_*=\sqrt{8|p|/\pi}.}
\tag{145.1}
$$

Here $G_e=|z|^{3/2}|\sin((\theta-\arg e)/2)|^3$, with convergence in $H^2$ and $C^1$ on compact annuli. The conditional angular law beyond $R$ tends to the point mass at $e$. All positive moments below $1/2$ are finite and every moment of order at least $1/2$ diverges. At $A=0$ only the second case occurs by (136.2).

This classifies the tails, including the coefficient and direction. An asymptotic slit does not identify the entire unit-scale solution.

## 1. A two-sided rigidity lemma allowing an obstacle on a line

On the punctured plane suppose $V\in H^2_{\rm loc}\cap C^1$ and $\Delta^2V=\eta\ge0$ supported on its zero set. Consider either of two settings.

1. $V\ge0$ everywhere.
2. $V$ is even in $x$, $V(0,y)\ge0$, and $\eta$ is supported on $x=0$. In this case $V$ may have either sign off the line.

Assume $\|V(r\,\cdot)/r^{1+h}\|_{H^2(1/2<|z|<4)}$ is bounded for all $r>0$ with $0\le h<1$. Then either $V=0$ or $h=1/2$ and $V$ is a positive multiple of $G_e$. In case 2 the ray lies on the line.

Here are the details that allow the weaker line hypothesis. On any compact annulus the scaled fields are precompact in local $H^2$ and $C^1$. A positive source has bounded mass on a smaller annulus by testing the equation with a cutoff. Its localized potential is precompact in both norms by compactness of the translated kernel family and bounded mass (approximate by a finite net). The biharmonic remainder is precompact by interior estimates. This argument passes support and complementarity under rescaling.

On the cylinder put $U=e^{-(1+h)t}V(e^t,\theta)$. The measure in the transformed equation of Stage 48 does zero work on $U$ and $U_t$, since at every pressure point the radial derivative vanishes in either setting. For $h=0$ use the cutoff test of Stage 54 Section 2. More explicitly the nonnegative density
$|U_{tt}|^2+2|U_{t\theta}|^2+2|U_t|^2+|U+U_{\theta\theta}|^2$
integrated against a smooth nonnegative cutoff $\chi(t/L)$ equal to one on $[-L,L]$ in the $t$ variable is bounded by the absolute integral of
$2\chi_L'(U_{tt}U_t+U_{t\theta}U_\theta+U_tU)+\chi_L'' U_{tt}U$.
Uniform strip bounds first give finite total density, then Cauchy–Schwarz makes the error $O(L^{-1/2})$. The remaining first harmonic is zero by positivity, or by evenness in $x$ and positivity on both half axes.

For $h>0$ the energy of (48.1) obeys

$$
\mathscr E'=4h(\|U_{tt}\|^2+\|U_{t\theta}\|^2+(1-h^2)\|U_t\|^2).
$$

One need not assume third derivatives in the line problem. Interpret the term $\langle U_{ttt},U_t\rangle$ as $\partial_t\langle U_{tt},U_t\rangle-\|U_{tt}\|^2$. Mollify the constant-coefficient cylinder equation in both variables. The measure work on the mollified time derivative converges to zero on compact tests by $C^1$ convergence, and all other terms pass distributionally by strong $H^2$. Thus the energy has a locally absolutely continuous monotone representative. Its integrals against translates of a fixed smooth nonnegative unit-mass test are bounded by the strip bounds, so both end limits are finite. On translating to either end the dissipation makes each subsequential limit stationary. The averaged energy passes by the same distributional formula. It is zero for a stationary profile $f$, since it equals half the pairing of $f$ with its angular equation, a measure on its zeros. Both end limits are therefore zero. The entire profile is stationary.

In case 1 use the angular classification of Stage 9 as in Stage 48. In case 2 let $k=1+h$ and measure angle from the positive line ray. Off the two rays the angular operator factors as $(\partial_\theta^2+k^2)(\partial_\theta^2+(k-2)^2)$. With no angular source there is no periodic solution except zero because both frequencies are nonintegral. If both rays carry pressure, $f=f'=0$ at $0,\pi$ by evenness and contact. In the basis $\cos k\theta,\cos((k-2)\theta),\sin k\theta,\sin((k-2)\theta)$ the cosine coefficients sum to zero, the sine coefficients sum to zero by $f(\pi)=0$, and their frequency-weighted sum is zero by $f'(0)=0$. Then $f'(\pi)=0$ kills the cosine pair as $\sin k\pi\ne0$. If only one ray carries pressure, take it at zero. Evenness about the opposite ray gives $f=A_1\cos k(\theta-\pi)+A_2\cos((k-2)(\theta-\pi))$. The equations at zero are $(A_1+A_2)\cos k\pi=0$ and $k A_1+(k-2)A_2=0$. A nonzero solution requires $k=3/2$, with profile proportional to $\sin^3(\theta/2)$ on $[0,2\pi]$. Its sign follows from the opposite trace. This proves the lemma.

## 2. Selecting a shell at infinity

Use $m_j,E_j,c_j$ of Stage 144. By (133.1) there is $0<\alpha<1/2$ with $m_j\le C e^{(1-\alpha)j}$ for $j\ge0$. Below a fixed index all masses vanish. Set $h_0=0$ if $p=0$, and $h_0=1/2$ otherwise. We claim

$$
m_j\le C e^{h_0 j}\qquad(j\ge0).
\tag{145.2}
$$

Suppose the ratio is unbounded at indices $n\to\infty$. Choose a function $F_n$ with $F_n(0)=0$, derivative $h_0$ through $n$, increasing linearly to $1-\alpha/2$ over the next $n$ units, then constant derivative. Maximize $m_j e^{-F_n(j)}$ over all integer indices. This maximum exists by the tail bound. At the selected $j=j_n$, $j\to\infty$, $m_j/e^{h_0 j}\to\infty$. Pass to $F_n'(j)\to h\in[h_0,1-\alpha/2]$. Then for fixed integer $l$,

$$
\limsup m_{j+l}/m_j\le e^{hl},\qquad
\limsup E_{j+l}/m_j\le C_\alpha e^{hl}.
$$

The latter follows by dominated convergence for upper bounds, since the ratios for positive offsets $q$ are bounded by $e^{(1-\alpha/2)q}$ and for negative offsets by one.

With $R=e^j$, $m=m_j$, consider

$$
V_j(Z)=\frac{v(RZ)-R[(I-\Pi)c_j]\cdot Z}{Rm}.
$$

On each fixed annulus these are bounded by (144.3) and the flat bound there. In rank one the confined coefficient differences satisfy $|(c_{j+l}-c_j)_x|\le C|l|$ by the Lipschitz dependence of the positive logarithm on log radius and $\int|\xi|\,d\nu<\infty$. Their divided differences tend to zero for each fixed $l$ since $m\to\infty$. Hence any limit has the two-sided bound at degree $1+h$ by the preceding $E$ estimate, first at integer log radii then by covering. Compactness follows as in Section 1. The limiting measure is nonzero because the scaled source on the closed shell $1\le |Z|\le e$ has mass at least one, and a compact cutoff equal to one there retains this bound.

For $A=0$ the limit is nonnegative and complementary. In rank one (144.1) puts all scaled pressure on the line in the limit. At its approximating support points $v=-\kappa x^2$ with $|x|=O(1+j)$ in physical coordinates, and the subtracted linear term is also $O((1+j)^2)$. Both vanish after division by $Rm$. The trace on the line stays nonnegative. To see evenness in $x$, use (144.3) with the confined affine term removed. In the integral on the base scale the adjusted kernel is
$P(Z,W)+(Z\cdot W)\log^+(1/|W|)/(4\pi)$.
The inner and outer shell tails are uniformly small on every fixed compact annulus by the summable estimates above. For each fixed finite band the scaled measures have bounded masses there and approach the line. The adjusted kernel for a line source is even in $Z_x$, uniformly by continuity on compact sets. The remaining flat affine term is even as well.

The projected flux of $V_j$ equals $2R p/m^2$ by (144.2), unchanged by subtracting the confined affine term (its flat derivative and Hessian vanish). This tends to zero in both cases by selection. Strong annular convergence passes the flux. But Section 1 forces the nonzero limit to be a slit, with nonzero projected flux $-9\pi a_*^2 e/4$ for its positive amplitude by (49.4). This contradiction proves (145.2).

## 3. Full limit and pressure coefficient

If $p=0$, summing the exterior shells gives $T(R)=O(1/R)$. Stage 136 excludes $A=0$, and Stage 142 now applies. Conversely those two rank-one cells have $p=0$ by symmetry.

For $p\ne0$, use arbitrary $R\to\infty$ with normalization $m=\sqrt R$. Bound (145.2) gives $E_j\le C e^{j/2}$ and (144.3) gives the requisite degree $3/2$ estimates. The confined affine term is $O((1+\log R)/\sqrt R)$ on fixed annuli and may be omitted. The same compactness, symmetry and support proof works since the shell masses divided by $\sqrt R$ are bounded by $C e^{l/2}$ at relative shell $l$ (round $\log R$ down). The flux now equals $2p$. Thus every limit is the same slit by (49.4), proving the field assertion. Away from zero the scaled measures $\sqrt R\,(w\mapsto w/R)_\#\nu$ converge to $(3a_*/2)t^{-3/2}dt$ on the ray $te$, by the jump of the third angular derivative. The tail beyond scaled radius $L$ is bounded by $C/\sqrt L$ by (145.2). Exhaustion gives (145.1), angular concentration and the stated moment threshold by layer cake.

## 4. Zeros, truncated moments and an independent normalization

Every sequence of geometric zeros with radii tending to infinity has direction tending to $e$ in the heavy branch. Indeed along a subsequence of unit directions at those zeros the scaled remainder in (145.1) is nonpositive because $A\succeq0$, while the limiting slit is positive except on $e$. In particular, in rank one the distant contact set lies on just one end of the logarithmic strip of Stage 144. This statement concerns all zeros, without requiring pressure support to fill the zero set. For $A=0$ the same direction statement holds without a strip assertion.

Write $C=3a_*$. For $q>1/2$, integration by parts using the tail gives

$$
R^{1/2-q}\int_{|z|\le R}|z|^q\,d\nu\ \to\ \frac{C}{2q-1},\qquad
\frac{\int_{|z|\le R}|z|^{1/2}\,d\nu}{\log R}\ \to\ \frac C2 .
$$

Indeed subtract $R^qT(R)$ from $q\int_0^R t^{q-1}T(t)\,dt$. Taking $q=1$ and using directional concentration gives $d_R/\sqrt R\to C e$ for the truncated dipole of Stage 141. No untruncated dipole is used.

For a normalization check take the exact slit of [Stage 11](11_EXACT_SLIT_CELL_AND_RELEASE.md), with $d=4^{2/3}$ and $F_0=3\pi/(2\sqrt d)$. Differentiate its axis trace (U1) at zero. The logarithmic term is $O(x^2|\log |x||)$, so after the Stage 136 dilation $|p|=3\sqrt d/(4\sqrt{F_0})$. Thus $8|p|/\pi=4d\sqrt{F_0}/\pi^2$, exactly the squared tail coefficient in (136.6). Adding a transverse quadratic as in Stage 141 preserves this check.

This adapts the moving-exponent method of Stage 54 to infinity with the annular pressure as normalization. Related work on [higher order fractional obstacles](https://arxiv.org/abs/2305.07201) and [thin bi-Laplacian obstacles](https://arxiv.org/abs/2509.11372) motivates the line formulation. The particular two-sided rigidity and the passage from the two-dimensional pressure to the line were derived here. No priority claim is made.
