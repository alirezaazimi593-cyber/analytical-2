# Stage 157 — Normal force transition and the shear balance at a fixed site

[Actual force estimates](131_UNBOUNDED_FORCE.md) · [Dual problem](153_INVERSE_SCALES.md) · [Profiles](156_PINNED_CUTOFF.md) · [Placement](154_PEAK_PLACEMENT.md)

Use the general fully overlapping rectangles of Stage 151, its supports, fixed interior site, fixed shear patch and zero maximal hard flux. Keep $D=D_r$. No relation between the two thicknesses, contact radius or force and the logarithm of stiffness is required.

## 1. Dual minimizer

For singular $x_i\to BU$ and $n_i\to\infty$ with $n_i t_i\to\infty$ set
$$
L_i^3(L_i+Dk_i)=n_i r_i^2,\quad L_i>0,\qquad
\eta_i=Dk_i/(L_i+Dk_i).
$$
Then $L_i\to\infty$ since $n_i t_i=L_i^3(L_i+Dk_i)/(1+k_i)$. Extract $\eta_i\to\eta$. With $Y_i,d_{n_i}$ as in (153.3) and $\widehat f_i=(n_i-M)a(Y_i)$,
$$
\boxed{\widehat f_i/L_i\to s_\eta,\qquad
n_i(d_{n_i}(x_i)+p_i)/L_i^2\to T_\eta,}
\quad T_\eta=\min_{s>0}(s^2+B_\eta(s)),\qquad s_\eta=W_\eta(s_\eta).
\tag{157.1}
$$
Indeed (156.2) has $l_i=L_i$ and $e_i=L_i^2/n_i$. Add $n_i p_i$ to (153.3), divide by $L_i^2$ and set $f=L_i s$. The objective becomes
$$
\frac{n_i}{n_i-M}s^2+\frac{n_i}{L_i^2}(p_i-j_{L_i s}(x_i)).
$$
The test at one bounds the minima. Nonnegative release excludes escape to infinity. Monotonicity of release and comparison at arbitrarily small fixed positive $s$ exclude zero. Local uniform convergence now passes the minimum to the limit. For each realized $\eta$, $W_\eta$ is nonincreasing by convergence of the rescaled decreasing openings. Hence the limiting derivative $2(s-W_\eta(s))$ has exactly one zero, proving convergence of minimizers.

## 2. Transfer to actual normalized winners

Let $W_i$ now denote $G$-unit winners converging strongly to $U$, $x_i=BW_i$, $N_i=n_i a(W_i)$, $\delta_i=H-\lambda_{n_i}$. Along singular sources
$$
N_i\to\infty\quad\Longleftrightarrow\quad n_i t_i\to\infty .
$$
Indeed let $J_n^x=Q+|B\cdot-x|^2+n a^2$. At $W_i$ its value is $-\delta_i$ and its half derivative is the nonnegative-on-$K$ Rayleigh residual minus $\delta_i G(W_i,\cdot)$, with residual zero at $W_i$. Expanding toward $Y_i$ and using Young's inequality gives, with $h=Y_i-W_i$,
$$
0\le d_{n_i}(x_i)-\delta_i
\le C\delta_i^2-\tfrac12\mathcal A[h]-(n_i-M)a(h)^2 .
$$
Since $\delta_i=o(n_i^{-1/2})$ by Stage 55, $n_i(d_{n_i}-\delta_i)=o(1)$ and
$|N_i-\widehat f_i|\le C\sqrt{n_i}\delta_i+M a(Y_i)=o(1)$.
Thus (157.1) proves one implication. Conversely $N_i\to\infty$ forces singularity eventually by (131.1). For any fixed $f>F_N(U)$, eventually
$\widehat f_i=(n_i-M)a_i(\widehat f_i)\le n_i a_i(f)$.
If $n_i t_i$ had a bounded subsequence, Stage 151 would give a further extraction with $a_i(f)/t_i$ bounded, a contradiction.

In particular on any diverging force sequence, (157.1) holds with $\widehat f_i,d_{n_i}$ replaced by $N_i,\delta_i$. Also $\alpha_i=p_i/t_i=O(L_i^2/(n_i t_i))\to0$. Applying (155.1) at the minimizing load and using the endpoint behavior of $\sigma$ gives, without extraction,
$$
\boxed{n_i r_i^2\sim 4N_i^4\sigma(Dk_i/N_i)^2/D.}
\tag{157.2}
$$
This also follows by substituting the root equation in (157.1). The energy equivalent concerns the sum $p_i+\delta_i$. Subtracting a comparable $p_i$ could lose its leading term.

| Limit | Force | Energy |
|---|---|---|
| $\eta_i\to0$ | $N_i^4\sim\pi D n_i r_i^2/6$ | $n_i(p_i+\delta_i)\sim2N_i^2$ |
| $\eta_i\to1$ | $N_i^3\sim n_i r_i^2/(16 k_i)$ | $n_i(p_i+\delta_i)\sim3N_i^2$ |

Indeed the endpoint roots satisfy $s_0^4=\pi D/6$ and $s_1^3=D/16$. For an intermediate limit the energy multiplier is $1+B_\eta(s_\eta)/s_\eta^2$.

## 3. Both physical rows

At an interior stationary site with one active placement gradient, write
$$
F_X=k\ell_s(W_i),\quad k=(M_x+1/k_{sX})^{-1},\quad
S_i=2F_X\nabla_s\ell_s(W_i)-F_X^2\nabla_s M_x .
$$
The endpoints are $k=0$ and $1/M_x$. Free relative transverse translation gives $F_Y=0$. The partial derivative holds the mode fixed. Stationarity gives $S_i=-2N_i\nabla g_{W_i}(s)$. By (131.1) and its proof $P(x_i)=-S_i+o(r_i)$, so
$$
n_i|S_i|^2\sim 4N_i^4\sigma(Dk_i/N_i)^2/D .
$$
In particular a shear contribution $O(n_i^{-1/2})$ excludes diverging force under these stationarity hypotheses. At ties one must combine the active physical gradients before rescaling, and a constrained boundary adds its normal cone. For global placement see [Stage 116](116_FIELD_AND_CONTACT.md).

These results characterize an escaping sequence if present. They neither construct one for an unequal rectangle nor exclude all such sequences. Universal validity of (152.1) and the stronger prediction $C_-=C_+=F_*^2$ remain undecided by these local arguments.
