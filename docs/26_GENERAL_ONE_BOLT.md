# Stage 26 — General one-bolt theorem with normal and shear compliance

[Model and scalar modes](01_ZERO_CONNECTORS.md) · [Membrane elimination](04_ONE_CONNECTOR_SHEAR.md) · [Exact series](24_ONE_BOLT_SERIES.md)

## 1. Scope

No reference dimensions, thickness ratio, aspect ratio, numerical material constants, or one-negative-free-mode assumption enter this result. The geometry is the family specified in this repository: two fully overlapping rectangles of length $L>0$, width $b>0$, arbitrary positive thicknesses, common isotropic $E>0$, $0<\nu<1/2$, simply supported transverse ends and free longitudinal edges. Use the prescribed common axial stress, Kirchhoff–Love kinematics and unilateral frictionless contact. The compact site rectangle lies in the interior, with a translated rectangular shear footprint of fixed positive area strictly inside the plate. Assume the Stage 4 in-plane supports. The results do not cover arbitrary planforms, eccentric preloads or different restraints.

Relabel the thinner plate first, reversing the displacement sign if needed to preserve the physical nonnegative gap. Put $T=t_1+t_2$, $D_i=Et_i^3/[12(1-\nu^2)]$. Denote the scalar bending and geometric forms of Stage 1 by $B,G$. Denote the critical stress at a site by $\lambda$. Normal work is $n g(s)^2$ for $n=k_n$ finite or the constraint $g(s)=0$ for hard normal. Both shear components are included before minimization:

$$\sum_{j=X,Y} k_{sj}\left(\overline{u_{1j}-u_{2j}}+
\tfrac12\overline{t_1 w_{1,j}+t_2 w_{2,j}}\right)^2.$$

The free relative transverse translation cancels the sole transverse average exactly. For axial shear put $R=M_x(s)+1/k_{sX}$, with $M_x>0$ the two-plate axial compliance. Hard physical shear has $R=M_x$; zero shear drops the work entirely. All work is twice the energy.

## 2. A strict upper bound valid at every unequal thickness

Use the normalized relative and common displacements

$$u=\sqrt{t_1t_2/T}(w_1-w_2),\qquad v=(t_1w_1+t_2w_2)/\sqrt T.$$

Then $u\ge0$, $g=\alpha u$ with $\alpha=\sqrt{T/(t_1t_2)}$, and $w_1=(v+\sqrt{t_2/t_1}u)/\sqrt T$, $w_2=(v-\sqrt{t_1/t_2}u)/\sqrt T$. Write

$$P=\frac{t_2D_1/t_1+t_1D_2/t_2}{T},\quad
C=\frac{D_1+D_2}{T},\quad
\beta=\frac{\sqrt{t_1t_2}}T(D_2/t_2-D_1/t_1),\qquad
\ell v=\frac{\sqrt T}{2}\overline{v_X}.$$

Here $P,C,\beta$ are coefficients of the scalar bending form, not first stresses. Substitution gives the exact target work

$$
Q_\sigma=P B[u]+C B[v]-2\beta B(u,v)
-\sigma(G[u]+G[v])+N[u]+(\ell v)^2/R,\tag{T1}
$$

where $N[u]=n\alpha^2u(s)^2$ or zero on the restricted hard domain. The bolt acts separately on $u$ and $v$; unequal bending stiffness couples them. In particular $PC-\beta^2=D_1D_2/(t_1t_2)>0$.

Let $\mu_1<\mu_2\le\cdots$ be scalar eigenvalues of $B$ against $G$, with multiplicity, and $\phi_j$ a $G$-orthonormal basis. Let $\lambda_c$ be the first stress with $u=0$, including the actual condensed shear. For $t_1<t_2$,

$$
\boxed{\lambda<\lambda_c\le C\mu_2
\le C\min\left\{4q^2,\ q^2+24(1-\nu)/b^2\right\},
\qquad q=\pi/L.}\tag{T2}
$$

**Proof.** The common first two modes contain a nonzero combination annihilated by $\ell$, giving the middle bound. For the last inequality use the two-dimensional spans of $\sin qX$ with either $\sin 2qX$ or $Y\sin qX$ (centred $Y$). Cross terms vanish in both forms. The second test has quotient $q^2+2(1-\nu)b/(b^3/12)$.

If equality $\lambda=\lambda_c$ held, take a common minimizing field $v_0\ne0$. At the target both $(0,v_0)$ and $(0,-v_0)$ are feasible null fields. Varying toward every nonnegative admissible gap in T1 forces $B(u,v_0)=0$ for all such $u$ because $\beta>0$. In particular on compact smooth tests away from the pin, $\Delta^2v_0=0$ distributionally. The common Euler equation there is

$$ C\Delta^2v_0+\lambda_c v_{0,XX}
+(\ell v_0/R)\,\ell^*=0.$$

The last term is a line measure on the vertical patch edges. The second term is an ordinary square-integrable density. The absolutely continuous part therefore implies $v_{0,XX}=0$ almost everywhere off the point, hence almost everywhere on the whole rectangle. The zero traces at both ends imply $v_0=0$, a contradiction. This proof includes zero shear, hard shear and the hard normal restriction. Compactness of the normalized problem follows from the same coercivity and embedding as Stage 5.

Thus **no unequal-thickness critical field has complete coincidence**. At the midpoint $\ell\phi_1=0$ by symmetry, so $\lambda<C\mu_1$ there for every stiffness. Strictness of T2 also applies to the maximum over a compact site set since it is attained. It does not imply a uniform positive separation as thicknesses approach equality.

## 3. Closed elimination of the entire common field

For unequal thickness and a proposed target $\sigma\ge C\mu_2$, reject it by T2. Otherwise put

$$c_j=C\mu_j-\sigma,\quad l_j=\ell\phi_j,\quad u_j=G(u,\phi_j),\quad b_j=\beta\mu_j u_j.$$

Only $c_1=c$ can be nonpositive, even if many **individual plate** eigenvalues have been crossed. Since $\phi_1>0$ and $\phi_{1,XX}=-q^2\phi_1$, $u_1=q^2\int u\phi_1>0$ for every nonzero admissible gap. Normalize it to one, so $b_1=\beta\mu_1=B_1>0$. Write $l=l_1$ and define

$$
m=\sum_{j\ge2}\frac{l_j^2}{c_j},\qquad
h=\sum_{j\ge2}\frac{l_j b_j}{c_j},\qquad D=R+m,
$$

$$
U=\sum_{j\ge1}(P\mu_j-\sigma)u_j^2+N[u]
-\sum_{j\ge2}\frac{b_j^2}{c_j},\qquad K=l^2+cD.
$$

These sums converge by boundedness of the patch functional, finite bending energy and coercivity on the higher common subspace. At fixed $v_1=z$, completing squares in every other common coefficient yields

$$U+cz^2-2B_1z+(lz+h)^2/D.$$

For positive physical shear the common block is strictly positive exactly when $K>0$. If $K\le0$, the target is impossible by T2, including equality. Otherwise

$$
\boxed{
v_1=\frac{DB_1-lh}{K},\qquad
F_X=\frac{lB_1+ch}{K},\qquad
v_j=\frac{b_j-l_jF_X}{c_j}\quad(j\ge2).
}\tag{T3}
$$

The condensed work is

$$
\boxed{\mathcal Q_\sigma[u]=U+
\frac{c h^2+2lB_1h-D B_1^2}{K}.}\tag{T4}
$$

Indeed $F_X=(lz+h)/D=(\ell v)/R$ by the higher-mode equations. The actual axial slip after membrane adjustment is $F_X/k_{sX}$ for finite positive stiffness, zero for hard shear. The normal force magnitude at finite stiffness is $n\alpha u(s)$ in the chosen normalization. At hard normal no finite reaction is presumed.

**Necessary and sufficient test.** The target is reached exactly when $K>0$ and T4 is nonnegative for every normalized admissible gap. Pure common fields are accounted for by the first condition. A critical gap has zero work and reconstructs its common component by T3. At $c=0$ the formula gives $F_X=B_1/l$ and $\mathcal Q=U+2B_1 h/l-D B_1^2/l^2$, without division by the vanishing modal coefficient. For zero physical shear one needs $c>0$ and $U-B_1^2/c\ge0$ for every gap, with $v_j=b_j/c_j$. This recovers the normal-only reduction.

## 4. General stiffness boundaries and placement test

At fixed $n,s,\sigma$, for each normalized gap put

$$a=l^2 U+c h^2+2lB_1 h,\qquad d=cU-B_1^2.$$

Then $K\mathcal Q=a+dD$. In particular

$$d l^2-ca=-(lB_1+ch)^2,\qquad
\partial_D\mathcal Q=-(lB_1+ch)^2/K^2=-F_X^2.\tag{T5}$$

This derivative is for the prescribed gap and target. It makes no differentiability assumption about a moving contact boundary. At $K>0$ the complete per-gap test is

| Case | Condition |
|---|---|
| $d<0$ | $D\le a/(-d)$ |
| $d=0$ | $a\ge0$ |
| $d>0$ | $D\ge-a/d$ |

Intersect these half-lines for all gaps with $D\ge M_x+m$ and $K>0$. If empty, no positive physical shear suffices. Otherwise the largest permitted $D$ gives the smallest shear via $k_{sX}=1/(D-M_x-m)$, interpreting the left endpoint as hard shear and checking zero shear separately. At a finite limiting $D$ the endpoint is included: the original stress is continuous in the bounded effective shear stiffness by compactness, and T2 precludes a common-block equality at any stable target. There is no need to identify the number of negative individual plate modes. For $c>0$ a gap with $d\ge0$ automatically passes, by adding shear to the stable shear-free gap work.

Conversely, at prescribed shear let $Q_0$ be T4 with $n=0$. All normalized nonnegative gaps vanishing at $s$ must have $Q_0\ge0$, a necessary and sufficient test at hard normal once the common gate passes. On passing it, the finite normal threshold is

$$
n_{\min}=\max\left(0,\sup_{u(s)>0}\frac{-Q_0[u]}{\alpha^2u(s)^2}\right).\tag{T6}
$$

The supremum is over normalized nonnegative gaps and can diverge. This separates failure of even a hard pin from a target achievable only at hard normal. A site reaches the target exactly when its stiffness pair passes these tests. The sites passing at the maximum stress form the full optimizer set. Stage 24 provides series for recovering it; T4–T6 do not turn the remaining cone test into a finite expression.

## 5. Equal thickness, multiplicity and limits of the result

For $t_1=t_2$, $\beta=0$. The exact answer is the lesser of the independent first stresses of the common shear sector and the nonnegative relative normal sector (Stage 5, P7). At a strict common-sector minimum the gap is identically zero; at a strict relative-sector minimum the common amplitude vanishes. At equality the compatible sums of critical fields are critical. Thus the strict comparison of T2 is specific to unequal thickness.

There cannot be one universally unique maximizing site. With equal thickness and either physical axial shear or normal stiffness zero, every site maximizes the same first stress. Even with **both positive**, Stage 12 §5 gives a family of unequal plates with two distinct exact global sites: for a symmetric clearance rectangle of positive transverse half-width, fixed positive weak coefficients with strict normal dominance in D's leading score, and sufficiently small common scale, the sites are $(L/2,\pm y_b)$. This disproves universal uniqueness. It does not classify all ties. At any transverse off-axis optimum the reflected point is also optimal under these supports.

The finite scalar elimination in T3–T5 is valid for arbitrary aspect and thickness ratios in the stated plate family. Its inputs still include convergent modal sums and a spatially nonnegative gap. Determining the critical gap, its zero set and the global maximizing coordinates by finitely many closed operations remains unresolved. No impossibility theorem for such formulas is inferred from nonuniqueness.

## 6. Reproducibility

Run **python verification/general26.py** with assertions enabled. The script compares a direct rational common matrix solve with T3–T5 on synthetic diagonal modal data with several negative thin-plate coefficients. It checks 108 below-pole, 72 pole and 60 above-pole cases, plus counts 84 cases outside the positive common gate. It tests algebra rather than the continuum contact set. No dimensions from the Stage 23 numerical example enter the derivation.
