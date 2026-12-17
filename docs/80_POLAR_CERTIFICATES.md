# Stage 80 — Polar certificates at neutral poles and arbitrary negative index

[Shifted spectrum](79_SHEAR_SHIFTED_INDEX.md) · [Hard forces](72_PRESSURE_TIGHTNESS.md) · [Force dual](52_ALL_INDEX_FORCE_DUAL.md) · [Checks](../verification/polar80.py)

## 1. Splitting off the kernel without projecting the obstacle onto a closed cone

Use Stage 79 supports, $K=\{g\ge0\}$, $a=g(s)$, $G$ geometric work, and $Q=A_0-HG$. The physical shear term in $A_0$ is $k\ell_s^2$, $k=k_{sX}/(1+M_x k_{sX})$ with hard limit $1/M_x$. Free relative transverse translation releases the other row. On a $G$-unit winner the normal and axial forces are $na$ and $k\ell_s$. Keep **all** components in $K$, including bilateral neutral modes.

For $G$-orthonormal bilateral modes $e_j$ at $\alpha_j$, let
$$
x_j(W)=\sqrt{H-\alpha_j}\,G(W,e_j)\quad(\alpha_j<H),\qquad
y_j(W)=\sqrt{\alpha_j-H}\,G(W,e_j)\quad(\alpha_j>H).
$$
Thus $Q[W]=\|y(W)\|^2-|x(W)|^2$ with $x$ finite dimensional and $y$ in a Hilbert space. If no negative direction exists there is saturation at zero. Otherwise for a unit vector $u$ and a scalar $b\ge0$ use the certificate
$$
u\cdot x(W)\le \langle p,y(W)\rangle+b a(W)\quad(W\in K),\qquad \|p\|\le1. \tag{80.1}
$$
This is positivity of one linear functional on the unpinned cone. It is equivalent to $u\cdot x(W)\le\|y(W)\|+b a(W)$ throughout $K$. Indeed each individual test defines a weakly closed constraint on the weakly compact unit ball. If finitely many constraints are inconsistent, the compact convex image of that ball under the finite list of pairings is disjoint from the translated positive orthant of required lower bounds. Strict separation gives nonnegative weights. Summing the tests with these weights violates the scalar inequality since the support of the ball is the norm. Compactness proves the equivalence. No closedness of the image of $K$ under elimination of neutral modes is needed.

In particular for **any finite** $n\ge0$ exact saturation is equivalent to having certificates for every unit $u$ with
$$
\|p\|^2+b^2/n\le1. \tag{80.2}
$$
At zero require $b=0$. Apply the same separation proof to $(y,\sqrt n a)$ and use $a\ge0$ to replace a negative last coefficient by zero. Taking the supremum over $u$ gives precisely $Q+n a^2\ge0$ on $K$. The hard trial realizes equality in the quotient. This gives a dual description, not a finite algorithm for testing continuum positivity.

## 2. A new alternative for the uncovered sign in Stage 79

Assume one negative coordinate, arbitrary neutral multiplicity and zero leading flux. For **each** sign $\sigma=\pm1$ admitting negative work on $K$, allow either the Stage 79 covering hard mode or a certificate (80.1) with $u=\sigma$ and any finite $b$. There is no requirement of strict slack in $\|p\|$. In fact a covering hard mode $V$ itself supplies
$$
p=y(V)/|x(V)|,\qquad b=F_N(V)/|x(V)|
$$
by the supporting inequality for $Q(V,\cdot)$. Signs without negative work use $b=0$ by Section 1.

Then the full inverse law (79.2) holds. To see the new part, at a normalized finite winner $W$ with negative work let $r=|x(W)|$, $N=na(W)$ and $\delta=H-\lambda_n$. By (80.1), $r-\|y\|\le b a$ and $r+\|y\|\le2r$. Consequently
$$
n\delta+(N-br)^2\le b^2r^2. \tag{80.3}
$$
For any subsequence approaching a neutral hard mode, $r\to0$, hence both $n\delta$ and $N$ tend to zero. At a nonneutral hard limit use its own certificate, so $br\to F_N(V)$. Now the Stage 50 lower bound and compactness give $n\delta\to F_*^2$ and $N\to F_*$ for every selection. Saturated subsequences have both quantities zero and force $F_*=0$. At an uncovered sign this proof does not infer finite saturation from zero inverse coefficient. If $\|p\|<1$ on that sign, (80.2) gives the sufficient threshold $b^2/(1-\|p\|^2)$ there.

**Strict extension in cone geometry.** Take coordinates $(x,y,z,a)$, $G=I$, $Q=y^2-x^2$, $H=2$, $K=\{a\ge0,\ y\ge2|x|-a\}$. The normalized hard critical modes lie on the neutral $z$ axis, both signs have negative work and neither is covered. For either sign use $p=b=1/2$. The exact threshold is $1/3$, attained by $x=1,y=1/2,a=3/2$. This illustrates the difference between the hypotheses. It is not a claim that a particular rectangular plate realizes this cone.

## 3. Arbitrary index and a finite algebraic saturation bound

One certificate per sign becomes one per direction. A uniform bound $b\le B$ implies at once $N\le2B\sqrt{H-\alpha_1}$ and $n\delta\le B^2(H-\alpha_1)$ by (80.3). Neutral limits again contribute zero. For nonneutral limits a sufficient local condition is that at each such hard field $V$, for every $\epsilon>0$ all directions in some neighborhood of $x(V)/|x(V)|$ admit certificates with
$$
b\le F_N(V)/|x(V)|+\epsilon .
$$
Indeed use these in (80.3) along the convergent subsequence and send $\epsilon$ to zero. This proves the same two limits at any index with this local condition and a uniform bound for neutral limits. When there are no neutral hard modes the uniform bound is unnecessary.

Here is a finite sufficient test for the uniform bound and even saturation. Supply finitely many vectors $u_i$ (now allowed outside the unit ball) whose convex hull contains the ball, and verify (80.1) for each with $\|p_i\|<1$. Then
$$
n_{\rm sat}\le\max_i b_i^2/(1-\|p_i\|^2).
$$
The enlarged vectors are deliberate. Interpolate certificates by convex combinations in the product ball in (80.2). For $m$ negative coordinates one may use the $2m$ vertices $\pm\sqrt m\,e_i$ in coordinate space by the Cauchy–Schwarz inequality. This formula requires verified polar data, which remain continuum inputs.

## 4. A quantitative obstruction to any missing certificate

For a fixed direction, failure for every finite $b$ is equivalent to the existence of $W_j\in K$ with $u\cdot x(W_j)=1$, $\|y(W_j)\|<1$ and
$$
0\le a(W_j)<(1-\|y(W_j)\|)/j .
$$
This follows by normalizing the violating scalar test in Section 1. At index one and an uncovered sign, every such sequence must escape to infinity in the neutral component. Otherwise $x$ is fixed, $y$ bounded, and the spectral gap above $H$ bounds the positive part in bending norm. Weak compactness then gives a pinned feasible field with the same signed coordinate and $\|y\|\le1$. Hard stability forces equality, contradicting noncoverage. Thus an uncovered sign with bounded neutral components on this normalized slice always has a finite certificate. This argument identifies precisely where a compactness proof can fail. It does not preclude escape for arbitrary plate data or prove an unrestricted special-function formula.
