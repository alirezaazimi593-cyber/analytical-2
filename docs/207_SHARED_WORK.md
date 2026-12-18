# 207 — Compare the changed rows, including when separate stress brackets overlap

[Root-free separation](206_ROOT_FREE_GAP.md) · [Shear balance](178_SIMILARITY.md) · [Independent layouts](184_ORDERED_PLACEMENT.md) · [Examples](208_OVERLAP_REGIONS.md)

## 1. A single-field comparison

Use the full supported pair of unequal plates in normalized variables. All sites satisfy the four setbacks, positive patch margins and squared pairwise pitch inequalities. For two feasible arrays P and Q, use the same bending and membrane gauges. Eliminate the **one** relative transverse translation for each array separately. For finite transverse weights $b_i$, put $b_\Sigma=\sum b_i$. The work rows are squared readings with weights
$$
(\alpha_i,g(s_i)),\quad(\beta_{iX},S_{iX}),\quad
(b_i b_j/b_\Sigma,S_{iY}-S_{jY})\quad(i<j).
$$
Omit the last group for zero sum. For hard transverse rows select one as anchor, require equality of every other hard reading with the anchor, and subtract its reading from each finite transverse row. Use the direct hard equalities for axial and normal rows. This representation retains the actual membrane fields. In particular inserting a transverse spring can change the coefficients of **old** pairs.

Suppose the hard feasible set for P is contained in that for Q. Subtract the two finite work lists, matching equal readings up to sign, and write the difference as $\sum_r d_r L_r^2$ with signed coefficients. Let W be any unit-geometric-work winner for P. Testing Q at the same gauged fields gives
$$
\boxed{\lambda(P)-\lambda(Q)\ge\sum_r d_r L_r(W)^2.} \tag{207.1}
$$
Common normal, axial, and unchanged transverse difference terms disappear exactly before estimation. A deleted hard row is handled by feasibility, not by subtracting infinities. Swapping P and Q gives the reverse bound when feasible. This argument permits active contact and ties.

## 2. Explicit control of every reading on P winners

Use $A$ for free work, $V$ the positive-gap first free unit field, $G_*$ the normalized geometric form and $c=\operatorname{sech}(\pi B/\sqrt2)$. Suppose $\lambda(P)\le\lambda_T+E$ for a **known** $E\ge0$. For finite rows, Stage 203 gives
$$
E=\frac{2\sum_j J_j(x_j)}{r_1\pi^2 Bc^2}
$$
using actual intensities and the smaller sheet as sheet 1. Drop a lone transverse weight. For hard rows use this only if the free trial satisfies them. An always-valid alternative is $E=5/[2(1-\nu^2)]-L_0$ by Stage 193. One may take the smallest valid bound. For any stated upper trial of stress U, $U-L_0$ also works.

With $L_c,\gamma$ from Stage 206 put
$$
R=\sqrt{E/\gamma},\qquad q_0=\sqrt{[1-R^2/L_c]_+}.
$$
Decompose $W=qV+h$ in free geometric coordinates. The spectral estimate gives $A[h]\le R^2$ and $1\ge|q|\ge q_0$. For each reading choose $a_r\le|L_r(V)|\le b_r$ and $|L_r(h)|\le K_r\sqrt{A[h]}$. Then
$$
l_r=[q_0a_r-K_rR]_+,\qquad u_r=b_r+K_rR
$$
bound the absolute reading on W. In particular
$$
\boxed{\lambda(P)-\lambda(Q)\ge
\sum_{d_r>0}d_r l_r^2+\sum_{d_r<0}d_r u_r^2.} \tag{207.2}
$$
A positive right side excludes Q from global optimality without comparing independent stress intervals. A nonpositive value need not indicate a loss.

## 3. Constants with no inverse operator

Let $N_-=\sqrt{2/(r_1\pi^2B)}$, $N_+=N_-/c$, and $H_x=\sin(\pi h_x)/(\pi h_x)$. For a normal reading take
$$
a_r=N_-c\sin(\pi x),\qquad b_r=N_+\sin(\pi x),\qquad K_r=\sqrt{B_s}
$$
with $B_s$ from Stage 204. For an axial reading take
$$
(a_r,b_r)=\frac{r_1\pi H_x}{2}|\cos(\pi x)|(N_-c,N_+).
$$
For a transverse difference take zero as lower bound and the sum of $(r_1\pi/\sqrt2)N_+|\sin(\pi x)|$ at the two sites as upper bound. These follow from the shape bounds of Stage 203. The expressions assume a common rectangular patch; use each local half-size where appropriate.

Here are explicit norm bounds for the full slips. Denote patch area by $a_P$, temporarily using P as a patch subscript. For a component of the bending part of the slip take
$$
K_{\rm bend}(a_P)=\frac1{2\sqrt{a_P}}\sum_i
\frac{r_i}{\sqrt{(1-\nu)d_i}} .
$$
Indeed both components of the slope have longitudinal mean zero or zero initial trace respectively. The unit-interval derivative inequality with constant one and bending coercivity bound each component in $L^2$ by the indicated Hessian bound. Patch averaging costs $1/\sqrt{a_P}$. For axial slip one may add $\sum_i1/\sqrt{a_P r_i}$, since the axial displacement has zero initial trace and $r_i\int U_{iX,\xi}^2\le A$. Use this sum plus $K_{\rm bend}$ as $K_r$.

For transverse differences take $\psi(y)=6y(B-y)/B^3$ on $[0,B]$. Write $(u,v)$ for either membrane displacement and $\langle\cdot\rangle$ for integration across the width. With
$$
M_i=2B+\sqrt B\left(\sqrt{12(1+\nu)/(5B)}+\sqrt{12/B^3}\right)
$$
one has $\|v-\mathrm{constant}\|_2\le M_i\sqrt{A/r_i}$ for a suitable constant. Indeed $v-\langle\psi v\rangle$ at fixed longitudinal position is bounded pointwise by $\sqrt B\|v_y\|_{L^2_y}$, costing at most $B\|v_y\|_2$. The derivative of the weighted mean is $\langle\psi(v_\xi+u_y)\rangle+\langle\psi' u\rangle$. Use $\|\psi\|^2=6/(5B)$, $\|\psi'\|^2=12/B^3$, $\|u\|_2\le\|u_\xi\|_2$, and $\|v_\xi+u_y\|_2^2\le2(1+\nu)A/r_i$. Subtract the longitudinal mean and apply the same interval inequality. The extra B in $2B$ is harmless. For each of the two patches add
$$
K_{\rm bend}(a_P)+\sum_i M_i/\sqrt{a_P r_i}
$$
to obtain a valid $K_r$ for their difference, since the representative constants cancel.

## 4. A strict count region

For basic setbacks write $s_{\min}=\min(\sin(\pi e_L),\sin(\pi e_R))$ and
$$
K_{\max}^2=\sum_i d_i^{-1}\left[
\frac1{48 B(1-\nu^2)}+\frac{B}{24(1-\nu)}
\right].
$$
This bounds every normal $B_s$ by $x(1-x)\le1/4$ and $y^3+(B-y)^3\le B^3$. For a uniform upper increment E through count n let
$$
l_*=\left[q_0 N_- c\,s_{\min}-K_{\max}R\right]_+ .
$$
If $l_*>0$, **every** normalized winner has positive opening throughout the allowed center rectangle. For a finite added normal weight $\alpha>0$, with other new rows nonnegative and all old rows retained, (207.1) gives a gain of at least $\alpha l_*^2$. For this step one can keep the actual relative shift of the larger-array winner in the smaller trial; re-minimizing the old translation can only improve the smaller trial. An added hard normal row would itself contradict the positive-opening estimate for the enlarged array, so no hard-row assertion is obtained from this test.

If every k-optimum is extendible by one through count n, the best count is uniquely n when all added normal weights are positive and the uniform test holds. A sufficient basic geometric condition is $(n-1)\pi p^2<|R_{\rm sites}|$ by Stage 184. For additional exclusions check extendibility separately. Under these conditions there is no count switch inside the certified region. This does not rule out changes of the best positions within a count. For every fixed unequal geometry with positive center clearances the opening test holds at all sufficiently small positive common scalings of any finite stiffness pattern, since $R\to0$ and $q_0\to1$. For given data the displayed inequalities use finitely many scalar calls.
