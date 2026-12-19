# 274 — A supported plate family with two active shear channels

[General model](210_GENERAL_DOMAIN.md) · [Gap construction](275_GAP_CONSTRUCTION.md) · [Conclusions](279_LIMIT_MAP.md)

We test universal claims by constructing members of the general class. All supports below are fixed closed homogeneous linear relations on boundary traces. They link the two sheets and different boundary points. They are engineered supports. The conclusions about failure of universal limits do not assert failure for the manuscript's end supports.

## Physical space

In fixed units take identical sheets on the same bounded connected Lipschitz extension domain symmetric in x, contained in $(-L,L)\times(-L,1)$, $L>1$, containing the origin and a strip $(-r,r)\times(1-r,1)$ with flat top. The overlap is the whole domain. One interior fastener at zero has a centered disk footprint strictly inside. Denote thickness by $\tau$, single-sheet rigidity by $2D$, and use Stage 210 material constants. Restrain both membrane traces to zero. Write $v=(w_1+w_2)/2$, $g=w_1-w_2\ge0$. Use

$$
G=\tau\int_\Omega (2v_x^2+g_x^2/2),\qquad
A=4D\int Q_\nu(\nabla^2v)+D\int Q_\nu(\nabla^2g)
+A_\mathrm{mem}+k_X\bar S_X^2+k_Y\bar S_Y^2,
\quad S=u_1-u_2+\tau\nabla v .
$$

Bars denote footprint averages. Both shear stiffnesses are strictly positive and fixed. Let $\lambda_n$ minimize $(A+n g(0)^2)/G$ on feasible positive-work fields. Only normal stiffness tends to infinity.

Choose H positive and sufficiently small for $Q=A-HG=Q_c+Q_g$ to be coercive on clamped remainders by Poincaré and Korn, also for the gap on a larger square containing the closure. Subscript c includes v and both membranes. Write brackets for quadratic values and parentheses for polarizations. Put $b=H\tau|\Omega|/2$. Then $Q_g[x]=-b$, and x and $y^2$ are stationary against clamped variations. Take the even-in-x gap $g_0$ of [275](275_GAP_CONSTRUCTION.md) with $Q_g[g_0]>0$.

## Realizing the coefficients

For any prescribed common bending trace pair, take its unique stationary extension for $Q_c$ with zero membrane traces. This is obtained by a coercive linear solve on $H^2_0\times(H^1_0)^4$. Denote the extensions of x and $y^2+c y$, $c\ne0$, by X and W. At zero shear stiffness these polynomials with zero membranes are stationary. By continuous dependence for sufficiently small positive stiffnesses,

$$
Q_c[X]=-A_-<0,\qquad Q_c[W]=A_+>0,\qquad G_c[X]>0.
$$

Reflection in x (including vector reflection of membranes) gives orthogonality for both forms. X has nonzero axial slip mean, W nonzero transverse slip mean by continuity from $\tau,\tau c$. The other two means vanish by symmetry.

For $\delta>0$ set

$$
V_0=\gamma X+\delta W,\quad
\gamma^2=(Q_g[g_0]+\delta^2 A_+)/A_-,\quad
V_1=\epsilon(W+\kappa X),\quad
\kappa=\delta A_+/(\gamma A_-)
$$

with positive root and small $\epsilon>0$. Thus $Q_c(V_0,V_1)=0$, $0<a=b-Q_c[V_1]<b$ and $G_{01}=G_c(V_0,V_1)>0$. Choose $V_2$ with

$$
Q_c(V_0,V_2)=2a-Q_g(g_0,y^2),\quad Q_c(V_1,V_2)=0,\quad
K=Q_c[V_2]+Q_g[y^2]
$$

as large as needed in the last equation. Start with a multiple of $V_0$ and add a scaled stationary extension orthogonal to both in Q with positive Q. Such a vector exists since the trace space is infinite dimensional and Q is positive on a finite-codimension subspace. Indeed adding the common $H^1$ norm squared with a sufficiently large factor makes it coercive, and this added form is compact relative to the full norm.

## Linked traces and exact energy

Allow precisely the fields

$$
(V,g)=\alpha U+t T+z Z+(R,h),\quad
U=(V_0,g_0),\quad T=(V_1,x),\quad Z=(V_2,y^2),
$$

where V includes the membranes, $R,h$ are arbitrary clamped remainders as above and $h\in H^2_0$. Thus only traces are restricted. In particular compact interior variations are unrestricted. A compact common deflection with $u_1-u_2=-\tau\nabla v$ gives a bonded test. The gap traces are independent by their top values. An affine gap forces $\alpha=0$ by nonaffinity there, then $z=0$ by the value and derivative on top and the value on the rest of the boundary (the discrepancy is $z(y-1)^2$). An affine common field then forces $t=0$ by the quadratic trace of W, using the same argument. Hence A is coercive by compactness, Korn and absence of an affine kernel.

Parity and stationarity now give the exact identity, $q=g(0)=h(0)$,

$$
Q=-a t^2+4a\alpha z+Kz^2+Q_g[h]-2\alpha Fq+Q_c[R]. \tag{274.1}
$$

In particular $G_0=G[U]>0$. All choices including K are made once before varying n.
