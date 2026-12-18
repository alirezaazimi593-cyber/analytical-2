# 208 — Two strict decisions inside overlapping Stage 204 intervals

[Shared work](207_SHARED_WORK.md) · [Membrane strip bounds](12_DIRECT_ONE_CONNECTOR_OPTIMUM.md) · [Global comparison](184_ORDERED_PLACEMENT.md)

## 1. A direct reflection test at positive stiffness

Compare a single site $P=(x,y)$ and $Q=(1-x,y)$, both permitted, with the same normal stiffness and common patch half-sizes. Let the positive axial weights be $\beta_P,\beta_Q$, allowing hard endpoints. The transverse row is released by the single translation. Under reflection of both bending fields the normal work, contact cone and geometric work agree and the mean axial bending reading $\ell$ changes sign. After minimizing membranes the axial work is $\kappa_s\ell^2$, where
$$
\kappa_s=(1/\beta_s+M_s)^{-1},\qquad
C_m\frac{x_s^2}{B}\le M_s\le C_m\frac{x_s-h_x/3}{2h_y},\quad
C_m=r_1^{-1}+r_2^{-1}.
$$
These are (D14) in Stage 178 units. They follow by testing axial displacement proportional to $\xi$ with transverse Poisson contraction, and bounding the squared axial averaging kernel by the integral of its squared linear tail. Neither estimate assumes a reflected membrane boundary condition.

Put
$$
\Delta=\left(1/\beta_P+C_m(x-h_x/3)/(2h_y)\right)^{-1}
-\left(1/\beta_Q+C_m(1-x)^2/B\right)^{-1}.
$$
Use the estimates $R,q_0$ of Stage 207 for P. For a normalized P winner the end-supported slope average satisfies
$$
|\ell|\ge L_\ell=\left[q_0\frac{r_1\pi H_x}{2}|\cos(\pi x)|N_- c-
\frac{R}{2\sqrt{|A_{\rm patch}|L_c}}\right]_+ .
$$
Indeed the residual bending reading is bounded by $\sqrt{G_*(h)}/(2\sqrt{|A_{\rm patch}|})$ by weighted Cauchy–Schwarz and $r_1+r_2=1$. If $\Delta>0$ then
$$
\boxed{\lambda(P)-\lambda(Q)\ge\Delta L_\ell^2.} \tag{208.1}
$$
Reflect the P winner into the Q trial after condensation. This cancels the full bending work even for a small stress difference. At exact equality of the two effective stiffnesses the stresses agree by the bijection. Where both residual lower bounds are positive, the sign of the exact difference is exactly the sign of $\kappa_P-\kappa_Q$. The finite strip bounds need not resolve equality of actual compliances.

## 2. One input family for two overlapping comparisons

Work on a unit length with
$$
B=1/10,\quad r_1=1/3,\quad r_2=2/3,\quad \nu=1/3,\quad
e_L=e_R=1/10,\quad e_B=e_T=1/40,\quad p=1/10,
$$
$$
h_x=1/100,\quad h_y=1/50,\qquad
0<\alpha\le10^{-10},\quad \beta_X=\beta_Y=10\alpha .
$$
The count decision compares counts one and two only. All three stiffnesses are positive. The bounds below are rational margins proved by elementary inequalities, not a numerical eigenvalue calculation.

From Stage 204 $L_c>1/4$ and $\gamma\ge23/32$. From $9<\pi^2<10$ and $\cosh x\le1/(1-x^2)$ for $0\le x<1$, $c>0.95$ and $N_->2$. Stage 207 gives $K_{\max}<9$ by substitution. Each $J_j$ is at most $\alpha(1+30\pi^2/36)<10\alpha$. Consequently a uniform choice is $E=300\alpha$ through two sites, since $4\cdot10/(r_1\pi^2 Bc^2)<300$. This gives $R<1/4000$ and $q_0>0.99$. Concavity of sine gives $\sin(\pi/10)\ge1/5$. Hence
$$
l_*>0.99\cdot2\cdot0.95/5-9/4000>0.37 .
$$

**Count.** The center area is $0.8\cdot0.05=0.04>\pi p^2$, so every single site can accept another. Thus
$$
\boxed{\Lambda_2-\Lambda_1\ge\alpha(0.37)^2>0.}
$$
This is a statement about **global** optima, not just a particular pair. To check overlap of the older test, put $A_0=2\alpha/(r_1\pi^2 B)$. Even the largest normal-only lower increment in (204.1) for either count is at most $2c^2 A_0<2A_0$. The one-site upper increment from its full permitted axial interval is at least $A_0(10\pi^2/36)\cos^2(\pi/10)/c^2>2A_0$, since $\cos^2(\pi/10)>0.9$. The two-site upper using those intervals is at least as large. Therefore the two original global brackets both contain $\lambda_T+2A_0$. The shared-field estimate separates the counts.

**Position.** Take $P=(0.1,0.05)$ and $Q=(0.9,0.05)$. Their Stage 204 single-site brackets are identical by reflection. Yet $(x-h_x/3)/(2h_y)=29/12<81/10=(1-x)^2/B$, so $\Delta>0$. Also $|A_{\rm patch}|=0.0008$, $H_x>0.99$ by $\sin u\ge u-u^3/6$, and $\cos(\pi/10)>0.9$. Therefore
$$
L_\ell>0.99\cdot(1/2)\cdot0.99\cdot0.9\cdot2\cdot0.95-
\frac{1/4000}{2\sqrt{0.0008/4}}>0.8.
$$
Equation (208.1) proves $\lambda(P)-\lambda(Q)>0.64\Delta>0$ over the entire stated interval. This rules out Q as a global winner, without asserting that P is the best of all sites. The compliance difference may be evaluated without subtraction of nearly equal numbers by putting the two fractions over their common denominator.

## 3. Which boundary information follows?

Every strict inequality above removes the corresponding point from the direct switch set in the fixed comparison. In particular the example has no one-versus-two count exchange anywhere in its stated positive stiffness interval. The general inequalities of Stages 206–208 use finitely many elementary evaluations. They still admit an undecided region. Vanishing of a lower bound is not evidence of a transition. No claim about full finite evaluation of every nonlinear switch is made.
