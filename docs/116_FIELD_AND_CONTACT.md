# Stage 116 — Reconstruction from the same scalar moments

[Stress and definitions](115_ANALYTICAL_SOLUTION.md) · [Evaluation](117_EVALUATION.md) · [Pressure at the ends](99_SUPPORTED_END.md)

Every formula below uses the Stage 115 moments, elementary operations, ordinary convergent limits and countable choices specified by the data. In particular no mode, multiplier or contact coordinates are given as inputs. Use exact limits in the displayed order. This solution does not assume that discontinuous selections commute with truncation.

## 1. Optimal site including ties

If the site is prescribed, proceed directly to Section 2. Otherwise let $S$ be the compact permitted rectangle and $S_j$ its nested level-$j$ dyadic vertex sets. Keep zero-width coordinates fixed. Write $m_d(s)$ for the running maximum of Stage 115. Then
$$
\Lambda=\left[\lim_{d\to\infty}\min_{s\in S_d} m_d(s)\right]^{-1/2},\qquad
\Delta(s)=\Lambda-\lambda(s).
$$
Uniform convergence and continuity of the limiting function prove this directly. The optimal set is $\{\Delta=0\}$. For continuous $b$ define
$$
P(b)=\lim_{k\to\infty}\lim_{j\to\infty}
\min_{s\in S_j}\{b(s)+k\Delta(s)\}.
$$
By density, each inner value is a minimum on the rectangle. Comparison to an optimal site forces defects of minimizing points to zero as $k$ increases. Compactness proves that $P(b)$ is the minimum of $b$ on the optimal set. Consequently $P(|s-s_0|)$ gives its distance from any query $s_0$. An actual maximizing site is $(x_*,y_*)$ with $x_*=P(x)$ and $y_*=\lim_{k\to\infty}P(y+k|x-x_*|)$. These tie choices minimize the first then the second coordinate. They need no unique optimum or differentiability.

## 2. All modes and a coherent choice of one field

Write $\|W\|_A=\sqrt{A[W]}$ with hard penalties omitted on the linear constraint space. For any admissible polynomial target $T$,
$$
\boxed{D(T)^2=\lim_{k\to\infty}2^k\big[\lambda^{-2}-M(2^{-k},T)\big]
=\min_{V\in\mathcal M_s}A[V-T].} \tag{116.1}
$$
This is a one-sided envelope derivative at a possibly multiple optimum. Indeed using a nearest actual maximizer gives the upper bound. Choose fields attaining the perturbed supremum within $h^2$. Their unperturbed scores tend to $\lambda^{-2}$, so (115.1) yields strong subsequential convergence to a maximizer. The difference quotient is at least their squared distance from $T$ minus $h$. This proves the reverse inequality. The right side in (116.1) explains the result; the left side evaluates it without knowing the maximizers.

Enumerate the Stage 115 corrected fields with rational cube coordinates, in increasing degree and denominator bounds by diagonal enumeration. Call the list $T_i$. The distance values determine the entire compact set $\mathcal M_s$ by density. For an explicit single field choose $V_1$ as the first target with $D(V_1)<2^{-1}$ and recursively the first $V_j$ satisfying
$$
D(V_j)<2^{-j},\qquad \|V_j-V_{j-1}\|_A<3\,2^{-j}.
$$
Such a target exists by approximating a nearest maximizer to $V_{j-1}$, whose distance is strictly less than $2^{1-j}$. With the **same choices in all observations** the solution is
$$
\boxed{W=\lambda\left[V_1+\sum_{j=2}^{\infty}(V_j-V_{j-1})\right],
\quad G[W]=1,\quad \|W-\lambda V_j\|_A\le3\lambda\,2^{-j}.} \tag{116.2}
$$
The series converges absolutely in energy and the distance of its unscaled limit to $\mathcal M_s$ is zero. Allowing all chains instead of the first choices gives every mode: approximate any specific maximizer to strictly less than $2^{-j}$ at each step. The estimate concerns exact choices from the limiting distance formula. A search based only on approximate distances cannot certify all equality decisions. For finite-level enclosures without these decisions use [Stage 103](103_DUAL_FIELD.md).

Bending displacements converge uniformly and membrane fields converge in $H^1$ in the fixed gauge. A gap error bound at every point is $3\lambda 2^{-j}\sqrt{B_0}$, where by the kernels of [Stage 31](31_STRAIN_CERTIFICATES.md) one may take
$$
B_0=\sum_i\left[\frac{L^3}{bD_i(1-\nu^2)}+\frac{Lb}{2D_i(1-\nu)}\right].
$$
The absolute bounds on the three scalar displacement kernels used here are respectively $L,1,1$. Strains, curvatures, membrane and bending resultants follow by linear operations on (116.2) with derivative convergence in the corresponding energy spaces. This makes no classical pointwise second-derivative claim at a singularity.

## 3. Exact contact and free boundary from one chain

Let $g_j$ be the gap of $\lambda V_j$, $\epsilon_j=3\lambda2^{-j}\sqrt{B_0}$, $\overline\Omega$ the closed rectangle and $D$ larger than its diameter. On the dyadic grid $P_j$ of $\overline\Omega$ set
$$
\begin{aligned}
c_j(z)&=\min_{p\in P_j}\{|z-p|+j[g_j(p)-\epsilon_j]_+\},\\
o_j(z)&=\min\left(D,\min_{p\in P_j}\{|z-p|+D[1-j[g_j(p)-\epsilon_j]_+]_+\}\right).
\end{aligned}
$$
Then the contact region is the zero set of $c=\lim c_j$ and the relative free boundary is the zero set of $c+o$, $o=\lim o_j$. In fact $c$ is distance to closed contact and $o$ is capped distance to the closure of the positive set. To see the first assertion take grid points within $O(2^{-j})$ of a nearest contact point. The gap is Hölder continuous with exponent $1/2$ by the planar $H^2$ embedding, so the penalty there tends to zero. Conversely any sequence of bounded costs for $c_j$ has only zero-gap cluster points. For $o_j$, a cost strictly below $D$ requires a genuinely open point. Every fixed positive-gap point is approximated by grid points with vanishing penalty. The empty opening case gives $o=D$. Convexity of the rectangle ensures that a segment from one set to the other crosses their relative boundary, so $c+o$ is its capped distance, including isolated contacts. Restrict its zero set to the open plate for the internal free boundary. These tests are valid on area, curve and more irregular contact sets and do not infer contact from pressure alone.

## 4. Forces and pressure

All quantities here are modal, per $G[W]=1$. With $a=g(s)$,
$$
F_N=n a\quad(n<\infty),\quad F_Y=0,\quad
F_X=-m_1((u_1,v_1),(X/x,0)).
$$
The last expression is the polarized membrane work, valid also at hard axial shear. The test changes the axial observation by one, so stationarity yields the sign shown. At finite stiffness it equals $k_{sX}S_X$. Equivalently, writing $\ell_s=\overline{t_1 w_{1,X}+t_2w_{2,X}}/2$, one has $F_X=\ell_s/(M_x+1/k_{sX})$ with zero and hard conventions from Stage 4. No unknown $M_x$ is needed for the membrane-work evaluation. At zero transverse stiffness other translation choices can change the slip without changing the force.

For a smooth test $\psi$ with zero supported-end trace define
$$
R(\psi)=D_1 B(w_1,\psi)-\lambda t_1\int_\Omega w_{1,X}\psi_X
+\tfrac12 t_1 F_X\overline{\psi_X}.
$$
Use the polarized bending form. At hard normal choose a nonnegative smooth cutoff $\chi$ equal to one on the half unit disk and zero outside the unit disk, radially nonincreasing. Set $\chi_j(z)=\chi(2^j(z-s)/R_0)$ with $R_0$ inside the patch. Then
$$
F_N=\lim_j[-R(\chi_j)]_+ .
$$
Indeed $R(\chi_{j_0}-\chi_j)$ increases to the mass of punctured pressure weighted by $\chi_{j_0}$, by monotone convergence. If infinite this gives infinite supporting force. Otherwise [Stage 54](54_PIN_DICHOTOMY.md) gives the finite decomposition into atomless pressure at the pin and the negative point force. No product of infinity and zero is used.

For finite $F_N$ the entire reaction measure satisfies
$$
\boxed{\int\psi\,d\mu=R(\psi)+F_N\psi(s).}
$$
For infinite hard reaction use $R$ only on tests supported away from the pin. This follows by the relative gap variation and reversible common variations, including membrane correction for a hard axial row. [Stages 96](96_WEIGHTED_PRESSURE.md) and [99](99_SUPPORTED_END.md) handle the ends and the free sides by weighted pressure with no end slope reaction. For example all moments of $X(L-X)\mu$ at finite reaction are given by this formula with $\psi=X(L-X)(X/L)^i(Y/b)^j$. They determine the finite weighted measure by polynomial density. Local area and line densities are in [Stage 101](101_AREA_CURVE_PRESSURE.md). Closure of the opening and support of pressure are different observations.

## 5. Stiffness saturation and a posterior check of any proposed load

Keep the desired shear rows and form the Stage 115 polynomial trials at **zero** normal stiffness. Let $A_0$ include the shear work and let $H$ be the hard stress from (115.2). For $0\le\tau\le H$ the exact required normal stiffness is
$$
n_{\min}(\tau)=\sup_{i:a_i>0}
\frac{[\tau G[T_i]-A_0[T_i]]_+}{a_i^2},\qquad a_i=a(T_i).
$$
Compute by increasing finite maxima, with zero default and infinity allowed. At zero opening the hard inequality already holds. Any strict violation on a positive opening persists on nearby trials, proving sufficiency as well as necessity. Above $H$ the target is impossible. At $H$ this gives the exact saturation threshold, including infinity. The full response is monotone and concave in finite stiffness at fixed other inputs by the infimum of affine quotients. The right and left slopes in normal stiffness at an interior positive value are respectively the minimum and maximum of $a(W)^2$ over all $G$-unit winners, by comparing winners in both directions and strong subsequential compactness. The same argument for physical axial stiffness uses $S_X(W)^2$ in the uncondensed formulation.
