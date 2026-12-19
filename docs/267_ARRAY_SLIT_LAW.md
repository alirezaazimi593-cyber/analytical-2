# 267 — The leading law for simultaneous singular and regular fasteners

[Local observables](266_LOCAL_FLUX.md) · [One-pin comparison](55_MOVING_HARD_COMPARISON.md) · [Full-plane cell](11_EXACT_SLIT_CELL_AND_RELEASE.md) · [Shear elimination](226_SHEAR_INVERSE.md)

## 1. Independent rates and tied modes

Use Stage 266. Write $\eta_i$ for individual normal compliances, and $\sigma_j$ for the individual compliances of the released axial and transverse shear rows. Zero compliance imposes rigidity. Let $f_j(U)$ be the signed shear reaction given by membrane lifts of Stage 226. For
$$
 \epsilon=\max\{\max_i\sqrt{\eta_i},\ \max_j\sigma_j\}
$$
use fixed numerical units, or nondimensionalize first. Omit empty maxima. Then as $\epsilon\downarrow0$,
$$
 \boxed{H-\lambda(\eta,\sigma)=
 \max_{U\in E}\left[\sum_i B_i(U)\sqrt{\eta_i}
                  +\sum_j f_j(U)^2\sigma_j\right]+o(\epsilon).} \tag{267.1}
$$
No finite normal support, isolated mode, gap curvature, sign of a higher variation or prescribed contact topology is needed. The square-root terms use only singular points. When the displayed maximum is little-oh of $\epsilon$, this is an absolute estimate and does **not** identify the next term. For instance with all stiffnesses proportional to t, finite normal and shear contributions of order $1/t$ lie below the resolution of (267.1).

At a sequence with $\sqrt{\eta_i}/\epsilon\to b_i$ and $\sigma_j/\epsilon\to d_j$, every normalized minimizing field accumulates only at modes maximizing the corresponding sum with weights b and d. Along a subsequence converging to U and for every $b_i>0$,
$$
 \eta_i^{-3/4}g(s_i)\to\sqrt{B_i(U)/2},\qquad
 \eta_i^{1/4}F_{N,i}\to\sqrt{B_i(U)/2}.
 \tag{267.2}
$$
Here $F_{N,i}=g(s_i)/\eta_i$ on a soft row. No individual force is asserted at a faster scale $b_i=0$. Released shear forces tend to the signed forces of U.

## 2. First remove only the released shear

In the notation of Stage 226 let $S=\operatorname{diag}\sigma$, C the fixed membrane lift matrix. Elimination at fixed deflections and hard-shear field Z subtracts
$$
 f(Z)^T S^{1/2}(I+S^{1/2}CS^{1/2})^{-1} S^{1/2} f(Z)
 =\sum_j \sigma_j f_j(Z)^2+O(\epsilon^2)\|Z\|^2
$$
from A. This holds also on zero coordinates by restriction. Elastic coercivity on the shear-hard space gives bounded normalized minimizers Z, since the subtracted work is $O(\epsilon)A[Z]$. The rigid trial, weak compactness, compactness of G and convergence of energy norms yield strong subsequential convergence to a hard U. The actual shear readings are O($\epsilon$) and the forces obey $F=f(Z)-C S F$ on the released coordinates. Thus the original fields have the same limits. The same compactness reasoning applies to normalized near-minimizers with error $o(\epsilon)$.

## 3. Upper bound on the loss from the disjoint disks

Use the shear-hard minimizers $W_m=Z_m$ and Stage 266 Section 3. Extract a subsequence with a fixed set of positive compliances and converging scaled ratios. Set $r_i=\sqrt{D\eta_i}$ on each positive normal row, $X=\|W_m-V_m\|_X/\sqrt\epsilon$, and denote the rescaled gap increment by
$$
 w_i(z)=r_i^{-3/2}g_{W_m-V_m}(s_i+r_i z),\quad x_i=w_i(0)\ge0,\quad
 u_i(z)=r_i^{-3/2}g_{V_m}(s_i+r_i z).
$$
Use X here as a scalar bound with the norm in the original supported space. For each fixed disk radius L, the scaled Hessian norm of $w_i$ there is at most $C\sqrt{\epsilon/r_i}X$. Its value at zero and the lower bound $w_i\ge-u_i$ give
$$
 \|w_i\|_{H^2(B_L)}\le C_L(1+x_i+\sqrt{\epsilon/r_i}X)
$$
by subtracting an affine approximation and testing opposite points; $u_i$ is uniformly bounded there. The cutoff residual has absolute value at most $C_L r_i(1+x_i+\sqrt{\epsilon/r_i}X)$ by the local equation and scaling. Apply the comparison identity and the sign inequality of Stage 266 at fixed L. The penalty is $D r_i x_i^2$, and the shear gain is $O(\epsilon)$. Hence
$$
 c\epsilon X^2+\sum_i D r_i x_i^2
 \le C\epsilon+C\sum_i(r_i+r_i x_i+\sqrt{\epsilon r_i}X).
$$
Young's inequality and the finite count give bounded X and $\sum r_i x_i^2=O(\epsilon)$. For $r_i=o(\epsilon)$ the residual is $o(\epsilon)$ for each fixed L. Discard its nonnegative penalty. For each remaining disk extract a weak local $H^2$ and locally uniform limit w with square integrable Hessian on the plane. Its obstacle is $A_i G_{e_i}+w\ge0$ by Stage 266.

For clarity on different Poisson ratios, retain the two positive sheet energies on each disjoint disk before taking limits. For each rescaled sheet increment subtract an affine function, using local Poincaré and compatible choices on nested disks. The limiting Hessians have finite squared integral on the plane and their difference is $D^2w$. On the whole plane the integrated Hessian square equals the integrated squared Laplacian for each sheet, by Fourier transformation of the $L^2$ Hessian (the compatibility identities force the symbol to be proportional to $\xi\otimes\xi$ almost everywhere). Thus the Poisson terms cancel after exhaustion. The sum of the limiting sheet works is at least $D\int|\Delta w|^2$ by weighted completion. A pointwise dropping of determinant terms on a truncated disk would not justify this step.

At each retained i, divide its residual, penalty and bending contribution by $D r_i$. With a cutoff at radius L in scaled coordinates the residual converges by strong convergence of $u_i$ and weak convergence of the increment, with the scaled $L^2$ load vanishing. Exhaust the disks **after** taking limits. The resulting local upper bound for the gain is
$$
 -2\langle\Delta^2(A_iG_{e_i}),w\rangle-\|\Delta w\|_2^2-x^2
 \ \le C_\infty A_i^{4/3} x^{2/3}-x^2,\quad
 C_\infty=9\pi/2^{5/3},\quad x=w(0).
$$
This is exactly the scalar cell inequality of Stage 55 Section 4, with the same compensated pressure at zero and a nonnegative pressure tail on the ray. The tail passes by monotone cutoffs, and local Hölder continuity of exponent greater than $1/2$ controls the compensation at zero. At $A_i=0$ only the nonpositive quadratic terms remain. The unique maximizing opening is $x_*=(C_\infty/3)^{3/4}A_i$, with value $2x_*^2$. Multiplication by $D r_i$ gives $B_i(U)\sqrt{\eta_i}$, since $A_i^2=4|P_i|/(9\pi D)$. The upper bound follows by summing and adding the shear gain at U. The proof uses only a lower bound of $-O(\epsilon)$ for the total gain until this last comparison. It therefore also gives the mode-specific upper bound for any strongly converging sequence of normalized trials satisfying that bound.

## 4. Simultaneous recovery

For each fixed hard U and each retained positive-amplitude pin choose a compact cell perturbation approximating the optimal value from Stages 11 and 49. Add a positive margin on its support before rescaling by $r_i^{3/2}$ and lifting to the two sheets with weights $(D_2,-D_1)/(D_1+D_2)$. The uniform gap limit ensures feasibility for each fixed margin. All lifts have disjoint support for large m. They preserve every patch mean, and the localized geometric terms are of smaller order by the $L^2$ interior load and shrinking support. Their Q increments and penalties therefore add with no cross terms, and their total field perturbation tends strongly to zero. Normalize the geometric work, eliminate the shear as in Section 2, then send approximation errors and margins to zero. Regions with vanishing coefficient use the unperturbed mode. This proves the matching bound for each U. Compactness of E and continuity of B and f give the maximum. Every compliance sequence admits the scaled extractions used in the proof, giving the stated joint little-oh.

Equality requires each retained scalar maximum, proving (267.2) by $g(s_i)=r_i^{3/2}x_i$ and $2D^{3/2}x_*^2=B_i$. In particular two active singular sites need not carry equal forces. The coefficient uses a single physical mode for the entire array.
