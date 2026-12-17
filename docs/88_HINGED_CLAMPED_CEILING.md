# Stage 88 — A sharper thickness-independent ceiling, explicit spectral count and algebraic placement upper witness

[Earlier ceiling](46_RIGID_BACKING_LIMIT.md) · [Common elimination](26_GENERAL_ONE_BOLT.md) · [Reference bounds](38_ENVELOPE_PLACEMENT.md)

## 1. Closed upper stress for every normal and shear stiffness

Relabel the thinner plate first as in Stage 26, with thickness t and rigidity D=Et³/[12(1-nu²)]. Let h_x be the longitudinal half-width of the positive-area shear patch. For a fixed admissible site x, put
$$l(x)=\max(x-h_x,L-x-h_x).$$
The longer of the intervals outside the patch touches a supported plate end. Introduce the universal scalar root z_0 in (pi,3pi/2) of tan z=z. It is unique since the derivative of tan z-z is tan² z, with opposite signs at the two interval ends. Numerically z_0=4.493409457909064... . On the interval, with u the distance from the supported end divided by l, use the field
$$p(u)=u-\frac{\sin(z_0u)}{\sin z_0},\quad 0\le u\le1.$$
This is a nonnegative function, strictly positive on (0,1). On u<=pi/z_0 the sine is nonnegative and sin z_0<0. On pi/z_0<=u<=1 its derivative is 1+z_0 cos(z_0u)/|sin z_0|<=0 since cos increases there to cos z_0=-|sin z_0|/z_0; p(1)=0. Also p(0)=p''(0)=p(1)=p'(1)=0. These are hinged and clamped beam conditions, respectively. Extend by zero into the rest of the plate, independently of Y, and set the thick plate displacement to zero. The end conditions and H² admissibility hold; both connector observations are zero, including both hard limits. The scalar ODE p''''+z_0²p''=0 and integration by parts give int p''²=z_0² int p'².

Hence the exact pointwise upper bound and uniform ceiling are
$$\boxed{\lambda(s)\le \frac{D z_0^2}{t l(x)^2},\qquad
\lambda_* \le U_{\rm hc}=\frac{4D z_0^2}{t(L-2h_x)^2}.}\tag{88.1}$$
Here and below lambda_* is maximum over the physical clearance rectangle. The original Stage 46 ceiling used a clamped-clamped trial on the same interval, unnecessarily imposing zero rotation at the supported physical end. The improved ceiling is z_0²/(4pi²)=0.511437128984574... times that old bound, a reduction of approximately 48.86 percent. If the physical axial shear is zero, one may take h_x=0 in (88.1) since only the point pin needs to be avoided. No claim is made that the actual optimizing gap is longitudinal or supported on a subinterval. This is a global variational upper bound, not an exact stress formula for the plates.

## 2. Explicit number of relevant free modes, including neutral poles

Use the scalar longitudinal harmonic m>=1, q_m=m pi/L. For its transverse function f the free bending work divided by q_m² is bounded below by
$$2(1-\nu)\int |f'|^2+(1-\nu^2)q_m^2\int |f|^2,$$
by the Stage 1 square completion. By min-max on the transverse space H² embedded in H¹ with no essential transverse restraint, the j-th transverse free stress in that harmonic, starting j=0, satisfies
$$\boxed{\lambda^{(i)}_{m,j}\ge
\frac{D_i}{t_i}\left[(1-\nu^2)(m\pi/L)^2+
2(1-\nu)(j\pi/b)^2\right].}\tag{88.2}$$
The comparison uses the Neumann spectrum of the one-dimensional first-derivative form on H¹; no Neumann condition is imposed on the physical plate trial space. Thus an explicit bound on the total nonpositive dimension of the free target form at any actual first stress is
$$\boxed{J_{\rm max}=\sum_{i=1}^2\sum_{m=1}^{M_i}
\left(1+\left\lfloor\frac b\pi\sqrt{
\frac{t_i U_{\rm hc}/D_i-(1-\nu^2)q_m^2}{2(1-\nu)}}\right\rfloor\right),\quad
M_i=\left\lfloor\frac L\pi\sqrt{\frac{t_i U_{\rm hc}}{D_i(1-\nu^2)}}\right\rfloor .}\tag{88.3}$$
An empty sum is zero; terms at exact equality count neutral modes as intended. Adding the nonnegative rank-one effective shear cannot increase this dimension, so this also bounds the number of nonpositive spectral coordinates required by Stages 27 and 80. Since D_i/t_i scales as t_i², the bound is uniform as thickness contrast increases with the thinner thickness fixed. This finite count does not truncate the positive-energy complement or the contact inequalities. It is sharper than using the earlier ceiling, with no numerical spectrum needed.

## 3. A finite algebraic, location-dependent upper witness for arbitrary data

The following witness can be used without knowing the continuum response M_x exactly. Let T=t_1+t_2, use the gap coordinate u=sqrt(t_1 t_2/T)g and common coordinate v=(t_1 w_1+t_2 w_2)/sqrt(T) of Stage 26. Let P,C,beta be the coefficients in its (T1):
$$P=(t_2D_1/t_1+t_1D_2/t_2)/T,\quad
C=(D_1+D_2)/T,\quad
\beta=\sqrt{t_1t_2}(D_2/t_2-D_1/t_1)/T.$$
Put alpha=sqrt(T/(t_1t_2)), q=pi/L. In the common field use e_j=sqrt(2/(Lb q_j²)) sin(q_j X), j=1,2,3, normalized by G_0=int |w_X|². Their bending levels are q_j² and slope observations are
$$l_j=\sqrt{T/(2Lb)}\,\operatorname{sinc}(q_j h_x)\cos(q_j x).$$
For the relative field use a single amplitude a>=0 times
$$u_x(X)=\sin(qX)(\cos(qX)-\cos(qx))^2.$$
It is nonnegative and vanishes at the bolt for every Y. Its coefficients in e_j are
$$d_j=\sqrt{Lb q_j^2/2}\,(c^2+1/4,-c,1/4)_j,\quad c=\cos(qx).$$
Set d=(d_1,d_2,d_3), S=d^Td>0, D_q=diag(q_1²,q_2²,q_3²). With geometric matrix diag(S,1,1,1), the work on these fields has the explicit symmetric matrix
$$\boxed{\mathcal M_x(k)=
\begin{pmatrix}P d^T D_q d &-\beta d^T D_q\\
-\beta D_qd &C D_q+k l l^T\end{pmatrix}.}\tag{88.4}$$
There is no normal energy even at a hard pin. Every real generalized eigenvector of this matrix can be oriented with a>=0 (a=0 is already feasible), hence its lowest generalized eigenvalue is exactly the restricted unilateral minimum. It is an upper bound on the original first stress. All four eigenvalues are roots of a quartic with explicit entries; no contact variables remain in this restricted problem. For finite normal n also use u=e_1 instead of the pinned trial, i.e. d=(1,0,0), S=1, and add n alpha² e_1(s)² to the first diagonal entry. Orient its gap in the same manner. The smaller of the two eigenvalues and (88.1) gives a valid pointwise upper bound, including any shear compliance.

For a **global finite algebraic upper bound** not involving M_x, take the lower membrane compliance from the two axial test fields (X,0) separately:
$$M_x(s)\ge \frac{(1-\nu²)x^2}{E Lb}(1/t_1+1/t_2).$$
This follows by the Stage 4 Riesz quotient and additivity of independent membrane compliances. For x>=x_->0 set
$$K=\min\{k_{sX},\,E Lb/[(1-\nu²)x_-^2(1/t_1+1/t_2)]\},$$
omitting the first entry at hard shear. Then k<=K, and replacing k by K raises the restricted work, so retains a valid upper bound. All entries of (88.4), its geometric matrix and the finite-normal second trial are now polynomial in c=cos(qx): use cos(jqx)=T_j(c) and sin²(qx)=1-c². For a site interval [x_-,x_+] the maximum of the smaller restricted eigenvalues is the largest real tau for which there exists c in [cos(qx_+),cos(qx_-)] with all principal minors of M_x(K)-tau diag(S,1,1,1) nonnegative, and, for finite normal, all corresponding minors for the second trial nonnegative. This condition is a finite polynomial system in two real scalars with the explicit geometry constants as coefficients. Real quantifier elimination or polynomial root isolation on the resulting univariate sign conditions determines that upper bound including multiplicities. At hard normal use the first matrix only. Take the smaller of this bound and U_hc for a global upper ceiling. There is no assertion that the polynomial feasible region equals the physical optimizer set.

The result gives an inexpensive closed spectral trial and a finite algebraic global **upper certificate**, rather than a new exact continuum solution. The reference Stage 38 bounds remain unchanged; no full reference optimization has been rerun. Actual site evaluation, full contact pressure and exact placement still require the continuum complement. The longitudinal reflection of a bending trial at fixed independent k does not imply reflection symmetry of the physical response: the axial hinge/roller restraints distinguish x=0 and x=L and M_x can change under reflection. In particular the Stage 38 strong reference range 196<x_*<388 mm is not to be duplicated by reflecting it into the second half.
