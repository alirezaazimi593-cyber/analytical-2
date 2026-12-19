# 275 — Prescribing a slowly varying contact profile at a second zero

[Supported plates](274_TRACE_PLATES.md) · [Local cost](276_PIN_REPAIR.md)

Let $M(l)$ be positive, bounded above and away from zero with bounded first two derivatives for large l. We require $M'(l)\to0$. Use $l=\log(1/|x|)$ and prescribe $\phi(x)=x^2M(l)$ near zero, $\phi(0)=0$.

## Construction

Set $\mathcal L=D\Delta^2+(H\tau/2)\partial_{xx}$. Start with

$$
P=x^2+y^2(1-y)+\frac{H\tau}{24D}(y^2-y^4).
$$

It solves $\mathcal LP=0$, has top value $x^2$, vanishes to second order at the pin and is strictly positive elsewhere except at $(0,1)$ for small H. Its inward derivative there is positive. Its gap Q is positive by continuity at $H=0$.

On the larger x-symmetric square solve $\mathcal Lw=-\delta_0$ with clamped traces by coercivity and continuity of evaluation. Near zero

$$
w=\frac{|p|^2\log(1/|p|)}{8\pi D}+w_\mathrm{reg},\quad p=(x,y).
$$

Indeed the displayed singularity has biharmonic source $-\delta_0/D$ by radial differentiation and the flux of $\log |p|$. Its second derivatives are locally square integrable, so the residual has locally square integrable biharmonic operator and belongs locally to $H^4$ by interior elliptic regularity. It is $C^2$ there. Away from the pin w is smooth.

Add $Fw$ with small fixed $F>0$. Correct the top by extending the even periodic datum

$$
f(x)=-F w(x,1)+\chi(x)x^2(M(l)-1)
$$

on $[-L,L]$, smoothly cutting off the first term beyond that interval before periodization. The even smooth cutoff $\chi$ equals one on $[-r_0,r_0]$ and zero beyond $2r_0$, with derivatives scaled from one fixed cutoff. The second term has bounded weak second derivative uniformly as $r_0\downarrow0$, hence periodic $H^2$ norm $O(\sqrt{r_0})$. Extend each Fourier mode with wave number k by

$$
e^{ikx}\exp\left((y-1)\sqrt{k^2+\sqrt{H\tau/(2D)}|k|}\right).
$$

This solves the homogeneous equation, including the constant mode. Parseval bounds the extension in $H^2$ on the rectangle by a constant times the data norm. Cauchy–Schwarz applied to $\sum(1+|k|)|f_k|$ gives the same bound in $C^1$, and exponential decay gives $C^2$ control away from the top.

Finally add $c_0+c_1 y-(c_0+c_1)y^2$ to cancel the regular value and y derivative at the pin. The x derivative vanishes by parity. Both constants tend to zero with $F+\sqrt{r_0}$. The resulting $g_0$ satisfies

$$
Q_g(g_0,h)=-Fh(0)\quad(h\in H^2_0),\qquad
g_0(p)=\frac{F}{2C}|p|^2\log(1/|p|)+O(|p|^2),\quad C=4\pi D.
$$

Density gives the identity from the interior equation. For small choices the regular Hessian remains positive near zero, the inward derivative remains positive in a fixed top neighborhood and the corrected top value is positive except at its midpoint (take $0\le\chi\le1$). The remaining compact set retains its positive margin. Continuity preserves $Q_g[g_0]>0$.

## Exact boundary obstruction

For $\alpha=1$ the clamped remainder has zero top trace. Thus

$$
z\ge W_*(t)=\max_{|x|\le r_0}(-t x-\phi(x)).
$$

With equality the gap without h is feasible in a fixed top neighborhood for small t by the inward derivative and the positive margin outside the central interval. Away from that neighborhood and the pin, small uniform perturbations preserve positivity.

Put $L_t=\log(1/|t|)$. Scaling $x=-t u$ confines maximizing u to a fixed compact subinterval of $(0,\infty)$ by the two bounds on M and a positive test value. Uniformly there $M(L_t-\log u)=M(L_t)+o(1)$. Maximizing the resulting parabola gives

$$
W_*(t)=t^2/(4M(L_t))+o(t^2).
$$

For $M(l)=1+d(l)/l$ with bounded d and $d'=O(1/l)$ the uniform error inside M is $O(L_t^{-2})$, giving

$$
4W_*(t)=t^2(1-d(L_t)/L_t+O(L_t^{-2})).
$$
