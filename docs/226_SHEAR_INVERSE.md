# 226 — Exact finite shear release and the joint high-stiffness limit

[Supported overlapping domains](210_GENERAL_DOMAIN.md) · [Normal envelopes](211_SATURATION_PROFILE.md) · [Single-pin asymptotics](224_FIXED_SITE_SHEAR.md)

## 1. A release matrix on fixed geometry

Use any fixed finite admissible array under the hypotheses of Stage 210, including partial overlap and unequal materials. Take physical membrane fields with just the common transverse translation gauged out. Let A contain the elastic work and all fixed finite background springs. Restrict to fixed hard rows. Denote by L the list of additional shear readings, each an axial or transverse patch average of the **full** slip. Apply the positive definite stiffness matrix $tD$ on those rows. Include any fixed normal rows in the background. The optional normal increment is $s b(W)$, a nonnegative quadratic form of point gaps alone. Write $G=1$, $g\ge0$ throughout. Assume the gauged elastic supports of Stage 210. If no row sees the free relative transverse constant, gauge it out too.

Require the selected shear rows to be onto by membrane-only variations satisfying all fixed hard conditions. This holds for distinct translations of one positive-area footprint: independence on smooth interior variations follows by the Fourier argument of Stage 210, including the fixed axial and transverse rows in the independence test. No independent release of transverse translations per bolt is made. The kernel of L on the background space is coercive for A: if the free relative translation remains, one active transverse row among the background or selected rows controls it. All-hard trials exist by bonding.

Among membrane-only variations with $LV=z$ and fixed homogeneous hard rows choose the A-minimal lift $Rz$. This is a linear map by coercivity on the kernel and orthogonality there. One construction starts with a membrane right inverse and subtracts its A-orthogonal projection on the membrane kernel, using limits of Gram solves as in Stage 210. Define
$$
 C_{ij}=A(Re_i,Re_j),\qquad f_i(Z)=-A(Z,Re_i).
$$
Here $e_i$ are the reading coordinate vectors. C is positive semidefinite and may be singular due to the transverse translation. Any feasible field has a unique representation $W=Z+Rz$, $LZ=0$, $z=LW$. Conversely every z is allowed with any such Z. The gap, normal work and G are unchanged. Completing the square for $t>0$ proves
$$
 \boxed{\lambda(s,t)=\min_{LZ=0}
 \left\{A[Z]+s b(Z)-f(Z)^T(C+tD)^{-1}f(Z)\right\}.} \tag{226.1}
$$
Keep normalization, contact and background conditions in this and all subsequent minima. For hard s require $b=0$ and omit its work. The exact selected readings and forces are
$$
 z=(C+tD)^{-1}f(Z),\qquad F_t=tDz .
$$
At a shear-hard winner Z, f is its vector of shear reactions in this sign convention, by taking variations $Re_i$. A different right inverse gives the same reaction there by stationarity on the membrane kernel. For a sole transverse spring with no transverse background the constant lift has zero energy, so its column of C and component of f vanish exactly.

## 2. Shear-only inverse law with arbitrary normal restraints

Put $H_s=\lambda(s,\infty)$ and let $E_s$ be its normalized winners. Define
$$
 J(Z)=f(Z)^TD^{-1}f(Z),\qquad
 \rho=\|D^{-1/2}CD^{-1/2}\|.
$$
Spectral diagonalization gives, with $J_t=t f^T(C+tD)^{-1} f$,
$$
 J/(1+\rho/t)\le J_t\le J,\qquad
 \|D^{-1/2}(F_t-f)\|\le \rho\,\sqrt J/(t+\rho).
$$
The following coefficient always exists for fixed s, including hard normal pins:
$$
 \boxed{\lim_{t\to\infty}t(H_s-\lambda(s,t))
 =\max_{U\in E_s}J(U).} \tag{226.2}
$$
The lower bound follows by testing a maximizing hard mode. For the upper bound a minimizing $Z_t$ in (226.1) gives $t(H_s-\lambda)\le J_t(Z_t)$. Since $J(Z)\le c A[Z]$ by Cauchy–Schwarz, $A[Z_t]+s b(Z_t)$ is bounded for large t by the hard trial. Weak limits preserve the constraints and G, the release term tends to zero, and equality of limiting energies gives strong convergence along subsequences to $E_s$. Thus every limiting mode maximizes J and the corresponding limiting forces are $f(U)$. At ties this is a selection rule, not an assertion that every maximizing mode must be selected at higher order. No asymptotic normal-force hypothesis occurs in this theorem.

## 3. Simultaneous normal and shear stiffening

Set $s=t$ with all fixed positive relative normal weights inside b. Let $H=\lambda(\infty,\infty)$ and E be its winner set. Define the normal-only scaled deficit $c_N(t)=t(H-\lambda(t,\infty))$ and the joint deficit $c(t)=t(H-\lambda(t,t))$. On the fixed shear-hard cone write
$$
 q_t(Z)=t(H-A[Z])-t^2 b(Z).
$$
Then the exact identity and its uniform expansion are
$$
 \boxed{c(t)=\max_{LZ=0}\{q_t(Z)+J_t(Z)\}
 =\max_{LZ=0}\{q_t(Z)+J(Z)\}+O(t^{-1}).} \tag{226.3}
$$
Indeed both maxima may for large t be restricted to $A\le 2H$ by $J\le c_0 A$ and testing a fully hard winner. On that set $0\le J-J_t\le 2H c_0\rho/(t+\rho)$. Every sequence within bounded additive error of the maximum converges along subsequences strongly to E: divide the error by t in the unscaled problem, use bounded work, $b\to0$, compact G and the hard lower bound. The same applies to maximizers of $q_t$.

Consequently
$$
 \min_E J\le\liminf(c-c_N)\le\limsup(c-c_N)\le\max_E J .
$$
Use a normal-only maximizer for the lower bound and a joint maximizer for the upper bound. In particular boundedness and divergence to positive infinity are unchanged by simultaneous shear release. When J is constant on E, including a unique hard mode up to sign, the entire inverse cluster set is translated by that constant. Thus uniqueness for simultaneous stiffening is **equivalent** to normal-only uniqueness in this case. For a single pin satisfying Stage 224 at hard axial stiffness and constant J, the joint limit is $F_*^2+J$ for unit normal scaling. A free transverse row contributes zero. For normal scaling $s=\gamma t$ the normal coefficient is divided by $\gamma$.

## 4. Nonconstant shear work at ties

For any stiffness subsequence $t_i\to\infty$ and $U\in E$ let
$$
 h(U)=\lim_{\delta\downarrow0}\limsup_i
 \sup_{\|Z-U\|<\delta,\ LZ=0} q_{t_i}(Z).
$$
Use the usual hard-shear feasible section with normal increment still soft. Each neighborhood contains U, so $h\ge0$. The exact sequence formula is
$$
 \limsup_i c(t_i)=\max_{U\in E}\{h(U)+J(U)\}.
$$
For the upper bound choose a realizing subsequence of winners and extract its strong limit U. For the lower bound test in successively smaller neighborhoods and use uniform continuity of J near U. The maximum is attained by the first extraction, including an infinite endpoint. Taking the infimum over increasing integer sequences gives the lower endpoint by monotonicity of the unscaled deficit and adjacent integer ratios. This keeps the two contributions attached to the **same** mode.

If each mode-local upper value h is independent of the subsequence, the joint limit exists even at ties and equals the displayed maximum. For example when the single normal problem has the local upper crossing bounded by $F_N(U)$ at every U, the upper bound on a maximizing joint sequence is $F_N(U)^2+J(U)$ by Stage 120's local source threshold: put $x=BZ$ and use $Q[Z]+M a^2+2f a\ge0$ for every fixed $f>F_N(U)$ eventually, then maximize $2ft a-t(t-M)a^2$. For this argument use the condensed one-pin bending variables at hard shear. Any excess membrane work in Z can only lower the score. Conversely the local normal recovery trials of Stage 50 at each U give the lower value $F_N(U)^2+J(U)$ by strong convergence. Thus in this case
$$
 \boxed{\lim c(t)=\max_{U\in E}\{F_N(U)^2+J(U)\}.}
$$
The condition is supplied, for instance, by the flat support test of Stage 216. The sum of two separate maxima may overestimate this value.
