# Stage 147 — Rigidity of the difference at a distant contact ray

[Flux](49_SPLIT_SITE_FORCE.md) · [Strip](144_FLAT_FLUX.md) · [Tail theorem](145_SINGULAR_TAIL.md) · [Classification](148_ALL_BALANCED_CELLS.md)

## 1. Setting and claim

Allow any strictly positive opening, keeping the normalized unit negative source and unit positive pressure in (132.5). The change $u_L(z)=L^2u(z/L)$ preserves the far matrix $A$, sends the slope $b$ to $Lb$, and scales the opening by $L^2$. Thus Stages 144–145 apply at any positive opening with the same slope formulas (the slit amplitude scales by $\sqrt L$).

Let two such cells $u_1,u_2$ have the same singular $A$ and the same $b$, with $p=\Pi_{\ker A}b\ne0$. In rank zero take $u_2$ to be the explicit slit of Stage 136, rotated and scaled to have this slope. This is possible since the normalized slit has a nonzero purely axial slope toward the negative ray direction. In rank one take any two such cells. We prove
$$
D=u_1-u_2=O(1+|z|).
\tag{147.1}
$$
The crucial point is to rule out growth between linear and the common leading slit, including logarithmic corrections. Throughout use $y$ along the common limiting ray $e=-p/|p|$ and $x$ transverse to it. Denote the open ray by $\mathcal R$.

This argument uses the half-line biharmonic problem also encountered in [Babadjian, Chambolle and Lemenant, Energy release rate for non-smooth cracks in planar elasticity](https://cvgmt.sns.it/media/doc/paper/2462/BCL9R_FINAL.pdf). The limiting boundary conditions for a difference of contact solutions are derived below.

## 2. Energy bound and scale selection

We have $\Delta^2 D=\nu_1-\nu_2$ and $-D\Delta^2D=u_2\nu_1+u_1\nu_2\ge0$. For any compact smooth cutoff $0\le\eta\le1$,

$$
\int\eta^4|\Delta D|^2+\int\eta^4(u_2\,d\nu_1+u_1\,d\nu_2)
\le C\int D^2(|\nabla\eta|^4+\eta^2|\nabla^2\eta|^2).
\tag{147.2}
$$

Indeed retain the measure term in the test $\eta^4D$ of Stage 142 Section 1. Its sign leaves the estimates for $I,J$ unchanged, then the same bound controls the retained term. Local $H^2$ norms are controlled on smaller sets by the Laplacian and $L^2$ norms. These bounds are invariant in form under rescaling the difference and its equation.

Suppose (147.1) fails. With $R_j=e^j$ and $\mathcal A=\{1/2\le |Z|\le4\}$, set $M_j=\sup_{\mathcal A}|D(R_j Z)|/R_j$ for $j\ge0$. These are unbounded but $M_j=o(e^{j/2})$ by Stage 145. Choose $n\to\infty$ with $M_n\to\infty$. Take $F_n=0$ through $n$, derivative increasing linearly from 0 to $1/2$ over the next $n$ units and thereafter equal to $1/2$. Maximize $M_j e^{-F_n(j)}$ over $j\ge0$. The maximum is attained and $j\to\infty$, $M_j\to\infty$. Write $R=R_j$, $m=M_j$, $\epsilon=m/\sqrt R\to0$. Along a subsequence $F'_n(j)\to h\in[0,1/2]$, and for every fixed integer $l$,

$$
\limsup M_{j+l}/m\le e^{hl}.
$$

The differences $D_j=D(RZ)/(Rm)$ are locally bounded on compact annuli and (147.2) gives local $H^2$ bounds there. Extract a weak local $H^2$ and locally uniform limit $V$ of norm one in supremum on $\mathcal A$. Covering by the annuli and applying (147.2) on dilated annuli gives

$$
\sup_{r>0}\|r^{-1-h}V(r\,\cdot)\|_{H^2(\mathcal A)}<\infty .
\tag{147.3}
$$

By Stage 145 the scaled pressures $\sqrt R\,\nu_i(R\,\cdot)$ converge off zero to the same positive slit density with full support on $\mathcal R$, and all scaled zeros approach the ray on compact annuli. Consequently $V$ is biharmonic away from the ray and has zero trace there: every ray point is approached by zeros of each field where the differences have opposite weak signs.

## 3. The two boundary conditions

**Rank zero.** Write $U_{i,j}=u_i(RZ)/R^{3/2}$ so $U_{1,j}-U_{2,j}=\epsilon D_j$. In (147.2) for $D_j$ the pressure work is divided by $\epsilon^2$ in these variables. On each closed interval $I\Subset(0,\infty)$ of the ray, the scaled explicit slit pressure has a density bounded below by a positive constant for large $R$ by (U3). It follows that

$$
0\le\int_I D_j(0,y)\,dy\le C_I\epsilon.
$$

Moreover $0\le U_{2,j}(x,y)\le C_I |x|^3$ locally there, uniformly in $j$. This follows directly from (U2): the scaled trace is supported to the left of the scaled tip tending to zero, bounded by $C(1+|t|^{3/2})$, and the integration denominator is separated from zero for $y\in I$ with integrable decay at infinity.

For nonnegative smooth $\psi$ supported inside $I$, Taylor expansion in the transverse variable after integration against $\psi$ has remainder $O(t^{3/2})$ by the local $L^2$ bound on the second derivative. Apply $D_j(\pm t,y)\ge-C_I t^3/\epsilon$ to get
$$
\left|\int\psi(y)\partial_xD_j(0,y)\,dy\right|
\le C_\psi(\epsilon/t+\sqrt t+t^2/\epsilon).
$$
Taking $t=\epsilon^{3/4}$ makes this tend to zero. By the weak trace theorem $V$ is clamped on the ray, with both value and normal derivative zero. No convergence of free-boundary tangents was assumed.

**Rank one.** Here $A=\operatorname{diag}(\kappa,0)$. Every smooth compactly supported test $\phi$ away from the origin with zero trace on the ray satisfies $\langle\Delta^2V,\phi\rangle=0$. Indeed the scaled source is $(R/m)(\nu_1-\nu_2)(R\,\cdot)$, the annular masses before multiplication are $O(R^{-1/2})$, and by (144.1) on the supports $|\phi|\le C(1+\log R)/R$. This proves the weak equation on the zero-trace test space by density. Locally across the straight ray this density follows by smoothing in the tangential variable and smoothing in the normal variable with a smooth correction for the trace (after tangential smoothing the trace error tends to zero in every tangential Sobolev norm). Off the ray use ordinary smoothing and a partition of unity.

Also $V$ is even in $x$. To check this, the odd part under reflection of each $u_i$, expressed as half the difference, is
$$
-\frac{x\log r}{4\pi}\int\xi\,d\nu_i+O(r),\qquad r=|z|\ge2.
$$
Indeed replace $w=(\xi,\zeta)$ by $w'=(-\xi,\zeta)$ in the reflected kernel of Stage 141. In $\Gamma(z-w)-\Gamma(z-w')$ split off the polynomial from $\log r$, giving $-4x\xi\log r/(8\pi)$ before halving. On $|w|\le2r$ the remaining difference costs $Cr|\xi|$ by bounded gradient of the scaled kernel on a fixed ball. On $|w|>2r$ the two squared distances divided by $r^2$ are comparable to $|w|^2/r^2$ and differ by $4|x\xi|/r^2$, giving $Cr|\xi|(1+\log |w|)$ by the scalar mean value estimate. The affine subtraction is integrable at this order by (144.1) and the power tail. Since the two confined means agree by (144.1), the log terms cancel. Division by $Rm$ proves evenness.

## 4. Linear rigidity on the slit

For clarity we supply the cylinder argument for these signed weak limits. Set $k=1+h$, $t=\log r$, $U(t,\theta)=r^{-k}V(r,\theta)$, with angular endpoints at the ray. The angular test space is clamped $H^2_0(0,2\pi)$ in rank zero, by approximation away from the cut. In rank one use periodic $H^2$ functions of zero value at the ray. In either case the solution lies in that space for almost every time and satisfies the Stage 48 cylinder equation against compact time tests there. Multiplying a test by the smooth radial weights in the change of variables preserves the boundary conditions.

For $h=0$ the cutoff argument of Stage 145 Section 1 works verbatim in the weak angular space: testing by a time cutoff times $U$ is admissible, with no source work. It forces a time-independent first harmonic. Clamping kills both coefficients in rank zero. In rank one evenness and zero value on the ray kill both.

For $h>0$ convolve in time alone with any compact smooth mollifier. The resulting solution has all time derivatives uniformly bounded in angular $H^2$ on the whole cylinder by (147.3). Testing by its time derivative gives (48.1) without a source term, using the angular quadratic forms $\langle Pf,f\rangle=-\|f'\|^2$, $\langle P^2 f,f\rangle=\|f''\|^2$. The energy is bounded and monotone. At both ends translated subsequences converge strongly on compact strips with time derivatives in angular $H^2$: indeed the equation expresses the fourth angular derivative in terms of at most two angular derivatives of time derivatives, uniformly in $L^2(0,2\pi)$ by testing first inside the open interval. The one-dimensional $H^4$ estimate on that interval and the same argument for every time derivative give compactness. Dissipation forces each end limit to be stationary. Its energy vanishes by testing the stationary angular equation with the limit itself. Thus the mollified solution is stationary. Letting the mollifier tend to the identity proves stationarity of $U$.

On the open angular interval the stationary solutions are spanned by the sines and cosines of frequencies $k,k-2$. Clamping at zero gives the basis
$$
\cos k\theta-\cos((k-2)\theta),\qquad
(k-2)\sin k\theta-k\sin((k-2)\theta).
$$
At $2\pi$ the value and derivative conditions force both coefficients to vanish unless $\sin(2\pi k)=0$. Thus only $k=3/2$ is possible, with span $G_e$ and its infinitesimal rotation (including the radial power). In rank one evenness gives zero angular derivative at the cut by periodic $H^2$ regularity, so the same clamped calculation applies with just $G_e$ surviving.

## 5. The linearized flux removes both critical modes

Use the projected quadratic flux $\Pi J_\chi$ of (144.2) and its symmetric polarization $\mathcal B$. On the unit annulus the two rescaled remainders $(u_i(RZ)-R^2 Z^TAZ)/R^{3/2}$ have identical projected flux $2p$ and converge strongly in $H^2$ there to $a_*G_e$. Subtract their fluxes and divide by $\epsilon$. Since their scaled difference is $D_j$, weak-strong pairing in (49.3) gives
$$
2\mathcal B(a_*G_e,V)=0.
$$
On the slit family the flux is $-9\pi a_*^2 e/4$ before projection. Differentiation in amplitude and rotation yields independent radial and tangential vectors in rank zero, and a nonzero amplitude derivative along the kernel in rank one. Differentiation is legitimate in annular $H^2$ since the angular slit is $H^3$. Hence $V=0$, contradicting its normalization. This proves (147.1).

Finally apply (147.2) to a smooth cutoff in $\log r/\log R$ equal to one up to $R$ and zero beyond $R^2$. The right side is $O(1/\log R)$ by linear growth. Thus $D$ is entire harmonic, hence affine, and its gradient vanishes because both pin slopes are $b$. The remaining constant vanishes by the two nonempty pressure supports and nonnegativity. The fields, openings and pressures coincide.
