# Stage 122 — Plate contact at a fixed excess load

[Fixed-load criterion](120_FORCE_THRESHOLD.md) · [Plate kernel](60_PRESSURE_COLLAPSE.md) · [Pressure tightness](72_PRESSURE_TIGHTNESS.md) · [Nearest contact](78_EXCESS_LENGTH_CURVATURE.md)

Use the original continuum model, zero maximal independent normal flux and the notation of Stage 120. Keep the physical shear patch fixed, with $k=k_{sX}/(1+M_x k_{sX})$ including both endpoints. Free relative transverse translation cancels the other shear row. Put $D_r=D_1D_2/(D_1+D_2)$. Lengths inside logarithms use fixed local units.

## 1. A plate-specific necessary pattern

Take any $U\in E$, $F=F_N(U)$, fixed $f>F$, $x_i\to BU$ and $Z_i=Z_{x_i,f}$ with positive openings $a_i$. Negativity of $j_f(x_i)$ suffices for positivity. Write $\ell_i$ for the distance from the pin to the nearest zero of $g_i=g_{Z_i}$. Then
$$
\boxed{\frac{8\pi D_r a_i}{\ell_i^2\log(1/\ell_i)}\to F.} \tag{122.1}
$$
If $F>0$, choose a sufficiently small fixed closed disk centered at the pin. The diameter $d_i$ of **all gap zeros in this disk** is eventually positive and satisfies
$$
\boxed{\frac{\log(1/d_i)}{\log(1/\ell_i)}\to\frac{f}{f-F}.} \tag{122.2}
$$
In particular $d_i=o(\ell_i)$. This exponent concerns the diameter, not the radius from the pin. No circular contact, fixed direction, smooth free boundary, or pressure density is assumed.

## 2. Local equation and the nearest zero

The fixed-load projection converges strongly to $U$ since $f>F$. Translate the pin to zero. Test the variational inequality in a disk strictly inside the patch with $(D_2,-D_1)\psi/(D_1+D_2)$. Its average slope vanishes. The physical $Q$ and the finite source coordinates in $B$ give
$$
D_r\Delta^2 g_i=\mu_i-N_i\delta_0+q_i,\qquad N_i=f+Ma_i,
$$
where $q_i$ converges strongly in local $L^2$. Indeed all lower terms are linear combinations of longitudinal second derivatives of $Z_i$ and the fixed modes defining $B$, with converging coefficients. The positive distribution $\mu_i$ is supported on zeros by reversible testing off contact. At the limit the residual is $\mu-F\delta_0$ after removing the limiting volume term, with $\mu$ locally finite and atomless at zero by Stage 54. Consequently $\mu_i\to\mu+(f-F)\delta_0$ locally weakly by positive cutoff testing. Thus $\ell_i>0$ tends to zero.

Stage 72 (72.3) applies with the numerical scale $n_i=N_i/a_i$. Its proof uses only the displayed equation, positivity, double zeros, the limiting measures and $a_i=N_i/n_i$, not a buckling eigenvalue equation. In particular for every $\epsilon>0$ some fixed $C$ gives
$\liminf\mu_i(B_{C\sqrt{a_i}})\ge f-F-\epsilon$.
The corresponding nearest-zero double-contact estimate of Stage 78 gives
$$
\limsup N_i\ell_i^2/a_i\le K_* D_r . \tag{122.3}
$$
Here $K_*$ is the explicit constant in (78.1). Its proof uses the same local inputs.

For detail on the logarithmic coefficient, choose a fixed smooth cutoff $\chi$ equal to one near zero, supported within a disk of radius less than one. Put $m_i=\int\chi\,d\mu_i$. In any direction $e$ the fundamental solution $|z|^2\log|z|/(8\pi)$ gives
$$
8\pi D_r g_i(re)=A_i+B_i(e)r+r^2 C_i(r,e),\qquad A_i=8\pi D_r a_i ,
$$
$$
C_i=(m_i-N_i)\log r+\int K(|z|/r,e\cdot\hat z)\chi\,d\mu_i+O(1).
$$
The smooth remainder has uniform $C^{2,\alpha}$ bounds for each fixed cutoff by interior $W^{4,2}$ estimates after subtracting the potentials. Stage 60 gives $K(t,x)=\log^+t+O(1)$ uniformly (use continuity for $t\le1$), and Stage 72 gives bounded $tK_t$. Thus $|r\partial_r C_i|\le C$. At any zero $re$ in a smaller disk the radial derivative vanishes, so
$$
A_i/r^2=C_i(r,e)+r\partial_r C_i(r,e). \tag{122.4}
$$
At $r=\ell_i$ the right side is at most $O(1+\log(1/\ell_i))$. In particular $\sqrt{a_i}/\ell_i=O(\sqrt{\log(1/\ell_i)})$. The integral of $\log^+(|z|/\ell_i)$ divided by $\log(1/\ell_i)$ therefore vanishes on $B_{C\sqrt{a_i}}$ for each fixed $C$. Outside, its upper limit is at most $\int\chi\,d\mu+\epsilon$ by tightness and the unit support radius. The lower bound is zero. Since $N_i-m_i\to F-\int\chi\,d\mu$, first let $\epsilon$ decrease and then shrink the fixed cutoff. This proves (122.1), including $F=0$.

## 3. Two-point gradient balance for positive hard force

For $F>0$ the hard gap has leading term $F r^2\log(1/r)/(8\pi D_r)$ uniformly in direction. This follows by the same kernel bounds with $A=B=0$, since the hard gap has a minimum at the pin and $\mu$ has no pin atom. In particular a closed disk strictly inside the patch has no other hard zeros. Choose $\chi$ supported inside this disk. All zeros in the disk tend uniformly to zero by uniform convergence and $\mu$ vanishes there. The lower bound $K\ge-C$ and (122.4) show that every such zero has
$$
8\pi D_r a_i\ge(F-o(1)) r^2\log(1/r).
$$
Together with (122.1) and monotonicity of $r^2\log(1/r)$ near zero this gives $r/\ell_i\to1$ uniformly. The cutoff mass tends to $f-F>0$ and all local zeros lie where $\chi=1$.

There can be no positive atom of $\mu_i$ at a zero away from the pin. In a disk avoiding the pin, center the same kernel expansion at the putative atom of mass $m>0$. Its term in the radial quadratic coefficient is $m\log r$. The remaining measure contributes $o(|\log r|)$ by shrinking the cutoff around the atom after subtracting it, as above. The affine terms vanish by the minimum, contradicting nonnegativity. Hence $d_i>0$ eventually.

Let $P,Q'$ realize this diameter and $e=(P-Q')/d_i$. Subtract their zero gradients, take the component along $e$, and divide by $d_i$. For $\Phi(z)=|z|^2\log|z|$, the divided gradient difference of $\Phi(\cdot-z)$ is
$$
2\int_0^1\log|Q'+t(P-Q')-z|\,dt+O(1).
$$
Indeed the remaining Hessian terms are bounded and the logarithmic singularity on a line is integrable. For every local pressure point the integral equals $\log d_i+O(1)$ uniformly. The upper bound follows from the diameter and the lower bound by projecting onto the chord and using $\int_0^1\log|t-b|\,dt\ge-1-\log2$ for real $b$. For the pin it equals $\log\ell_i+O(1)$: if $d_i<\ell_i/2$ use the triangle inequality, otherwise use the same chord estimate and $d_i=O(\ell_i)$. The regular part has bounded Hessian. Consequently
$$
m_i\log d_i-N_i\log\ell_i=O(1).
$$
Division by $\log\ell_i$ proves (122.2). This argument uses the sign and logarithmic Hessian of the plate Green kernel, information absent in Stage 121's abstract examples.

## 4. Consequences for the actual inverse law

Write $H(s+y)$ for hard stress with **only** the normal point displaced and set
$$
C_{\log}=\limsup_{y\to0}\frac{[H-H(s+y)]_+}{|y|^2\log(1/|y|)},\qquad
C_2=\limsup_{y\to0}\frac{[H-H(s+y)]_+}{|y|^2}.
$$
If Stage 120 fails at fixed $f>F_*$ and $x_i\to BU$, the nearest zero makes $Z_i$ a hard trial at the displaced pin. Since $G[Z_i]\to1$,
$$
H-H(s+\ell_i e_i)\ge -Q[Z_i]/G[Z_i]>2 f a_i/G[Z_i].
$$
Hence for $F>0$ one needs $C_{\log}\ge f F/(4\pi D_r)$ by (122.1). For $F=0$ one needs $C_2\ge 2 f^2/(K_* D_r)$ by (122.3). If $F_{\min}=\min_E F_N>0$, Stage 120 therefore yields
$$
F_*^2\le\liminf n(H-\lambda_n)\le\limsup n(H-\lambda_n)
\le\max\{F_*^2,(4\pi D_r C_{\log}/F_{\min})^2\}.
$$
In particular $4\pi D_r C_{\log}\le F_* F_{\min}$ suffices, allowing a nonzero logarithmic curvature budget at arbitrary index. Alternatively for any hard forces, finite $C_2$ eliminates every positive-force obstruction, leaving the upper bound $\max\{F_*^2,K_*D_r C_2/2\}$ by the zero-force test. Whenever these bounds coincide, the normalized force law follows by Stage 76 secants.

The local identities are unconditional for the specified fixed-load sequences. They do not prove that the curvature budgets hold at every site. A positive-force failure would require the shrinking contact cluster (122.2) together with sufficient hard stress loss. At zero force the leading logarithmic coefficient in (122.1) vanishes and the diameter argument no longer isolates the contact. Neither case has been universally excluded.
