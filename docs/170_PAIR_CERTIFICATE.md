# Stage 170 — A constructive count bound from two-anchor shear control

[Two-bolt balance](166_TWO_TO_MANY.md) · [Exact count](168_MINIMUM_COUNT.md) · [Response bound](169_DENSE_LIMIT.md)

This gives a second sufficient test with **explicit constants**. It eliminates the unknown Korn quotient in (169.1) by pairing neighboring bolts. No bending mode or interface force is prescribed. The certificate applies to positive normal and both shear stiffnesses, hard endpoints included. Stage 168 still applies if any of these are zero.

## 1. A local rigidity estimate by chords

Let $C$ be a rectangle of area $A$, diameter $d$ and shorter side $l$. For $S\in H^1(C)^2$, subtract its best $L^2$ rigid motion $R(x)=a+\omega J(x-\bar x)$, where $J$ rotates by a right angle and $\bar x$ is the centroid. Then
$$
\|S-R\|_{L^2(C)}^2\le\frac{24d^4}{l^2}\|\operatorname{sym}\nabla S\|_{L^2(C)}^2. \tag{170.1}
$$
Indeed center coordinates at $\bar x$, put $v=S-R$ and $M=\int_C v x^T$. Least squares gives $\int v=0$ and symmetry of $M$ by orthogonality to $Jx$. The following double integral is unchanged by subtracting a rigid motion:
$$
I=\iint_{C^2}[(v(x)-v(y))\cdot(x-y)]^2\,dx\,dy .
$$
Expanding with the zero means gives
$$
I=2A\int_C(v\cdot x)^2+2(\operatorname{tr}M)^2+
2\int_C v^T\left(\int_C yy^Tdy\right)v+2\operatorname{tr}(M^2)
\ge A l^2\|v\|_2^2/6.
$$
Along the segment between $x,y$, the axial increment uses only the symmetric gradient. Cauchy–Schwarz bounds the integrand by $d^4\int_0^1|\operatorname{sym}\nabla S((1-t)x+ty)|^2dt$. For $t\le1/2$ change the $x$ variable and otherwise change $y$, with inverse Jacobian at most four. Convexity gives $I\le4Ad^4\|\operatorname{sym}\nabla S\|_2^2$. Approximation by smooth fields completes the proof.

## 2. Why two readings are sufficient on a block

Suppose $C$ contains two footprints of area at least $\theta A$, centered at $\bar x\pm z/2$ with $|z|=p_C>0$. Let
$$
H_C=\max\{1,d^2/(3p_C^2)\}.
$$
The sum of the two squared means of $R$ is $2|a|^2+\omega^2 p_C^2/2$ while $\|R\|_2^2=A(|a|^2+\omega^2 d^2/12)$. Since the patch means of $v$ have squared norms at most $\|v\|_2^2/(\theta A)$ each, orthogonality yields
$$
\boxed{\|S\|_{L^2(C)}^2\le A H_C(|S_1|^2+|S_2|^2)
+(1+2 H_C/\theta)\frac{24d^4}{l^2}
\|\operatorname{sym}\nabla S\|_{L^2(C)}^2.} \tag{170.2}
$$
This local argument explains the role of transverse difference in (166.3). A single mean vanishes for a rigid rotation about its own center while that rotation has zero symmetric gradient and positive slip norm.

In the full plates,
$$
\|\operatorname{sym}\nabla S\|_2^2\le K_e\,\mathcal E,\qquad
K_e=\sum_{i=1}^2\left(\frac{1+\nu}{Et_i}
+\frac{t_i^2}{4D_i(1-\nu)}\right).
$$
Indeed the membrane work controls $Et_i/(1+\nu)$ times squared strain, and bending controls $D_i(1-\nu)$ times squared Hessian. Apply weighted Cauchy–Schwarz to the four contributions.

## 3. Explicit count for a rectangular family

Use the $m$ by $l_y$ centered array of Stage 169 with $m$ even. Pair adjacent columns. Write $u=L/m$, $v=b/l_y$, $h=\sqrt{u^2+v^2}$, $d=\sqrt{4u^2+v^2}$, $l=\min(2u,v)$, $H=\max(1,d^2/(3u^2))$, $\theta=4h_xh_y/(2uv)$. Each pair occupies a block $2u$ by $v$.

For point openings a fully explicit replacement for $M_g(h)^2$ is $C_1 h+C_2 h^2$, where
$$
C_1=\sum_i\frac{L+b}{D_i(1-\nu)},\qquad
C_2=\sum_i\frac{L}{bD_i(1-\nu^2)}.
$$
For (A31.1) the $H_X$ kernel is Lipschitz in $X$ with constant one. The squared $L^2$ differences of $K_X$ and $J_Y$ at displacements of at most $h$ are at most $h$ each, and their squared norms are at most $L,b$ respectively. Split the product difference in two terms and apply the inverse local strain weights. This proves the bound without any modulus left to evaluate.

Combining the single-cell point comparison with (170.2) on disjoint pair blocks gives $\|g\|_2^2+\|S\|_2^2\le D_{\rm pair}A_P$ where
$$
\boxed{D_{\rm pair}=\frac{2uvH}{k_0}
+2Lb(C_1h+C_2h^2)
+(1+2H/\theta)\frac{24d^4 K_e}{l^2}.} \tag{170.3}
$$
The coefficient of observed normal work is $2uv/k_0$, and that of observed shear work is $2uvH/k_0$, so their maximum suffices. Use $D_{\rm pair}$ in both stress and support bounds of Stage 169. Swap the grid pairing direction if useful, keeping the physical hinge unchanged.

For fixed hardware, search only the finite list satisfying the spacing, footprint and edge tests of Stage 169. For each pair of integers the explicit inequality
$$
D_{\rm pair}\le D_*=\frac{\lambda_\alpha^{\rm lin}/\tau-1}{\alpha}
$$
with any $\alpha>0$ and $\lambda_\alpha^{\rm lin}>\tau$ proves $N_{\min}\le m l_y$. One may replace $\lambda_\alpha^{\rm lin}$ on the right by a certified lower value. A tighter sufficient threshold uses the supremum over $\alpha$. For $0<\tau<\lambda_B$, this threshold is positive. At equality with a positive finite supremum, take a maximizing sequence. Its $\alpha$ values stay bounded above since $\lambda_\alpha^{\rm lin}\le\lambda_B$. Therefore $\lambda_\alpha^{\rm lin}-\tau(1+\alpha D_{\rm pair})$ tends to zero, which suffices by (169.2).

## 4. A count formula along scalable refinements

For a separate design family let $m=2j$, $l_y=j$, $u_0=L/2$, $v_0=b$, $u=u_0/j$, $v=v_0/j$. Let patch widths be fixed fractions of their cell sides, so $\theta$ and $H$ are fixed. Keep a common lower bound $k_0$ on physical stiffnesses. Evaluate $h_0,d_0,l_0$ at $j=1$. Then (170.3) equals $a/j+c/j^2$ with
$$
a=2Lb C_1h_0,\qquad c=2u_0v_0H/k_0+2Lb C_2h_0^2+
(1+2H/\theta)24d_0^4K_e/l_0^2 .
$$
Hence a sufficient construction is
$$
\boxed{j=\max\left(1,\left\lceil\frac{a+\sqrt{a^2+4D_*c}}{2D_*}\right\rceil\right),
\qquad N_{\rm sufficient}=2j^2.} \tag{170.4}
$$
All geometric tests must hold at that $j$. This is an upper bound for this family, not a claim of minimum count or of practical efficiency. It starts with two bolts at $j=1$. For fixed footprint sizes use (170.3) with their actual area fractions at each count. For the minimum over all layouts use (168.1)–(168.3).
