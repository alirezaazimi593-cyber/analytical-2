# Stage 120 — Exact upper endpoint from fixed-force projections

[Hard envelope](119_HARD_ENVELOPE.md) · [Lower trial](50_HARD_NORMAL_MODE_SELECTION.md) · [Singular example](121_SINGULAR_EXAMPLE.md)

Keep the actual two-plate continuum, $K,G,Q,H,a,B,M,A,V_x,p,S,\mathcal R$ of Stage 119. In particular $A=Q+|B|^2+Ma^2$ is coercive. The energy includes the axial patch term $k\ell_s^2$, $k=k_{sX}/(1+M_x k_{sX})$ including the hard endpoint. The freely translating transverse row has zero force. Use zero maximal normal flux, so $F_*<\infty$. The limit below concerns $n(H-\lambda_n)$, not the term after a nonzero square-root coefficient.

## 1. A fixed-load problem on the full contact cone

For $f\ge0$ define
$$
J_{x,f}(Z)=A[Z]-2x\cdot BZ+|x|^2+2f a(Z),\qquad
Z_{x,f}=\arg\min_K J_{x,f},\qquad j_f(x)=J_{x,f}(Z_{x,f}).
$$
This uses a prescribed compressive point load in the gap variable, with no varying physical spring. It is an auxiliary coercive problem. Its solution is the $A$-metric projection of the Riesz representative of $x\cdot B-f a$ onto $K$. Testing the two variational inequalities against each other proves Lipschitz dependence on both parameters. Testing against zero and twice the solution gives $j_f(x)=|x|^2-A[Z_{x,f}]$. In particular $j$ is continuous, nondecreasing in $f$ and $j_f\le p$.

Put $b(x)=\inf\{f\ge0:j_f(x)\ge0\}$. This threshold is **finite at every x**, including singular sources. Indeed as $f\to\infty$ the minimizers are bounded by coercivity, their openings tend to zero and every weak limit minimizes the hard problem by lower semicontinuity and the upper test $V_x$. Thus $j_f(x)\uparrow p(x)$, sufficient if $p(x)>0$. Otherwise $x=BU$ for a possibly scaled hard winner or zero. Then $V_x=U$ and $J_{x,f}(U)=0$. Nonnegativity of the minimum is equivalent by convexity to $Q(U,\cdot)+f a\ge0$ on $K$, so $b(x)=F_N(U)$ with zero at the origin. Continuity in $f$ gives attainment. For regular $x$, $b(x)\le f_x$ since that supporting force makes $V_x$ the full minimizer.

## 2. Formula without a stiffness sweep

With extended nonnegative values define
$$
L=\lim_{\epsilon\downarrow0}\sup_{\operatorname{dist}(x,S)<\epsilon} b(x).
$$
Then
$$
\boxed{\limsup_{n\to\infty} n(H-\lambda_n)=L^2.}\tag{120.1}
$$
In particular $L\ge F_*$. For an actual $G$-unit winner $W$ take $x=BW$, $N=na(W)$ and $\delta=H-\lambda_n$. Since $J_{x,b(x)}(W)\ge0$,
$$
n\delta+(1-M/n)N^2\le2 b(x) N .
$$
Compactness brings $x$ to $S$, so completing the square gives the upper bound.

For the converse let $0<f<L$ and take $x_i\to BU$ with $U\in E$ and $j_f(x_i)<0$. If $f<F_*$ the lower bound follows directly from Stage 50. Otherwise $Z_i=Z_{x_i,f}\to U$ strongly by Lipschitz dependence and the supporting inequality at $U$. Its opening $a_i$ is strictly positive by hard stability and tends to zero. Set $n_i=M+f/a_i$. Then
$$
-Q[Z_i]-n_i a_i^2>f a_i+|BZ_i-x_i|^2,
\qquad n_i(H-\lambda_{n_i})\ge n_i f a_i/G[Z_i]\to f^2
$$
where the arrow applies to the lower bound. Let $f$ increase to $L$, including unbounded $L$. The case $L=0$ follows from the upper bound.

Consequently the predicted inverse law and convergence of every normalized normal force hold **if and only if** for every fixed $f>F_*$, $j_f$ is nonnegative in some neighborhood of $S$. Sufficiency uses Stage 50 and the concavity secants of Stage 76. Necessity follows from (120.1). This tests the predicted coefficient, not uniqueness at a different value.

## 3. What the singular pattern must do

For each fixed $f>F_*$, all regular sources sufficiently near $S$ have $j_f=p$, by Stage 119 and compactness. If $L>F_*$ then for each $F_*<f<L$ the open set $\{j_f<0\}$ accumulates at $S$ and consists locally only of singular sources. At every such point the exact release exceeds the entire hard margin,
$$
A[Z_{x,f}]-A[V_x]>p(x).
$$
This follows by subtracting the two stationary values. There is also a quantitative ball test. Put $D=BZ_{x,f}-x$ and $h=-j_f(x)>0$. Reusing the same trial at $x+v$ gives $j_f(x+v)\le-h-2D\cdot v+|v|^2$. Thus the whole ball centered at $BZ_{x,f}$ of radius $\sqrt{|D|^2+h}$ has negative value. Along $x\to S$ these balls shrink to the critical set by the Lipschitz projection property. This refines the regular-source exclusion in (119.3) by specifying the required load and sign on the singular side.

Conversely, an open set of infinite supporting reactions alone is insufficient. It only guarantees $j_f<p$ for each finite $f$. It need not imply $j_f<0$. [Stage 121](121_SINGULAR_EXAMPLE.md) separates the two questions in cone geometry. The missing plate result is a uniform control of this release relative to $p(x)$ at singular sources near $S$. No such estimate for arbitrary unequal plates is assumed here.
