# Stage 165 — A null direction must also have zero pin slope on regular pressure curves

[Signed tilt](161_SIGNED_TILT.md) · [Zero reaction](163_EXTERIOR_GROWTH.md) · [Pressure curvature](164_PRESSURE_CURVATURE.md)

We prove an exclusion theorem even when the augmented second variation has null directions beyond the mode. This is a contact regularity regime, with no dimension ratio or spectral index restriction. Keep the same physical shear and normal model.

## 1. Assumptions and result

Fix $U\in E$ eligible in the sense of Stage 163. Assume the following at this mode only.

* Besides the supported ends and pin the zeros consist of finitely many disjoint smooth embedded closed curves $\Gamma$ strictly inside the plate away from the pin. The gap dominates a positive constant times distance to the supported ends near those ends, and stays positive on the remaining free sides.
* In signed normal coordinates $(s,r)$ on each curve (here $s$ denotes arclength), $g_U(s,r)=\kappa(s)r^2/2+O(|r|^{2+\alpha})$ uniformly. The pressure there is $\rho(s)\,ds$. Both $\kappa,\rho$ are positive Hölder functions of exponent $0<\alpha\le1$. The residual on the full bending space is $Q(U,Z)=\int_\Gamma \rho g_Z\,ds-F_N(U)a(Z)$.

Use the linear space and quadratic form
$$
X=\{Z:a(Z)=0,\ g_Z|_\Gamma=0\},\qquad
J[Z]=Q[Z]+\int_\Gamma(\rho/\kappa)|\partial_r g_Z|^2\,ds .
$$
Then $J\ge0$ on $X$. Its kernel there is finite dimensional, contains $U$, and each kernel gap has a well-defined gradient at the pin. If
$$
\boxed{Z\in X,\quad J[Z]=0,\quad G(U,Z)=0,\quad
\nabla g_Z(0)=0\quad\Longrightarrow\quad Z=0,} \tag{165.1}
$$
the local threshold limsup is $F_N(U)$. Thus a failing sequence at such a mode needs a nonzero null direction invisible to **both** components of the gap slope. This test allows up to two independent null directions after removing $U$. It requires no definability of the exterior projection.

## 2. Nonnegative second variation

First take smooth $Z\in X$ vanishing near the pin. In the tube use a smooth function $b(s)$ strictly above $|\partial_r g_Z(s,0)|^2/(2\kappa(s))$, extended constantly along normals with a nonnegative smooth cutoff. For small $\epsilon>0$, $U+\epsilon Z+\epsilon^2 P b$ is feasible and pinned. Indeed the least quadratic gap after tilt is $-\epsilon^2|\partial_r g_Z|^2/(2\kappa)$ and all possibly negative points have $|r|=O(\epsilon)$ by the uniform lower bound. The supported-end margin and compact positivity handle the rest. Hard nonnegativity and $Q(U,Z)=0$ give $Q[Z]+2\int\rho b\ge0$. Approximate the threshold from above uniformly.

For general $Z$ only its **gap** must vanish near the pin. This can be achieved by the logarithmic cutoff of Stage 59 since the gap is pinned. Smooth approximation preserving supported traces follows by odd extension across the two ends, extension across free sides and mollification, retaining a smaller gap hole. Restore the zero curve traces by a smooth-data right inverse of $H^2\to H^{3/2}(\Gamma)$ supported in the tubes. For example in periodic arclength extend Fourier mode $j$ by multiplying by $\chi((1+|j|)r)$ with a fixed smooth unit cutoff supported inside the tube. Its squared $H^2$ cost is bounded by $C(1+|j|)^3$ per squared coefficient. This proves density for the gap requirement. Common displacements need only be approximated in bending norm since they change no sign constraint. Thus $J\ge0$ on $X$. The curve derivative trace is compact into $L^2$ by the trace theorem, so coercive bending plus compact terms gives finite nullity. For a null vector $J(Z,Y)=0$ for every $Y\in X$ by polarization. Compact relative tests in a disk about the pin vanishing at zero imply a local biharmonic equation with $L^2$ volume and one point mass. The representation (161.1) therefore gives a gradient.

## 3. A quantitative exterior inequality

For any small pinned variation $h$ with $g_{U+h}\ge0$ in the tubes put $d=\|h\|_{H^2}$, $v=\partial_r g_h(s,0)$. If $\int_\Gamma\rho g_h\,ds=O(d^2)$, then for some $\eta>0$
$$
Q[U+h]\ge J[h]-O(d^{2+\eta}),\qquad J[h]\ge -O(d^{2+\eta}). \tag{165.2}
$$
All constants can depend on the fixed upper bound for the pressure integral divided by $d^2$.

First $\|v\|_{L^4}\le C d$ by the one-dimensional $H^{1/2}$ trace embedding. Test positivity at $r=-v/\kappa$ clipped to $|r|\le d^{3/4}$, using the continuous gap and almost every normal slice. The loss from clipping the quadratic minimum is at most $C\int_{|v|>c d^{3/4}}v^2=O(d^{5/2})$. The integrated Taylor error of $g_U$ is at most $C d^{3\alpha/4}\int v^2$. The remainder for $g_h$ is bounded on each slice by $C|r|^{3/2}\|\partial_{rr}g_h(s,\cdot)\|_2$, giving integrated error $O(d^{1+9/8})$. Thus $2\int\rho g_h\ge\int(\rho/\kappa)v^2-O(d^{2+\eta})$. Expansion about $U$ gives the first inequality.

For the second, average $h$ under small tangential shifts in each disjoint tube. Use the smooth diffeomorphism $(s,r)\mapsto(s+\tau\chi(r),r)$ equal to a pure shift near zero and identity near tube boundaries, and a nonnegative smooth unit mollifier on $|\tau|\le\sigma$. Denote the average by $h_\sigma$. Then
$$
J[h_\sigma]\le J[h]+C\sigma^\alpha d^2.
$$
Indeed bending is convex and each pulled-back bending energy differs by $O(\sigma d^2)$ by change of variables. The $H^1$ difference is $O(\sigma d)$ by integration of the transport derivative, sufficient for the geometric and patch terms. The curve derivative is averaged by arclength translations, so Jensen and the Hölder coefficient give the indicated error. The trace of the gap on the curve has $L^1$ norm $O(d^2)$ by positivity and the lower density bound. Its tangential convolution has $H^2$ norm $O(d^2\sigma^{-5/2})$ by the scaled $L^2$ norms of the first two derivatives and the mollifier. Subtract this trace with a fixed normal cutoff via $P$ to obtain a field in $X$. With $\sigma=d^{1/4}$ the correction has norm $O(d^{11/8})$. Boundedness of the quadratic form and nonnegativity on $X$ prove the second inequality after reducing $\eta>0$.

## 4. Excluding the last tilt

If the local threshold exceeds $F=F_N(U)$, choose fixed $f>F$ and sources $x_i\to BU$ with $j_f(x_i)<0$. The exterior inequality forces $e_i<0$ since $f>b_{x_i}$ eventually. Rescale $V(x_i)$ and $x_i$ together by $1/G(U,V(x_i))\to1$ to arrange $G(U,h_i)=0$ for $h_i=V(x_i)-U$. The load in the negative test scales by the same factor, so one may decrease it to any fixed value strictly between $F$ and $f$ for late indices by monotonicity. The signed projection is positively homogeneous.

Write $d_i=\|h_i\|>0$. Since $Q[U+h_i]+|BV(x_i)-x_i|^2<0$, the pressure integral is $O(d_i^2)$, the source mismatch is $O(d_i)$ and $|x_i-BU|=O(d_i)$. By (165.2),
$$
0<-e_i\le C d_i^{2+\eta},\qquad J[h_i]\le C d_i^{2+\eta}.
$$
Extract $h_i/d_i\rightharpoonup Z$. Its curve trace vanishes by positivity, the pressure integral and compact trace convergence. Thus $Z\in X$, $G(U,Z)=0$ and $J[Z]=0$ by weak lower semicontinuity. It is nonzero since otherwise the compact negative term vanishes while the bending norm is bounded below. Moreover the tilt divided by $d_i$ tends to $\nabla g_Z(0)$: the normalized local equations have bounded $L^2$ densities and bounded point coefficients by the source bound and Stage 161. Subtracting the fundamental solution gives local $W^{4,2}$ boundedness and compact gradient convergence. By (165.1), $t_i\asymp d_i$.

Now $d_i^{2+\eta}=o(t_i^2/\log(1/t_i))$. The strictly positive loaded cost in (161.2) or (163.3) contradicts the negative test. This proves (165.1)'s consequence. Combined with Stage 120 the local tests can be checked separately at each mode. Area contact, vanishing pressure density, singular endpoints and slope-invisible null vectors are not eliminated by this curve theorem.
