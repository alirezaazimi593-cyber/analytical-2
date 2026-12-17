# Stage 127 — Sharp energy and logarithmic tilt repair for collapsing contact

[Local scale and mass](126_CONTACT_SCALE.md) · [Fixed-load projection](120_FORCE_THRESHOLD.md) · [Hard envelope](119_HARD_ENVELOPE.md)

Keep the model and hypotheses of Stage 126, including l_i²=o(a_i) and N_i->f>F>=0. This includes every bounded excess subsequence at a positive finite limiting hard reaction, but not every zero-force or unbounded-force sequence. Use the fixed finite source map B and coercive form A=Q+|B|²+Ma² of Stage 119, with Q=A_b+k ell_s²-HG and a(W)=g_W(s). For projection sequences use x_i as supplied and J_i=J_{x_i,f_i}. For actual winners set x_i=BW_i, f_i=(n_i-M)a_i and the same J_i, so that
$$J_i(W_i)=-\delta_i+(n_i-M)a_i^2,\quad \delta_i=H-\lambda_{n_i}.$$
Let V_i=V_{x_i} be the unique pinned hard projection, p_i=p(x_i), and h_i=V_i-W_i. The symbol h_i here denotes the pair difference, not the regular kernel remainder of Stage 126. Then
$$\boxed{
\frac{p_i-J_i(W_i)}{a_i}\to2f,\quad
\frac{A[h_i]}{a_i}\to2F,\quad
\frac{\mathcal L_i(V_i)}{a_i}\to f-F.
}\tag{127.1}$$
Here the positive residual on K is
$$\mathcal L_i=A(W_i,\cdot)-x_i\cdot B+f_i a$$
for fixed-load projections, and the same expression plus delta_i G(W_i,.) for actual winners. In both cases it vanishes on W_i and has local positive pressure mu_i on gap tests supported inside the patch. The difference h_i/sqrt(a_i) converges weakly to zero in H²; if F=0 it converges strongly to zero. If F>0 its bending energy concentrates at s, entirely in the relative field. In particular
$$B h_i=o(\sqrt{a_i}),\qquad G[h_i]=o(a_i). \tag{127.2}$$

## 1. Upper comparison by transporting the nearest contact

Use a fixed smooth inner translation supported in a disk strictly inside the patch, equal to a constant translation near the pin. It preserves K, the essential traces and the shear slope average exactly. For bounded fields the target J_x^0=Q+|B W-x|² has a first material derivative with uniform O(|y|²) remainder for a displacement y. For Q this is the usual smooth change of variables in the two-field bending and geometric forms. For each B row use longitudinal integration by parts, G(W,e_j)=-sum t_i int w_i e_{j,i,XX}, with e_{j,i,XX} in L². The translated w differs from its first Taylor expression in L² by O(|y|²)||W||_H², by integrating the transport derivative twice; the fixed cutoff is smooth and compactly supported. Thus no extra smoothness of the pinned spectral modes is needed.

At W_i stationarity of J_i on K under either sign of the inner translation gives the material derivative of J_x^0 as 2 N_i grad g_i(s) dot y. For actual winners it is 2 N_i grad g_i(s) dot y minus delta_i times the geometric material derivative: the finite target is Q+delta_i G+n_i a², and |BW_i-x_i|² has zero first derivative. The sign follows from the fixed-point observation of the transported field, whose derivative is -grad g_i(s) dot y. The gradient exists by the local pressure representation.

Transport the nearest contact back to s by y=-l_i e_i. The result is a hard feasible trial, so its J_x^0 is at least p_i. By (126.3) and l_i²=o(a_i),
$$p_i\le J_i(W_i)-Ma_i^2-2f_i a_i+4N_i a_i+o(a_i)
=J_i(W_i)+2f a_i+o(a_i).\tag{127.3}$$
For actual winners the extra delta_i l_i term is o(a_i), since Stage 55 gives delta_i=o(n_i^-1/2)=o(sqrt(a_i)) when N_i->f>0. No second-order Taylor expansion of a moving pressure boundary is used.

The exact stationary expansion is
$$p_i-J_i(W_i)=A[h_i]+2\mathcal L_i(V_i)-2\delta_i G(W_i,h_i),\tag{127.4}$$
with delta_i=0 in the projection case. Positivity on K, coercivity and (127.3) first give ||h_i||_H²=O(sqrt(a_i)) (absorb the last term by Young's inequality, since delta_i²=o(a_i)). Consequently the last term of (127.4) is o(a_i) also for actual winners.

## 2. Outer affine difference and exact pressure contribution

On the nearest-zero scale,
$$\int_{|z|\le R}|D_z^2(g_{h_i}(l_i z)/a_i)|^2 dz
\le C_R l_i^2/a_i=o(1).$$
By second-order Poincare, the rescaled difference is close in H² and uniformly on each fixed ball to an affine function. Its constant tends to -1 because V_i is pinned and W_i has opening a_i. Its slopes are bounded by nonnegativity of g_{V_i} at opposite points and (126.3). Every subsequential affine limit must make |z-e|² plus that affine function nonnegative with zero at z=0. Its gradient there must be zero, hence the affine limit is -1+2e dot z. It follows for moving e_i that
$$\boxed{g_{h_i}(l_i z)/a_i=-1+2e_i\cdot z+o(1),\qquad
g_{V_i}(l_i z)/a_i=|z|^2+o(1)}\tag{127.5}$$
uniformly on compact sets. In particular the hard projection looks quadratic at scale l_i; it need not have finite force at still smaller scales.

Use a nonnegative cutoff equal to one on a fixed inner disk, split the relative lift of its product with g_{V_i} from V_i, and apply positivity of the residual to the remaining feasible pair. The compact gap lift sees zero shear average and has zero pin value. Hence the residual is bounded below by the integral of the cutoff gap against mu_i. By (126.4), or its mass proof with C sqrt(a_i), and (127.5),
$$\liminf \mathcal L_i(V_i)/a_i\ge f-F.\tag{127.6}$$
All discarded pressure work is nonnegative. This step does not use a density or assume the cluster is a disk.

## 3. Sharp lower bound on the bending cost

For a compactly supported scalar H² gap v on the plane, let
$$u(r)=\frac{1}{\pi r}\int_0^{2\pi}v(r,\theta)\cos(\theta-\theta_0)d\theta.$$
Its first angular harmonic is r u(r) cos(theta-theta_0). In logarithmic coordinate t=log r its squared Laplacian energy is
$$\pi\int_{\mathbb R}|u_{tt}+2u_t|^2dt=\pi\int_{\mathbb R}(|u_{tt}|^2+4|u_t|^2)dt.$$
For smooth compact fields the cross term integrates to zero at both ends; extension to H² follows by approximation, or first truncation of the logarithmic interval and convergence of the harmonic energy. Thus for v supported within radius R,
$$\int|\Delta v|^2\ge 4\pi u(l)^2/\log(R/l).\tag{127.7}$$
Also, for any *fixed* compact H² gap v, u(l)=o(sqrt(log(1/l))): split the integral of u_t into a fixed interval and a tail of arbitrarily small squared derivative norm and apply Cauchy–Schwarz. This is the critical logarithmic capacity of the first angular harmonic, not the (positive) capacity of a point value.

To use (127.7) with A, extract any weak H² limit h of h_i/sqrt(a_i), subtract h and localize the relative gap by a fixed smooth cutoff equal to one near zero, supported inside radius R in the patch. By weak splitting of A,
$$A[h_i]/a_i=A[h]+A[h_i/\sqrt{a_i}-h]+o(1).$$
The latter difference converges strongly to zero in H¹ by compactness, so its geometric, B, point and shear terms vanish. Its bare bending splits into nonnegative common and relative contributions. Multiplying its relative gap by the cutoff costs o(1) beyond the original bending energy, since all terms differentiating the cutoff contain only strongly vanishing H¹ factors. The compact relative gap has isotropic plate energy equal to its squared Laplacian integral by integration by parts. These facts give a lower bound for A by A[h] plus D_r times that cutoff Laplacian energy, up to o(1). This avoids discarding a possibly negative geometric term without justification.

At l=l_i choose theta_0 along e_i. Equation (127.5) gives the first harmonic slope of g_{h_i}/sqrt(a_i) as (2 sqrt(a_i)/l_i)(1+o(1)). For F>0, the fixed weak limit's slope is o(sqrt(log(1/l_i))) and thus negligible by (122.1). Equations (127.7) and (122.1) give
$$\boxed{\liminf A[h_i]/a_i\ge A[h]+
\lim_i\frac{16\pi D_r a_i}{l_i^2\log(R/l_i)}
=A[h]+2F.}\tag{127.8}$$
If F=0, the same lower bound A[h] follows directly from weak lower semicontinuity; no ratio of small first harmonics is required.

Combine (127.3), (127.4), (127.6) and (127.8). Their lower sum is A[h]+2F+2(f-F), while the upper is 2f. Therefore A[h]=0, h=0, both lower costs attain equality and (127.1)-(127.2) follow. Since the relative energy on an arbitrarily small fixed disk already accounts for the entire leading energy 2F, the bending energy outside each such disk and the common bending energy divided by a_i tend to zero. For F=0 coercivity yields the stated strong convergence.

## 4. The complete first harmonic profile on logarithmic radii

When F>0, fix a cutoff as above and form u_i(r) from the cutoff relative gap of h_i, theta_0 along e_i. Its inner slope is u_i(l_i)~2a_i/l_i. Its value at R is zero. Set T_i=log(R/l_i) and v_i(tau)=u_i(R exp(-T_i tau))/u_i(l_i) for 0<=tau<=1. Equality in (127.8) forces
$$\int_0^1|v_i'|^2d\tau\to1,\qquad v_i(0)=0,\quad v_i(1)=1.$$
Indeed (127.7) bounds this energy below by one, and the total cutoff bending energy is at most (2F+o(1))a_i, matching the first harmonic Cauchy–Schwarz cost. Thus
$$\boxed{v_i\to \tau\quad\text{strongly in }H^1(0,1).}\tag{127.9}$$
This identifies the logarithmic tilt-repair mechanism and the exact energy split, rather than only giving an order estimate. It is not a classification of the much smaller inner pressure-cluster boundary.

In the actual-winner case (127.1) gives
$$\boxed{p(BW_i)+\delta_i=3N_i a_i+o(a_i),\qquad
\nabla p(BW_i)=o(\sqrt{a_i}).}\tag{127.10}$$
Here p gradient follows from Stage 119 and (127.2). In particular limsup n_i delta_i <=3f² on this bounded excess sequence, even without a curvature condition at the site. At a positive-force limit this comparison is automatic on every bounded excess sequence. It still permits p to be of order a_i and does not exclude flat hard envelopes or prove inverse uniqueness.
