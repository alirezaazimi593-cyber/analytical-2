# Stage 171 — A coupled normal and shear lower bound on the bolt count

[Array model](166_TWO_TO_MANY.md) · [Other necessary tests](167_CONTINUOUS_BOND.md) · [Exact minimum](168_MINIMUM_COUNT.md) · [Sufficient count](170_PAIR_CERTIFICATE.md)

## 1. A two-coordinate field test with arbitrary normal and shear stiffness

Take a target stress $\tau>0$. Use identical bolts of finite positive normal stiffness $n$ and axial stiffness $k_X$ with any transverse stiffness and the common footprints of Stage 168. Both transverse and axial shear remain in the full solution. Here the transverse reading is zero on a specific family of admissible trials, so the screen applies even with a hard transverse row.

Set $q=\pi/L$, $J=Lb/2$, $T=t_1+t_2$, $t_r=t_1t_2/T$, $\sigma=\sin(qh_x)/(qh_x)$ and
$$
w_1=(a+t_2 c/T)\sin(qX),\quad
w_2=(a-t_1 c/T)\sin(qX),\qquad \mathbf u_1=\mathbf u_2=0 .
$$
Then $g=c\sin(qX)$. Simultaneously reversing $(a,c)$ makes $c\ge0$ without changing any quadratic work. Thus positivity on this cone is exactly positivity of a two-by-two matrix. The bolt readings are $c\sin(qx_j)$ and $aTq\sigma\cos(qx_j)/2$ in normal and axial directions. The shared coordinate $x_j$ is essential.

Define
$$
\begin{aligned}
A&=J\{\tau q^2T-q^4(D_1+D_2)\},\\
B&=J\{\tau q^2t_r-q^4(D_1t_2^2+D_2t_1^2)/T^2\},\\
C&=Jq^4(D_1t_2-D_2t_1)/T,\qquad
K=k_X(Tq\sigma/2)^2,\\
x&=\sum_j\cos^2(qx_j),\qquad y=\sum_j\sin^2(qx_j)=N-x.
\end{aligned}
$$
A necessary condition for $\lambda(P)\ge\tau$ is
$$
\boxed{\begin{pmatrix}Kx-A&C\\ C&ny-B\end{pmatrix}\succeq0.} \tag{171.1}
$$
Indeed $G=Jq^2(Ta^2+t_r c^2)$ and direct expansion of $A_P-\tau G$ on these fields gives the matrix. Using independent maxima for normal and shear would spend the same bolt twice.

## 2. Closed lower bound

Put $a_0=A/K$, $b_0=B/n$, $d=|C|/\sqrt{Kn}$, $u_0=\max(0,-a_0)$ and $v_0=\max(0,-b_0)$. If $u_0v_0\ge d^2$, take $(u_*,v_*)=(u_0,v_0)$. Otherwise $d>0$ and take
$$
u_*=\min\{\max(d,u_0),d^2/v_0\},\qquad v_*=d^2/u_*,
$$
using $+\infty$ for the upper end if $v_0=0$. Then
$$
\boxed{N\ge N_{\rm mix}=
\left\lceil a_0+b_0+u_*+v_*\right\rceil.} \tag{171.2}
$$
To see this write $u=x-a_0,\ v=y-b_0$. The exact relaxed constraints are $u\ge u_0$, $v\ge v_0$, $uv\ge d^2$. Minimize $u+v$ on the hyperbola by clipping its unconstrained minimizer $d$ to the admissible interval. If the lower corner is feasible it already minimizes the sum. In particular for $A,B\ge0$ the answer simplifies to
$$
N_{\rm mix}=\left\lceil\frac A K+\frac B n+\frac{2|C|}{\sqrt{Kn}}\right\rceil .
$$
The last contribution is zero at equal thickness and positive for unequal thicknesses. This is a lower bound on the physical minimum; it is the exact smallest integer passing the screen with freely allocatable nonnegative shares summing to $N$.

## 3. Two bolts, edges and spacing

For any proposed count, in particular $N=2$, let $M=N-a_0-b_0$. If $M<2d$ reject it. Otherwise form the interval
$$
I_N=\left[a_0+\max\{u_0,(M-\sqrt{M^2-4d^2})/2\},\
a_0+\min\{M-v_0,(M+\sqrt{M^2-4d^2})/2\}\right].
$$
Negative width means failure. This follows by substituting $v=M-u$. The axial share $x$ must lie in $I_N$. With $c(X)=\cos^2(qX)$ on $[e_L,L-e_R]$, intersect it with $[N\min c,N\max c]$. The extrema use the endpoints and $L/2$ if present.

For two bolts under the basic Euclidean spacing, write $H=b-e_B-e_T$. After ordering $x_1\le x_2$, the projected spacing condition is exactly
$$
x_2-x_1\ge s=\sqrt{\max(0,p^2-H^2)}
$$
since opposite transverse extremes attain the greatest possible transverse distance. If feasible the ordered axial triangle is connected. Thus the **exact** achievable share interval for this screen is the range of $c(x_1)+c(x_2)$ on it. Evaluate its extrema at the vertices, interior stationary points and boundary stationary points. On a fixed-coordinate edge use the possible midpoint of the free coordinate. On $x_2=x_1+s$ use
$$
c(X)+c(X+s)=1+\cos(qs)\cos(2qX+qs),
$$
so include the stationary values $2qX+qs\in\pi\mathbb Z$ in range, or the constant if $\cos(qs)=0$. Degenerate segments and points use the same endpoint rule. Disjointness from $I_2$ proves two bolts impossible. Intersection proves feasibility of the two-field test only.

For larger counts, one additional spacing bound uses a partition of the allowed axial interval into strips of widths $w_i<p$. Two centers in strip $i$ differ transversely by at least $\sqrt{p^2-w_i^2}$, hence at most $1+\lfloor H/\sqrt{p^2-w_i^2}\rfloor$ fit there. Use disjoint half-open strips including the final endpoint. Bound the share above by filling these capacities in decreasing order of the strip maxima of $c$, and below by filling in increasing order of its minima. This gives a necessary interval without assuming straight rows. Extra geometric exclusions can only reduce the attainable shares.

## 4. Endpoints and a count bracket

For zero stiffness use (171.1) directly without divisions. If some rows are hard, impose the corresponding linear zero readings on $(a,c)$ before testing the matrix of the remaining finite terms. For unlike finite bolts replace $Kx,ny$ in (171.1) by the appropriate weighted sums with each patch's own sinc. Equation (171.2) is stated for the identical positive finite case.

Combine the maximum of all applicable lower bounds, including the chosen starting count, with the packing cap. Discard infeasible counts and apply the spacing screens. A successful Stage 170 construction supplies an upper count; absent that, retain the full packing range. On the remaining counts use (168.3) in increasing order. No inference of success is based solely on a necessary inequality.
