# Stage 99 — Elimination of supported-end reactions without a regularity hypothesis

[Weighted measure](96_WEIGHTED_PRESSURE.md) · [Free edges](97_FREE_EDGE_CONTACT.md) · [Checks](../verification/end99.py)

## 1. Statement

For the continuous rectangular two-plate problem of Stage 96 the two supported-end slope measures vanish. This holds locally even for an infinite-force hard pin. It does not require a smooth contact boundary, a finite zero set, a spectral gap at the critical stress, or a prescribed positive end slope. In particular at finite normal stiffness or finite hard force (96.2) reduces to the ordinary pressure integral on the strip including its free sides. The integral is weighted by the vanishing test function. Finiteness of the unweighted total pressure at the ends is not assumed.

Keep the original relative lift, $D_r=D_1D_2/(D_1+D_2)$, normal force $n g(s)$ at finite stiffness and axial shear force $k\ell_s$, $k=k_{sX}/(1+M_x k_{sX})$ including its hard limit. The transverse row is released by free relative translation. Both connector observations vanish on variations supported sufficiently near the ends. Their effect on the critical field and stress is retained.

The argument uses a three-dimensional spherical average for a **two-dimensional** reflected plate potential. The auxiliary dimension accounts for a uniform interval average. No assumption of flatness of the unknown contact boundary is made. For context on improvement of flatness see [Aleksanyan](https://doi.org/10.1007/s00526-019-1638-5).

## 2. Reflected representation

Use inward coordinate $x$ and tangent coordinate $y$ at an open supported end. Take nested neighborhoods avoiding the other edges and the connector. Locally the positive relative residual on smooth tests vanishing at $x=0$ is
$$
D_r B(g,h)+\int f h=\int h\,d\mu+\int h_x(0,y)\,d\beta(y),\qquad f\in L^2.
$$
This follows by the Stage 96 argument with weight $x$ and a local cutoff. Integration by parts in the prestress term uses the zero test trace. For infinite hard force the same argument works because these variations preserve the pin. The residual vanishes on a nonnegative smooth localization of the gap, by reversible multiplication of the gap by $1\pm t\chi$. End atoms including corners are excluded by the local logarithmic cutoff of Stage 96.

Multiply the positive sources by a nonnegative smooth cutoff equal to one on a smaller neighborhood. Denote by $\sigma$ the resulting finite measure with interior part $a\,d\mu(a,b)$ and boundary part $d\beta(b)$ at $a=0$, using $(a,b)$ for source coordinates. Reflect $g$ oddly across $x=0$. Its odd extension is locally $H^2$ by zero trace. Testing with the odd difference of a whole-plane test gives the reflected bilaplacian, since the compact full-plane bending form equals the distributional bilaplacian. The interior source acts by the difference of the two test values divided by $a$ against $\sigma$, with limit twice the inward derivative at zero.

For $\Gamma(z)=|z|^2\log|z|/(8\pi)$ define
$$
U(x,y;a,b)=\frac{\Gamma(x-a,y-b)-\Gamma(x+a,y-b)}a
$$
with limit $-2\Gamma_x(x,y-b)$ at zero. This potential is continuous jointly on compact sets by the continuous first derivatives of $\Gamma$. Subtracting its integral leaves an odd function with locally $L^2$ bilaplacian. Consequently on a smaller neighborhood
$$
D_r g=R+\int U\,d\sigma,\qquad R\in W^{4,2}_{\rm loc}\subset C^{2,\alpha}_{\rm loc},\quad 0<\alpha<1 .
$$
Here and below local regularity for $R$ includes the reflected line. In particular $R(x,y)/x=R_x(0,y)+O(x^{1+\alpha})$ uniformly on compact end segments by oddness.

## 3. Spherical monotonicity and the actual slope at charged points

Write $r^2=a^2+(y-b)^2$. Direct integration of the derivative of $s\log s$ gives
$$
\frac{U}{x}=-\frac{1+M(x)}{4\pi},\qquad
M(x)=\frac12\int_{-1}^1\log(r^2+x^2+2ax t)\,dt .
$$
This is the spherical mean on a radius $x$ sphere in $\mathbb R^3$ of $\log(|z-a e_1|^2+(y-b)^2)$. Its Laplacian is
$$
\frac{2|z-ae_1|^2+6(y-b)^2}{(|z-ae_1|^2+(y-b)^2)^2}\ge0 .
$$
Thus $M$ increases from $\log r^2$. The assertion follows also by adding a positive constant inside the logarithm and then decreasing it to zero. For $r\le x$, on the ball of radius $x$ the Laplacian is at least $2/(5x^2)$ in the limit. The spherical mean derivative formula (divergence theorem) integrated from $x/2$ to $x$ gives
$$
M(x)-M(x/2)\ge1/20 .
$$
Indeed at radius $s$ the derivative is at least $2s/(15x^2)$. This estimate includes the boundary source $a=0$.

By monotone convergence with a fixed lower bound for $U/x$ on compact sets the inward slope exists pointwise in extended units:
$$
S(y)=\lim_{x\downarrow0}D_r g(x,y)/x
=R_x(0,y)-\frac1{4\pi}\int(1+\log r^2)\,d\sigma\ \ge0 .
$$
It is lower semicontinuous by Fatou. More precisely $D_r g(x,y)/x$ has joint lower limit at $(0,y_0)$ at least $S(y_0)$, since each kernel has that joint limit, including positive infinity at coincidence. Hence wherever $S(y_0)>0$, even if infinite, the gap dominates $c x$ in a relative neighborhood. Any smooth supported-end test there vanishing on the end can be applied with either sign at small amplitude. This forces $\beta$ to vanish on that neighborhood. Thus $S=0$ on the support of $\beta$.

At any such point nonnegativity and the slope formula now imply
$$
0\le D_r g(x,y)/x\le C x^{1+\alpha}
-\frac1{80\pi}\sigma\{r\le x\}.
$$
In particular $\beta([y-x,y+x])\le C' x^{1+\alpha}$ locally uniformly at its support. Cover a compact segment by $O(1/x)$ intervals of length $x$, choosing a support point in each charged interval. Its mass is $O(x^\alpha)$ in total, so it is zero. Exhaust the open ends and use corner nonatomicity. This proves the assertion.

## 4. A quantitative end expansion

There is more information even at end points with positive slope. At an interior contact $(a,b)$ near the end, compare the nonnegative quotient at $(2a,b)$ to its zero value at $(a,b)$. The same mean increment estimate gives
$$
\sigma\{(a',b'):(a')^2+(b'-b)^2\le4a^2\}\le C a^{1+\alpha}.
$$
All constants are uniform on compact subsegments. For a boundary-centered half disk of radius $t$, divide its interior into layers $h\le a\le(3/2)h$ with $h=t(2/3)^j$, $j\ge1$. Divide each layer into tangential intervals of length at most $h$. In each charged box choose an ordinary contact in that box by pressure support. The whole box lies in the preceding source disk because $(3h/2)^2+h^2<4h^2$. The layer costs at most $C(t/h+1)h^{1+\alpha}$. Summing, and using absence of boundary measure, gives
$$
\boxed{\sigma(B_t(0,y))\le C_\alpha t^{1+\alpha}.}
$$
This bound makes the slope finite and continuous by uniform logarithmic integrability. For $r\le2x$ the mean increment above its zero-radius value is bounded by $C+2\log(2x/r)$, whose integral is $O(x^{1+\alpha})$ by dyadic subdivision. For $r>2x$ the linear term in the spherical Taylor expansion averages to zero and the increment is at most $C x^2/r^2$. Dyadic shells give the same order since $\alpha<1$. Therefore uniformly on compact open end segments,
$$
\boxed{D_r g(x,y)=x S(y)+O_\alpha(x^{2+\alpha}) .}
$$
Also $S\in C^{1,\alpha}$ locally: the derivative of the logarithmic kernel is bounded by $2/r$, integrable uniformly by the mass bound. Truncate smoothly at radius $\epsilon$ and pass uniformly in the derivative, with error $O(\epsilon^\alpha)$. For two centers distance $h$ apart use $O(h^\alpha)$ on the near disks and the derivative difference bound $Ch/r^2$ outside radius $2h$ about the first center. Summing the shells gives $O(h^\alpha)$.

These are boundary expansions, not a uniform interior Hessian estimate or a corner expansion. They do not determine the unknown slope or interior pressure. They remove the end regularity hypothesis for reaction elimination in Stage 97, but end slope **constraints** may still matter for feasible perturbations.
