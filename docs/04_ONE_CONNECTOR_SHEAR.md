# Stage 4 — One connector with normal and shear stiffness

2026-12-16. Continuation of [Stage 3](03_ALL_STIFFNESS_CONTACT.md). The full field and unilateral contact are retained. A support convention must be selected because the transverse hinge/roller description alone does not uniquely specify relative in-plane motions. All statements below assume fixed common uniform prestress, not a connector-dependent pre-buckling stress field. The normal spring is a point opening observation; shear uses a finite positive-area footprint, not unbounded point slope or membrane point evaluation.

## 1. Explicit in-plane model

The primary convention studied here is independent axial restraint of both plates on the hinged edge $x=0$: incremental $u_{i,x}^{\rm disp}(0,y)=0$, where the subscript x on the displacement denotes its component, not a derivative. The roller edge $x=L$ permits axial displacement; incremental tractions there vanish for the prescribed dead-load prestate. Transverse translation is free; a mean-zero gauge can fix the arbitrary common translation but must not artificially suppress relative transverse slip. The remaining in-plane boundary conditions are natural zero incremental traction, including tangential traction at the hinge. If an actual hinge also fixes relative transverse motion, use the general condensation below instead.

Write $\mathbf u_i=(u_i,v_i)$, $\epsilon_i=\operatorname{sym}\nabla\mathbf u_i$. Define membrane energy (twice the stored energy)
$$m_i[\mathbf u_i]=\frac{Et_i}{1-\nu^2}\int_\Omega[
u_{i,x}^2+v_{i,y}^2+2\nu u_{i,x}v_{i,y}+
\frac{1-\nu}{2}(u_{i,y}+v_{i,x})^2].$$
In this formula the subscripts after the comma are derivatives. On the quotient by the admissible rigid modes, Korn's inequality makes the sum $m=\sum_i m_i$ a positive coercive norm. The rigid kernel under the primary convention consists of the two independent transverse translations: axial translation and rotation violate $u_i(0,y)=0$ on the whole end line.

At the interface of upper plate 1 and lower plate 2, for a fixed averaging footprint $A_s$ of nonzero area inside the plate, define
$$\mathbf s=\mathbf u_1-\mathbf u_2+
\tfrac12(t_1\nabla w_1+t_2\nabla w_2),\quad
\overline{\mathbf s}=\frac1{|A_s|}\int_{A_s}\mathbf s.$$
Let $K_s=\operatorname{diag}(k_{sx},k_{sy})\succeq0$. The connector work is $k_n g(s)^2+\overline{\mathbf s}^T K_s\overline{\mathbf s}$. Finite-area observations are bounded on the required H1/H2 spaces. No tangential contact friction is included.

## 2. Exact condensation for arbitrary linear in-plane restraints

Split the membrane space into its rigid kernel $\mathcal Z$ and a fixed representative quotient $\mathcal U$. Let $A:\mathcal U\to\mathbb R^2$ extract the average relative membrane displacement, $A_Z$ its action on the rigid motions, and $l(w)=\frac12\overline{t_1\nabla w_1+t_2\nabla w_2}$. The positive membrane compliance is $M=A m^{-1}A^*$, understood by Riesz representation on the quotient. Let $\Pi$ be the Euclidean orthogonal projector onto $\operatorname{range}(K_s^{1/2}A_Z)$ and set $E_s=(I-\Pi)K_s^{1/2}$. First minimize over all admissible rigid motions, then minimize the remaining positive quadratic form. The exact result is
$$
\min_{\mathbf u}\{m[\mathbf u]+|K_s^{1/2}(A\mathbf u+A_Z z+l)|^2\}
=l^T K_{\rm eff}l,\qquad
K_{\rm eff}=E_s^T(I+E_s M E_s^T)^{-1}E_s. \tag{S1}
$$
The quotient representative minimizer is
$$\mathbf u^*=-m^{-1}A^*E_s^T(I+E_s M E_s^T)^{-1}E_s l.$$
Choose a rigid motion that cancels the component in the projected range. Proof is completion of squares / the finite-rank Riesz identity; it is valid also for zero shear stiffness or a singular rigid observation. The expression is independent of the chosen quotient representative. $0\preceq K_{\rm eff}\preceq K_s$.

If both relative translations are free, the projector removes the whole shear observation and $K_{\rm eff}=0$. If both are fixed, $K_{\rm eff}=K_s^{1/2}(I+K_s^{1/2}M K_s^{1/2})^{-1}K_s^{1/2}$. The primary end convention removes transverse shear exactly, regardless of the value of $k_{sy}$, while the axial shear survives:
$$
K_{\rm eff}=\operatorname{diag}(\kappa_x,0),\quad
\kappa_x=\frac{k_{sx}}{1+k_{sx}M_x},\quad
M_x=M_{11}>0. \tag{S2}
$$
The positivity of $M_x$ follows from a nonzero admissible axial observation (e.g. $u_1=x$, other components zero), so $\kappa_x\to1/M_x$ as $k_{sx}\to\infty$. This saturation of the effective shear stiffness does not assert a universal saturation rate of buckling stress.

## 3. Exact analytical expression for membrane compliance

The factor $t_i$ in the membrane energy implies $M_x=(t_1^{-1}+t_2^{-1})M_{\rm unit}$ for common material, geometry, footprint and identical end constraints. An exact algebraic series for $M_{\rm unit}$ is available without assuming a membrane mode. Use nested tensor-polynomial spaces for the unit-thickness quotient, with $u=x p(x,y)$, $v=q(x,y)$ and zero mean of $v$. All polynomials of increasing degree are included. Their union is dense in the H1 space with zero axial trace on the hinged edge: extend the zero-trace component by odd reflection across that edge, approximate by smooth functions respecting the trace, then approximate smoothly by polynomials with the x factor. The other component has ordinary H1 polynomial density, and subtraction of its mean preserves density. After fixing the transverse rigid translation the membrane Gram matrix $M_j^{\rm mem}$ in any independent polynomial basis is positive definite. With $a_j$ the row observation of the averaged axial displacement, 
$$M_{\rm unit}=\lim_{j\to\infty}a_j(M_j^{\rm mem})^{-1}a_j^T. \tag{S3}$$
This is a monotone increasing limit by the variational Riesz characterization; density and coercivity give equality. Every integral is elementary for a rectangular footprint and polynomial basis. For a general linear support use any dense conforming quotient basis, giving the matrix version of (S3). The expression is an exact convergent representation, not a finite elementary membrane Green function. No numerical compliance for a particular physical footprint has been certified here.

## 4. Full coupled normal–shear buckling

After condensation the exact bending problem is
$$
\sigma_{\rm ns}=\inf_{w_1\ge w_2,\ G_{\rm tot}>0}
\frac{D_1 B[w_1]+D_2 B[w_2]+k_n g(s)^2+l(w)^TK_{\rm eff}l(w)}
{t_1G[w_1]+t_2G[w_2]}. \tag{S4}
$$
It is nondecreasing in each physical stiffness for fixed prestate. For bilateral contact-free fields, with bounded observation $Cw=(g(s),l(w))$, use
$$
\mathbb H(\sigma)=C\,\operatorname{diag}(\mathcal L_1^{-1},\mathcal L_2^{-1})C^*,\quad
\mathbb K=\operatorname{diag}(k_n,K_{\rm eff}).
$$
The secular determinant $\det(I+\mathbb H\mathbb K)=0$ is at most 3x3 (2x2 under the primary convention); reconstruct $w=-\operatorname{diag}(\mathcal L_1^{-1},\mathcal L_2^{-1})C^*\mathbb K Cw$. Green entries are point/averaged-slope integrals of the exact plate kernels of Stage 2, with the footprint preventing an unbounded slope observation. Check dark modes and all poles separately. The determinant alone does not solve active contact.

For arbitrary stress and active contact apply the finite-face method of Stage 3 §6 directly to the two-field free form rather than the reduced normal gap form: choose the finite spectral subspace containing its nonpositive directions, retain its positive complement, and include Riesz representers of all finite shear/normal observations and sampled gap evaluations. The complementary residual is positive and observation-free. The finite matrix gains the PSD term $l^TK_{\rm eff}l$; the cone inequalities remain linear. With increasing dense contact nodes the relaxed normalized minimizers are bounded in H2 by positive bending energy, and converge subsequentially weakly in H2, strongly in H1 and uniformly. Footprint slope observations are continuous in strong H1. Thus the relaxed critical values converge monotonically to the exact continuum minimum and reconstruct the true fields along convergent subsequences. Equality of elastic norms gives strong H2 convergence for any convergent subsequence of minimizing fields. This procedure also works for hard normal or specified hard bounded shear observations, imposed as linear equalities (if the corresponding effective constraint is actually hard; (S2) need not become hard). It does not need the normal-only ceiling when shear raises it. The Stage 3 strict normal monotonicity theorem is for the normal-only model and is not automatically transferred to arbitrary eccentric shear.

## 5. Exact shear-neutrality theorem at mid-length

Assume the primary support convention (S2) and a footprint symmetric under $x\mapsto L-x$ at $x_0=L/2$. Let $\sigma^{\rm n}(k_n,s)$ be the normal-only first stress. A sufficient condition for its critical fields to be reflection-even is
$$
\sigma^{\rm n}(k_n,s)<\sigma_{\rm odd}^{\rm lower}
=\frac{D_1}{t_1}(1-\nu^2)(2\pi/L)^2 \tag{S5}
$$
for $t_1\le t_2$. Reflection-odd fields have longitudinal harmonics $m=2,4,\ldots$; the completed-square lower bound proves their strict stability. Split any normal-only minimizer into reflection-even and reflection-odd parts. The even gap is the average of two nonnegative gaps, hence admissible. The odd gap vanishes at the central longitudinal site. The elastic and geometric forms split orthogonally. At the first normal critical stress the even part has nonnegative energy while the odd part has strictly positive energy unless it vanishes. Since the total is zero, every minimizer is even. The axial footprint average of the slope of each even field is then zero by reflection. Transverse shear has already condensed away. Thus
$$\sigma_{\rm ns}(k_n,k_{sx},k_{sy};L/2,y)=\sigma^{\rm n}(k_n;L/2,y) \tag{S6}$$
for all shear stiffnesses satisfying the specified support and footprint conditions, including their limits. The normal-only minimizing fields remain shear-admissible. The same argument applies to the normal hard limit if (S5) holds there.

A geometry-independent sufficient comparison for a particular thickness ratio is $s_C<\sigma_{\rm odd}^{\rm lower}$, i.e. $(1-\rho+\rho^2)\eta_1^2<4(1-\nu^2)$. In the reference case $\rho=2$, $s_C=.494703922732$ MPa and $\sigma_{\rm odd}^{\rm lower}=.657973626739$ MPa, so all normal stiffnesses satisfy (S5) at every mid-length transverse site. This is a full all-stiffness statement for that class, not a claim that adding shear cannot change the global optimal location.

For equal thickness the common first mode is still exact at mid-length for every normal/shear stiffness under these conditions: its axial footprint slope is zero, and transverse shear is eliminated. At an off-center axial site with a nonzero first-mode average slope, positive normal and effective axial shear stiffness eliminate the free common mode, so strict gain is possible (and indeed follows from compactness for this equal-thickness, positive-stiffness case). This distinguishes normal and eccentric shear control.

## 6. Analytical location transition in the weak combined-stiffness limit

For unequal thickness and fixed site let $(k_n,k_{sx})=\tau(n_0,s_0^{\rm sh})$, $\tau\downarrow0$, with nonnegative fixed coefficients. Under (S2), $\kappa_x=\tau s_0^{\rm sh}+O(\tau^2)$. The simple thin-plate free mode gives the derivative
$$
\frac{d\sigma}{d\tau}(0)=
\frac{n_0\phi(s)^2+s_0^{\rm sh}(t_1/2)^2(\overline{\phi_x})^2}{J_1}. \tag{S7}
$$
The normal and shear terms are the first-order positive quadratic work of the unperturbed field. This is also the unilateral derivative: the bilateral perturbed eigenvalue supplies a lower bound and the admissible free field supplies the same first-order upper bound; no contact-free persistence assumption for the coupled shear problem is necessary for this derivative.

For a rectangular symmetric footprint of half-length $h_x$ and half-width $h_y$ lying inside the plate, write $\bar\Phi(y)=(2h_y)^{-1}\int_{y-h_y}^{y+h_y}\Phi(z)\,dz$. Then 
$$\overline{\phi_x}=q\cos(qx)\operatorname{sinc}(qh_x)\bar\Phi(y),\qquad q=\pi/L.$$
Let $P$ include the footprint clearance, with longitudinal bound $\epsilon_x$ and transverse bound $y_b>0$. Both $\Phi$ and $\bar\Phi$ are even and strictly increasing in $|y|$ away from zero, by the explicit hyperbolic shape. For a nonzero gain, the leading maximizing transverse sites are $y=\pm y_b$ (in a degenerate zero-gain case no uniqueness assertion). At these sites define
$$
R_{\rm tr}=\frac{4\Phi(y_b)^2}{t_1^2q^2\operatorname{sinc}^2(qh_x)\bar\Phi(y_b)^2}. \tag{S8}
$$
For $n_0>0$, the first-order optimum is mid-length when $s_0^{\rm sh}/n_0<R_{\rm tr}$, and the two extreme allowed longitudinal locations $x=\epsilon_x,L-\epsilon_x$ when the ratio exceeds $R_{\rm tr}$. At equality every allowed x gives the same leading gain. For normal-free shear-only positive coefficient use the second case. Proof: the numerator is exactly $A\sin^2(qx)+B\cos^2(qx)$, so maximize it on the permitted interval. This is an explicit first-order phase boundary between bending-opening control and slope/slip control. It does not prove persistence of coordinates under shear at finite stiffness, especially at the transition. A footprint of zero area is not used in the model.

## 7. Scope and remaining work

The simple linear shear model has been condensed exactly, including support rigid modes, with an exact convergent membrane compliance representation. The midpoint theorem and the weak-stiffness phase boundary are closed-form results. The all-stiffness coupled contact problem has a provably convergent finite algebraic representation, not a finite elementary solution for arbitrary site and geometry. Specific physical restraints, footprint and screw calibration remain design inputs. The full coupled optimizer and contact topology are not analytically classified; independent experimental or high-fidelity numerical validation remains open.


**Stage 5 update:** [General placement](05_ONE_CONNECTOR_PLACEMENT.md) resolves the equal-thickness sector split and the joint near-equal-thickness/weak-stiffness phase transition, and gives two-sided optimizer recovery. The fixed-contrast phase law above is not uniform as the thickness contrast vanishes.
