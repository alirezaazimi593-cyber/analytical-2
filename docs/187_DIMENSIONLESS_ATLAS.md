# 187 — Dimensionless global map from one to n fasteners

[Similarity](178_SIMILARITY.md) · [Stress brackets](168_MINIMUM_COUNT.md) · [Coordinates](184_ORDERED_PLACEMENT.md) · [Transition sets](188_TRANSITION_SETS.md) · [Explicit sections](189_WEAK_PHASES.md)

## 1. Inputs and outputs

Use the two fully overlapping rectangular Kirchhoff–Love plates, common axial stress, common isotropic material and supports of Stage 178. Put $T=t_1+t_2$. The parameter vector for identical bolts is
$$
\theta=(B,r,\nu,h_x,h_y,e_L,e_R,e_B,e_T,p,\alpha,\beta_X,\beta_Y),
\quad B=b/L,\quad r=t_1/T,\quad
(\alpha,\beta_X,\beta_Y)=\left(\frac{k_N L^2}{ET^3},\frac{k_X}{ET},\frac{k_Y}{ET}\right).
$$
Here $h_x,h_y$ are patch half-sizes, $e$ are center setbacks, and $p$ is center pitch, **all already divided by length L**. Set $r_1=r,r_2=1-r$. Require $B>0$, $0<r<1$, $0<\nu<1/2$, positive half-sizes and pitch, $e_L,e_R>h_x$, $e_B,e_T>h_y$. Stiffnesses range from zero through the hard endpoint. Use separate lists for heterogeneous hardware, retaining the fixed-patch row independence of Stage 166. Equalities at the design limits are allowed. Additional closed semialgebraic exclusions can be appended to the layout tests.

On the normalized plate, use
$$
R=[e_L,1-e_R]\times[e_B,B-e_T],\quad
P_k=\{s\in R^k:\ |s_i-s_j|^2\ge p^2\quad(i<j)\}.
$$
The map for each $1\le k\le n$ returns feasibility, optimum dimensionless stress $V_k$, **all** optimal centers $O_k$, and the active layout constraints. At infeasible counts return the empty set and no stress. For a maximum of $n$ bolts with no other cost, return all feasible $k$ attaining $\max_{j\le n}V_j$. A minimum-cost tie rule can choose the smallest. For exactly $k$ bolts use its own sheet of the map. The physical coordinates and stress are $Ls_i$ and $ET^2V_k/L^2$. For no relocation use Stage 184's prefix criterion instead of comparing independent maxima.

For a layout let $\lambda_\theta(s)$ denote (178.2). In the unit geometric-work section with $g\ge0$ everywhere it minimizes
$$
A+\alpha R_N+\beta_X R_X+\beta_Y R_Y,\quad
R_N=\sum g(s_i)^2,\quad R_X=\sum S_{iX}^2,\quad
R_Y=k^{-1}\sum_{i<j}(S_{iY}-S_{jY})^2 .
$$
Here $A=\mathcal E_*$ and the readings are the full membrane and slope averages in fixed translation gauges. This is exact after minimizing the one free relative translation, including $R_Y=0$ for one bolt. Infinite coefficients impose zero corresponding residual. For unequal transverse weights use (178.3) instead. No frictional tractions or postbuckling strengths are modeled.

## 2. Geometry boundaries before mechanics

Let $w=1-e_L-e_R$, $h=B-e_B-e_T$. Negative width or height removes all counts. For $w>0$ define the universal packing functions for $k\ge2$
$$
D_k(z)=\max_{(u_i,v_i)\in[0,1]^2}\ \min_{i<j}
\sqrt{(u_i-u_j)^2+z^2(v_i-v_j)^2}.
$$
The maximum ranges over all k points. Then the last feasible pitch is
$$
p_k=wD_k(h/w).
$$
The boundary belongs to the feasible side. $D_2(z)=\sqrt{1+z^2}$, $D_k(0)=1/(k-1)$, and for $w=0$ the threshold is $h/(k-1)$. This follows by rescaling, with the segment case from summing the ordered gaps. Each graph is semialgebraic: impose all squared distances at least $d^2$, $d\ge0$, and exclude any strictly larger feasible $d$ by real quantifiers. Moreover $|D_k(z)-D_k(z')|\le |z-z'|$ by the reverse triangle inequality at fixed points. Thus only one scalar aspect parameter is needed for each basic packing boundary. Additional patch-exclusion rules require the corresponding modified feasibility test. For nonempty R the single site has no pitch cutoff.

## 3. Exact stress and coordinate sheets by two limits

For any compact layout family $C_\theta\subseteq P_k$ specified by closed polynomial conditions at fixed inputs, form
$$
l_d(C)=\sup_C L_{kd},\qquad u_d(C)=\max_C U_{kd}
$$
using Stage 168 in dimensionless units. Test emptiness first. The upper polynomials retain the product of all hard normal factors. The lower relaxation keeps the transverse reconstruction. For nonempty fibers
$$
V_C=\lim_d l_d(C)=\lim_d u_d(C),\qquad
O_C=\bigcap_d\{s\in C:U_{kd}(s)\ge l_d(C)\}. \tag{187.1}
$$
The two brackets are monotone. The second formula follows by passing to the pointwise limit at each candidate, with the reverse inclusion from the upper trial and lower bound. For $C=P_k$ these are $V_k,O_k$. Minimize successive coordinates over the nested sets as in Stage 184 to obtain a particular vector. This construction handles isolated feasible layouts, repeated modes and multiple global optima. It needs no continuous selection of a single optimizer. Each finite step uses polynomial integration, linear algebra and real quantifiers. General real inputs are parameters. No finite decision of arbitrary limiting equality is assumed.

For a finite union of counts use the disjoint union of the corresponding sheets. For an ordered prefix objective replace the brackets in (187.1) with (184.2) and its associated outer sets. These constructions do not require monotonicity of $V_k$ in k.

## 4. Explicit normal stiffness sections at arbitrary shear

Hold everything except finite $\alpha$ fixed. For a target $z$ define at each layout $A_s=A+\beta_XR_X+\beta_YR_Y$ on the fixed admissible section including hard shear constraints. Put
$$
t_s(z)=\max\left(0,\sup_{R_N>0}\frac{z-A_s}{R_N}\right)
$$
with zero for an empty positive-row set and infinity if any field with $R_N=0$ has $A_s<z$. Then
$$
T_C(z)=\inf_{s\in C}t_s(z),\qquad
V_C(\alpha)\ge z\ \Longleftrightarrow\ \alpha\ge T_C(z)
\quad(0\le\alpha<\infty). \tag{187.2}
$$
Indeed every competitor must meet the target. If the infimum is finite a minimizing sequence of sites has a cluster point meeting the target by joint continuity at finite stiffness (Stage 188). Thus the infimum is attained in that case. Evaluate $T_C$ without field suprema by taking the infimum of nonnegative rational $\alpha$ with $\lim_d u_d(C;\alpha)\ge z$, using infinity for the empty set. Monotonicity supplies the same infimum even at plateaus. Hard $\alpha$ is evaluated separately by (187.1).

For each target z the complete finite stiffness interval on which the class optimum equals z is
$$
I_C(z)=[T_C(z),\infty)\ \setminus\
\bigcup_{m\ge1}[T_C(z+1/m),\infty)
$$
where an infinite left endpoint denotes the empty set. This formula follows because strict exceedance contains some $1/m$ margin. Two classes tie at the global optimum exactly on
$$
\bigcup_z I_C(z)\cap I_D(z)\cap I_{\rm all}(z).
$$
Here the union over real z describes the graph parametrically. Stage 188 supplies countable boundary tests, including whether a tie actually switches. Swapping the selected residual gives the axial or transverse stiffness section for identical hardware. More generally along any nonnegative stiffness ray replace $R_N$ by its nonnegative weighted row sum and include the fixed background in $A_s$. The interval construction does not assume a unique crossing or differentiate an optimized stress.
