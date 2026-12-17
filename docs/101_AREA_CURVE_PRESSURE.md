# Stage 101 — Area and curve pressure on the continuous obstacle

[Local equilibrium](25_FORCE_SIGNS_AND_CONTACT.md) · [Global measure](96_WEIGHTED_PRESSURE.md) · [Checks](../verification/contact101_102.py)

## 1. Interior balance with both connector observations

Use $g=w_1-w_2$, $D_C=D_1+D_2$, $D_r=D_1D_2/D_C$, $v=(D_1w_1+D_2w_2)/D_C$ and the actual critical stress $\lambda$. Set
$$
m=(t_1D_2-t_2D_1)/D_C,\qquad
c=\lambda(t_1D_2^2+t_2D_1^2)/D_C^2,\qquad f=\lambda m v_{XX}.
$$
The axial force is $F_X=k\ell_s$, $k=k_{sX}/(1+M_x k_{sX})$ with hard limit $1/M_x$. The transverse row is released by free relative translation. For the rectangular footprint $A_s$ put $J=mF_X/(2|A_s|)$, and let $\ell_R,\ell_L$ be length measures on its right and left vertical sides. The relative test of Stage 25 gives
$$
D_r\Delta^2 g+c g_{XX}+f=\mu-N\delta_s-J(\ell_R-\ell_L). \tag{101.1}
$$
Here $N=n g(s)$ or the finite hard reaction. For infinite hard reaction use only the punctured equation. All conclusions below are interior, and local away from an infinite-force pin. No boundary pressure is folded into the area density.

## 2. Arbitrary measurable contact, including sets with empty interior

Write $Z=\{g=0\}$. The full Lebesgue density is
$$
\boxed{\frac{d\mu_{\rm ac}}{dX\,dY}=\mathbf1_Z\,\lambda m v_{XX}.} \tag{101.2}
$$
Indeed $g\in H^2$ implies its gradient and Hessian vanish almost everywhere on $Z$ by Sobolev locality applied twice. Put $u=\Delta g\in L^2_{\rm loc}$. Its distributional Laplacian is locally a signed measure by (101.1). The level-set theorem of [Ambrosio, Ponce and Rodiac, Critical weak-Lp differentiability of singular integrals](https://dial.uclouvain.be/pr/boreal/object/boreal%3A216700/datastream/PDF_01/view) gives $(\Delta u)_{\rm ac}=0$ almost everywhere on $\{u=0\}$, hence on $Z$ up to area-null sets. The connector point and side terms are singular. Off $Z$ pressure vanishes. This proves (101.2) without differentiating an unknown interface.

In particular contact has zero area wherever $f<0$, and equal thickness gives zero area **pressure** even when the geometric contact has positive area. On an open contact set the stronger distributional equality $\mu=f\,dX\,dY+J(\ell_R-\ell_L)$ holds away from the pin, with no other singular pressure there. On a connected open contact component avoiding the sides and pin, the common displacement satisfies $D_C\Delta^2 v+\lambda(t_1+t_2)v_{XX}=0$. Hence $f$ is analytic and nonnegative there, either identically zero or positive almost everywhere.

## 3. Five gap observations for line density

Take any embedded $C^1$ arc $C$ in the interior, away from the pin. At a point $z$ with unit normal $e$ define
$$
L_h g=g(z+2he)-4g(z+he)+6g(z)-4g(z-he)+g(z-2he).
$$
For length-almost every point of the arc, even with other nearby pressure components,
$$
\boxed{\frac{d(\mu|_C)_{\rm ac}}{d\mathcal H^1|_C}(z)
=\frac{3D_r}{2}\lim_{h\downarrow0}\frac{L_h g}{h^3}
+J(\mathbf1_R(z)-\mathbf1_L(z)).} \tag{101.3}
$$
Here absolute continuity is relative to arclength, and $R,L$ denote the actual segments. The formula applies arc by arc to a countable union, counting overlaps once. The limit is a local recovery rule, not a finite evaluation at nonzero spacing.

**Proof.** Localize the signed right side of $D_r\Delta^2g=\nu$ in (101.1), including the two volume terms with reversed signs. On a smaller neighborhood $D_r g=\Gamma*\nu+$ a smooth biharmonic remainder, with $\Gamma(x)=|x|^2\log|x|/(8\pi)$. At length-almost every point, measure differentiation relative to the arc gives $\nu(B_r(z))$ with linear growth in total variation and
$$
h^{-1}\nu(z+h\,\cdot)\rightharpoonup q\,\mathcal H^1|_{e^\perp}
$$
locally, where $q$ is the signed length density. Indeed the singular remainder has absolute mass $o(r)$ there, and for the density part use arclength parametrization and one-dimensional differentiation. The area terms have zero length density. Segment overlaps have density one at almost every common point by differentiation.

Scaling the fourth difference cancels the quadratic $\log h$ term. Its unit kernel $K_e(\xi)=\sum_{j=-2}^2 b_j\Gamma(je-\xi)$ with weights $(1,-4,6,-4,1)$ is continuous and $O(|\xi|^{-2})$ outside radius four by Taylor expansion. Thus $D_r L_h g/h^3$ pairs this kernel with the displayed scaled measure up to $O(h)$. On dyadic shells beyond radius $M$ the bound on mass gives a summed error $O(1/M)$, and sources at fixed positive distance give $O(h)$. The tangent limit therefore applies to the whole kernel.

Its integral on the tangent line is $2/3$. In fact for the normal variable $x$ and tangent variable $t$,
$$
\Gamma_{xxx}(x,t)=\frac{x(x^2+3t^2)}{4\pi(x^2+t^2)^2},\qquad
\int_{\mathbb R}\Gamma_{xxx}(x,t)\,dt=\tfrac12\operatorname{sign}x.
$$
This third derivative is locally integrable in the plane and has integrable tails uniformly for bounded $x$. Subtract the Taylor polynomial through order two at $x=0$ for each $t\ne0$, then integrate the third-order remainder by Fubini. The result is $|x|^3/12$. The polynomial cancels in the stencil and $L_1(|x|^3/12)=2/3$. This proves (101.3).

Where $g$ is piecewise $C^3$ up to the two sides with matching derivatives through order two, the limit gives the finite formula $D_r[\partial_e^3g]+J(\mathbf1_R-\mathbf1_L)$ for the density, where the jump is the plus trace minus the minus trace in a common normal coordinate. This follows directly by Taylor expansion. No such trace regularity is presumed in (101.3).

The area and line laws do not exclude a residual measure singular to area and to every smooth arc, or singular relative to length on an arc. Nor do they supply the unknown gap, stress or free boundary.
