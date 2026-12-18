# Stage 151 — Reading the contact scale and the entire excess-load response from a pinned field

[Projection](119_HARD_ENVELOPE.md) · [Point-load auxiliary problem](120_FORCE_THRESHOLD.md) · [Smaller contact scale](127_LOG_TILT_ENERGY.md) · [Flux](129_HARD_FLUX_THRESHOLD.md) · [Cell classification](148_ALL_BALANCED_CELLS.md) · [Pin repair](149_PIN_REPAIR.md)

## 1. Data and result

Use fixed numerical units throughout, in particular for the conversion of a flux magnitude to a probe radius. Keep the fully overlapping Kirchhoff–Love rectangles of arbitrary positive dimensions and thicknesses, the original end supports, free longitudinal edges, unilateral gap and fixed strictly interior bolt and patch. For the given physical shear let
$$
Q=A_b+k\ell_s^2-HG,\quad
k=(M_x+1/k_{sX})^{-1},\quad
\ell_s=\tfrac12\overline{t_1w_{1,X}+t_2w_{2,X}}.
$$
The normal observation is $a(W)=g_W(s)$ and $D_r=D_1D_2/(D_1+D_2)$. Use zero maximal independent normal flux at the hard minimum $H$. The normalized hard critical set is $E$, $F_*$ its largest normal reaction. Both the zero and hard axial shear endpoints are included, with $k=0$ and $1/M_x$ respectively. The transverse shear force vanishes by free relative translation. No spectral index, site symmetry or isolated contact assumption is made.

Use the finite spectral rows $B$ and coercive $\mathcal A=Q+|B|^2+Ma^2$ from Stage 119. On the continuous gap cone $K$ define
$$
V_x=\arg\min_{K\cap\ker a}(Q[W]+|BW-x|^2),\quad
p(x)=Q[V_x]+|BV_x-x|^2,\quad S=B(E).
$$
Consider singular sources $x_i\to BU$, $U\in E$, with $F=F_N(U)\ge0$. The material derivative $P(x)$ of Stage 129 is nonzero at these sources and vanishes on $S$. Define the following observations using **only the pinned projection**:
$$
r_i=|P(x_i)|,\quad q_i=P(x_i)/r_i,\qquad
H_i(z)=\frac{g_{V_{x_i}}(s+r_i z)}{r_i^2},\quad
k_i=\frac1{2\pi}\int_{S^1}H_i(e)\,d e,\qquad
t_i=\frac{r_i^2}{1+k_i}.
\tag{151.1}
$$
Here $d e$ is arc length, $k_i$ is a nonnegative gap reading distinct from shear stiffness, and $r_i\to0$. The radius is eventually inside the patch. Multiplying the conversion factor by a fixed constant would require using that factor consistently in the relations below.

For the proof use the Stage 120 minimizer $Z_{x,f}$ on $K$ of
$$
J_{x,f}(W)=Q[W]+|BW-x|^2+Ma(W)^2+2f a(W),
$$
its value $j_f(x)$, release $R_i(f)=p(x_i)-j_f(x_i)$ and opening $a_i(f)=a(Z_{x_i,f})$. For singular sources both quantities are strictly positive for finite $f$ by Stage 128's argument, valid also at $F=0$.

After subselection $q_i\to q$, and exactly one of the following two types occurs. In **both**, locally uniformly for $f>F$,
$$
a_i(f)/t_i\to w(f),\qquad R_i(f)/t_i\to R(f).
\tag{151.2}
$$

* **Diverging circle mean.** If $k_i\to\infty$, $H_i/k_i\to |z|^2$ locally uniformly, and
$$
w(f)=\frac1{16f^2},\qquad R(f)=\frac1{8f}.
\tag{151.3}
$$
* **Bounded circle mean.** Extract $H_i\to H_0$ locally uniformly and $k_i\to k_0$. Necessarily $F=0$. There is a nonnegative matrix $D$ determined by
$$
H_0(Lz)/L^2\longrightarrow z^TDz\qquad(L\to\infty).
$$
Let $u_f$ be the unit-opening Stage 148 cell with matrix $D_rD/f$ and slope direction $q$, and $\sigma_f=|\nabla u_f(0)|$. Then
$$
w(f)=\frac{(1+k_0)D_r}{4f^3\sigma_f^2},\qquad
R(f)=f\,w(f)\,C(u_f)
\tag{151.4}
$$
with $C$ from (149.1). In particular at $Dq=0$ the law is $w=(1+k_0)\pi D_r/(6f^3)$ and $R=(1+k_0)\pi D_r/(6f^2)$.

Thus an ordered blow-up of the pinned field fixes the *full* matrix, including the isotropic part left undetermined by a hard eigenmode alone. The source sequence still matters. No auxiliary finite-load fields are needed as inputs to (151.3)–(151.4).

## 2. Proof when contact is below the opening scale

Take any $f_i\to f>F$, abbreviate $a_i=a_i(f_i)$, $Z_i=Z_{x_i,f_i}$, $N_i=f_i+Ma_i$ and $\rho_i=\sqrt{D_r a_i/N_i}$. Projection continuity gives $Z_i\to U$, $a_i\to0$ and $N_i\to f$. Stages 122 and 126 give $l_i=O(\rho_i)$ for the nearest-zero distance. First suppose $K_i=a_i/l_i^2\to\infty$. Equations (127.1) and (129.1), including their zero-reaction subscale versions, give
$$
R_i(f_i)\sim2f a_i,\qquad r_i\sim4f a_i/l_i,\qquad
\|V_{x_i}-Z_i\|_{H^2}=O(\sqrt{a_i}).
$$
In particular $r_i/l_i\sim4fK_i$. At radius $r_i$, the gap of $Z_i$ divided by $K_i r_i^2$ tends locally uniformly to $|z|^2$. Indeed the coefficient $c_i(l_i)$ in (126.2) equals $8\pi D_r K_i+O(1)$, and its variation to $r_i$ costs $O(1+\log K_i)$. The constant and linear terms after division are $O((l_i/r_i)^2)$ and $O(l_i/r_i)$, and the local quadratic remainder costs $O(1/K_i)$.

The normalized difference between the pinned and loaded gaps has Hessian norm on each fixed ball bounded by $C\sqrt{a_i}/(K_i r_i)=O(K_i^{-3/2})$. Its value at zero tends to zero. Its affine approximations have bounded slopes by nonnegativity of the pinned gap at opposite points. Each limiting linear function added to $|z|^2$ must give a nonnegative function vanishing at zero, hence is zero. This proves $H_i/K_i\to |z|^2$ and $k_i\sim K_i$. Substitution yields (151.3). For $F>0$ this is the only case by (122.1), and $k_i\sim F\log(1/r_i)/(8\pi D_r)$ since $\log(r_i/l_i)=O(1+\log K_i)$. This recovers (129.3).

## 3. Proof at comparable scales

Otherwise extract $l_i/\rho_i$ bounded away from zero, which forces $F=0$. We detail why the cell extraction and repair used for actual winners also apply to these projections.

The local pressure equation, positive mass, strong convergence of volume terms and tightness on $\rho_i$ are precisely the fixed-load conclusions of Stage 122. The compactness argument of (132.3)–(132.6) uses these inputs and the comparable nearest zero, with numerical stiffness $N_i/a_i$. Thus $g_{Z_i}(s+\rho_i z)/a_i\to u$ locally strongly in $H^2$ and $C^1$ on extraction, with balanced unit pressure. For the repair put $h=Y-Z_i$ for hard feasible $Y$. The expansion is exactly
$$
Q[Y]+|BY-x_i|^2-j_{f_i}(x_i)=\mathcal A[h]+2\mathcal L_i(Y),\quad
\mathcal L_i=\mathcal A(Z_i,\cdot)-x_i\cdot B+f_i a .
$$
This is (149.4) with the geometric error absent. The compact upper comparison there lifts $a_i$ times a compact correction, with energy scale $N_i a_i$ and vanishing axial observation. Its residual is the scaled local pressure. Coercivity bounds $V_{x_i}-Z_i$ by $O(\sqrt{N_i a_i})$. Splitting off its normalized weak limit and exhausting fixed scaled disks as in Stage 149 gives the matching lower bound from (149.1) plus the coercive energy of that weak limit. Therefore the weak limit vanishes, $R_i(f_i)/(N_i a_i)\to C(u)$, and the repaired scaled gap converges locally strongly in $H^2$ to $v=u+h_*$ of Stage 149. The material derivative of $Q+|BW-x_i|^2$ at $Z_i$ is $2N_i\nabla g_{Z_i}(s)$ by stationarity under both inner translations. The derivative difference to $V_{x_i}$ is $o(\sqrt{a_i})$ by the normalized weak convergence and strong background convergence, exactly as for (149.3). Consequently
$$
P(x_i)=2N_i(a_i/\rho_i)(\nabla u(0)+o(1)),\qquad
r_i/\rho_i\to \lambda=2f^2|\nabla u(0)|/D_r>0 .
$$
This gives
$$
H_i(z)\to H_0(z)=\frac f{D_r\lambda^2}v(\lambda z).
$$
The repair has finite Hessian energy, so $h_*(Lz)/L^2\to0$ locally uniformly. For example approximate it on balls of radii $2^j$ by affine functions with uniform error $O(2^j)$ by scaled second-order Poincaré and embedding. On nested balls successive slopes differ by $O(1)$ and values at zero by $O(2^j)$. This gives growth $O(L(1+\log L))$, sufficient here. Thus $D=f A_\infty/D_r$ and the measured direction is $q$. Stage 148 determines $u=u_f$. Squaring the flux equivalent gives $r_i^2/a_i\to4f^3\sigma_f^2/D_r$ and proves (151.4).

## 4. No selection of the probe by the auxiliary load

Take one fixed reference load above $F$ to extract the hard data. The two contact cases force respectively $k_i\to\infty$ or a finite limiting mean and profile. For any other converging loads above $F$, every further subsequence has a subsubsequence in one of the two contact cases. The same hard mean forces the same case. In the bounded case the already fixed $H_0$ determines the same $D$ by the ordered large-radius limit. This proves the sequential formulas for all varying loads, hence continuity and uniformity on compact subintervals. In particular $R'=-2w$ follows by integrating the exact touching derivative of Stage 128. The function $w$ is positive and nonincreasing by the two minimizing inequalities.

In both cases $R(f)\downarrow0$ as $f\to\infty$. In (151.4) the matrices tend to zero, slopes are bounded below by (148.1), and $C(u_f)$ stays bounded by testing $h=-\chi u_f$ with fixed compact cutoff, using Stage 148 compactness. Thus one may replace the repair problem entirely by
$$
\boxed{R(f)=2\int_f^\infty w(v)\,dv.}
\tag{151.5}
$$
No interchange of infinite integration with the original sequence is needed. The integral concerns the limiting response alone.

## 5. The scalar matching term, and recovery of the hard profile without a second plate solve

For the bounded-mean case let $A_H$ be the hard gap matrix at $U$ from [Stage 139](139_ZERO_FORCE_CURVATURE.md). Then
$$
D=A_H+\zeta I,\qquad
\zeta=\lim_{L\to\infty}\frac1{2\pi L^2}\int_{S^1}H_0(Le)\,de-\tfrac12\operatorname{tr} A_H,\qquad
\gamma_f=D_r\zeta/f.
\tag{151.6}
$$
Indeed the proof of (139.5) applies to the fixed-load solutions: the signed physical measures tend weakly to the hard pressure after subtraction of the point force, with locally bounded total variation by Stage 122. The local volume terms converge in $L^2$ since $BZ_i-x_i\to0$ and the row densities are fixed. Thus the regular remainders converge in $C^2$ on a smaller disk by the same interior estimate. In the scaled compensated kernel, the bounded-radius mass converges to the cell pressure, the part outside a fixed physical radius contributes the angular quadratic of the hard pressure divided by $f$, and the intermediate mass tends to zero in the ordered limits by unit cell mass and absence of a hard atom. The remaining logarithmic coefficient is scalar. Therefore $\operatorname{dev} A_\infty=(D_r/f)\operatorname{dev} A_H$. Section 3 gives $D=f A_\infty/D_r$, and averaging $e^TDe$ on the circle yields the formula. Only the ordered limits are used.

Conversely, for any such record, $D,q$ determine $H_0$ as well as $k_0$: choose any fixed $f>0$, construct $u_f$ by Stage 148 and its unique repair $v_f$ by Stage 149, and use $H_0(z)=f v_f(\lambda z)/(D_r\lambda^2)$ with $\lambda=2 f^2\sigma_f/D_r$. This expression is independent of $f$ for realized records by Section 4. In particular if $Dq=0$ the explicit repair gives
$$
H_0(z)=z^TDz+\frac{2}{3\sqrt{\pi D_r}}G_{-q}(z).
$$
The coefficient follows from $a_*^2=8\sigma_f/(9\pi)$ and homogeneity of degree $3/2$. The formula does not imply that a given value of $\zeta$ is realized by every source approaching the same normalized mode.
