# Stage 82 — Universal certificates below the hard target and their sharp cost

[Stress law](55_MOVING_HARD_COMPARISON.md) · [Polar split](80_POLAR_CERTIFICATES.md) · [Obstruction](81_POLAR_OBSTRUCTION.md) · [Checks](../verification/polar81_82.py)

Use the fixed Stage 80 split at $H$ throughout. Let $z_j(W)=G(W,e_j)$ for **all** modes so that $\|z\|^2=G[W]$. For $\epsilon>0$ define $T(\epsilon)$ as the least common budget $t\ge0$ such that for every negative-space unit direction $u$ there are $p,q,b$ with
$$
u\cdot x(W)\le \langle p,y(W)\rangle+\langle q,z(W)\rangle+b a(W)\quad(W\in K),
\qquad \|p\|^2+\|q\|^2/\epsilon+b^2/t\le1,\quad b\ge0 .
$$
At $t=0$ require $b=0$. No negative directions means zero budget. The added row permits a small error measured by geometric work and includes every neutral mode. It leaves the physical shear and the contact cone unchanged.

**Existence at arbitrary degeneracy.** By the finite intersection and separation argument of Stage 80 applied to $(y,\sqrt\epsilon z,\sqrt t\,a)$, the condition is equivalent to
$$
|x|^2\le\|y\|^2+\epsilon G+t a^2\quad\text{on }K .
$$
Thus the feasible budgets are a closed upper interval and
$$
T(\epsilon)=\min\{n\ge0:H-\lambda_n\le\epsilon\}
=\max\left(0,\sup_{W\in K,\ a>0}\frac{-Q[W]-\epsilon G[W]}{a(W)^2}\right).
$$
They exist for every positive tolerance by hard convergence. A direct quantitative certificate for each direction can also be constructed by projecting the origin onto the **closed** convex hull of the image of the section $u\cdot x=1$ under the displayed three-row map. If the section is empty use zero. Otherwise the projection $d$ has norm at least one by convexity of the image and the budget inequality. The vector $d/\|d\|^2$ supports the image at level one. Its last coordinate is nonnegative. For tests with $u\cdot x=0$ use addition of arbitrary positive multiples to a section element. For negative tests this construction requires care: a supporting vector on the positive section alone need not control a negative right side. Here when the minimum norm exceeds one, use the **minimum-norm** vector from the section as follows. For an image $v$ with $u\cdot x=-c<0$ and positive-section images $d_j\to d$, the vectors $(d_j+\tau v)/(1-c\tau)$ belong to the section image for $0<\tau<1/c$. Taking the limit and differentiating the squared norm at zero gives $\langle d,v\rangle\ge-c\|d\|^2$. The same proof works at equality. This constructs a certificate without assuming that elimination of the kernel gives a closed image.

**Cost at zero tolerance.** Set $B_*=\sqrt{2\pi D_r/3}\,P_*$ as in Stage 55. For all geometries,
$$
\boxed{\lim_{\epsilon\downarrow0}\epsilon^2 T(\epsilon)=B_*^2 .}
$$
For any finite $C\ge0$ there is also the equivalence
$$
\boxed{\epsilon T(\epsilon)\to C\quad\Longleftrightarrow\quad
n(H-\lambda_n)\to C .}
$$
Indeed write $\delta(n)=H-\lambda_n$. For any $p>0$, if $n^p\delta(n)\to D$, compare $\delta$ with $(D\pm\eta)n^{-p}$ for large $n$. Monotonicity then squeezes $\epsilon T(\epsilon)^p$ between $D-\eta$ and $D+\eta$ in the limit, using only the upper bound when $D=0$. Conversely if $\epsilon T(\epsilon)^p\to D$, take $\epsilon=(D\pm2\eta)n^{-p}$ for positive numerators and use $T(\epsilon)\le n$ iff $\delta(n)\le\epsilon$. The assertions follow with $p=1/2$ and $p=1$. Exact saturation is included.

In particular, for the physical family of Stage 81 the budget diverges as $(2\pi D_r/3)P_*^2/\epsilon^2$. The zero-flux case gives $o(\epsilon^{-2})$ without a universal inverse coefficient. Neither this inversion nor the Hilbert projection is a finite closed form for general finite stiffness.
