# 233 — A necessary matching of signed curvature, tilt and excess at zero reaction

[Exterior branch](231_CURVE_INVERSE.md) · [Other sign tests](232_ZERO_SIGN.md) · [Direction test](234_TILT_DIRECTION.md)

Use the analytic zero-reaction setting of Stage 232. We only need the finite observations $e,T,b_x,H_x$ of (161.1) to be definable in the polynomially bounded field of restricted analytic functions near $x_0$. The regular quadratic matrix $H_x$ is analytic in the curve case by the same $H^4$ estimate that gives T. Write
$$
 C=4\pi D_r,\quad t=|T|,\quad L=\log(1/t),\quad
 u=[-b_x]_+,\quad k=\lambda_{\min}(H_x)>0 .
$$
The symbol k here is a local quadratic coefficient, not a shear stiffness. Work on a small compact source ball with $k$ bounded away from zero. Suppose for some fixed $f>0$ there exist $x\to x_0$ with $j_f(x)<0$. Such a sequence is necessary for a positive local crossing limsup at this mode. The main result is
$$
 \boxed{t>0,\quad u>0,\qquad
 \frac{uL}{2Ck}\to1,\qquad
 \frac{(-e)L}{Ct^2}\to1.} \tag{233.1}
$$
In fact $2k(-e)/(u t^2)\ge1-O(\log L/L)$. The tilt T is the gradient of the signed-disk gap at the pin. All logarithms are in fixed numerical units.

## 1. A two-point evaluation norm

On the full bending space with the coercive A of Stage 161 let $\ell_z h=g_h(s+z)-g_h(s)$, $r=|z|$. Uniformly in direction,
$$
 \|\ell_z\|_{A^*}^2=\frac{r^2}{C}\log(1/r)+O(r^2). \tag{233.2}
$$
Translate the pin to zero. Lift the relative function
$$
 R_z(y)=\chi(y)\frac{\Phi(y-z)-\Phi(y)}{8\pi D_r},
 \qquad\Phi(y)=|y|^2\log|y|,
$$
by the bending-weighted relative lift, with a smooth cutoff equal to one on a fixed smaller disk, supported inside the footprint. Use the same name for the lift. The principal operator gives the two point evaluations plus a smooth commutator of $L^2$ norm $O(r)$ on the cutoff annulus by differentiation away from the poles. The $H^1$ norm of the lift is $O(r)$ by local $H^2$ translation of the fundamental solution. Its patch slope mean vanishes and its pin value is $O(r^2\log(1/r))$. The other terms of A are bounded on $H^1$ except the pin penalty. Thus $\|A R_z-\ell_z\|_*=O(r)$ and $(A R_z-\ell_z)(R_z)=O(r^2)$. Completing the dual square gives
$\|\ell_z\|_*^2=2\ell_z R_z-A[R_z]+O(r^2)=\ell_z R_z+O(r^2)$.
Direct evaluation proves (233.2). This argument uses the local biharmonic kernel and retains the global shear and support terms in A.

## 2. Lower cost and the negative logarithmic core

At a negative loaded minimum put $h=Z_{x,f}-V(x)$ and $w=-e/t^2$ when $t>0$. By Stage 232, $t=0$ would imply $e\ge0$ and $j_f\ge0$ locally. Moreover
$$
 A[h]+2(f-b_x)a(h)< w t^2,\qquad a(h)\ge0 .
$$
In particular $w>0$. For any point in the disk put $d=[-g_{V(x)}(s+z)]_+$. Feasibility and the dual norm give
$$
 w t^2\ge \inf_{a\ge0}\left\{
 \frac{[d-a]_+^2}{\|\ell_z\|_*^2}+2(f-b_x)a\right\}.
$$
The minimum is at zero when $d/\|\ell_z\|_*^2\le f-b_x$. The bound remains true with any smaller nonnegative d.

Independently, (163.3) gives $w\ge(C-o(1))/L$. Also $w\to0$. Otherwise for some fixed $\epsilon>0$ the semianalytic conditions $t>0$, $-e\ge\epsilon t^2$ accumulate at the base. Analytic curve selection contradicts (163.2) since the tilt then has finite order along the arc. Thus $t=o(w^N)$ for every fixed N. We next prove
$$
 u\ge (1-o(1))\,2k w. \tag{233.3}
$$

## 3. A subanalytic interpolation argument

We give the elementary selection detail used twice in this analysis. If a relatively compact subanalytic subset of the positive $(v,t)$ plane contains a sequence $v\downarrow0$, $0<t=o(v^N)$ for every N, then it contains $(v,\exp(-a/v))$ for **every** sufficiently small v for any prescribed constant $a>0$. Indeed use finite cell decomposition over v near zero. In a single cell containing a subsequence, a positive lower boundary or a positive graph has a power lower bound by polynomial boundedness of its reciprocal. Hence the cell is a strip with lower endpoint zero and a positive upper endpoint having a power lower bound. This proves the claim. The exponential is used only after the cell has been identified. See the [growth dichotomy used in Stage 163](163_EXTERIOR_GROWTH.md).

If (233.3) failed with fixed relative slack $\delta>0$, project the compact-ball conditions
$$
 0<t=|T(x)|,\quad -e(x)\ge v t^2,\qquad
 u(x)\le(1-\delta)2k(x)v,\qquad v>0
$$
onto $(v,t)$, restricting to small v,t. This is a bounded subanalytic set. It contains the offending pairs with $v=w$. Thus it contains $t=\exp(-(1+\eta)C/v)$ for all small v, choosing $\eta>0$ with $(1-\delta)(1+\eta)<1$.

On these new sources (161.1) has regular quadratic lower bound $k$ before the log correction. For radii at least $K t$ and up to a fixed small radius the corrected coefficient is uniformly positive, since $uL/(2C)\le(1-\delta)(1+\eta)k$. Choose K large so the entire tilt is dominated. In the core subtract the tilt by a first-harmonic cutoff equal to one through $Kt$, decreasing linearly in log radius to zero at a fixed outer radius, with smooth joins as in Stage 161. The squared correction cost is at most $(C+o(1))t^2/L$. There is one additional issue inside $Kt$: if u is positive the negative radial core can persist. Choose $\eta'>0$ so $(1+\eta')(1-\delta)(1+\eta)<1$. For $r\ge t^{1+\eta'}$ the quadratic lower bound still holds. Add the nonnegative compact relative lift of $u r^2\log(1/r)/(2C)$ through radius $t^{1+\eta'}$ with a smooth cutoff at twice that radius. Its bending norm is $O(t^{1+\eta'})$ by radial integration and $uL=O(1)$, negligible even after the cross term. Outside a fixed small radius through the disk boundary the base gap is strictly positive uniformly after shrinking the source ball. Both changes are pinned with zero exterior first variation. Thus $p(x)\le e(x)+(C+o(1))t^2/L<0$ since $vL=(1+\eta)C$. This contradicts hard stability and proves (233.3).

## 4. Quantitative matching

By (233.3) $b_x<0$ eventually. Test feasibility along a unit eigenvector for the **smallest** eigenvalue k of $H_x$, choosing its sign so the tilt is nonpositive. Use radius $r=t L^2$. By (233.2), $|g_h(s+z)|\le O(t^2)+O(t r\sqrt L)$ since $A[h]\le t^2$. Dividing by $r^2$ and using (161.1) gives
$$
 u(L-2\log L)/(2C)\le k+O(L^{-3/2}).
$$
Hence $u=O(1/L)$. With $b_x<0$ take $r=K t/L$ opposite the tilt for a **fixed** sufficiently large K. Use in the scalar cost of Section 2 the lower bound $d_0=tr-O(r^2)$ in place of d. Since $d_0/\|\ell_z\|_*^2\to C/K<f/2$, its minimum is at zero opening. Therefore
$$
 w\ge\frac{C}{L}\left(1-O(\log L/L)\right),\qquad
 u\le\frac{2Ck}{L}\left(1+O(\log L/L)\right).
$$
Together with (233.3) these prove (233.1) and the stated one-sided rate. In particular, if $e=T=0$ has no nearby negative signed coefficient, the earlier sign test suffices; even without that test the specific logarithmic matching above is necessary.
