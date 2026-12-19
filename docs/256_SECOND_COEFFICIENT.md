# 256 — Second inverse coefficient and actual drift of a smooth optimum

[Contact cost](249_CONTACT_COST.md) · [Layout derivatives](250_SECOND_TRANSPORT.md) · [First joint expansion](251_LOCAL_EXPANSION.md) · [Quadratic localization](252_QUADRATIC_PLACEMENT.md)

## 1. The scale when the leading translation vanishes

At an isolated rigid winner U assume Stages 249–251. Use $\eta_j=\beta_j h$, $h=1/t\downarrow0$, with fixed $\beta_j\ge0$. Let
$$
 z_j=\beta_j r_j,\qquad J=\sum_j\beta_j r_j^2,\qquad
 Y_z=\{Z:RZ=z,\ G(U,Z)=0,\ g_Z|_{D\cup\Gamma}=0\}.
$$
The normal entries of z are nonnegative. The affine space is a translate of Y. It has a member L made of the positive pin bumps and membrane lifts of Stage 249, followed by subtraction of $G(U,L)U$ using the initial lift on the right. Thus $\Lambda(L)=0$ and $U+hL$ is feasible for small positive h. Normalize it if required. The separation of pressure from the pins is used here.

For $d=h v$ with bounded v define
$$
 \begin{aligned}
 T_U(v;\beta)={}&\tfrac12 Q''_{vv}[U]-(c_U v-J)G'_v[U]\\
 &+\min_{Z\in Y_z}\{\mathcal J[Z]+2Q'_v(U,Z)\}.
 \end{aligned} \tag{256.1}
$$
This is a quadratic polynomial in v including linear and constant terms. Use $\mathcal J=Q+B$ on the affine space, with positivity only required on the parallel space Y. Then uniformly on bounded v,
$$
 \boxed{\lambda_U(hv,h\beta)=
 H+h(c_Uv-J)+h^2T_U(v;\beta)+o(h^2).} \tag{256.2}
$$
In particular at $v=0$ this gives the second inverse coefficient of the stress, including the interactions of different released pins and shear rows through a single constrained linear system.

## 2. Estimates needed before expansion

Set $q_d=Q_d[U]/G_d[U]$. For any small d the normalized lift trial from Section 1 gives
$$
 \lambda_U(d,h\beta)-H\le q_d-hJ+O(h^2+h|d|).
$$
Indeed normalization differs from one by $O(h^2)$, the fixed Q linear work is $-2hJ$ and the spring work is $hJ+O(h^3)$. The transport produces an $O(h|d|)$ mixed change, including the effect of $G_d$ on the first-order release.

For the matching lower estimate take a minimizing W and $a=\|W-U\|$. Apply (251.1) before dividing by $G_d[W]$. For positive $\beta_j$ write $e_j=(RW)_j-hz_j$ and set all hard entries to zero. Then
$$
 Q_d[W]-q_dG_d[W]+\sum_{\beta_j>0}(RW)_j^2/(h\beta_j)
 \ge -hJ+c a^2-O(|d|a+h^2)+
 \tfrac12\sum_{\beta_j>0} e_j^2/(h\beta_j).
$$
This follows by completing the squares and absorbing $C|RW|^2\le2C|e|^2+2Ch^2|z|^2$. Since $G_d[W]=1+O(|d|)$, comparison yields
$$
 a=O(h+|d|),\qquad
 \sum_{\beta_j>0}e_j^2/(h\beta_j)=O((h+|d|)^2).
$$
For $|d|=O(h)$ this improves the earlier mode estimate to $a=O(h)$ and $RW/h\to z$.

## 3. Affine contact recovery and proof of (256.2)

The lower proof of Stage 249 applies verbatim with $RZ_i\to z$ in place of zero, yielding the same cost B on $Y_z$. For recovery at $Z\in Y_z$ first subtract a fixed lift of z consisting of bumps constant near the pins and membrane fields, with no change near D or the curves. Apply the density construction to the remainder, which has zero readings. The density argument does not require G-orthogonality before the final normalization. Add back the lift to the approximating directions. Near each pin the new variation gap is a nonnegative constant. Away from the pin neighborhoods the same strict reference margins and curved-contact corrections apply. Correct the order $h^2$ shear changes by membranes so $RW=hz$ exactly before normalization. The normalization is $1+O(h)$ uniformly on a bounded sequence of directions, giving reading errors $O(h^2)$ and squared penalty error after completion $O(h^3)$. The diagonal choice can keep the curve corrections bounded after multiplication by h, and tending to zero in that norm. For supported ends use the exterior alternative in Stage 249.

For a minimizing sequence write $W=U+h Y_h$. The estimates give bounded $Y_h$, $RY_h\to z$ and $\Lambda(W)=O(h^2)$ by polarization. Extract a weak limit Z. The numerator relative to H is the sum of
$$
 h(c_U v-J)+h^2\left\{\tfrac12 Q''_{vv}[U]+
 2Q'_v(U,Y_h)+Q[Y_h]+2\Lambda(W)/h^2\right\}
 +\sum_{\beta_j>0}e_j^2/(h\beta_j)+o(h^2).
$$
Division by $1+hG'_v[U]+o(h)$ produces the term $-(c_U v-J)G'_v[U]$. The lower bound, affine recovery and strict minimization now give (256.2) as in Stage 251, including uniformity by extraction for $v_i\to v$. Equality forces strong convergence to the affine minimizer and $e_j=o(h^{3/2})$ for each released row. The same proof applies with zero z.

## 4. Explicit linear systems and a location formula

Let $Z_0\in Y_z$ solve $\mathcal J(Z_0,Y_1)=0$ for every $Y_1\in Y$. Subtract any lift and solve on Y. Let $Z_v\in Y$ be the linear response from Stage 251. The minimizer in (256.1) is $Z_0+Z_v$. Polarization gives
$$
 T_U(v;\beta)=K_U(v)+\ell_\beta v+B_\beta,\qquad
 \ell_\beta v=2Q'_v(U,Z_0)+J G'_v[U],\quad B_\beta=\mathcal J[Z_0].
$$
In particular $\ell_\beta$ is linear and $B_\beta$ quadratic in the compliance ratios. The latter can have either sign at the level of this formula because coercivity was imposed on Y only. No sign classification is needed.

Now suppose the global rigid maximizing array $P^0$ is unique up to equivalent labels, lies in the interior of the permitted placement coordinates, and has one normalized rigid mode U. Assume $c_U=0$ and $K_U(v)=-v^T M v$ with M positive definite. The theorem below also works in a fixed linear subspace using its coordinates. By (251.2) the optimizing positions satisfy $d=o(\sqrt h)$ as in Stage 252. To obtain the sharper scale, write $s=|d|+h$ and repeat the lower expansion of Section 3 on any sequence with $|d|/h\to\infty$ using $Y_s=(W-U)/s$. Then $RW/s\to0$, $\Lambda(W)=O(s^2)$ and, after subtracting the exact constant $-hJ$, the lower bound is $s^2 K_U(v)+o(s^2)$ with $v=\lim d/s$. For the **upper** bound use the Stage 249 recovery at $Z_v$ with a first-order additional lift $hL$ before normalizing, where the bump part is nonnegative and supported away from pressure. More precisely use the unnormalized recovery at scale s with readings zero, add h times the unadjusted compact lift of z and restore normalization. The scaled direction still tends to $Z_v$ and the pressure cost is unchanged to leading order. Reading errors $O(hs)$ after normalization contribute $O(h s^2)$ to the completed square. The change in the denominator multiplying $-hJ$ is $O(hs)=o(s^2)$. Thus
$$
 \lambda_U(d,h\beta)=H-hJ+s^2K_U(v)+o(s^2)
$$
along this subsequence. Since $|v|=1$ the result is strictly below the fixed-center value $H-hJ+O(h^2)$ eventually, a contradiction. Therefore all optimizers have $d=O(h)$.

Finally maximize (256.2) over bounded v, using feasibility of every fixed v for small h. The unique optimum and value are
$$
 \boxed{\begin{aligned}
 P_{\mathrm{opt}}(t)&=P^0+\frac{M^{-1}\ell_\beta^T}{2t}+o(t^{-1}),\\
 V(t)&=H-\frac{J}{t}
 +\frac{B_\beta+\ell_\beta M^{-1}\ell_\beta^T/4}{t^2}+o(t^{-2}).
 \end{aligned}} \tag{256.3}
$$
The price of keeping rigid-optimal coordinates at large finite stiffness is therefore $\ell_\beta M^{-1}\ell_\beta^T/(4t^2)+o(t^{-2})$. The leading price vanishes precisely when $\ell_\beta=0$. This cancellation alone does not force the exact location to remain fixed. For a closed recoverable tangent cone and negative definite K on it use the maximizers of $K_U(v)+\ell_\beta v$ there, with the same scale proof when $c_U=0$.
