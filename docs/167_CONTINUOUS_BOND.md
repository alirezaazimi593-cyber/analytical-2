# Stage 167 — What a continuous bond means and why every finite array falls short

[Model and two bolts](166_TWO_TO_MANY.md) · [Minimum count](168_MINIMUM_COUNT.md) · [Dense limit](169_DENSE_LIMIT.md)

## 1. Perfect bonding under the actual end constraints

Use the full-area kinematic benchmark $g=0$, $S=0$ almost everywhere, with the original independent axial hinge traces, common material and prescribed common compressive stress. A continuous elastic layer of specified finite stiffness per area is a different target treated in Stage 169. Write $T=t_1+t_2$, $D_T=ET^3/[12(1-\nu^2)]$. Perfect bonding forces
$$
w_1=w_2=w,\quad \mathbf u_1-\mathbf u_2=-T\nabla w/2,\qquad
w(0,Y)=w(L,Y)=w_X(0,Y)=0 .
$$
The last slope trace is essential: the difference of axial displacements has zero trace at the hinge. Thus simply substituting total thickness into the original simply supported single sheet changes the problem.

Split the membrane fields into their thickness-weighted mean and their difference. The two weights in the squared membrane work are $T$ and $t_1t_2/T$. The mean can be zero and the exact relative lift is
$$
\mathbf u_1=-t_2\nabla w/2,\qquad \mathbf u_2=t_1\nabla w/2
$$
up to a common translation. Since $t_1^3+t_2^3+3t_1t_2T=T^3$, the stress is
$$
\boxed{\lambda_B=\min_{w\ne0}\frac{D_T B[w]}{T\int w_X^2},\qquad
w\in H^2,\quad w|_{X=0,L}=w_X|_{X=0}=0.} \tag{167.1}
$$
The symbol $\lambda_B$ on this multi-bolt track denotes the bonded benchmark. Both longitudinal sides are natural. The minimum is attained by coercivity and compactness. One convergent analytical evaluation minimizes over $w=X^2(L-X)p(X,Y)$ of increasing tensor polynomial degree. For density, extend across the free sides by an $H^2$ extension acting in $Y$. Extend by zero at the clamped end, translate the clamped portion a small distance to the right using a partition in $X$, and use odd extension at the simply supported end. Smoothing on a smaller scale preserves the zero neighborhood and end trace. Divide those smooth fields by the displayed factor and approximate the quotient in $C^2$ by polynomials. Finite values are the least generalized eigenvalues of polynomial moment matrices. A lower certificate uses [Stage 31](31_STRAIN_CERTIFICATES.md) with a single bending sheet of thickness $T$, omitting contact and membrane, and imposing increasingly many polynomial moments of $p(0,Y)=0$ with $p=w_X$ from its $P_X f$ kernel. Testing all moments imposes exactly that trace in the compatible limit.

## 2. A uniform quantitative obstruction

Choose any minimizer of (167.1) normalized by $T\int w_X^2=1$. Its bonded lift is feasible for all arrays, so $\lambda(P)\le\lambda_B$. Inside the plate
$$
D_T\Delta^2 w+\lambda_B T w_{XX}=0 .
$$
In particular $w$ is real analytic there by constant-coefficient elliptic regularity. On **every** nonempty open subrectangle some component of $\nabla\Delta w$ is nonzero somewhere. Otherwise analytic continuation makes $\Delta w$ constant throughout, the equation gives $w_{XX}=0$, and the two end traces force $w=0$.

Consequently there is a closed square $Q$ of side $a>0$ inside the rectangle, an index $i=X$ or $Y$ and $q>0$ such that $\partial_i\Delta w$ has constant sign and magnitude at least $q$ on $Q$. They may be chosen inside any specified open strip. These data depend only on the continuous benchmark. For an analytical choice enumerate rational interior squares in normalized coordinates (or physical units), components, signs and positive rational $q$. Require the signed derivative to dominate $q$ on a dense set inside the square by continuity. The derivative can be taken by interior difference quotients of the exact minimizing field. At ties an individual field can be selected by maximizing successive linear functionals on the compact normalized eigensphere, or by projecting the first nonorthogonal polynomial onto that eigenspace.

Vary just the first membrane displacement by $\eta e_i$ supported in $Q$. Subtract a common transverse constant if necessary for the gauge. The polarized membrane work against the bonded field is
$$
m_1(\mathbf u_1,\eta e_i)=c_0\int_Q\eta\,\partial_i\Delta w,\qquad
c_0=\frac{Et_1t_2}{2(1-\nu^2)}.
$$
This follows by integration by parts of $(1-\nu)D^2w+\nu\Delta w\,I$. The squared cost is bounded by $c_1\int|\nabla\eta|^2$ with $c_1=Et_1/(1-\nu^2)$.

Divide $Q$ into $m^2$ equal squares. For each retained square use $\eta$ equal to the product of the two rescaled unit-interval tents $\min(u,1-u)$, extended by zero. For side $h=a/m$ one has
$$
\int\eta=h^2/16,\qquad \int|\nabla\eta|^2=1/6.
$$
**Unobserved squares.** In a strip disjoint from every footprint, take one square ($m=1$). The energy decrease after optimizing its scalar amplitude is at least
$$
\boxed{\Delta_Q=\frac{3c_0^2q^2a^4}{128c_1}>0,\qquad
\lambda(P)\le\lambda_B-\Delta_Q.} \tag{167.2}
$$
No normal or shear reading changes. A fixed positive gap between the footprint edges and any physical edge therefore prevents arbitrarily close stress agreement even if separation tends to zero.

**Any finite number of rectangular footprints.** A constant patch weight on a square still observes the integral of a positive tent. Use a membrane variation of zero integral to leave such a patch unchanged. Some component $\partial_j\partial_i\Delta w$ is nonzero on an interior square. Indeed if the Hessian of $\Delta w$ vanished on an open set, then $\Delta^2w=0$ there and the same equation and continuation give a contradiction. Choose $Q,a,q$ anew for this derivative. Within a cell of side $h$ use two identical tents of side $h/2$ placed side by side along direction $j$ with opposite signs and equal transverse location. Their total integral is zero, their total gradient work is $1/3$, and pairing with $\partial_i\Delta w$ has magnitude at least $qh^3/128$ by translation through $h/2$.

Each of the $4N$ axis-aligned footprint edges meets interiors of at most $m$ cells. With $m=8N$ for $N\ge1$, at least $m^2/2$ cells have no edge through their interior. Each patch indicator is constant almost everywhere in each such cell. Hence these signed variations have zero observation for **every** patch, even with overlap or hard shear. Their supports have disjoint interiors, so the optimized decreases add. This proves
$$
\boxed{\lambda(P)\le\lambda_B-\frac{K_Q}{(8N)^4}<\lambda_B,\qquad
K_Q=\frac{3c_0^2q^2a^6}{32768c_1}.} \tag{167.3}
$$
The exponent is a guaranteed obstruction, with no optimal-rate claim. The argument keeps the bonded transverse displacement, hence zero gap and all normal constraints, and varies only admissible membrane fields. For no transverse rows one may reset the individual transverse means without changing active work. Exact equality with a perfect full-area bond is impossible at every finite count under the model.

## 3. Necessary count bounds before placement

Let the target stress be $\tau>0$. For $\tau<\lambda_B$, (167.3) requires
$$
N\ge\left\lceil\frac18\left(\frac{K_Q}{\lambda_B-\tau}\right)^{1/4}\right\rceil
$$
for positive counts. There are also elementary bounds independent of a bonded eigenfield.

* Take common bending fields in the span of $\sin(j\pi X/L)$, $1\le j\le N_X+1$, constant across the width, with zero membranes. Here $N_X$ counts active axial shear rows. There is a nonzero combination annihilating all those rows. Thus
$$
\lambda(P)\le\frac{D_1+D_2}{T}\left(\frac{(N_X+1)\pi}{L}\right)^2,\qquad
N_X\ge\left\lceil\frac{L}{\pi}\sqrt{\frac{T\tau}{D_1+D_2}}\right\rceil-1 .
$$
More generally count all scalar common-sheet eigenvalues strictly below $\tau$ using bending $D_1+D_2$ and thickness weight $T$ with the original end traces. Their number cannot exceed $N_X+\max(0,N_Y-1)$ by the same kernel argument with relative transverse translation. $N_Y$ counts active transverse rows.
* Project all footprints onto $X$. A free interval has length at least $(L-2Nh_x)_+/(N+1)$ for common half-width $h_x$. In any open free interval of length $d$, take the thinner sheet alone with oriented gap $\sin^2(\pi(X-X_0)/d)$ and extend by zero. This is an $H^2$ trial; its Rayleigh value is $4\pi^2D_{\rm thin}/(t_{\rm thin}d^2)$. Thus with $d_\tau=2\pi\sqrt{D_{\rm thin}/(t_{\rm thin}\tau)}$ one needs
$$
N\ge\max(0,\lceil(L-d_\tau)/(2h_x+d_\tau)\rceil).
$$
At an uncovered end interval the sharper hinged–clamped constant in [Stage 88](88_HINGED_CLAMPED_CEILING.md) applies. The same bound there uses the root in $(\pi,3\pi/2)$ of $\tan z=z$.

These necessary tests cannot certify that the remaining counts meet the target. Stage 168 gives the exact test including spacing and clearance.
