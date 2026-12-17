# Stage 113 — A certified contact sector and reaction interval without solving the free boundary

[Circle balance](108_RELEASE_SHAPE.md) · [Primal](110_EXTERIOR_POLYNOMIAL.md) · [Dual](111_TEN_PAIR_BOUND.md) · [Rational checks](../verification/disk112.py)

## 1. Energy error and anchor

Use the true even optimizer $w_*$, total gap $U_*=S+w_*$, and the explicit Stage 110 trial $w_T$, $U_T=S+w_T$. Set
$$
\delta=0.788735528675-0.782994211125.
$$
Apply optimality to $(1-t)w_*+t w_T$ and expand the quadratic objective. Dividing by $t>0$ and taking $t\downarrow0$ gives
$$
\|D^2(w_*-w_T)\|_2^2\le C_{\rm disk}-J(w_T)<\delta<0.076^2 .
$$
There is a separate bound on the otherwise uncontrolled affine part. In Stage 98 retain the unused budget rather than dropping it. For the upper expression $B$ of Stage 111 and its slack $b=m-2\sum x_i t_i>0.124$, (77.3) and the completed square imply
$$
C_{\rm disk}+2b\,U_*(1,0)\le B .
$$
Indeed $U_{\rm ray}(1,0)=0$ and each paired test subtracts $2x_i U_*(1,0)$ before multiplication by $2t_i$. Thus $0\le U_*(1,0)<0.024$. The trial has $U_T(1,0)=0.00061316$ from its integer table.

## 2. Circle contact is confined to a narrow forward sector

Write $z=(x,y)=(\cos\theta,\sin\theta)$ and $s=|\sin(\theta/2)|$. For even pinned fields the observation $M_z(v)=v(z)-xv(1,0)$ is represented by paired half weights at $(x,\pm y)$ and weights $-x,-(1-x)$ at the anchor and origin. This annihilates all affine functions on the full space. The Stage 98 Gram identity gives
$$
\|M_z\|_*^2=\tfrac12\Gamma(2|y|)-2x\Gamma(2s)
$$
where $\Gamma(r)=r^2\log r/(8\pi)$ and $\Gamma(0)=0$. Distances from the origin to every other node are one. Therefore
$$
U_*(z)\ge U_T(z)+x[U_*(1,0)-U_T(1,0)]-0.076\|M_z\|_* .
$$
The following bounds suffice.

| Range | Upper bound on norm | Strict lower bound on trial gap | Maximum anchor loss |
|---|---:|---:|---:|
| $0.28\le s\le0.32$ | 0.155 | 0.013 | 0.00061316 |
| $s\ge0.32,\ x\ge0$ | 0.27 | 0.022 | 0.00061316 |
| $x<0$ | 0.54 | 0.3 | 0.024 |

For the first two norm estimates use $\Gamma\ge-1/(16\pi\mathrm e)$ and respectively $2|y|\le1.28$ or $2|y|\le2$. For the last use $\max_{[0,2]}|\Gamma|=\Gamma(2)$. The trial column uses the integer table at $u=1$ and univariate Bernstein positivity on $[0.28,1],[0.32,1],[0.7,1]$ respectively. All three rows give strictly positive true gap. Thus
$$
\boxed{U_*(1,\theta)=0\ \Longrightarrow\
|\theta|<2\arcsin(7/25),\qquad -\pi\le\theta\le\pi,}
$$
where $U_*(1,\theta)$ here uses polar coordinates. Stage 108 ensures positive nonatomic mass in this sector on the circle. No connectedness or positive arclength is asserted. For example, the shape derivative under any smooth velocity vanishing in this sector on the circle is zero. For translation of the release circle along the ray while keeping the pin fixed (velocity equal to $e_1$ near the circle and zero near the pin), the derivative divided by $C_{\rm disk}$ lies strictly between $527/625$ and one, by (108.1), $x=1-2s^2$ and nonatomicity.

## 3. Total pressure and center force

Take the Stage 75 pinned Green test $B_0=1-r^2+2r^2\log r$ on the disk, extended by zero. Its value at the pin is one, its clamped traces vanish, and $\|\Delta B_0\|_2^2=16\pi$ by the interior source $16\pi\delta_0$. Testing the difference of the two gap equations against $B_0$ measures only the difference in pin loads because all exterior pressure does zero work and both boundary traces of the test vanish. The trial's interior load is $-F_T\delta_0$, where
$$
F_T=16/3-8\pi(b_0-2a_0),\quad a_0=0.05309328,\quad b_0=0.06751452 .
$$
This follows from the clamped field's term $-f_0B_0/4$ and the correction's $r^2\log r$ coefficient in Stage 110. Consequently
$$
|F-F_T|\le\sqrt{16\pi\delta}<0.538,\qquad
\boxed{5.767<F=\mu(\mathbb R^2)<6.844 .}
$$
These are dimensionless cell forces. They are not the physical finite normal force $n g(s)$ or the shear force $k\ell_s$. The sector describes the auxiliary release circle and does not prescribe an angular contact sector on the original rectangular plates.
