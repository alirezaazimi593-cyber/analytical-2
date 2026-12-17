# Stage 60 — Concentration of pressure and the inverse coefficient from site regularity

[Pin dichotomy](54_PIN_DICHOTOMY.md) · [Earlier growth criterion](59_INVERSE_CLUSTER.md) · [Checks](../verification/pressure60_61.py)

## 1. Scope

Keep the Stage 49 split between normal point $p$ and shear footprint center $s$. Evaluate the physical problem at $p=s$, but in the following **site test only** vary $p$ while freezing the shear patch. Let $H(p)$ denote the hard-normal stress with this convention. The spring stress at the original point is $\lambda_n$, and $\delta_n=H(p)-\lambda_n$. All fields are $G$-unit. Use the original bending space and $k=k_{sX}/(1+M_x k_{sX})$ with hard limit $1/M_x$. The transverse row is released by the free translation of Stage 4. There is no assumption on the index, dimensions, number of active rays or growth of the hard energy away from its minimizers.

We prove the following sufficient local condition for a unique finite inverse coefficient:
$$
H(p+y)\ge H(p)-o(|y|^2). \tag{60.1}
$$
Under (60.1),
$$
\boxed{n\delta_n\to F_*^2,\qquad n g_n(p)\to F_*},\qquad
F_*=\max_{W\in E}F_N(W), \tag{60.2}
$$
where $E$ is the normalized hard critical set. If every hard mode has strictly positive finite force, the weaker condition
$$
H(p+y)\ge H(p)-o(|y|^2\log(1/|y|)) \tag{60.3}
$$
suffices. Lengths inside logarithms use fixed local units. A local minimum in the independent pin coordinates satisfies (60.1). A local maximum does not automatically satisfy it.

## 2. A signed radial derivative of the kernel

Use the Stage 54 kernel with $t=|\xi|/r$, $x$ the directional cosine and $L=1+t^2-2tx$:
$$
K=\tfrac12 L\log L-t^2\log t+(2\log t+1)tx,\qquad
D=tK_t=(t^2-tx)\log(L/t^2)+2tx .
$$
For every $t\ge1$ including the limiting coincident point,
$$
\boxed{D\ge c_0=1-\log 2>0,\qquad |K-\log t|\le C .} \tag{60.4}
$$
Indeed set $a=1/t$ and $v=L/t^2\in[0,4]$. Then
$$
D/t^2=\tfrac{1+v}{2}\log v+1-v+a^2(1-\tfrac12\log v).
$$
For $v\ge1$ the first two terms together are nonnegative by $\log v\ge2(v-1)/(v+1)$. For $v<1$, $a^2\ge(1-\sqrt v)^2$. Substituting this lower value gives $2(\sqrt v\log\sqrt v+1-\sqrt v)\ge(1-\sqrt v)^2$ by convexity with second derivative at least two in $\sqrt v$. The remaining coefficient of $a^2-(1-\sqrt v)^2$ is at least one. At coincidence take the continuous limit in the original derivative. Finally $K-\log t=1/2+t^2(v\log v-v+1)/2$ is bounded since $|v-1|\le3/t$ and the entropy is bounded by a constant times $(v-1)^2$ on $[0,4]$.

## 3. The length forced by excess pressure

Take any sequence $n\to\infty$ of actual finite modes converging strongly in $H^2$ to a hard mode $W$ with finite reaction $F$. Compactness is as in Stage 55. Write $a_n=g_n(p)$, $N_n=n a_n$. Suppose along this sequence
$$
N_n\ge F+\eta,\qquad \eta>0. \tag{60.5}
$$
We will prove that the distance $l_n$ to the nearest contact satisfies
$$
l_n\to0,\qquad n l_n^2\le C,\qquad
n l_n^2\log(1/l_n)\le C\quad\text{if } F>0 \text{ and }N_n\text{ is bounded}. \tag{60.6}
$$
In fact the estimate with the logarithm below will first be obtained with an extra factor $N_n$ on the right, which is useful when $N_n$ is unbounded.

Translate $p$ to zero. On a disk strictly within the footprint,
$$
D_r\Delta^2 g_n=\mu_n-N_n\delta_0+f_n,\qquad \|f_n\|_2\le C ,
$$
where the positive pressure is supported on zeros and the prestress forcing converges in $L^2$. The shear term on compact lifts vanishes exactly. For a fixed smooth cutoff $0\le\chi\le1$ equal to one near zero the mass $M_n=\int\chi\,d\mu_n$ satisfies
$$
M_n-N_n\to\int\chi\,d\mu-F
$$
by distributional convergence, with the hard pressure extended by zero at the pin. Choose the disk small enough that $\int\chi\,d\mu$ is as small as desired. Applying the same argument to arbitrarily small cutoffs and (60.5) gives $l_n\to0$. Also $a_n>0$ so $l_n>0$.

Use $\Gamma(z)=|z|^2\log |z|/(8\pi)$ to write
$$
D_r g_n=\Gamma*(\chi\mu_n)-N_n\Gamma+h_n .
$$
On a smaller fixed disk $\|h_n\|_{C^{2,\alpha}}\le C(1+N_n)$ for any fixed $0<\alpha<1$. Indeed the potential has local $L^2$ norm bounded by the mass times a uniform translate bound, and the remainder has biharmonic source $f_n$ there. Interior $W^{4,2}$ estimates give the claim. In particular $g_n$ is continuously differentiable since the gradient of the kernel is continuous. Along the unit direction $e$ to a nearest zero write
$$
8\pi D_r g_n(re)=A+B r+r^2 C_n(r),\qquad A=8\pi D_r a_n .
$$
The slope $B$ can depend on $n$ and $e$. Subtracting the affine terms of the representation gives
$$
C_n(r)=(M_n-N_n)\log r+\int K(|\xi|/r,e\cdot\hat\xi)\chi\,d\mu_n+H_n(r),
$$
where $H_n(r)=H_n(0)+O((1+N_n)r^\alpha)$ and $rH_n'(r)=O((1+N_n)r^\alpha)$ by Taylor's theorem. For $r\le l_n$ all source radii in the integral are at least $r$. Differentiation at $l_n$ is valid by continuity of the kernel gradient for fixed $n$. By (60.4),
$$
l_n C_n'(l_n)\le(1-c_0)M_n-N_n+O((1+N_n)l_n^\alpha)\le-c_1N_n
$$
for some $c_1>0$. Choose the cutoff mass error small compared with $c_0\eta$ before taking $n$ large. Also for $0<\theta<1$,
$$
|C_n(\theta l_n)-C_n(l_n)|\le C N_n(1+|\log\theta|),
$$
since $K-\log t$ is bounded and $1+N_n\le(1+1/\eta)N_n$.

At the contact both value and derivative vanish. Eliminating $C_n(l_n)$ gives $B l_n=-2A+l_n^3 C_n'(l_n)$. Evaluate at $\theta l_n$ and eliminate the same value again:
$$
0\le A(1-\theta^2)+(\theta-\theta^2)B l_n+
\theta^2 l_n^2[C_n(\theta l_n)-C_n(l_n)] .
$$
Choose a fixed $\theta>0$ small enough that the last upper error is at most $c_1(\theta-\theta^2)N_n l_n^2/2$. This gives $N_n l_n^2\le C A$ and hence $n l_n^2\le C$.

For $F>0$ choose $\chi$ also with hard mass below $F/4$. The lower bound on $K$ gives
$$
C_n(l_n)\ge (F/2)\log(1/l_n)-C N_n
$$
for all large $n$. Use the contact value alone to remove $B$ at $\theta=1/2$. Then
$$
0\le A/2-l_n^2 C_n(l_n)/4+O(N_n l_n^2).
$$
Consequently $l_n^2\log(1/l_n)\le C N_n/n$, proving the last part of (60.6) and its stated extension.

## 4. Force selection

Either lower support condition implies zero independent normal slope for every active hard mode: use opposite directions in the Stage 49 minimum derivative. By Stage 54 each force is finite. Under (60.5) the finite mode itself is admissible at the displaced hard pin $p+l_n e$, with the very same shear energy. Therefore
$$
0\le\delta_n+N_n^2/n\le H(p)-H(p+l_n e). \tag{60.7}
$$
Under (60.1) the right side is $o(1/n)$ by (60.6), which contradicts $N_n\ge\eta$. Under (60.3) with $F>0$ it is $o(N_n/n)$ by the extended estimate, again impossible. Thus along every subsequence converging to $W$ one has $\limsup N_n\le F_N(W)$. Conversely $M_n\ge0$ and the cutoff identity with successively smaller supports give $\liminf N_n\ge F_N(W)$.

This argument also proves uniform boundedness of actual $N_n$ for large $n$ by subsequence compactness. Hard forces are bounded as well: for hard $W_j\to W$ the analogous cutoff comparison alone need not bound excess, so use the next energy argument first. Let $L=\limsup_{n\to\infty}\sup N_n$ over normalized critical fields, finite and attained as a subsequential limit $F_N(W)$. The stress is locally absolutely continuous in $n>0$ by concavity. Wherever differentiable, $\lambda_n'=a_n^2$ for every active mode by the touching affine trial. Thus $n\delta_n\le(L+\epsilon)^2$ for all sufficiently large $n$ by integrating to infinity. The Stage 50 lower trial gives $\liminf n\delta_n\ge\sup_E F_N^2\ge L^2$, proving attainment and the stress limit. Finally concavity bounds $n^2\lambda_n'$ from either side by secants to $(1\pm h)n$ even for any active supergradient at a corner. Their limiting bounds are $L^2/(1+h)$ and $L^2/(1-h)$, so all forces converge to $L$. This proves (60.2).

## 5. Almost-everywhere scope and exceptions

For a fixed patch, the independent hard stress $H(p)$ is locally semiconcave while $p$ stays strictly inside the patch. Use a smooth inner translation supported in the patch as in Stage 49. The averaged derivative is unchanged, and the remaining coefficients have uniformly bounded second derivatives in the translation parameter on bounded-energy trials. Testing the translated hard mode at both displacements gives the local upper second-difference bound. By [Alexandrov's theorem for semiconcave functions](https://www.math.toronto.edu/mccann/papers/cms.pdf), there is a second-order expansion almost everywhere. At almost every point of the set where every hard force is finite, the gradient is zero by Stage 49 and the Hessian is zero as well. To see the latter, take a density point of this set with a second-order expansion. At nearby points of the set the gradient is zero. For each unit direction choose such points $p+r e+o(r)$ by density. The semiconcavity upper tangent there, evaluated a further $\pm h r v$ away, and the second-order expansion at $p$ imply $|h\,v^T D^2H(p)e|\le C h^2$ for any unit $v$ after division by $r^2$ and passage to the limit. Send $h$ to zero. Equivalently use the measurable stationary set, since zero independent gradient is equivalent to all finite reactions by Stages 49 and 54. This proves (60.1) almost everywhere on that set. On the other branch the inverse quantity diverges by Stage 50 and the square-root law is Stage 55.

This almost-everywhere statement is in the **independent pin coordinate** for a frozen patch. It applies directly to the physical normal-only problem. For nonzero shear an exceptional set in a product space may contain the entire coincident diagonal. At an actual bolt the pointwise test (60.1) or (60.3) remains valid, but no generic diagonal inference is made. Neither test establishes universal uniqueness at a degenerate stationary maximum.
