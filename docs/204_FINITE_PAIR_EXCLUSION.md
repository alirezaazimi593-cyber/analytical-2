# 204 — A finite exclusion test between positive-gain layouts

[Normalization and placement](187_DIMENSIONLESS_ATLAS.md) · [Point bound](33_CRITICAL_FIELD_COORDINATES.md) · [Joint growth](203_UNEQUAL_ARRAYS.md)

The test below can certify which of two positive-gain classes wins without a degree search, a free dispersion root or a contact solve. It returns **undecided** in the overlap region. No claim of complete classification is made.

## 1. A geometry-only gap bound

Use the normalized unequal sheets of Stage 203. Set
$$
U_0=a_1\pi^2,\qquad
L_+=\min\left\{
a_2(1-\nu^2)\pi^2,\ 
4a_1(1-\nu^2)\pi^2,\
a_1[(1-\nu^2)\pi^2+2(1-\nu)\pi^2/B^2]\right\}.
$$
The first free stress $\lambda_T$ is at most $U_0$. The next distinct free stress is at least $L_+$. To see this impose one linear condition, zero transverse mean of the thin-sheet first longitudinal sine coefficient. For that harmonic use the completed square of Stage 1 and the transverse mean-zero Poincaré inequality. For all higher thin harmonics and all thick harmonics use the corresponding unrestricted completed-square bounds. Membrane energy is nonnegative. The codimension-one variational principle gives the claim. When $L_+\le U_0$ report undecided. Otherwise let $\gamma=1-U_0/L_+>0$.

## 2. Lower bound from the actual normal sites

Let $A$ denote free work, with individual transverse gauges, and use the free unit positive-gap winner V with $G_*[V]=1$. Any normalized competitor writes $W=qV+h$, with $G_*(h,V)=0$. Set $r^2=A[h]$. Then
$$
A[W]\ge\lambda_T+\gamma r^2,\quad
q^2\ge1-r^2/L_+ .
$$
Free translations can be discarded in these inequalities. For any list $0\le n_j\le\alpha_j$ of **finite** normal weights below the actual ones, including at hard sites, put
$$
m=\frac{2c^2}{r_1\pi^2 B}\sum_j n_j\sin^2(\pi x_j),\quad
C_N=\sum_j n_j B_{s_j},\quad c=\operatorname{sech}(\pi B/\sqrt2),
$$
where for $s=(x,y)$ with lower-left ordinate
$$
B_s=\sum_{i=1}^2\frac1{d_i}
\left[\frac{x^2(1-x)^2}{3B(1-\nu^2)}
+\frac{x(1-x)(y^3+(B-y)^3)}{6B^2(1-\nu)}\right].
$$
Stage 33 bounds the weighted squared gap of h by $C_N r^2$. Stage 203 gives $c\le\Phi\le1$, so the squared gap reading of V with these weights is at least m. For $0<\theta<1$, the squared norm inequality
$\|u+v\|^2\ge\theta\|u\|^2-\theta\|v\|^2/(1-\theta)$
implies
$$
\lambda(P)\ge\lambda_T+\theta m
\quad\text{if}\quad
\theta m/L_++\theta C_N/(1-\theta)\le\gamma .
$$
This follows by taking $u$ to be the weighted readings of $qV$, bounding $q^2$ as above, and retaining the nonnegative coefficient of $r^2$. All omitted shear contributions are nonnegative. The inequality remains valid on the hard constrained space. For $C_N>0$ use
$$
\boxed{\theta=\frac{2\gamma}{\gamma+C_N+m/L_+
+\sqrt{(\gamma+C_N+m/L_+)^2-4\gamma m/L_+}} .} \tag{204.1}
$$
This is the smaller root of the equality after multiplication by $1-\theta$. When all $n_j=0$ use lower increment zero. For a no-choice test with infinite normal stiffness one can set $n_j=1$ at each such site in dimensionless units. Other finite positive choices remain valid.

## 3. A certificate for the winning region

For a compact competing class D with finite hardware let each possible axial coordinate be confined to a known interval, for example the setback interval or a tighter interval forced by packing. Let $J_j^*$ be the Stage 203 maximum on that interval, now using the actual dimensionless stiffnesses directly as $(A_j,X_j,Y_j)$. For multiple counts take the maximum below over those counts. A single feasible candidate P outside D certifies that no member of D is globally optimal if
$$
\boxed{
\theta m > \max_{\text{counts in D}}
\frac{2\sum_j J_j^*}{r_1\pi^2 Bc^2}.} \tag{204.2}
$$
The unknown $\lambda_T$ cancels exactly. Edge and pitch equalities require no perturbation. If C and D exhaust the designs and P belongs to C, the entire strict region (204.2) belongs to C. The equality in this test is a **bound** on a possible transition region, not the transition itself. For hard rows on the upper side this particular upper trial need not be feasible; report undecided unless that trial satisfies all hard readings. The lower side allows arbitrary hard rows.

## 4. Nonempty all-positive comparison

Take a single central axial site versus two end strips $x\le e$ or $x\ge1-e$ on the same plate. Compare one bolt with one bolt first. With $\alpha>0$ and finite positive shears, use $n_1=\alpha$ and drop the singleton transverse term on the upper side. As $\alpha\downarrow0$ with fixed $\beta_X/\alpha=\kappa>0$, $\theta\to1$. After canceling the positive scale, a sufficient strict limiting condition is
$$
\sin^2(\pi e)+\kappa r_1^2\pi^2/4<c^4 .
$$
Choose thickness contrast and B with $L_+>U_0$, then e and $\kappa$ sufficiently small and positive, with the footprint strictly inside the permitted margins. This produces a nonempty interval at positive stiffness by continuity. **At any supplied stiffness** use (204.1)–(204.2) directly, without an asymptotic test. The same comparison excludes every feasible pair when its two axial coordinates are forced into the two strips as in Stage 185 and twice the strip upper bound, now including transverse shear, satisfies (204.2). A sufficiently small positive transverse-to-normal ratio and smaller e make this possible. This is a finite test of a genuine one-versus-two conflict with unequal thickness and both shear components, not just a zero-gain classification.

## 5. An explicit open range with exactly two possible positive counts

The following rational inequalities check that this test can certify a global count decision. They do not define the scope of the general estimates. Set $B=1/10$, $r_1=1/3$, $r_2=2/3$, $\nu=1/3$, axial setbacks $1/100$ at both ends, transverse setbacks $1/50$ on both sides, both footprint half-sizes $1/200$, and $p=98/100$. Use
$$
0<\alpha\le1/1000,\qquad
0<\beta_X,\beta_Y\le\alpha/100.
$$
The available dimensions are $0.98$ and $0.06$. Two points fit. Every pair has axial separation at least $\sqrt{0.98^2-0.06^2}>0.97$, forcing opposite strips with $e=0.02$. Three cannot fit by summing two consecutive axial separations. The center of the plate is feasible alone.

For that single candidate, $L_+/U_0=32/9$ and $\gamma=23/32$. Also $c>0.95$ by $\cosh x\le1/(1-x^2)$ for $0\le x<1$ and $\pi^2<10$. The displayed point formula at the center gives $B_s<77$. Using $9<\pi^2<10$ gives $m<7\alpha$, $L_+>1/4$. Thus $\theta=1/2$ satisfies the inequality in Section 2 since $14\alpha+77\alpha<23/32$. For each member of any pair the upper increment numerator uses
$$
J_j^*/\alpha\le10(0.02)^2+(1/100)(10/36)(1+2)<0.013.
$$
Hence $\sum_j J_j^*/\alpha<0.026< (0.95)^4/2<\theta c^4$. Equation (204.2) proves $\Lambda_1>\Lambda_2$ for this entire stiffness range. The strict inequalities persist for nearby geometry retaining two-site feasibility. No particular point is asserted to be the exact single-site maximizer. This comparison determines the winning count and excludes both end strips from the single-site optimum.
