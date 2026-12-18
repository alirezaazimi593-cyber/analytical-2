# Stage 172 — How stiff can one bolt and its supporting sheets be?

[Original contact and supports](04_ONE_CONNECTOR_SHEAR.md) · [Arrays](166_TWO_TO_MANY.md) · [Combined directions](173_MIXED_STIFFNESS.md) · [A local bearing region](174_LOCAL_REGION.md) · [Buckling criterion](175_UPGRADE_OR_ADD.md)

## 1. Specify the measurement

The material or shank stiffness $k$ is an input. Plate deformation limits the **measured series stiffness** for a prescribed relative displacement. The buckling stress has a different ceiling. One needs the loading direction, constraints and displacement reference to define either ceiling. Below we use the supported sheets of Stage 166 at zero prestress for a static compliance measurement. Stage 174 gives a second measurement with a local boundary. Neither value is to be inserted as a new spring on top of the same deformable sheets.

Use twice stored energy and the full spaces, notation and conditions of Stage 166. A scalar actuator commands mismatch $d$ at one spring reading $r(W)$, replacing $k r(W)^2$ by $k(d-r(W))^2$. Its conjugate force on the plates is $k(d-r(W))$. This is a rest-displacement test of the interface, not the force in a buckling mode. At zero mismatch the original energy is recovered. For the point normal reading take $d>0$ pulling the sheets apart. A closing command at a closed frictionless interface bears against the unilateral stop and is not the tensile stiffness.

Remove just this spring term. Denote the remaining twice work by $A_0$ and its feasible cone, including all other hard constraints, by $\mathcal K$. The other springs have zero imposed mismatch. For $\sigma=\pm1$ define
$$
K_p^\sigma=\inf_{\mathcal K,\ r(W)=\sigma}A_0[W],\qquad
C_p^\sigma=1/K_p^\sigma
=\sup_{\mathcal K,\ A_0\le1}[\sigma r(W)]_+^2 .
$$
A free rigid direction of the chosen sign gives $K_p=0$, and an impossible reading gives $K_p=\infty$. This formulation also applies to **one selected row in a multi-bolt array**, keeping every interaction through the other springs.

By positive homogeneity, producing reading $\sigma x$ for $x>0$ costs $K_p^\sigma x^2$. The wrong sign cannot improve over the zero trial. Minimizing $K_p^\sigma x^2+k(|d|-x)^2$ gives, for $0<K_p^\sigma<\infty$,
$$
\boxed{
K_{\rm measured}^\sigma(k)=\frac{kK_p^\sigma}{k+K_p^\sigma},\qquad
K_{\rm measured}^\sigma(\infty)=K_p^\sigma,\qquad
\frac{x}{|d|}=\frac{k}{k+K_p^\sigma}.} \tag{172.1}
$$
Use the continuous limiting formulas for zero and infinite plate stiffness at finite $k$. For the impossible closing reading of a closed gap the entire command remains in the spring. Contact in compression does not provide a tensile stiffness bound.

There is no finite exact plateau for a positive finite $K_p$. For a relative shortfall $0<\epsilon<1$ from the **measured stiffness ceiling**,
$$
\boxed{k_{\min}=(\epsilon^{-1}-1)K_p,\qquad
\frac{d\log K_{\rm measured}}{d\log k}=\frac{K_p}{k+K_p}.} \tag{172.2}
$$
At $k=K_p$ half the displacement is in the sheets. At $9,19,49,99$ times $K_p$ the assembly reaches $90,95,98,99$ percent of its directional ceiling, respectively. At $19K_p$ the maximum remaining gain relative to the **current** stiffness is $1/19$, whereas the shortfall relative to the ceiling is $1/20$. To bound the remaining gain relative to the current stiffness by $\epsilon$, require $k\ge K_p/\epsilon$. None of these percentages is a design rule for buckling.

## 2. Eliminate the common field and both membranes

For a single site $s$ with rectangular patch $\mathcal A$ let $Lw=\fint_{\mathcal A} w_X$, $a(g)=g(s)$ and $B$ be the Stage 115 scalar bending form on end-supported $H^2$. Write
$$
D_C=D_1+D_2,\quad D_r=D_1D_2/D_C,\quad T=t_1+t_2,\quad
v=(D_1w_1+D_2w_2)/D_C,\quad
\beta=\frac{t_1D_2-t_2D_1}{2D_C}.
$$
Bending work splits into $D_CB[v]+D_rB[g]$ and the axial bending reading is $(T/2)Lv+\beta Lg$. Free relative transverse translation cancels the sole transverse mismatch for any chosen fields. Thus the **supported one-bolt** transverse stiffness in this measurement is zero. With two active transverse rows it is their difference that matters, by Stage 166.

Define
$$
C_0=M_x+\frac{T^2}{4D_C}\sup_{B[v]\le1}(Lv)^2>0
$$
using the membrane compliance (S3) of Stage 4. The first term is in-plane deformation, the second is common bending. Independent scalar readings on orthogonal spaces add their compliances, by the Riesz identity. At prescribed normal opening $a$ and axial reading $b$ the exact minimum sheet work is therefore
$$
\boxed{J(a,b)=\min_{g\ge0,\ g(s)=a}
\left\{D_r B[g]+\frac{(b-\beta Lg)^2}{C_0}\right\},\quad a\ge0.} \tag{172.3}
$$
It is infinite at $a<0$. This retains contact globally. In particular $1/M_x$ in Stage 4 is the maximum coefficient after relaxing only the membranes at frozen bending. It is generally higher than the axial stiffness after the bending fields also deform.

## 3. Normal ceiling with the axial spring retained

Write $k_X$ for the physical axial stiffness. Impose only a normal command and hold the axial spring rest displacement at zero. Eliminating $b$ in $J+k_X b^2$ gives
$$
\boxed{K_{p,N}(k_X)=
\min_{g\ge0,\ g(s)=1}\left[D_rB[g]+\frac{\beta^2(Lg)^2}{C_0+1/k_X}\right].} \tag{172.4}
$$
Use zero coefficient for $k_X=0$ and $1/k_X=0$ for hard axial shear. This is strictly positive by point continuity and finite by a smooth nonnegative interior lift. Equation (172.1) now uses $k=n$. At $k_X=0$ the result scales as $D_r/L_{\rm plate}^2$ times a dimensionless function of aspect ratio, normalized site and Poisson ratio. The thinner plate dominates the relative rigidity when thicknesses are very different.

For a directly evaluable bound from [Stage 31](31_STRAIN_CERTIFICATES.md), write $L_{\rm plate}=l$ and width $b_{\rm plate}=w$. With $s=(x,y)$ and $R<\operatorname{dist}(s,\partial\Omega)$,
$$
\frac{D_r}{l^3/[w(1-\nu^2)]+lw/[2(1-\nu)]}
\le K_{p,N}(k_X)\le\frac{16\pi D_r}{R^2}
$$
where the upper bound requires the disk to lie inside the averaging patch, or $k_X=0$. The lower bound follows by squaring the point kernel in the inverse local bending norm. For the upper bound extend the nonnegative clamped point solution $1-(r/R)^2+2(r/R)^2\log(r/R)$ by zero. It has unit central value, zero averaged derivative in the indicated case, and $B=16\pi/R^2$ by radial integration. At finite patch size one can always choose a sufficiently small disk. This is a bound on the supported problem, not an identification of a physical restraint radius.

## 4. Axial shear ceiling with the normal spring retained

For a positive or negative axial command put
$$
\boxed{K_{p,X}^{\sigma}(n)=
\left(C_0+
\sup_{g\ge0,\ D_r B[g]+n g(s)^2\le1}
[\sigma\beta Lg]_+^2\right)^{-1}.} \tag{172.5}
$$
At hard normal use $g(s)=0$ and omit the penalty. Indeed the support of a scalar reading on the product energy ball is the Euclidean norm of the two separate supports: optimize the split of unit energy between the gap and the remaining fields. This proves (172.5) including a vanishing gap contribution. Use $k=k_X$ in (172.1). A nonnegative gap need not be invariant under reversal of the shear reading, so the two signs must be checked. In all cases
$$
0<K_{p,X}^{\sigma}(n)\le1/C_0\le1/M_x .
$$
When $t_1=t_2$, $\beta=0$ and the two coordinates separate exactly. In general the normal ceiling is nondecreasing in $k_X$ and the shear ceiling in $n$ by their variational formulas. The signed response depends on the **same** geometry and physical stiffness held fixed in each test.

## 5. Convergent evaluation for arbitrary rectangular inputs

Use the nested positive Bernstein gap polynomials of Stage 115, with the squared distance factor for a hard zero. For a positive prescribed opening divide an approximating nonnegative gap by its value at $s$ and multiply by the target. For zero use the hard cutoff and density proof there. For the free common slope take the unrestricted end-supported polynomial quotient. Compute $M_x$ by the increasing membrane Gram sequence (S3). Every integral uses monomial moments and every finite cone extremum is a quadratic optimization or a support over a quadratic ball with linear inequalities. Ordered limits, first for $C_0$ then for the gap, give (172.3)–(172.5). Coercivity and weak compactness give the minima; density supplies convergence. For (172.5) normalizing each nonzero polynomial in the stated energy proves convergence of the support. There is no selected plate dimension or assumed contact shape.
