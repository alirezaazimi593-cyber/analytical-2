# Stage 98 — Multiple exact circle probes for the full exterior release-cell upper certificate

[Full disk law](71_DISK_LAW.md) · [Exact ray relaxation](77_RAY_RELAXATION.md) · [Lower witness](95_TWO_ANGLE_DISK.md)

Use the original unrestricted exterior disk cell of Stage 71. The Stage 77 ray optimizer U_ray, its value C_ray and positive atom m at (1,0) are as defined by its (77.1)-(77.4). The full optimizer cannot have this atom or violate exterior nonpenetration. This stage improves the upper certificate by testing on the actual release circle, not merely on the vertical tangent through (1,0).

Let w be any full admissible perturbation of finite objective, v=w-w_ray. The exact ray deficit identity (77.3) gives
$$C_{\rm ray}-J(w)\ge\|\Delta v\|_2^2+2m v(1,0).$$
Write s_0=v(1,0)>=0, and note v(0,0)=0. Choose finitely many heights 0<h_i<1, x_i=sqrt(1-h_i²), and paired circle points z_i^+=(x_i,h_i), z_i^-=(x_i,-h_i). Define q_i=-U_ray(x_i,h_i), not clipped. Since U_ray is even in y, feasibility gives v(z_i^+) and v(z_i^-) both >=q_i. The affine-annihilating observation
$$M_i(v)=v(z_i^+)+v(z_i^-)-2x_i v(1,0)-2(1-x_i)v(0,0)$$
thus satisfies M_i(v)>=2(q_i-x_i s_0). The last term ensures cancellation of the constant and both linear moments even though the probes no longer lie on the tangent line.

Let lambda_i be the four signed point masses defining M_i. Their total mass and first moments vanish, so their biharmonic potentials have square-integrable Hessian and represent these functionals on the homogeneous bending space modulo affine fields, as in Stage 77. With Gamma(z)=|z|² log|z|/(8pi), Gamma(0)=0, the Gram matrix is exactly
$$Z_{ij}=\sum_{a\in\lambda_i}\sum_{b\in\lambda_j}c_a c_b\,\Gamma(z_a-z_b).$$
It is positive semidefinite. The finite sum is explicit in the circle heights, square roots and logarithms. For every vector t with t_i>=0 and 2 sum x_i t_i<=m, completing the square gives
$$\|\Delta v\|²\ge 2\sum t_i M_i(v)-t^T Zt.$$
Combining with the ray deficit and using s_0>=0 yields the exact finite certificate
$$\boxed{C_{\rm disk}\le C_{\rm ray}-4\sum_i t_i q_i+t^T Zt.}\tag{98.1}$$
No contact geometry is assumed. The strongest bound at supplied heights comes from maximizing the concave quadratic 4 t dot q-t^T Zt on the nonnegative budget simplex. For positive definite Z this is an ordinary finite active-set solve, including the possible active budget row. Singular cases can use the generalized inverse and range tests; a chosen admissible t does not require solving that optimization.

For a new explicit witness choose
$$h_1=7/50,\quad h_2=1/4,\qquad t_1=73/100,\quad t_2=98/100.$$
These fixed rational amplitudes satisfy the budget rigorously: from the root bracket .743<t_root<.744, log((1+t_root)/(1-t_root))<2, Stage 77 gives
$$m=\frac{2\pi}{\sqrt{1-t_{\rm root}^2}\,[2t_{\rm root}+(1-t_{\rm root}^2)\log((1+t_{\rm root})/(1-t_{\rm root}))]}
>\frac6{.67(1.488+.898)}>3.42=2(t_1+t_2).$$
Since x_i<=1 the required budget follows. The formula (98.1) with these exact choices, the Stage 77 specified scalar root and the finite Gram expression is a proved upper bound. Its numerical evaluation at 65 decimal working digits is
$$0.78883393458708170536831477456892586\ldots,$$
compared with the previous exact upper expression evaluated as 0.8001539428704649.... These decimals are illustrative evaluations, not outward-rounded intervals; no rigorous rounded decimal upper bound is claimed. The Stage 95 lower expression, certified there above 0.6374755, remains unchanged. This improves the analytic upper witness but does not identify the exact unrestricted constant or its free boundary.

The physical radius law and its normal/shear transfer remain those of Stage 71. No reference stress or optimum coordinate is revised.
