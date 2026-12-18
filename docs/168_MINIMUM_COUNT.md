# Stage 168 — Exact minimum count, packing and optimal sites

[Two or more bolts](166_TWO_TO_MANY.md) · [Bonded target and obstructions](167_CONTINUOUS_BOND.md) · [Sufficient array](169_DENSE_LIMIT.md)

This is a convergent analytical answer in the physical inputs. It uses polynomial integration, finite real algebraic operations and ordered limits. It does not require finite elements, fitted interaction factors or a guessed buckling shape.

## 1. Geometry and finite stopping index

Specify positive center clearances $e_L,e_R,e_B,e_T$, common footprint half widths $h_x,h_y>0$ and minimum center separation $p>0$. The clearances include the chosen physical edge rules and exceed the corresponding half widths to leave the patches interior. If clearances are measured from the footprint boundary, add its half width first. For a rule on clear distance between equal round holes add the hole diameter to that clear distance for $p$, and the radius for center-to-edge conversion. No code-specific numerical distance is assumed.

Let
$$
R=[e_L,L-e_R]\times[e_B,b-e_T],\quad
W=L-e_L-e_R,\quad H=b-e_B-e_T,
$$
$$
\mathcal P_N=\{P\in R^N:|s_i-s_j|^2\ge p^2\ (i<j)\}.
$$
An empty interval makes all positive counts impossible. Equality in the clearance and spacing rules is allowed. Add any required nonoverlap of rectangular patches by the disjunction $|x_i-x_j|\ge2h_x$ or $|y_i-y_j|\ge2h_y$. Spacing alone does not imply this. Directional pitch rules and excluded regions may also be used if closed, semialgebraic and retaining a positive distance between sites. All subsequent extrema use the actual chosen set.

With the basic rules, two sites exist exactly when $W,H\ge0$ and $W^2+H^2\ge p^2$, by opposite corners. At every count a rigorous upper packing index for nonempty $R$ is
$$
N_{\rm cap}=\left\lfloor\frac{4(WH+p(W+H)+\pi p^2/4)}{\pi p^2}\right\rfloor .
$$
Indeed the disjoint open disks of radius $p/2$ lie inside the rounded offset of $R$, including the segment and point cases. The coaxial rectangular grid gives at least $(1+\lfloor W/p\rfloor)(1+\lfloor H/p\rfloor)$ sites under the basic rules. The exact packing number $N_{\rm pack}$ is the greatest index through the cap for which $\exists P\in\mathcal P_N$ holds. This is a finite polynomial feasibility test by real quantifier elimination, independent of the stress. For purely algebraic bounding one can replace $\pi$ by 3 in the denominator of the expanded nonconstant part of the cap. Grid packing alone need not be optimal.

## 2. Solution as a count function

Let $0\le\epsilon<1$ be the allowed **relative critical-stress shortfall** against the perfect full-area bond. A specified stress $\tau$ may instead be used directly. Define
$$
\Lambda_N=\max_{P\in\mathcal P_N}\lambda(P),\qquad
\epsilon_N=1-\Lambda_N/\lambda_B,\qquad
\tau=(1-\epsilon)\lambda_B .
$$
Assign $-\infty$ to an empty placement maximum and $+\infty$ to its shortfall. Use fixed identical bolt data across counts or a specified list at each count. For the requested progression put $N_0=2$; use $N_0=1$ for the minimum over all bolted connections. Include the no-bolt case only if specifically desired. With empty minimum interpreted as infinity, the answer is
$$
\boxed{N_{\min}(\epsilon)=\min\{N_0\le N\le N_{\rm pack}:\epsilon_N\le\epsilon\}.} \tag{168.1}
$$
Equivalently, the exact interval on which $N$ first succeeds is
$$
\boxed{\epsilon_N\le\epsilon<\min_{N_0\le j<N}\epsilon_j.} \tag{168.2}
$$
This determines the whole tolerance staircase once and for all, including equality. If no count passes, the smallest achievable shortfall is $\epsilon_{\rm best}=\min_{N_0\le N\le N_{\rm pack}}\epsilon_N$. The least count attaining it gives the closest feasible stress with the fewest bolts, also when no tolerance was chosen. If even the first count is infeasible report no admissible array. Stage 167 proves $\epsilon_{\rm best}>0$ whenever the finite list is nonempty. Zero tolerance is impossible. A maximizer at one count need not extend by one point, so monotonicity for nested fixed layouts does not justify binary search on these independent maxima.

The remainder eliminates the unknown continuum and placement extrema from this prescription.

## 3. Upper sequence from polynomials

At degree $d$ use tensor polynomials of degrees at most $d$ in each variable. In the notation of Stage 115 put
$$
w_2=X(L-X)P_0,\qquad w_1=w_2+X(L-X)P_1
\prod_{j:n_j=\infty}\left[((X-x_j)/L)^2+((Y-y_j)/b)^2\right].
$$
The Bernstein coefficients of $P_1$ on the normalized rectangle are nonnegative. Use $u_i=Xr_i$, $v_i=z_i$, both polynomial factors unrestricted, and impose the translation gauges and every hard shear equality exactly. Use **physical** shear energies on these fields. The least quotient $U_d(P)$ on this cone is a finite polynomial test: integrate monomials by powers at rectangle endpoints, impose $G=1$ and minimize a quadratic form under linear inequalities and equalities. For instance $U_d(P)\ge c$ means that no such coefficient tuple has work strictly below $c$. Take infinity if there is no trial. Degree elevation retains previous fields.

These upper values decrease to $\lambda(P)$. For hard normal sites apply the logarithmic pinned approximation of Stage 59 on disjoint disks, smooth, then divide by the product as in Stage 115. Vanishing near each hard site makes the division smooth. End-odd sign-preserving smoothing and positive Bernstein approximation of the gap quotient give density in bending norm. Independently approximate the membranes with their axial trace. The hard shear residuals tend to zero. Correct them using a finite polynomial membrane right inverse: independence from Stage 166 and density imply eventual full row rank, since a proper stabilized image of the nested finite-dimensional ranges would contradict independence. Common transverse gauge corrections do not change any slip. With no transverse rows the individual gauges also preserve all active observations.

Rank persists in a neighborhood of each layout by continuity of the minors. Compactness gives one degree with such rank everywhere, also found by a finite quantified rank test at successive degrees. At sufficiently large degree a common trial with $G>0$ always exists by right inversion. The finite values are continuous then: upper semicontinuity follows by transporting fixed coefficients in the moving product and making the small hard shear correction. For lower semicontinuity, bounded-energy normalized minimizing fields have bounded coefficients locally by coercivity and injectivity of multiplication by the nonzero product at the limiting layout. Extract a convergent coefficient subsequence.

For the continuum lower semicontinuity use weak compactness of bounded minimizing sequences, compactness of $G$ and uniform convergence of bending displacements. Patch averages pass to limits under moving sites since indicators converge in $L^2$ and the fields and slopes are bounded there. The translation bound is uniform for fixed positive patch sizes. Upper semicontinuity follows from the decreasing continuous upper sequence. Hence $\lambda$ is continuous and $U_d\downarrow\lambda$ uniformly by compactness.

## 4. Lower sequence including transverse shear

Use the twelve independent strain components, local energy norm, point kernels, compatibility tests and dyadic tent rows of [Stage 31, Sections 2, 4 and 5](31_STRAIN_CERTIFICATES.md). In particular for each plate write $p_i=w_{i,X}$, $f_i=w_{i,XX}$, $g_i=w_{i,XY}$, $e_i=u_{i,X}$, $m_i'=v_{i,Y}$, $r_i'=u_{i,Y}+v_{i,X}$ and $I$ for the longitudinal primitive starting at zero. On true fields $u_i=Ie_i$ and $w_{i,Y}=Ig_i$ by the end trace. Stage 31 supplies all axial and normal rows. The following additional reconstruction retains **every** transverse row.

For a single plate choose $\psi(Y)=6Y(b-Y)/b^3$ with integral one, and write $Jm'(X,Y)=\int_0^Y m'(X,\eta)d\eta$. Angular brackets denote transverse integration at fixed $X$. Use
$$
\widetilde v=Jm'-\langle\psi Jm'\rangle+
I\{\langle\psi r'\rangle+\langle\psi' Ie\rangle\}.
$$
Indeed $\partial_X\langle\psi v\rangle=\langle\psi r'\rangle+\langle\psi'u\rangle$ by integration by parts. Thus $v=\widetilde v+$ constant. Append one free scalar $z$ for the difference of constants if transverse rows are active, giving
$$
S_{jY}=z+\fint_{A_j}
\left[\widetilde v_1-\widetilde v_2+\tfrac12(t_1 Ig_1+t_2 Ig_2)\right].
$$
These are bounded piecewise polynomial rows in the relaxed strain variables. Their formula extends to the compatible limit by the membrane approximation of Stage 31 or by Korn closure. The relative constant is bounded on energy sublevels by any active transverse row.

At level $d$ retain the Stage 31 compatibility moments and tent rows through level $d$, dense nested contact tests, all hard equalities, finite spring terms and the new transverse rows. Let $B_d(P)$ be the maximum projected geometric work (cell means of $p_i$) for total work at most one in that relaxation. For maximum cell sides $l_X,l_Y$ use
$$
\eta_d=\tfrac19\max_i(t_i/D_i)
\max\{l_X^2/(1-\nu^2),l_Y^2/[2(1-\nu)]\},\qquad
L_d(P)=\max_{j\le d}\frac1{B_j(P)+\eta_j}.
$$
Then $L_d(P)\uparrow\lambda(P)$. For the bound the cell Poincaré estimate only uses true bending fields. For convergence weak limits of maximizing strain variables satisfy all compatibility moments and all gap tests. Projected slope work converges by the tent argument: a dyadic mean detail at side length $l$ costs at most $C l^2$ times the bounded squared strain norm, by integrating against the tent in the split direction. Summing the tail over alternating splits gives a uniform vanishing bound, and fixed coarse means converge weakly as scalar observations. The transverse rows pass to the limit as above. Thus the limiting work cannot exceed the continuum maximum of $G$ on the unit energy ball. Conversely projected true maximizing fields approach that maximum. This proves the claim.

For finite evaluation restrict to the Riesz span of the finitely many strain rows and keep $z$ separately. Orthogonal projection preserves every reading and cannot increase work. Gram entries are integrals of piecewise polynomials with breakpoints at patch, site and partition coordinates. Splitting by their orders and allowing dependent rows via redundant Gram coefficients gives a finite semialgebraic problem without a rank assumption on the relaxation.

## 5. Exact count decisions and layout recovery

Using real polynomial quantifiers on the finite problems, form
$$
\boxed{\sup_{P\in\mathcal P_N}L_d(P)\ \uparrow\ \Lambda_N,\qquad
\max_{P\in\mathcal P_N}U_d(P)\ \downarrow\ \Lambda_N.} \tag{168.3}
$$
For the first assertion evaluate at a true optimum. The second uses uniform convergence. With algebraic inputs the finite tests use real algebraic arithmetic; arbitrary real inputs are treated as parameters with exact comparisons. No grid density on a possibly isolated packing configuration is assumed. These expressions and (167.1) are the analytical inputs to (168.1). For example if $\lambda_B\in[B_d^-,B_d^+]$, success is certified by the lower placement bound reaching $(1-\epsilon)B_d^+$ and failure by the upper bound strictly below $(1-\epsilon)B_d^-$. Strict comparisons terminate under refinement. At exact equality the ordered limits define success; a finite equality decision is not promised.

An equivalent equality-safe test at exact $\tau$ is that for **every** sufficiently large degree the compact set
$$
\mathcal P_N\cap\{P:U_d(P)\ge\tau\}
$$
is nonempty. These sets are nested and their intersection gives all qualifying layouts. At $\tau=\Lambda_N$ it gives precisely the maximizers. To extract a specific layout minimize the first coordinate over these sets and take the increasing limit. Restrict to that exact coordinate, repeat for the next and continue through $2N$ coordinates. Compactness proves each step and resolves permutation ties. This also gives two-bolt locations without presupposing their symmetry. For a given chosen layout, normalized modes follow from strong cluster limits of near-optimal polynomial fields by (115.1); to obtain all modes allow all approximating sequences. Reactions then follow from Stage 166.
