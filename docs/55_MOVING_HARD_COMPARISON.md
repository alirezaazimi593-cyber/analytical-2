# Stage 55 — Sharp all-index stress coefficient and release with physical shear

[Pin dichotomy](54_PIN_DICHOTOMY.md) · [Cell](11_EXACT_SLIT_CELL_AND_RELEASE.md) · [Previous transfer](53_SHEAR_SLIT_TRANSFER.md) · [Checks](../verification/pin54_55.py)

## 1. Statement

Fix any allowed site and patch, dimensions, positive thicknesses and physical shear stiffnesses in Stage 4. In the original in-plane convention the relative transverse translation cancels the transverse shear row. In the axial row $k=k_{sX}/(1+M_x k_{sX})$ with hard limit $1/M_x$. For a mode $W$ the axial force and elastic connector slip are $F_X=k\ell_s(W)$ and $\ell_s(W)-M_x F_X$. The finite normal force is $n g_W(s)$. Amplitudes below use $G[W]=1$. These are buckling-mode quantities.

Write $A_0$ for bending plus $k\ell_s^2$, $H$ for hard-normal stress, $Q=A_0-HG$, $K$ for the nonnegative gap cone and $K_0$ for its hard face. Let $\mathcal E$ be the entire normalized hard critical set. With the normal derivative from (49.3), put
$$
P_*=\max_{W\in\mathcal E}|\mathbf P_N(W)|,\qquad
B_*=\sqrt{2\pi D_r/3}\,P_* .
$$
Then at fixed site, including arbitrary ties and any spectral index,
$$
\boxed{\lim_{n\to\infty}\sqrt n\,(H-\lambda_n)=B_* .} \tag{55.1}
$$
Every limit of normalized finite-spring critical modes maximizes the displayed normal flux magnitude. For any choice of those modes,
$$
\boxed{n^{3/4}g_n(s)\to\sqrt{B_*/2},\qquad n^{-1/4}F_{N,n}\to\sqrt{B_*/2}.} \tag{55.2}
$$
If $P_*>0$ the nearest actual zero of the gap is at distance
$$
\boxed{d_n\sim\sqrt{6\pi D_r/n}.} \tag{55.3}
$$
If $P_*=0$ the zero limits in (55.1)–(55.2) are little-oh bounds. They do not determine the next term.

## 2. Compare to a moving hard solution

Take actual finite critical fields $W_n$. Along subsequences they converge strongly in the two-field $H^2$ space to some $W\in\mathcal E$. Indeed bounded bending gives weak compactness, compactness preserves $G$ and the cone, and $n g_n(s)^2\le H$ gives the hard point in the limit. Lower semicontinuity and the hard upper trial force convergence of the bending norms. The same compactness applies to $\mathcal E$, and the flux is continuous by a fixed cutoff. Thus the maximum exists.

Instead of fixing a carrier, solve the coercive convex problem
$$
V_n=\arg\min_{V\in K_0}\{A_0[V]-2H G(W_n,V)\},\qquad
T_n=A_0(V_n,\cdot)-H G(W_n,\cdot).
$$
The variational inequality gives $T_n\ge0$ on $K_0$ and $T_n(V_n)=0$. At input $W$ the solution is $W$ itself by hard criticality. Testing the two inequalities against each other's solutions gives
$A_0[V_n-W]\le H G(W_n-W,V_n-W)$, so $V_n\to W$ strongly. Put $h_n=W_n-V_n$. The exact identity
$$
Q[W_n]=Q[V_n]+2T_n(h_n)+A_0[h_n]+H G[h_n] \tag{55.4}
$$
has **three nonnegative terms** apart from the residual. In particular no sign on $Q[h_n]$ is needed.

Write $v_n=g_{V_n}$ and $b_n=g_{h_n}$. In the interior disk, $T_n$ vanishes on common tests. Its action on a compact gap test $\phi$ is
$$
D_r\int\Delta v_n\Delta\phi-D_r\int q_n\phi,\qquad
q_n=-\frac{H}{D_r D_C}(t_1D_2 w_{n,1,XX}-t_2D_1 w_{n,2,XX}).
$$
The derivative average vanishes for this compact lift. The hard variational inequality implies precisely the punctured positive pressure and complementarity of Stage 54, with $q_n$ strongly convergent in $L^2$. For any local cutoff $0\le\chi\le1$ equal to one near the pin,
$$
T_n((1-\chi)h_n)\ge0. \tag{55.5}
$$
Indeed $(1-\chi)W_n$ is hard feasible and both pieces of $V_n$ are hard feasible with zero summed residual. Cutoffs here act on both fields.

## 3. Compactness at the spring length

Use $r=\sqrt{D_r/n}$ and coordinates centered at $s$. Define
$$
u_n(z)=r^{-3/2}v_n(s+rz),\quad w_n(z)=r^{-3/2}b_n(s+rz),\quad
x_n=w_n(0)\ge0,\quad X_n=\|h_n\|_{H^2}/\sqrt r .
$$
Stage 54 for moving fields gives $u_n\to U_0=A G_e$ strongly on compact balls, allowing $A=0$. On $B_2$,
$$
\|w_n\|_{H^2}\le C(1+x_n+X_n).
$$
The Hessian is bounded by $C X_n$, the value at zero is $x_n$, and opposite-point bounds from $w_n\ge-u_n$ control the slopes of an affine approximation. With $\chi$ supported on $B_{2r}(s)$, the compact residual formula gives
$|T_n(\chi h_n)|\le C r(1+x_n+X_n)$.
The forcing term alone is bounded by $C r^{5/2}(1+x_n+X_n)$. By (55.4)–(55.5), coercivity and $Q[W_n]+n g_n(s)^2\le0$,
$$
c X_n^2+D_r x_n^2\le C(1+x_n+X_n).
$$
Thus both are bounded. The same affine estimate on every fixed ball gives a subsequential weak local $H^2$ and locally uniform limit $w$ with square integrable Hessian on the plane, $x=w(0)\ge0$ and $U_0+w\ge0$.

## 4. Sharp comparison and equality cases

Divide the negative of (55.4), including the negative penalty, by $D_r r$. Drop $Q[V_n]$, $H G[h_n]$, the common bending and shear costs. Retain relative bending on each fixed scaled ball, and use (55.5) with cutoff $\chi_L$ at scaled radius $L$. Weak lower semicontinuity and then exhaustion give
$$
\limsup\frac{H-\lambda_n}{D_r r}
\le -2\langle\Delta^2 U_0,w\rangle-\|\Delta w\|_2^2-x^2 . \tag{55.6}
$$
Here take subsequences realizing the upper limit. For fixed $L$ the residual pairing passes by strong convergence of $u_n$ and weak convergence of $\chi_L w_n$. At infinity the slit pressure acts on nonnegative ray values of $w$ and the tail passes by monotone cutoffs. An infinite adverse tail contradicts the nonnegative left side. Near zero the compensated ray integral converges by local Hölder continuity of exponent above $1/2$. The full-plane bending identity follows by the logarithmic cutoff of Stage 10. For $A=0$ the pairing is simply zero.

If $A x>0$, set $l=(x/A)^{2/3}$ and $w(z)=x\,\widehat w(z/l)$. The unrestricted unit cell in Stages 10–11 gives the upper envelope
$$
C_\infty A^{4/3}x^{2/3}-x^2,\qquad C_\infty=9\pi/2^{5/3}.
$$
For $x=0$ the pairing with the positive ray measure is nonnegative since no subtraction remains, giving the same upper bound. The unique maximizing opening is $x_*=(C_\infty/3)^{3/4} A$, including zero. The maximum is $2x_*^2$. Multiplying by $D_r^{3/2}$ converts this into $\sqrt{2\pi D_r/3}\,|\mathbf P_N(W)|$ by (49.4).

The opposite bound for **each** hard slit follows by compact recovery (49.7), now applicable by Stage 54. If every flux is zero use monotonicity. This proves (55.1), forces every cluster mode to attain $P_*$, and gives (55.2) by uniqueness of the scalar maximizer. In particular no regular-variation hypothesis or directional continuity of a supporting force enters.

For $P_*>0$ equality also forces the unique completed cell of Stage 11. Along a convergent subsequence, in coordinates rotated to $e$,
$$
r^{-3/2}g_n(s+rz)\to x_* U(z/l),\qquad l=\sqrt{C_\infty/3},
$$
where $U$ is (U1)–(U3). Local uniform convergence suffices here. The scaled positive pressure converges weakly on compact sets by the finite critical equation: divided by $D_r$ and multiplied after pushforward by $\sqrt r$, it is the scaled biharmonic gap plus $x_n\delta_0$ and a vanishing $L^2_{\rm loc}$ term. Its limit is the positive ray part in (U3) after dilation, since $x_* F_0/l^2=x_*$ with $F_0=C_\infty/3$. Thus there are no zeros strictly inside the limiting release radius on compact subballs, and positive pressure forces zeros arbitrarily close to every ray point beyond the tip. The radius is $4^{2/3}l=\sqrt{6\pi}$ in scaled units, independent of the selected direction. Subsequence compactness proves (55.3) for the full family.

## 5. Boundaries of the result

This gives the sharp singular branch for fixed site. For finite forces the Stage 50 one-negative-mode inverse law now needs no classification assumption, since Stage 54 settles that choice. At higher index the all-zero-flux case still requires control finer than (55.6) for the inverse coefficient or finite saturation. The coefficient uses hard fields, and reoptimizing the bolt at finite stiffness is a separate problem. No finite evaluation of the general contact boundary or maximizing coordinates follows.
