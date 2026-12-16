# Stage 29 — Where the optimal bolt lies and which side opens

[Edge fields and scaling](28_EDGE_INTERACTION.md) · [General plate mechanics](26_GENERAL_ONE_BOLT.md) · [Calculator](../verification/location29.py)

## 1. Main result and restrictions

Use the full overlapping rectangular family with fixed length, unequal thicknesses $t_2/t_1=\rho>1$, common material $E>0$, $0<\nu<1/2$, free longitudinal edges, simply supported ends, the Stage 4 in-plane hinge/roller convention and prescribed common axial stress. Keep the unilateral gap and the point normal bolt. Coordinates are scaled by $q=\pi/L$: $0<\xi<\pi$ and $0<r<B=qb$. The admissible bolt centre $(x,y)$ satisfies
$x_0\le x\le\pi-x_0$ and $d_0\le y\le B-d_0$, with fixed $0<K<x_0<\pi/2$, $0<H<d_0<B/2$ for the patch half-sizes $K,H$. Write $d=\min(y,B-y)$.

Use Stage 28's $h=1-\nu$, $t$ (the algebraic edge root), $a=\sqrt{1-t}$, $c=\sqrt{1+t}$, $R=(t-h)/(t+h)$, $cR^2=a$, $X=e^{-aB}$, $w(r)=e^{-ar}+Re^{-cr}$. Stress is $\lambda=\sigma t_1/(D_1 q^2)$. Define

$$\kappa=\frac{n}{D_1q^2},\qquad s=\frac{k_{sX}t_1^2}{4D_1},\qquad
N=\frac{2\kappa}{\pi}(1+R)^2,\quad
S=\frac{2s}{\pi}\operatorname{sinc}^2(K)
[\operatorname{sinhc}(aH)+R\operatorname{sinhc}(cH)]^2.$$

The physical connector work before membrane condensation is $n g(x,y)^2+\sum_j k_{sj}(\overline{u_{1j}-u_{2j}}+\overline{t_1w_{1,j}+t_2w_{2,j}}/2)^2$ with physical derivatives. The transverse average is cancelled by a free relative translation. Axial compliance gives the effective coefficient $(M_x+1/k_{sX})^{-1}$. In lower bounds we retain the normal term and drop the nonnegative condensed shear work. In upper bounds we use zero axial membrane correction so that $S$ involves the physical shear stiffness. Both comparisons apply to the coupled problem.

**Fixed positive spring family.** For any fixed $\kappa>0$, $s\ge0$ satisfying $\max(N,S)<2at$, as $B\to\infty$:

* Every global optimum is within a bounded distance of a free longitudinal edge. In particular the set of accumulation points of $y_*/B$ is exactly $\{0,1\}$, by transverse reflection.
* The optimum has the sharp order $t^2-\lambda_*=\Theta(e^{-2aB})$. The corresponding unconnected deficit has order $e^{-aB}$ by U6.
* At every maximizing site the critical ray is unique for sufficiently large widths, although there are at least two maximizing sites.
* Away from the supported ends the entire plate except a bounded strip along the **bolt-side** edge is open. The fractional area in contact tends to zero.

Sections 2–5 give finite inequalities to test these statements. Section 6 extends the fixed-site conclusions to arbitrary shear and hard ties at sites within a prescribed edge strip. No global edge-location theorem for arbitrary hard ties follows. These are formulas in geometric and material parameters; no particular numerical cross-section is required.

## 2. A lower bound at an edge-side witness

Use the dimensionless scalar energy $E_0$ and geometric form $G_0$ of V6–V7, with $G_0[w_1]+\rho G_0[w_2]=1$. In this normalization the elastic terms are $E_0[w_1]+\rho^3 E_0[w_2]$ and the normal penalty is $\kappa g(x,y)^2$. Orient the transverse axis from the nearer edge. Let $A$ and $F$ denote the **near and far amplitudes**, respectively, in the Stage 28 interpolation

$$w_1=\sin\xi\,[A w(r)+F w(B-r)]+z.$$

The first sine coefficient of $z$ vanishes at both transverse edges. Put $Z^2=E_0[z]+\rho^3 E_0[w_2]$. For $B\ge1$ set

$$
\eta_L=\max(\sqrt{1-\nu^2},t-4X),\quad
\gamma=\min(1-t^2,1-t^2/(\rho\eta_L)^2),\quad
C_2=2\sqrt{3/h}(1+\rho^{-3/2}),\quad
D=\sqrt{\pi/2}(1+R)/\sqrt{2a}.
$$

Require $\gamma>0$, which holds eventually at each fixed $\rho>1$. To check the elementary lower bound $\eta_L$ on the Stage 27 finite-width spectral parameter, use $F_0=P-S_{\rm edge}$ from U6, where $S_{\rm edge}(u)=\sqrt{(1-u)/(1+u)}$. On $0<u<1$ one has $-S_{\rm edge}'=1/[(1+u)\sqrt{1-u^2}]\ge1/2$. On the root interval $P'\ge0$. At the finite-width root the hyperbolic ratio is at least $\tanh(Ba/2)\ge1-2X$, so $|F_0|\le2X$ and the claimed bound follows.

Let $P_n=\sqrt\kappa |g(x,y)|$, or zero with $g(x,y)=0$ for hard normal. Put $W^2=\gamma Z^2+P_n^2$. The following estimates from Stage 28 hold for any critical field with known upper stress $\lambda\le U$:

$$
|A|,|F|\le M=\frac{2\sqrt{U/(\pi h)}}{1+R-w(B)},\qquad
\|z-w_2\|_\infty\le C_2 Z.
$$

If $d\le d_b$ and $\sin x\ge s_b>0$, evaluating the gap at the bolt gives

$$
|A|\le L_b W+A_b X,\qquad
L_b=\frac{e^{ad_b}}{s_b}\sqrt{1/\kappa+C_2^2/\gamma},\qquad
A_b=M(1+R)e^{2ad_b}.\tag{W1}
$$

Indeed $w(d)\ge e^{-ad_b}$, $w(B-d)\le(1+R)Xe^{ad_b}$, and the spring and residual errors combine by Cauchy–Schwarz. This step uses $1/\kappa=0$ at hard normal.

The two diagonal terms of V1 cost at most $2\pi ahM^2X^2$ in negative work. The off-diagonal term costs at most $4\pi at M X |A|$. The moment terms against $z$ cost at most $4\pi M(t-h)XZ/\sqrt{\pi h}$ by V7. Consequently,

$$
\lambda-t^2\ge W^2-T_b XW-C_b X^2,\qquad
C_b=2\pi ahM^2+4\pi atM A_b,\qquad
T_b=4\pi atM L_b+\frac{4\pi M(t-h)}{\sqrt{\pi h\gamma}}.\tag{W2}
$$

For the specific admissible witness $(\pi/2,d_0)$ evaluate these constants at $d_b=d_0,s_b=1,U=t^2$. If the witness stress exceeds $t^2$ there is nothing to prove; otherwise the estimates apply. Completing the square gives for **all** $\kappa>0$ including hard and **all** shear stiffnesses,

$$\boxed{\lambda_*\ge t^2-C_*X^2,\qquad C_*=C_b+T_b^2/4.}\tag{W3}$$

This witness does not assume the optimal axial position. No reference stress or fitted constant is used.

## 3. Closed transverse exclusion and the sharp exponent

Now suppose $\delta_B=2at(1-e^{-(c-a)B})-\max(N,S)>0$. Use the Stage 28 V2 trial with weights $e^{-a(B-y)},e^{-ay}$. Its dimensionless target work is at most $-2\pi\delta_B X^2$ since $P_0/(D_1q^2)=\pi/2$. Its geometric norm is at most $2D e^{-ad}$ by the triangle inequality. Dividing a negative upper work by an upper bound on the positive geometric work gives

$$\lambda(x,y)\le t^2-G_B e^{2ad}X^2,\qquad G_B=\frac{\pi\delta_B}{2D^2}.$$

Combining with W3 yields

$$
\boxed{d_0\le d_*\le d_{\max}=\frac{\log(C_*/G_B)}{2a},\qquad
G_B e^{2ad_0}X^2\le t^2-\lambda_*\le C_* X^2.}\tag{W4}
$$

A physical transverse distance is obtained by dividing by $q$. Each site with $d>d_{\max}$ is strictly suboptimal. Under the fixed strict spring inequality of Section 1, $G_B$ stays bounded away from zero and $C_*$ is bounded above, proving the sharp order. Once $d_{\max}<B/2$, transverse reflection gives at least two distinct optimum sites. This proves nonuniqueness for an open family of fixed positive stiffnesses with growing width. It gives no reason for the maximizer to sit exactly on the clearance line.

## 4. A uniqueness test for the mode at an optimal site

Evaluate W1–W2 with $d_b=d_{\max}$, $s_b=\sin x_0$, $U=t^2$. Define

$$
J_b=(T_b+\sqrt{T_b^2+4C_b})/2,\qquad
Z_b=J_b/\sqrt\gamma,\quad A_0=A_b+L_b J_b,\quad
m=(1-Z_bX)/D-A_0X.
$$

By W2, $W\le J_bX$, $Z\le Z_bX$ and $|A|\le A_0X$. Normalization gives $1\le D(|A|+|F|)+Z$, hence $|F|\ge m$. The far-edge gap at $\xi=\pi/2$ forces $F>0$ if

$$m>0,\qquad (1+R)m>(1+R)A_0X^2+C_2Z_b X.\tag{W5}$$

To prove uniqueness, work on the **linear subspace** $F=0$ without enforcing the gap inequality. For an arbitrary difference field here W1 improves to $|A|\le L_bW$, since the far contribution vanishes. No normalization is needed. The diagonal and mixed moment bounds now use only one edge, so target work at $t^2$ is at least

$$
\left[1-\pi ah(XL_b)^2-
\frac{2\pi(t-h)XL_b}{\sqrt{\pi h\gamma}}\right] W^2.\tag{W6}
$$

The shear term is nonnegative also for signed differences. If $W=0$, then $z=w_2=0$ and $A=0$, so the field is zero. When the bracket is positive, work at the actual critical stress $\lambda\le t^2$ is strictly positive on every nonzero difference with $F=0$. Two distinct critical fields scaled to $F=1$ would have a feasible average with strictly negative work by the quadratic midpoint identity. This is impossible. Hence W5 and positivity in W6 certify **one oriented critical ray per site**. These conditions hold eventually since $X\to0$, $d_{\max}$ stays bounded and the constants in these inequalities stay bounded.

## 5. Exclusion of contact except in a bounded strip

For any $0<\varepsilon<\pi/2$ and $\varepsilon\le\xi\le\pi-\varepsilon$, the preceding estimates give

$$
g(\xi,r)\ge X\left[m\sin(\varepsilon)e^{ar}-(1+R)A_0-C_2 Z_b\right].
$$

Therefore with $r$ measured **from the bolt-side edge**, every point satisfying

$$
\boxed{r>r_{\rm cut}=
\max\left(0,\frac1a\log\frac{(1+R)A_0+C_2Z_b}{m\sin\varepsilon}\right)}
\tag{W7}
$$

is strictly open. The threshold stays bounded as width grows. For each fixed $\varepsilon$ the fractional contact area is at most $2\varepsilon/\pi+r_{\rm cut}/B$. Taking the large-width limit first and then $\varepsilon\downarrow0$ proves vanishing fractional contact area. One may also use $\varepsilon=1/B$ for large $B$ to obtain $O((1+\log B)/B)$. W7 does not imply contact on the entire complementary strip.

## 6. Arbitrary stiffnesses at a prescribed bounded edge distance

There is a separate extension with no small-spring threshold. Assume fixed $d_b,s_b>0$, $d\le d_b$, $\sin x\ge s_b$, and $B-d_b-H>2$. Use the far-edge cutoff of Stage 28 §4 with depth $D_f=B-d_b-H$. It avoids the patch and the pin. Define

$$
C_f=\frac{(1+R)^2 e^{2a(d_b+H+1)}}{(1-e^{-2a})/(2a)}
\left[(c^2+3c+6)^2+2\nu(c^2+3c+6)+2h(c+3/2)^2+1\right].
$$

Indeed the uncut target integral on $[0,D_f-1]$ is nonpositive by V1 at that length. On the last unit interval $|w|,|w'|,|w''|$ are bounded by $(1+R)e^{a(d_b+H+1)}X$ times $1,c,c^2$. The cubic cutoff has derivative bounds $3/2,6$; the first unit interval supplies the denominator lower bound. Thus $\lambda\le U=t^2+C_f X^2$. Use this $U$ in W1–W2 and replace $C_b$ by $C_b+C_f$ **only in the formula for $J_b$**. W5 and W7 then apply directly.

For uniqueness, let $G_{\rm pair}$ be the geometric work on a difference field with $F=0$. The norm bound gives $G_{\rm pair}\le(DL_b+1/\sqrt\gamma)^2W^2$. Subtract $C_fX^2(DL_b+1/\sqrt\gamma)^2$ from the bracket of W6. Positivity of the modified bracket yields the same uniqueness conclusion at the actual stress. All tests pass eventually for fixed $\kappa>0$ including infinity and arbitrary axial shear including infinity. These are fixed-site results. Without W4 they do not prove that the globally optimal site stays near an edge.

## 7. Verification and limitations

Run **python verification/location29.py** with assertions enabled. It evaluates W3–W7 for 81 dimensionless positive spring examples and checks that 27 double-hard examples do not receive a W4 location claim. The calculator takes $B=qb$ and scaled clearances, with $\kappa=n/(D_1q^2)$ and $s=k_{sX}t_1^2/(4D_1)$. It uses ordinary floating arithmetic and the Stage 27 half-line root routine. These checks illustrate sufficient conditions, not interval proofs or independent PDE solutions. The 27 double-hard examples also pass the Section 6 mode and strip tests at prescribed edge distances up to 0.6 in scaled units. Supply site_radius to use this fixed-site calculation. It leaves the global location field empty. No finite-width exact global coordinates or full free boundary are claimed.
