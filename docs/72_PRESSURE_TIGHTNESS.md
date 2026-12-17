# Stage 72 — Pressure concentration at the spring scale and continuity of hard forces

[Kernel](60_PRESSURE_COLLAPSE.md) · [Sharp bound](65_FORCE_SLOPE.md) · [Disk comparison](70_LOCAL_RELEASE.md) · [Radius law](71_DISK_LAW.md) · [Checks](../verification/disk71_72.py)

## 1. Results for the original continuous obstacle

Keep the geometry, shear condensation, normalization and $Q=A_0-HG$ of Stage 70. All lengths and stiffnesses below are numerical in fixed units. The physical spring length is $\sqrt{D_r/n}$, so fixed factors of $\sqrt{D_r}$ can be absorbed in scale constants.

* Along any strongly convergent sequence of normalized hard modes with finite reactions whose limit also has finite reaction, the reactions converge. In particular if $P_*=0$ the hard force is continuous and bounded on the whole compact set $E$ and attains its maximum $F_*$. No spectral or growth restriction is used.
* For actual finite winners approaching a finite-force hard mode, excess positive pressure concentrating at the pin is tight on the spring scale after division by the normal force, in the precise sense of Section 3. This controls the entire concentrating mass, beyond the nearest-contact estimate of Stage 60.
* Consequently the Dini sum in Stage 70 can be removed if
$$
d_\rho=o(\rho^2). \tag{72.1}
$$
Under (72.1), at any multiplicity, $n(H-\lambda_n)\to F_*^2$ and $N_n=n g_n(s)\to F_*$. Even $d_\rho=O(\rho^2)$ implies bounded $N_n$ and $H-\lambda_n=O(1/n)$.

## 2. A two-point estimate for the differentiated kernel

Use $D(t,x)=tK_t(t,x)$ from Stage 60, $x$ the directional cosine. For $t>0$,
$$
D(t,x)\ge-2/\mathrm e^2,\qquad
D(t,x)+D(1/t,x)\ge b:=2-\mathrm e/2-2/\mathrm e^2>0 . \tag{72.2}
$$
Indeed put $v=1+t^{-2}-2x/t$. For $v\le1$ the Stage 60 convexity argument gives $D\ge1$ (it only needs $1/t\ge1-\sqrt v$). For $v>1$,
$$
D=t^2[(1+v)\log(v)/2+1-v]+1-\tfrac12\log v .
$$
The bracket is nonnegative. At fixed $v$ the smallest possible $t$ is $u=1/(1+\sqrt v)$, attained at $x=1$. Hence
$$
D\ge 2u[1-(1-u)\log((1-u)/u)]\ge2u(1+\log u)\ge-2/\mathrm e^2.
$$
One of $t,1/t$ is at least one, so Stage 65 supplies the second inequality. The kernel $D$ is bounded, tends uniformly to zero as $t\downarrow0$ and to one as $t\to\infty$ by expansion of the Stage 60 formula. At coincidence use the continuous extension. In particular
$|K(t/\theta,x)-K(t,x)|\le C|\log\theta|$ for $0<\theta<1$.

## 3. No escaping pressure at intermediate radii

Translate the pin to zero. Write $W_i\to V$ strongly, $F=F(V)<\infty$. Use either finite winners with $n_i\to\infty$, $a_i=N_i/n_i$, or hard modes with finite reactions $N_i$ and $a_i=0$. Let $\mu_i$ denote positive pressure off the pin. The local distribution is $\mu_i-N_i\delta_0$ in physical force units, and the limit is $\mu-F\delta_0$, with $\mu$ finite locally and no atom at zero by Stage 54. For hard modes the gap is $C^1$ locally by convolution with the plate fundamental solution and its slope at zero is zero. In either case nonnegative cutoff testing gives $\liminf N_i\ge F$.

Consider a subsequence with $N_i\ge F+\eta$, $\eta>0$. After extraction let $1/N_i\to h\ge0$. The normalized measures $\nu_i=\mu_i/N_i$ are locally bounded by cutoff testing and converge locally weakly to
$$
h\mu+(1-hF)\delta_0.
$$
Pick radii $R_i\downarrow0$ sufficiently slowly that
$\nu_i(B_{R_i})\to m=1-hF>0$ and in the finite case $R_i\sqrt{n_i}\to\infty$. This follows by diagonal selection at continuity radii. We prove that in the finite case
$$
\lim_{L\to\infty}\limsup_i
\nu_i\{L/\sqrt{n_i}<|z|<R_i\}=0 . \tag{72.3}
$$
In the hard case we prove $m=0$, a contradiction.

First establish an estimate at **any** sequence of contact points $r_i e_i$ tending to zero with $r_i>0$ and $a_i/(N_i r_i^2)\to0$. Use the Stage 60 representation with a fixed cutoff $\chi$ equal to one near zero, $M_i=\int\chi\,d\mu_i$. In the following formulas suppress the index and write $A=8\pi D_r a$, $B=8\pi D_r\nabla g(0)\cdot e$,
$$
8\pi D_r g(re)=A+Br+r^2 C(r),\qquad
rC'(r)=M-N-\int D(|\xi|/r,e\cdot\hat\xi)\chi\,d\mu_i+O((1+N)r^\alpha).
$$
The derivative identity follows from the same representation even with pressure inside radius $r$, since $D$ is bounded. The remainder estimate is for each fixed cutoff. Thus $|C(\theta r)-C(r)|\le C_0 N(1+|\log\theta|)$ for sufficiently small radii. At a contact, $Br=-A-r^2 C(r)$ and $r C'(r)=2A/r^2+B/r$. Nonnegativity at $\theta r$ gives
$$
(\theta-\theta^2)C(r)\le (1-\theta)A/r^2+
\theta^2[C(\theta r)-C(r)].
$$
First take the upper limit after division by $N$, then send $\theta$ to zero. This yields $\limsup C(r)/N\le0$, hence $\liminf r C'(r)/N\ge0$. In particular at these points
$$
\limsup_i\int D(|\xi|/r_i,e_i\cdot\hat\xi)\chi(\xi)\,d\nu_i(\xi)
\le h\left(\int\chi\,d\mu-F\right). \tag{72.4}
$$
This holds uniformly over contact sets whose outer radii tend to zero and whose minimum scaled radii tend to infinity in the finite case, by selecting near maximizers. In the hard case all punctured radii qualify.

For the finite case suppose (72.3) fails. Extract a weak limit of the radial images of $\nu_i|_{B_{R_i}}$ under $z\mapsto\sqrt{n_i}|z|$ on the compactified interval $[0,\infty]$ with mass $p>0$ at infinity. Such a limit follows by choosing a subsequence with positive mass beyond thresholds tending to infinity. Choose $L_i\to\infty$ so slowly that the masses above $L_i$ and above $\sqrt{L_i}$ both tend to $p$, by a second diagonal choice at continuity radii. Let $S_i$ be the portion of the disk above $L_i$. In the hard case take $S_i=B_{R_i}\setminus\{0\}$ and $p=m$.

Integrate (72.4) over $S_i$ against $\nu_i$. Almost every test point is a contact. The self-interaction on $S_i\times S_i$ is at least $b\,\nu_i(S_i)^2/2$ by (72.2). Exterior sources beyond $R_i$ contribute nonnegatively since $t\ge1$. In the finite case the transition strip between $\sqrt{L_i}$ and $L_i$ has vanishing mass. Sources below it contribute $o(1)$ by uniform decay of $D$ at zero. Thus
$$
b p^2/2\le p h\left(\int\chi\,d\mu-F\right).
$$
Shrinking the fixed cutoff after the sequence limit gives a nonpositive right side. This contradicts $p>0$. This proves (72.3) and excludes every hard excess subsequence, giving the asserted hard-force continuity.

**Further localization for positive limiting force.** If $F>0$ and $N_i$ is bounded on the excess subsequence, all the collapsing mass in (72.3) actually tends to the origin in spring coordinates. At any contact $r\to0$, the displayed inequality with $\theta=1/2$ gives $C(r)\le 2A/r^2+C_1 N_i$ (enlarging the constant). Choose the cutoff with limiting punctured mass below $F/4$. The representation in Stage 60 gives
$$
C(r)\ge (F/2)\log(1/r)-C_2 .
$$
Indeed $M_i-N_i\le-F/2$, the kernel $K$ is bounded below for all ratios by (54.2) and the large-ratio bound, and the smooth remainder is bounded. Consequently every such contact satisfies $n_i r^2\log(1/r)\le C_3$. This extends the nearest-zero conclusion to every contact approaching the pin. In particular for every fixed $\epsilon>0$ the annulus $\epsilon/\sqrt{n_i}\le r<R_i$ eventually has no contact. This argument gives no bound on the amount of pressure at the smaller radii.

For context, [Aleksanyan's free-boundary regularity analysis](https://link.springer.com/article/10.1007/s00526-019-1638-5) uses improvement of flatness. The two-point argument here uses no flatness of the contact set. In particular regularity away from the pin is not invoked to infer a rate at the pin.

## 4. A single scale replaces the Dini series

Either rate in Section 1 implies $P_*=0$ by Stage 71. Take a convergent subsequence of finite winners and use the notation of Section 3. To exclude unbounded force, or a persistent excess above $F_*$, it suffices to consider $N_i\ge F+\eta$ after extraction. For fixed $L$ put $\rho=L/\sqrt{n_i}$, and use the gap lift $U_\rho$ of Stage 70. The finite equilibrium identity on this lift gives
$$
q_\rho(W_i)=N_i-\int\chi_\rho\,d\mu_i+
(H-\lambda_{n_i})G(W_i,U_\rho).
$$
The last term is $o(1)$ uniformly since $G[U_\rho]$ is bounded. Since $\chi_\rho=1$ on the half disk, (72.3) and $\rho<R_i$ eventually imply
$$
\lim_{L\to\infty}\limsup_i |q_\rho(W_i)/N_i-hF|=0 .
$$
Using $W_i-a_iU_\rho$ in the signed-disk comparison of Stage 70 yields
$$
1+\frac{n_i(H-\lambda_{n_i})}{N_i^2}
\le 2q_\rho(W_i)/N_i+C/L^2+C n_i d_\rho/N_i^2 . \tag{72.5}
$$
If $N_i\to\infty$ and $d_\rho=O(\rho^2)$ the last term vanishes for fixed $L$, and $h=0$. Sending $L$ to infinity contradicts the left side. Hence all forces are bounded. The same inequality gives bounded scaled deficits on excess subsequences. More generally the bounded forces give $H-\lambda_n=O(1/n)$ by integration of the concave stress derivative as in Stage 60.

Under (72.1) the last term vanishes even for bounded excess. For $N_i\to N>F_*$, use (50.2) and then let $L$ increase to obtain
$$
N^2+F_*^2\le2NF\le2NF_*,
$$
which is impossible. Thus all limiting forces are at most $F_*$. Integrating the stress derivative gives the matching upper coefficient, and the secant bounds of Stage 60 give convergence of every force. A persistent excess over a smaller limiting mode force would contradict the same inequality with $N=F_*$, so every cluster mode maximizes the hard force.

## 5. Remaining distinction

The scalar rate $\rho^2/(1+\log(R/\rho))^2$ meets (72.1) but fails the Dini test. No such example is asserted to be realized by a plate. Pressure tightness excludes loss at intermediate scales. It still permits nonzero mass at bounded scaled radii or smaller. Stage 71 gives only $o(\rho)$ at zero flux. The gap between that estimate and (72.1) remains, as does unconditional uniqueness of the inverse coefficient at degenerate zero-flux sites. Nothing here evaluates a general finite-stiffness obstacle eigenfield by a finite list of special functions.
