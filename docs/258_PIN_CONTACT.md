# 258 — A finite normal force at a pin reached by contact

[General domains](210_GENERAL_DOMAIN.md) · [Least support](236_ARRAY_REACTIONS.md) · [Single-point curvature](139_ZERO_FORCE_CURVATURE.md) · [Contact recovery](259_JUNCTION_COST.md)

## 1. Statement

Use the full supported two-sheet problem of Stage 241 with possibly different positive isotropic rigidities and Poisson ratios. A hard array has point openings $a_i=g(s_i)$, $g=w_1-w_2\ge0$, and signed patch means $L_{iX},L_{iY}$ of the full slip. Use compactly supported interior variations, independent shear lifts and positive clearances as there. Take a normalized rigid winner U, $Q=A-HG$. Assume finite least supporting forces as in Stage 236. Write
$$
 Q(U,W)+ f\cdot LW+F\cdot a(W)=\Lambda(W)\ge0\qquad (W\in K)
$$
with $F_i\ge0$. The signed shear reactions include both components. The same local argument applies with fixed background springs if their loads in the disk have the regularity specified below.

At any interior pin with a small disk disjoint from other centers and all footprint boundaries,
$$
 \boxed{g_U(s_i+z)=\frac{F_i}{8\pi D_r}|z|^2\log(1/|z|)
       +o(|z|^2\log(1/|z|)),\qquad D_r=\frac{D_1D_2}{D_1+D_2}.}
 \tag{258.1}
$$
In particular if other gap zeros approach the pin, $F_i=0$. The converse is not required and is generally not implied by the expansion. If $F_i>0$, there is an open punctured disk with no pressure. This statement concerns the **least** normal force. A decomposition obtained by adding equal and opposite coincident atoms would not identify it. The length in the logarithm is in fixed units.

## 2. Local proof and the sign of a possible residual atom

On a compact interior disk the residual acting on scalar gap lifts is a positive distribution, hence a locally finite measure $\mu$. It vanishes on zero-gap variations by using both signs, and is supported on the gap zeros by local two-sided variation. Use the lift $(D_2,-D_1)/(D_1+D_2)$ times a compact scalar test. Integration of the isotropic plate terms gives
$$
 D_r\Delta^2 g_U=\mu-F_i\delta_{s_i}+q,\qquad q\in L^2_{\mathrm{loc}}.
$$
Only second deflection derivatives enter the geometric density. A patch average of a compact gradient has zero integral if its support is inside that patch, and is zero if outside. This is why several overlapping patches and different thicknesses present no difficulty. Membrane tests retain their signed reactions.

Translate the pin to zero. Temporarily write $\mu=m\delta_0+\mu_0$ with $\mu_0\{0\}=0$. On a smaller disk the gap is the convolution of the cut-off signed measure with $\Phi/(8\pi D_r)$ plus a $C^{2,\alpha}$ function for $0<\alpha<1$, where $\Phi(x)=|x|^2\log|x|$. This follows from the interior $H^4$ estimate for q and the fundamental solution. It also works if q includes finite bounded densities on finitely many smooth arc segments, since the logarithmic Hessian kernel has uniformly integrable restrictions to such segments. The gap is $C^1$ and has vanishing value and gradient at the center by nonnegativity.

After subtracting the constant and linear terms, the contribution of $\mu_0$ is $o(r^2\log(1/r))$ uniformly for $|z|=r$. Indeed on $|\xi|\le 2r$ the compensated kernel is bounded by $C r^2(1+|\log r|)$ and the mass tends to zero. Outside that ball use Taylor's formula with bound $C r^2(1+|\log|\xi||)$ and dominated convergence after division by $r^2\log(1/r)$. This gives coefficient $(F_i-m)/(8\pi D_r)$ in (258.1). Nonnegativity forces $m\le F_i$. If $m>0$ the coefficient $F_i$ could be reduced by m, since removing the residual atom preserves positivity on the entire cone. To see the latter, split off a localized gap lift by a cutoff between zero and one equal to one near the pin. The remaining gap is still nonnegative and the removed part is integrated against the local measure. This contradicts least support. Thus $m=0$.

## 3. What zero force implies, and what it does not

If $F_i=0$ the compensated kernel divided by $r^2$ equals $\log(\max(r,|\xi|))+O(1)$ uniformly in direction and $\xi$ on the localized disk. For $|\xi|\le 2r$ scale by r and use boundedness of the remaining function and gradient. Elsewhere use the Hessian of $\Phi$. Since $g_U\ge0$, monotone convergence gives the finite logarithmic moment $\int |\log|\xi||\,d\mu_0(\xi)<\infty$ locally. Dominated convergence now gives a quadratic expansion
$$
 g_U(s_i+z)=\tfrac12 z^T K_i z+o(|z|^2),\qquad K_i\succeq0.
$$
Every limiting unit direction of a sequence of distinct zeros approaching the pin lies in $\ker K_i$. Two nonparallel such directions force $K_i=0$. In particular this holds on a contact area with a positive interior angle there, or at intersecting arcs with different tangents. Along a regular pressurized line of positive normal curvature the tangent is the sole null line. None of these implications requires a rectangular plate.

The finite-support assumption is essential to this proof. A divergent punctured pressure in the singular branch of [Stage 54](54_PIN_DICHOTOMY.md) cannot be treated by setting its force to zero. The test also does not replace a finite point spring by a distributed normal spring.
