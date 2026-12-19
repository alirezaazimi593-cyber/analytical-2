# 273 — An exact finite-source chart when extra null directions remain

[Pressure dual](271_PRESSURE_DUAL.md) · [Bounded profile](272_SECOND_ENVELOPES.md) · [Null-direction concentration](264_RAY_TEST.md)

## 1. No local growth or finite reaction required

Use Stage 241, positive compliances tending to zero on the released normal and signed shear readings R, and hard rows restricted in the field space. A position change d uses the exact transport with all readings fixed. At fixed centers no shape derivatives are needed. Write K for the cone after enforcing the permanent rows and H for the rigid minimum. Use the chart $U+Y$, $G(U,Y)=0$, $\|Y\|\le\delta$ at any normalized hard winner U. In reference coordinates $G[U+Y]=1+G[Y]\ge1$ and for small d the transported denominator $G_d$ is bounded below by $1/2$ and above by a finite constant on this ball. The feasibility tests are $g_U+g_Y\ge0$. Use $K_h$ below for the diagonal matrix of actual finite spring stiffnesses at parameter h, each tending to infinity. The subscript h need not denote a particular power law.

Take a candidate stress s close to H and define
$$
 Q_s=A_d-sG_d,\quad M_s=Q_s+|B|^2+|R|^2,\quad
 L_s=Q_s(U,\cdot),\quad K'_h=K_h-I.
$$
Choose B once at the reference center as in Stage 272, so $M_s$ stays uniformly coercive on $X_U$ by form continuity. For small h, $K'_h$ is nonnegative. Let $x_k$ be the dense evaluation list of Stage 271. For $|p|\le\|B\|\delta$ set
$$
 \begin{aligned}
 b&=L_s-B^*p-\sum_{k\le N}\alpha_k\ell_{x_k},\\
 T&=M_s+R^* K'_h R+\theta I_X,\\
 \Psi(s,h,p)&=Q_s[U]+|p|^2+
 \lim_{N\to\infty}\sup_{\alpha_k\ge0,\ \theta\ge0}
 \left\{-2\sum_{k\le N}\alpha_k g_U(x_k)-\theta\delta^2-b(T^{-1}b)\right\},\\
 m_U(s,h)&=\min_{|p|\le\|B\|\delta}\Psi(s,h,p).
 \end{aligned}
$$
This is a fixed-dimensional source ball even if the kernel of the critical form is nontrivial. The number of tests in the inner limit increases. The positive inverse must be evaluated before the finite dual supremum.

By the finite half-space argument of Stage 271 and completion of the B square,
$$
 m_U(s,h)=\min_{Y\in X_U,\ \|Y\|\le\delta,\ U+Y\in K}
 \{Q_s[U+Y]+(RY)^TK_h(RY)\}.
$$
Indeed the $|R|^2$ added to the coercive operator cancels exactly against the subtraction of I in $K'_h$. The fixed radius clips the optimizing p to the stated ball automatically. The functions before the p minimum are uniformly Lipschitz there with constant $4\|B\|\delta$ independently of h and s. Thus even a trial stress difference of order $h^k$ can be resolved in the source variable to little-oh of that order by nets of mesh $o(h^k)$. This statement concerns the source net alone. No uniform error of the pressure truncation in N is assumed.

## 2. Turning signs into stress endpoints at any prescribed scale

Cover the compact rigid winner set by interiors of finitely many such projective charts on the normalized cone, using the positive chart normalization $G(U,W)>0$. For small h and $d\to0$, global winners belong to their union by compactness, including after pullback. With $m=\min_U m_U$ over the finite cover, the sign of m equals the sign of $\lambda(h)-s$: every quotient in the charts has a strictly positive denominator, the minimum is attained, and a global winner is present. The same holds for one prescribed local chart with its local value. The sign comparison uses no previously computed soft stress.

For any proposed leading expression $s_0(h)\to H$ and positive $w(h)\to0$ use
$$
 \begin{aligned}
 L_-&=\sup\{q\in\mathbb Q:m(s_0(h)+q w(h),h)>0\text{ eventually}\},\\
 L_+&=\inf\{q\in\mathbb Q:m(s_0(h)+q w(h),h)<0\text{ eventually}\}.
 \end{aligned}
$$
These are respectively the liminf and limsup of $(\lambda(h)-s_0(h))/w(h)$ with the extended conventions. For example $s_0=H+h(c_v-J)$ and $w=h^2$ test the proposed second coefficient even when it diverges or when no bounded-direction expansion is valid. Equality of the two values is necessary and sufficient for an extended limit. This is a calculation with ordered limits and rational sign tests. It is not a finite stopping rule at equality.

## 3. Where the bounded-direction computation can miss a branch

For a fixed-center isolated mode U take the assumptions of Stage 259 including finite reactions, but allow a nonzero kernel. Choose a sufficiently small chart containing no other normalized rigid winner. Set $\eta=h\beta$, $d=0$ and use the lift of Stage 272. For actual local winners written $U+Y_h$, $Y_h\to0$ strongly by compactness and the isolated chart. If along a subsequence $\rho_h=\|Y_h\|$ satisfies $\rho_h/h\to\infty$, put $Z_h=Y_h/\rho_h$. Then upon extraction
$$
 Z_h\to Z\ \text{strongly},\qquad \|Z\|=1,\quad
 Z\in\ker\mathcal J,\qquad
 \frac{\|RY_h-hz\|}{\sqrt h\,\rho_h}\to0 .
$$
Indeed the lift trial bounds the quotient by $H-hJ+O(h^2)$. Expand its comparison with the actual winner, complete the row square, and use $G[U+Y_h]=1+G[Y_h]$. After division by $\rho_h^2$ this gives
$$
 Q[Z_h]+\frac{2\Lambda(U+Y_h)}{\rho_h^2}
 +\frac{\|RY_h-hz\|_D^2}{h\rho_h^2}\le o(1).
$$
Boundedness first gives $RZ_h\to0$. Stage 259 gives a lower bound $\mathcal J[Z]\ge0$ at the weak limit, so the penalty vanishes in these units and no positive elastic norm can be lost. Polarization and coercivity with R give strong convergence. Thus directions escaping the $O(h)$ chart cannot do so in an arbitrary part of the full field space. They concentrate on the finite-dimensional kernel. This observation alone does not determine the sign of the next coefficient there. The exact sign calculation in Sections 1–2 retains these directions regardless of scale.
