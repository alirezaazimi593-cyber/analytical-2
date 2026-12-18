# Stage 161 — Sharp cost of restoring contact inside a signed disk

[Signed disk](70_LOCAL_RELEASE.md) · [Spectral rows](119_HARD_ENVELOPE.md) · [Threshold](120_FORCE_THRESHOLD.md) · [Angular energy](127_LOG_TILT_ENERGY.md)

Use the original fully overlapping rectangles of arbitrary positive dimensions and thicknesses, simply supported ends, free sides, frictionless gap $g=w_1-w_2\ge0$ and interior bolt. Normalize physical winners by $G=1$. Let $Q=A_b+k\ell_s^2-HG$ with $H$ the hard normal stress, $k=(M_x+1/k_{sX})^{-1}$ including both endpoints and $\ell_s=\overline{t_1w_{1,X}+t_2w_{2,X}}/2$. Free transverse translation releases the transverse shear row. Put $D=D_1D_2/(D_1+D_2)$, $C=4\pi D$. Fix numerical units and take zero maximal hard flux. Use $B,A=Q+|B|^2+Ma^2,K,a,E$ from Stage 119 and $p,j_f$ from Stages 119–120. Here $B$ denotes finite spectral rows, not the scalar boundary of Stage 160.

## 1. The exterior problem

Fix $U\in E$ with $F=F_N(U)>0$. Center coordinates at the pin. A sufficiently small closed disk of radius $2R$ is inside the footprint and has positive gap except at zero. Indeed the positive reaction gives the positive logarithmic leading term of Stage 54. Define
$$
\mathcal C=\{W:g_W\ge0\text{ outside the open disk of radius }R\},\quad
I_x(W)=Q[W]+|BW-x|^2+Ma(W)^2,
$$
$$
V(x)=\arg\min_{\mathcal C\cap\ker a} I_x,\qquad e(x)=I_x(V(x)),\quad
T(x)=\nabla g_{V(x)}(0),\quad t=|T(x)|.
$$
These differ from the fully constrained projection and its nonnegative margin. In particular $e$ can have either sign. $V$ is Lipschitz by coercivity. If $L_x=A(V(x),\cdot)-x\cdot B$, define $b_x=-L_x(P\chi)$, where $P u=(D_2,-D_1)u/(D_1+D_2)$ and $\chi$ is a smooth unit cutoff in the disk. By free variations with zero center this is independent of cutoff. Subtracting the point value times $P\chi$ gives
$$
(L_x+b_x a)(W-V(x))\ge0\quad(W\in\mathcal C)
$$
with equality for all gap changes compactly supported there via $P$. At $x_0=BU$, $V(x_0)=U$, $b_{x_0}=F$. Indeed the supporting residual of $U$ vanishes inside the disk after adding $F a$ and is nonnegative on $\mathcal C$ by the exterior contact representation. Hence the pinned first variation holds and coercivity gives uniqueness.

In a smaller disk,
$$
g_{V(x)}(z)=T(x)\cdot z+\frac{b_x}{8\pi D}|z|^2\log(1/|z|)+z^TH_xz+O(|z|^{2+\alpha}). \tag{161.1}
$$
Here $0<\alpha<1$ and $T,H_x,b_x$ are locally Lipschitz. Indeed the relative equation is $D\Delta^2g=-b_x\delta_0+q_x$ with $q_x$ locally Lipschitz in $L^2$ as a function of $x$ by longitudinal integration by parts in $G$ and the fixed rows. Compact relative changes have zero patch average derivative. Subtract the fundamental solution and use the interior $W^{4,2}$ estimate and planar embedding. The remainder is uniform. In particular $T(x_0)=0$. On fixed closed annuli through radius $R$ positivity persists near $x_0$.

## 2. The two sharp prices

For $x\to x_0$ with $t>0$ put $l=\log(1/t)$ and $m=t^2/l$. For every fixed $f>F$,
$$
\boxed{p(x)=e(x)+Cm+o(m),\qquad j_f(x)=e(x)+C(1-F/f)m+o(m).} \tag{161.2}
$$
When $t=0$ both values equal $e(x)\ge0$ locally for fixed $f>F$ by (161.1) and the exterior inequality. The formulas are absolute errors on scale $m$ even if $e$ is larger.

**Upper bound.** Write $u=T/t$. Choose a small fixed outer radius $R_0<R$ where the radial remainder after subtracting the tilt in (161.1) dominates $c r^2\log(1/r)$, $c>0$. Use a cutoff $\eta$ equal to one for $r\le t$ and zero for $r\ge R_0$, decreasing linearly in $\log r$ between, with smooth joins. More precisely on $[0,L]$, $L=\log(R_0/t)$, take minus its derivative to be a smooth window equal to one on $[1,L-1]$, zero near the ends, divided by its integral. For $0\le s\le1$ add
$$
P\{- (1-s)t (u\cdot z)\eta(r)+a_0\chi_0(z)\}
$$
where $\chi_0$ is a fixed nonnegative unit cutoff equal to one through $R_0$ and supported in the disk. By the first harmonic identity of Stage 127, the tilt has bending cost $C(1-s)^2m+o(m)$ since the integrals of the squared first and second log derivatives are $1/L+O(L^{-2})$ and $O(L^{-2})$. Its $H^1$ norm is $O(t/L)$ by radial integration, and the lifting term with $a_0=O(m)$ costs $O(m^2)$ in squared norm. Thus the same leading cost holds for $A$.

For $t\le r\le R_0$ the radial lower bound dominates $tr$ eventually (take $R_0<1/e$). Inside $t$, the residual tilt is $sT$ and the quadratic coefficient is at least $(F/(8\pi D)-o(1))l$. Completing a square makes the trial feasible with
$$
a_0=(C s^2/(2F)+o(1))m,
$$
taking exactly zero for $s=0$. The linear work for $j_f$ is $2(f-b_x)a_0$. The pinned price follows from $s=0$ and the loaded upper price from minimizing $(1-s)^2+(f-F)s^2/F$ at $s=F/f$.

**Lower bound.** Take either minimizing field $V(x)+h$. By the exterior inequality and the upper bounds, $A[h]=O(m)$ and $a(h)=O(m)$, identically zero for the pinned case. Pass to a subsequence with $u\to u_0$ and $a(h)/m\to a_*$. On the scale $d=t/l$ the relative gap change $g_h(dz)/m$ has Hessian norm on any fixed ball bounded by $O(d/\sqrt m)=O(l^{-1/2})$. By second-order Poincaré and embedding it differs from affine functions by $o(1)$ uniformly on each ball. Their constants converge to $a_*$, and their slopes are bounded by positivity of the total gap on opposite unit vectors and (161.1). Extract one common affine limit $a_*+v\cdot z$ by overlap. Thus on the whole plane
$$
a_*+(u_0+v)\cdot z+\frac{F}{8\pi D}|z|^2\ge0,\qquad
a_*\ge C|u_0+v|^2/(2F).
$$

Moreover $\liminf A[h]/m\ge C|v|^2$. For clarity, split off the weak limit of $h/\sqrt m$ in the $A$ norm. The remainder tends strongly to zero in $H^1$ so only bending remains. Localize its gap by a fixed cutoff as in (127.7), using the nonnegative common bending term and the compact gap identity for the Laplacian. The vector of first harmonic slopes at $d$ before weak subtraction is $\sqrt l(v+o(1))$ by the affine limit. Each fixed weak limit contributes $o(\sqrt{\log(1/d)})$ by (127.7), and $\log(1/d)\sim l$. Apply (127.7) in the direction of $v$ to obtain the bound, trivial if $v=0$.

The pinned condition forces $v=-u_0$. In the loaded case the lower price divided by $Cm$ is at least $|v|^2+(f-F)|u_0+v|^2/F$, with unique minimizer $v=-(1-F/f)u_0$. This proves (161.2) and also gives the opening
$$
a(Z_{x,f})\sim CFm/(2f^2).
$$
No assumption on the exterior contact topology or on a finite number of active pressure points occurs in this argument.
