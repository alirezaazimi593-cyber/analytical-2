# 280 — Two nonzero hard shear reactions at a normal pin

[Plate space](274_TRACE_PLATES.md) · [Gap profile](275_GAP_CONSTRUCTION.md) · [Joint limits](281_JOINT_PHASES.md)

We construct a new support for each profile in 277 and 278. The normal stiffness is n, the axial and transverse shear stiffnesses are $n d_X,n d_Y$ with **any prescribed** $d_X,d_Y>0$. All support and footprint choices are fixed before n varies. Use the same material, domain class, trace variables, gap and membrane supports as in 274. Remove the two finite background spring terms. Write $L=\bar S$ and $D_s=\operatorname{diag}(d_X,d_Y)$. The fully rigid space imposes $L=0$ and $g(0)=0$.

## Making the hard patch inexpensive without turning it off

Take a disk of radius $\rho$ at zero, with a larger concentric disk of radius R strictly interior. On clamped common and membrane remainders let $Q_c$ be the coercive spring-free form at H in 274. Denote by $P_\rho z$ its minimum-energy lift of $L=z$ and by $T_\rho$ its two-by-two energy matrix. The lift exists by the projection theorem. A membrane displacement on sheet one equal to z inside the patch, multiplied in the annulus by $\log(R/r)/\log(R/\rho)$, and zero beyond R has exactly the required mean. Its squared gradient integral is $2\pi |z|^2/\log(R/\rho)$. Thus

$$
0<T_\rho\le \frac{c I}{\log(R/\rho)},\qquad
\|P_\rho\|=O((\log(R/\rho))^{-1/2}).
$$

Strict definiteness follows from boundedness of L at each fixed radius and coercivity. Reflection in x makes the matrix diagonal. This uses the two-dimensional logarithmic capacity estimate directly. No point evaluation of a membrane is taken.

For the free stationary extensions $X^0=x$, $W^0=y^2+c y$ with zero membranes, set

$$
X=X^0-P_\rho(\tau,0),\qquad W=W^0-P_\rho(0,\tau c).
$$

These are the stationary extensions on the hard shear kernel. Indeed the free extensions are stationary on all clamped remainders and each lift is orthogonal to the clamped kernel. Their Q values are the free ones plus the corresponding lift costs. For sufficiently small positive radius $Q_c[X]<0<Q_c[W]$. Both extensions converge strongly to the free fields as radius tends to zero. The hard shear multiplier of an extension Y is defined by $Q_c(Y,B)=-f(Y)^T L B$ on clamped tests B. Orthogonality gives exactly

$$
f(X)=T_\rho(\tau,0)^T,\qquad f(W)=T_\rho(0,\tau c)^T
$$

where the pairs on the right denote column vectors. In particular neither active component vanishes for fixed radius.

## Reconstructing the linked supports

Use the formulas for $\gamma,\delta,\epsilon,\kappa,V_0,V_1,V_2,a,K$ in [274](274_TRACE_PLATES.md) with these hard extensions. Take $\delta>0$ fixed and $\epsilon>0$ uniformly small so $0<a<b$ also in the zero-radius limit. Choose $V_2$ among stationary hard extensions. Every trace still admits one by the lift above and the finite-codimension argument of 274 applies unchanged. Choose K as large as required by the rigid proof. The actual soft support prescribes only the linked traces of 274. On its shear kernel the remainder R in (274.1) must satisfy $LR=0$. All gap remainders remain free. The earlier identity and rigid proof therefore give the same unique rigid ray U, with shear reactions

$$
f_0=\gamma f(X)+\delta f(W),\qquad
f_1=\epsilon(f(W)+\kappa f(X))
$$

for the base and tilt extensions respectively. Both entries of $f_0$ are nonzero. The least normal reaction remains $F/\sqrt{G_0}$ after normalization since the gap bump changes no slip. Here and below $G_0=G[U]$.

Write $J_{ij}=f_i^TD_s^{-1}f_j$ and $J_*=(F^2+J_{00})/G_0$. The coefficient

$$
p=J_*G_{01}-J_{01}
$$

is strictly positive for all sufficiently small fixed radii. Indeed $J_{00},J_{01}\to0$, while $G_0$ tends to a finite positive value and $G_{01}$ has strictly positive limit from the axial term $\gamma\epsilon\kappa G_c[X^0]$. F was chosen positive before the radius. No uniformity over unbounded compliance ratios is required.

This construction uses the linked boundary conditions of 274. Its role is to answer the universal question for simultaneous hardening. The independently supported rectangular plates have a separate treatment in [282](282_END_SUPPORTS.md).
