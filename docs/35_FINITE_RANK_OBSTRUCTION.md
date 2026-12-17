# Stage 35 — What a finite one-bolt field expansion misses

[Force identities](25_FORCE_SIGNS_AND_CONTACT.md) · [Field coordinates](33_CRITICAL_FIELD_COORDINATES.md) · [Joint solution](34_JOINT_SOLUTION_TEST.md)

## 1. Model and reversible equation

Allow all positive lengths $L,b$, thicknesses $t_i$, rigidities $D_i$ and common $0<\nu<1/2$ of the repository model. On $(0,L)\times(-b/2,b/2)$ take $H^2$ deflections with zero end traces at $X=0,L$ and free long edges. Use

$$B[w]=\int(w_{XX}^2+w_{YY}^2+2\nu w_{XX}w_{YY}+2(1-\nu)w_{XY}^2),\qquad G=\sum_i t_i\int w_{i,X}^2=1.$$

The gap $g=w_1-w_2$ is nonnegative. At $s=(x,y)$ take $A_s=s+[-h_x,h_x]\times[-h_y,h_y]$ strictly interior with both half-widths positive. Each physical shear slip averages $u_{1j}-u_{2j}+(t_1 w_{1,j}+t_2 w_{2,j})/2$ over this footprint for $j=X,Y$. Free relative transverse translation cancels the transverse slip. With axial restraint at the hinge, membrane minimization leaves

$$\ell=\tfrac12\overline{t_1 w_{1,X}+t_2 w_{2,X}},\qquad k=(M_x+1/k_{sx})^{-1},\qquad F=k\ell.$$

Here $M_x>0$ is the axial membrane compliance, $k=0$ at zero shear stiffness and $k=1/M_x$ at hard shear. The stress $\sigma$ minimizes $\sum_i D_i B[w_i]+n g(s)^2+k\ell^2$ under the above constraints. Replace the point term by $g(s)=0$ at hard normal restraint. Coercivity gives $\sigma>0$.

Write $D=D_1+D_2$, $T=t_1+t_2$, $W=D_1w_1+D_2w_2$ and let $P$ be arclength measure on the right vertical patch side minus that on the left. Vary the homogeneous energy minus $\sigma G$ in both signs by $(\psi,\psi)$. The gap is unchanged. Integrating the averaged derivative in $X$ gives, in the interior,

$$\Delta^2 W+\sigma\sum_i t_i w_{i,XX}+\frac{TF}{2|A_s|}P=0.\tag{35.1}$$

This cancellation holds for arbitrary contact sets, including a hard pin.

## 2. Strict polynomial error for every stiffness

No normalized minimizing pair consists of two global polynomials. If $g$ is positive somewhere, choose an open disk of positive gap avoiding $s$ and the vertical sides. Independent compact variations give $D_i\Delta^2 w_i+\sigma t_i w_{i,XX}=0$ there and hence everywhere by polynomial identity. For a nonzero polynomial the coefficient $p(X)$ of its highest power of $Y$ satisfies $D_i p''''+\sigma t_i p''=0$. Comparing degrees forces $p$ affine. Both end traces vanish, a contradiction. If $g=0$ everywhere, apply the same proof to (35.1) off the sides with coefficients $D,T$ and the common field.

Thus even after **exact** membrane elimination each fixed finite polynomial space incurs strictly positive stress error. The normalized feasible subset is compact when nonempty. The error stays bounded away from zero over a compact admissible site set for fixed stiffnesses. Otherwise a sequence with vanishing error has a convergent site and polynomial subsequence. Feasibility passes to the limit, including a moving hard pin, and continuity of the exact site stress gives a polynomial minimizer. This also applies to a finite union of such spaces. It supplies no degree-independent margin.

## 3. Local infinite separation rank caused by shear

Finite rank on a rectangle means a finite sum $\sum_{j=1}^r f_j(X)h_j(Y)$ with square-integrable factors. In a minimal representation both families are independent. Smooth compact dual tests exist by density and finite-dimensional linear algebra. Contracting an $H^2$ field against these tests shows each factor belongs to $H^2$.

**If $F\ne0$, $W$ has infinite rank in every neighborhood of each of the four footprint corners.** Restrict to a small rectangle crossing just one vertical side at its endpoint. If the rank were finite, then

$$\Delta^2 W=\sum_j(f_j''''\otimes h_j+2 f_j''\otimes h_j''+f_j\otimes h_j'''').$$

Contract (35.1) against the transverse dual tests. All terms except the first group and the line load give $L^2$ functions of $X$. Consequently each $f_j''''$ equals an $L^2$ function plus a multiple of $\delta_{x\pm h_x}$. Now contract against an arbitrary transverse test and compare the delta coefficients. A linear combination of the continuous $h_j$ would equal a nonzero multiple of the indicator of one side of $y\pm h_y$ almost everywhere across that endpoint. This is impossible. At least one plate therefore requires infinite rank locally.

## 4. Local obstruction from the normal reaction

The half variation omitting the pin, lifted by $(D_2v,-D_1v)/D$, is

$$\mathcal T=\frac{D_1D_2}{D}\Delta^2g+
\frac{\sigma}{D}(t_1D_2 w_{1,XX}-t_2D_1 w_{2,XX})
+\frac{(t_1D_2-t_2D_1)F}{2D|A_s|}P.$$

For finite $n$, $\mathcal T+n g(s)\delta_s$ is positive on nonnegative gaps and vanishes in the open gap by reversible variations. At a hard pin $\mathcal T$ is positive on nonnegative increments vanishing at $s$. In either case it is a locally finite positive measure off $s$ in the interior.

Suppose $g$ has finite rank on a rectangle about $s$ strictly inside the patch. In the proof of Section 3 choose transverse dual tests avoiding $y$ (removing one point preserves density). Contraction of $\mathcal T$ now gives locally finite signed measures in $X$, even across $x$. Subtracting the $L^2$ terms shows each $f_j''''$ is a locally finite signed measure. Exchanging axes gives the same for $h_j''''$. Thus $\mathcal T$ throughout the rectangle is a sum of locally finite product measures with at least one absolutely continuous factor and an $L^2$ density. It has no point atom. This also holds for zero rank.

For $n g(s)>0$ this contradicts $\mathcal T=-n g(s)\delta_s$ near the open pin. For a hard pin the atom-free extension is positive since it is positive off $s$. A smooth cutoff equal to one near $s$ splits any nonnegative admissible gap test into a local part controlled by this measure (approximate compact $H^2$ tests by mollification) and a part vanishing at $s$. Thus zero supporting reaction suffices. Any hard ray requiring positive or unbounded supporting reaction must have infinite gap rank.

For strictly positive finite stiffnesses, finite rank of both plates would therefore imply $F=n g(s)=0$. This pair satisfies both hard conditions with zero connector energy, so by monotonicity the fixed-site stress already equals its double-hard value. A strict deficit from that value rules out every finite-rank minimizing pair.

## 5. A lower bound on omitted longitudinal bending energy

Let $q=\pi/L$, $k_m=mq$ and $w_{i,m}$ denote the whole $m$th longitudinal sine component. Put $H_m=\sum_i D_i B[w_{i,m}]$. The zero end traces permit odd reflection in $H^2$ and hence orthogonal decomposition of bending and geometric work. Set

$$K=\max_i\frac{t_i}{D_i(1-\nu^2)},\quad
U=\frac DT\min\left(\frac{40}{L^2},\frac{10}{L^2}+\frac{24(1-\nu)}{b^2}\right),\quad J=1+UK/q^2.$$

Stage 33 gives $\sigma<U$. Completing the square gives $G_m\le K H_m/k_m^2$. Test the common weak equation with $\psi=\sin(k_m X)$ constant across the width. Cauchy–Schwarz for the two work forms bounds the absolute free contribution by $(1+\sigma K/k_m^2)\sqrt{H_m}\sqrt{DLb/2}\,k_m^2$. The patch contribution has magnitude $T|F d_m|/(4h_x)$ with $\theta_\pm=q(x\pm h_x)$ and $d_m=\sin(m\theta_+)-\sin(m\theta_-)$. Thus

$$H_m\ge c F^2 d_m^2/m^4,\qquad c=\frac{2}{DLb}\left(\frac{T}{4h_x J q^2}\right)^2.$$

Take the four distinct nodes $z=(e^{i\theta_+},e^{-i\theta_+},e^{i\theta_-},e^{-i\theta_-})$ and $V_{aj}=z_j^a$ for $a=0,1,2,3$. Each block of four consecutive differences starting at $m$ is $V$ times the unit vector with entries $(1,-1,-1,1)_j z_j^m/(2i)$. Since $\|V\|_F=4$, its least singular value is at least $|\det V|/4^3$. Summing disjoint blocks and bounding $\sum_{j\ge0}(M+4+4j)^{-4}$ below by its integral gives

$$\boxed{\sum_{m>M} H_m\ \ge\
\frac{c F^2|\det V|^2}{12\cdot4^6(M+4)^3}}\qquad(M=0,1,\ldots).\tag{35.2}$$

This bounds the squared bending norm of the error of **any** first-$M$ longitudinal sine approximation. It does not bound the stress error by the same expression. The determinant stays uniformly away from zero on compact interior site sets for fixed positive patch dimensions.

### Eliminating the unknown force above the common stress

Assume the unequal-plate hypotheses of Stage 25. Let $\lambda_1<\lambda_2$ be the two first stresses and $\mu=\sigma_{\rm next}$ the lowest free stress outside the first thin mode (including the thick first mode). Suppose a certified bracket satisfies

$$C=(t_1\lambda_1+t_2\lambda_2)/T<a\le\sigma\le u<\mu.$$

Write $A=t_1(\sigma-\lambda_1)$, $B=t_2(\lambda_2-\sigma)$, $A_0=t_1(a-\lambda_1)$ and $B_0=t_2(\lambda_2-a)$. For the common positive first shape $\phi$ normalized by $\int\phi_X^2=1$, let $p_i=\int w_{i,X}\phi_X$. Dropping connector work gives $\sigma\ge\lambda_1 t_1p_1^2+\mu(1-t_1p_1^2)$. Stage 25 gives

$$F T\overline{\phi_X}/2=Ap_1-Bp_2,\qquad Bp_2^2\le Ap_1^2.$$

The reverse triangle inequality gives a lower bound $(A-\sqrt{AB})|p_1|$ on the magnitude of the right side. Since $A_0>B_0>0$ and $|\overline{\phi_X}|\le |A_s|^{-1/2}$, both signs of the ray satisfy

$$\boxed{F^2\ge\frac{4|A_s|}{T^2}(A_0-\sqrt{A_0 B_0})^2
\frac{\mu-u}{t_1(\mu-\lambda_1)}.}\tag{35.3}$$

Thus (35.2) needs no unknown field or force given such a bracket and free spectral data. Conservative spectral bounds can also be used by bounding each positive factor in the safe direction.

## 6. Consequences and limits

In the same spectral setting, if $\lambda_1<\sigma<C$ and $F=0$, then $Ap_1=Bp_2$, $A<B$ and $p_1\ne0$ by the spectral estimate above. The gap implies $p_1-p_2=q^2\int g\phi\ge0$, so $p_1>0$. Testing the unpinned variation with $(\phi,0)$ gives $-Ap_1<0$. Section 4 excludes finite gap rank. At $\sigma=C$ and $F=0$, equality $p_1=p_2$ forces $g=0$ and the common first shape attains the common minimum. The infinite-rank assertion deliberately excludes this possibility.

Whenever every minimizer has at least one infinite-rank plate, the infimum over pairs of rank at most any fixed $r$ per plate is strictly higher at that site. A sequence approaching equality is bounded in $H^2$ by the work and end conditions. A subsequence converges weakly there and strongly in $H^1$ and uniformly, preserving normalization and constraints. Rank at most $r$ is closed in $L^2$ since all order-$(r+1)$ minors of pairings against product tests vanish, equivalently the associated integral operator has rank at most $r$. Lower semicontinuity would give a forbidden minimizer.

These results apply to the full range of rectangular proportions in the model. They do not address arbitrary planforms. Infinite separation rank does not exclude a finite expression in nonseparable functions. Neither it nor strict polynomial error proves a general impossibility theorem for scalar stress or placement. The general optimum stress, maximizing set and complete contact boundary still use the convergent construction of Stage 34.

[Reproducible checks](../verification/rank35.py) exercise the polynomial coefficient and the four-frequency calculation. The continuum statements rest on the proofs above.
