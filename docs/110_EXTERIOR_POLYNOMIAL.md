# Stage 110 — Exact polynomial certificate on the whole exterior of the release disk

[Physical law](71_DISK_LAW.md) · [Clamped field](75_CLAMPED_DISK_CONSTANT.md) · [Earlier lower bound](95_TWO_ANGLE_DISK.md) · [Integer certificate and coefficients](../verification/disk110.py)

## 1. Result

For the unrestricted two-dimensional cell,
$$
\boxed{C_{\rm disk}>0.782994211125.}
$$
This bound uses an explicit feasible two-dimensional field, including off the ray and out to infinity. The coefficients were sought numerically and rounded with a feasibility correction. The proof uses the fixed integer table and exact arithmetic independently of that search. Neither the number of angular modes nor the contact geometry is a restriction on the true optimum.

Use the Stage 71 slit $S=r^{3/2}|\sin(\theta/2)|^3$, pin $w(0)=0$, exterior obstacle $S+w\ge0$ on $r\ge1$, and objective
$$
J(w)=-3\int_0^\infty w(t,0)t^{-3/2}dt-\|\Delta w\|_2^2 .
$$
Let $w=w_{\rm cl}+v$, with the elementary Stage 75 clamped solution extended by zero. The following construction eliminates all interior degrees of freedom of the correction at prescribed matched traces.

## 2. Field from a rectangular array

Take the integers in DATA of the linked certificate divided by $10^8$ as $c_{mj}$, with rows $m=0,\ldots,8$ and columns $j=1,\ldots,10$. Put $p_j=1-j/2$, $a_m=\sum_j c_{mj}$ and $b_m=\sum_j p_j c_{mj}$. Define $v=\sum_m v_m(r)\cos(m\theta)$ by
$$
v_m(r)=\sum_j c_{mj}r^{p_j}\quad(r\ge1),
$$
$$
v_0(r)=r^2[a_0+(b_0-2a_0)\log r],\qquad
v_m(r)=a_m r^m+\tfrac12(b_m-ma_m)(r^{m+2}-r^m)\quad(m\ge1,\ 0<r<1).
$$
The interior constant mode formula applies for $0<r<1$ as well. The traces and radial derivatives match. At the pin take zero. The inner powers are smooth harmonics or their multiples by $r^2$, apart from the allowed logarithmic fundamental solution. Exterior exponents are below one, giving square-integrable Hessian. The first column sums to zero, canceling the borderline positive-ray trace at infinity. Distributionally inside the disk $\Delta^2v$ is a multiple of the center delta. Thus $\int\Delta v\Delta w_{\rm cl}=0$. The inner correction minimizes the bending cost at its two traces and pin value by the same orthogonality against all clamped pinned differences.

## 3. Global sign verification

Take $u=r^{-1/2}$ and $s=|\sin(\theta/2)|$. Divide the exterior total gap by $r^{3/2}$. The resulting polynomial is
$$
P(u,s)=s^3+\sum_{m,j}c_{mj}u^{j+1}T_m(1-2s^2),
\qquad 0\le u,s\le1,
$$
where $T_m$ are Chebyshev polynomials. To verify the sign on the closed square the script converts both variables to Bernstein coefficients of degrees 11 and 16. In one variable the power coefficients $v_i$ give Bernstein coefficients $\sum_{i\le k}v_i {k\choose i}/{n\choose i}$. The implementation multiplies by a common positive denominator. Midpoint de Casteljau subdivision uses only integer sums and positive powers of two to give a common scale on each child. Split alternating coordinates until all coefficients on each box are nonnegative. The exact table gives 39 leaves and maximum depth 14. The nonnegative basis and the complete binary subdivision prove the required sign everywhere.

## 4. Finite evaluation

Let $W$ denote the weighted integral of $v$ on the ray. Integrating the powers yields
$$
W=\tfrac23 a_0-\tfrac49(b_0-2a_0)
+\sum_{m\ge1}\left[\frac{a_m}{m-1/2}
+\frac{b_m-ma_m}{2}\left(\frac1{m+3/2}-\frac1{m-1/2}\right)\right]
+\sum_{m=0}^8\sum_{j=2}^{10}\frac{c_{mj}}{1/2-p_j}.
$$
The last sum includes all rows and columns 2 through 10. The cost $D=\|\Delta v\|_2^2/\pi$ is
$$
4[b_0^2+(b_0-2a_0)^2]+\sum_{m\ge1}2(m+1)(b_m-ma_m)^2
+\sum_{m,i,j}(1+\mathbf1_{m=0})c_{mi}c_{mj}
\frac{(p_i^2-m^2)(p_j^2-m^2)}{2-p_i-p_j}.
$$
Indeed the exterior radial Laplacian multiplier is $p_j^2-m^2$, and the interior positive harmonics contribute only through the $r^{m+2}$ terms. Hence
$$
J(w)=9\pi/16-34/(9\pi)-3W-\pi D .
$$
The two corrections $W,D$ are rational. Alternating bounds for Machin's formula enclose this value strictly between $0.782994211125$ and $0.782994211126$. This is a lower witness for the true cell. The next stage supplies an independent upper certificate.
