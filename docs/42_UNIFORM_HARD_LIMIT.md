# Stage 42 — Unconditional quantitative hard-bolt limit and small tied patch

[Stage 26](26_GENERAL_ONE_BOLT.md) · [Stage 36](36_POSITIVE_CONTACT_QUADRATURE.md) · [Stage 37](37_QUADRATIC_PLACEMENT.md) · [Checks](../verification/hard_contact42_43_checks.py)

## 1. Main result and mathematical context

This note supplies an explicit uniform modulus for the hard **normal** limit, without any finite-pressure, regular free-boundary, unique-mode, single-negative-mode, or bilateral-opening assumption. It also controls the joint hard normal/shear limit and a small fully tied normal disk. The proof uses a positivity-controlled logarithmic capacity cutoff. In particular it avoids assuming that an unbounded hard reaction is a finite measure. The result is a conservative upper error, not a sharp saturation exponent.

Related modern mathematical work: Felli and Romani, [Perturbed eigenvalues of polyharmonic operators in domains with small holes](https://doi.org/10.1007/s00526-023-02467-w), Calc. Var. 62, 128 (2023), uses higher-order capacities for singular spectral perturbations; Felli, Liverani and Ognibene, [Quantitative spectral stability for the Neumann Laplacian in domains with small holes](https://doi.org/10.1016/j.jfa.2024.110817), JFA (2025), gives quantitative small-hole stability in a different second-order setting. The present construction uses a point restraint on the **relative nonnegative** displacement, not a hole in both plates. Neither paper's simple-eigenvalue asymptotics is assumed. The estimates below have independent proofs. No claim of priority in the engineering literature is made.

Use all the original rectangular family: arbitrary L,b,t_i,E>0, 0<nu<1/2, common prescribed axial prestress, simply supported transverse ends, free longitudinal edges, Stage 4 in-plane convention, compact strictly interior site rectangle S and positive-area shear patch. No reference dimensions enter. Write D_i=Et_i^3/[12(1-nu^2)], D=D_1+D_2, d_r=D_1 D_2/D. Use twice-stored work and

$$q(H)=(1-\nu)|H|_F^2+\nu(\operatorname{tr}H)^2,\quad B[w]=\int_\Omega q(\nabla^2w),\quad G[W]=\sum_i t_i\int_\Omega w_{i,X}^2.$$

Let g=w_1-w_2>=0, n=k_n, k=(M_x+1/k_{sX})^{-1}, and
$$\ell(W)=\tfrac12\overline{t_1 w_{1,X}+t_2 w_{2,X}},\quad
A_{n,k}[W]=D_1B[w_1]+D_2B[w_2]+n g(s)^2+k\ell(W)^2.$$
Both physical shear components enter before condensation; independent free relative transverse translation cancels the sole transverse average exactly under the stated supports. For hard axial shear k=1/M_x, for zero shear k=0. Hard normal is the restriction g(s)=0, without the n term. Denote the attained first stress by lambda_{n,k}(s). Normalize G=1.

Uniform bounds for all sites and stiffnesses are
$$0<\lambda_0\le\lambda_{n,k}(s)\le U=\frac{4\pi^2D}{L^2(t_1+t_2)},\qquad 0\le k\le K_0=\frac{Et_1Lb}{(1-\nu^2)x_-^2}.$$
Here x_- is the minimum longitudinal site coordinate, and lambda_0 is the first unconnected stress. For U use the two-dimensional common trial span of sin(pi X/L), sin(2 pi X/L), with a nonzero combination annihilating the one retained shear row. For K_0 use the membrane trial u_1=(X,0), u_2=0: its averaged axial slip is x and its membrane work is Et_1 Lb/(1-nu^2). The compliance variational quotient gives M_x>=1/K_0. These bounds are intentionally safe.

## 2. Positive gap estimate on every scale

Choose a fixed R>0 so that every closed square of half-side R centered at s lies inside the plate. Write d=(1-nu)d_r, E_*=sqrt(U/d), and a=g(s). For any G-unit minimizing finite-normal field,
$$\|\nabla^2 g\|_2\le E_*,\qquad a\le\sqrt{U/n}\quad(n>0).$$
Indeed, the stiffness-weighted common displacement v=(D_1 w_1+D_2 w_2)/D gives the exact decoupling
$$D_1B[w_1]+D_2B[w_2]=D B[v]+d_r B[g].\tag{42.1}$$

On a square Q_r of half-side r<=R centered at s, subtract the affine function A whose gradient and mean equal those of g. The elementary square estimate of Stage 36 (or two successive one-dimensional averaged fundamental-theorem inequalities and mean-zero Poincare inequalities on the unit square) gives
$$\|g-A\|_{\infty,Q_r}\le8r E_*,\qquad
\|\nabla g-\nabla A\|_{2,Q_r}\le2r E_*.$$
The second follows from the mean-zero Poincare inequality for the gradient. For the first on the unit square the supremum of the mean-zero affine remainder is bounded by the sum of its L2, first derivative and mixed derivative norms; Poincare bounds this sum by four times its Hessian norm. Scaling a square of side 2r gives the stated constant. Point evaluations are valid by the continuous H2 representative.

If a<=r E_*, nonnegativity at the point opposite the direction of grad A at distance r yields |grad A|<=a/r+16 E_*<=17 E_*. The constant A(s) differs from a by at most 8r E_*. Consequently
$$\|\nabla g\|_{2,Q_r}\le36r E_*,\quad
\sup_{B_r(s)}g\le34r E_*,\quad
\|g\|_{2,B_r(s)}\le68r^2 E_*.\tag{42.2}$$
These are scale-uniform consequences of positivity and bending energy, not estimates of pressure or pointwise gradient.

## 3. Logarithmic cutoff, with an O(1/N) work increment

Take an integer N>=1 such that a<=R exp(-N) E_*. Put r_j=R exp(-j), j=0,...,N. On r=|z-s| between r_N and R set t=log(r/r_N)/N and
$$\chi(r)=1-(1-t^2)^4.$$
Set chi=0 inside r_N and chi=1 outside R. The function is C1, piecewise smooth with bounded weak second derivatives for each fixed N. Multiplication preserves H2. It also preserves g>=0. For 0<t<1,
$$\frac{|\chi_t|}{\sqrt{1-\chi^2}}\le8,\quad
\frac{|\chi_{tt}|}{\sqrt{1-\chi^2}}\le48,\quad
1-\chi\le8(1-t).$$
These follow directly from 1-chi^2>=(1-t^2)^4, chi_t=8t(1-t^2)^3, chi_tt=(1-t^2)^2(8-56t^2). In two dimensions the Hessian of log r has Frobenius norm sqrt(2)/r^2, so the spatial derivative ratios are bounded by 8/(Nr) and 60/(Nr^2), respectively.

Set g'=chi g, delta g=g'-g, and
$$e=\nabla^2(\chi g)-\chi\nabla^2g
=2\operatorname{sym}(\nabla\chi\otimes\nabla g)+g\nabla^2\chi.$$
On annulus r_{j+1}<r<r_j, (42.2) and exp(1)<3 give
$$\|\nabla g/r\|_2\le108E_*,\qquad \|g/r^2\|_2\le612E_*.$$
Hence the norm of e/sqrt(1-chi^2) on each annulus is at most 38500 E_*/N. The squared sum over N annuli is at most 38500^2 E_*^2/N. The exact quadratic identity, for the inner product of q, is
$$q(H)+\frac{q(e)}{1-\chi^2}-q(\chi H+e)
=\frac{q((1-\chi^2)H-\chi e)}{1-\chi^2}\ge0.$$
Also q(e)<=(1+nu)|e|_F^2 in two dimensions. Inside the inner disk the new Hessian vanishes, and outside R nothing changes. We obtain the upper work increment, rather than a strong-H2 rate for arbitrary bounded fields,
$$\boxed{B[g']-B[g]\le(1+\nu)38500^2 E_*^2/N.}\tag{42.3}$$

For the first derivatives, on the same annulus use 1-chi<=8(j+1)/N and |grad chi|<=8/(Nr). It follows that
$$\|\nabla\delta g\|_{2,\mathrm{annulus}}\le
[288(j+1)+1632]r_j E_*/N.$$
Sum the norms, use sum exp(-j)<2, sum (j+1)exp(-j)<4, and bound the inner disk by 36 r_N E_*<=36 R E_*/N. Thus
$$\boxed{\|\nabla\delta g\|_2\le \epsilon_N=4500 R E_*/N.}\tag{42.4}$$
The large integer constants are safe, not optimized. The same proof allows replacement by measured local energies and exact cutoff integrals.

## 4. Explicit normal hard-limit bound

Hold v fixed and reconstruct the trial
$$w'_1=v+\alpha g',\quad w'_2=v-\beta g',\qquad
\alpha=D_2/D,\ \beta=D_1/D.$$
The trial is admissible at hard normal: g'(s)=0, in fact g'=0 on B_{r_N}. Its modification is compactly supported inside the plate, so the essential end conditions are unchanged. Hard shear has already been condensed and the membrane can re-equilibrate; no hard shear constraint is violated.

Define
$$c_G=\sqrt{t_1\alpha^2+t_2\beta^2},\qquad
c_\ell=\frac{|t_1\alpha-t_2\beta|}{2\sqrt{|A_s|}},\qquad \eta_N=c_G\epsilon_N.$$
The patch area |A_s| is fixed. Cauchy-Schwarz gives |ell(W')-ell(W)|<=c_ell epsilon_N and sqrt(G[W'])>=1-eta_N. Since k ell(W)^2<=U and k<=K_0, the increment in the numerator is at most
$$E_N=d_r(1+\nu)38500^2 E_*^2/N+
2\sqrt{UK_0}\,c_\ell\epsilon_N+K_0c_\ell^2\epsilon_N^2.$$
The positive original normal penalty can be discarded. For n>0 choose
$$N=\left\lfloor \log\left(R\sqrt{n/d}\right)\right\rfloor.$$
Then the condition of Section 3 follows from a<=sqrt(U/n), and the logarithm is dimensionless. Whenever N>=1 and eta_N<1,
$$\boxed{0\le\lambda_{\infty,k}(s)-\lambda_{n,k}(s)
\le \Delta_N:=\min\left\{U-\lambda_0,
\frac{E_N+U(2\eta_N-\eta_N^2)}{(1-\eta_N)^2}\right\}.}\tag{42.5}$$
Use the trivial U-lambda_0 if the conditions fail or n=0. The proof is the Rayleigh comparison lambda_{infty,k}<=(lambda_{n,k}+E_N)/(1-eta_N)^2. In particular the hard-normal stress error is O(1/log(n/n_ref)), uniformly in site and physical shear stiffness, including hard shear. Here n_ref=d/R^2. The result is valid with arbitrary mode multiplicity or active contact and does not infer a finite hard reaction. The constants can be very pessimistic and need not improve numerical bounds at practical stiffnesses.

## 5. Joint hard shear, locations and tied normal disk

Put m_0=1/K_0. At fixed n including hard normal, k_f/k_H=M_x/(M_x+1/k_{sX})>=1-a_s with a_s=1/(1+k_{sX}m_0). At zero shear a_s=1, at hard shear a_s=0. For every admissible trial the work without shear is at least lambda_0 G. Thus
$$0\le\lambda_{n,\infty}(s)-\lambda_{n,k_{sX}}(s)
\le a_s(\lambda_{n,\infty}(s)-\lambda_0)
\le a_s(U-\lambda_0).\tag{42.6}$$
In this formula the second index denotes physical shear stiffness. Combining (42.5) and (42.6) gives the uniform double-hard error
$$\boxed{0\le H(s)-\lambda_{n,k_{sX}}(s)\le
\min(U-\lambda_0,\Delta_N+a_s(U-\lambda_0))=:D_{n,s_h}.}\tag{42.7}$$
Here H is the double-hard profile; set Delta_N=0 at hard normal. The same inequality holds for the difference between the two globally optimized stresses. If s_f is any finite-stiffness global optimizer, then H_* - H(s_f)<=D_{n,s_h}. Conversely each hard optimum has finite-profile deficit at most D_{n,s_h}. Thus every finite optimizer lies in a certified hard-profile superlevel set; a coordinate error requires a separate growth bound and is not inferred from stress alone.

For a fixed normal constraint g(s)=0, let H_r be the value with g identically zero on a disk of radius r>0 about s (normal only; same shear patch). Use a=0 and N=floor(log(R/r)) so r_N>=r. The same proof gives 0<=H_r-H_point<=Delta_N uniformly in site and shear. This is a quantitative point-to-small-tied-disk approximation, not the physical finite-normal patch-averaged spring. The cutoff also establishes strong H2 approximation of each fixed nonnegative hard gap by gaps vanishing on a neighborhood: (1-chi) Hess g tends to zero by dominated convergence, the error e tends to zero by the squared bound above, and the lower derivatives converge by (42.4) and compactly supported Poincare. No uniform strong H2 convergence on all bounded fields is asserted.

## 6. Sharp scalar inverse-stiffness criterion at arbitrary spectral index

At fixed site and physical shear (including hard) let A_0 be the bending plus condensed shear work, H the hard-normal minimum and G=1. For a finite normal stiffness n, the following equality is immediate from the Rayleigh infimum:
$$H-\lambda_n=\sup_{\substack{W\in K\\G=1}}
[H-A_0[W]-n g_W(s)^2].\tag{42.8}$$
Here K is the full unpinned nonnegative-gap cone. Define the local secant constant, possibly infinite,
$$d_*=\lim_{\epsilon\downarrow0}\sup_{\substack{W\in K,\ G=1\\0<a=g_W(s)\le\epsilon}}
\frac{[H-A_0[W]]_+}{a}.$$
Then
$$\boxed{\limsup_{n\to\infty} n(H-\lambda_n)=d_*^2/4.}\tag{42.9}$$
For the upper bound take finite-n minimizers, for which a<=sqrt(U/n); their deficits are bounded by d_epsilon a-na^2<=d_epsilon^2/(4n), also if a=0. For the lower bound when d_*>0 take a_j down to zero and fields with positive secant ratios d_j tending to d_* (or diverging), and test (42.8) at n_j=d_j/(2a_j), which tends to infinity. This gives n_j(H-lambda_{n_j})>=d_j^2/4. If d_*=0 the upper bound proves equality. Thus an O(1/n) error holds if and only if the local secants are bounded, without a simple-mode hypothesis. Equivalently a finite F exists such that A_0[W]+2F g_W(s)>=H for every G-unit feasible field; the global secant is bounded away from a=0 since A_0>=lambda_0. This is an exact **global energy-penalty** criterion, not an assertion of a finite local Lagrange multiplier at every hard critical field. A full asymptotic coefficient requires convergence of the upper secants in a stronger sense, not merely this limsup. In particular the sharp general hard-contact exponent remains open.

At finite n the right derivative of lambda_n is min g(s)^2 over G-unit minimizing fields; its left derivative is max g(s)^2. Compactness of minimizing fields and comparison with the old and new minimizers prove both formulas. Concavity of the infimum of affine functions gives differentiability almost everywhere and
$$H-\lambda_n=\int_n^\infty \lambda'_m\,dm=\int_n^\infty F_m^2/m^2\,dm$$
for n>0, with F_m=m g_m(s) for any selected critical mode at almost every m. This is exact even across ties, not an evaluation of unknown forces.

For fixed normal (finite or hard), write epsilon=1/k_sX and H_s=lambda at epsilon=0. By the same compactness argument, now using the smooth bounded change (M_x+epsilon)^(-1),
$$\boxed{H_s-\lambda(\epsilon)
=\epsilon\max_{W\ \mathrm{hard\ shear\ critical},G=1}(\ell(W)/M_x)^2+o(\epsilon).}\tag{42.10}$$
Proof: evaluate the finite-epsilon work on each hard minimizer for one bound, and evaluate hard work on finite-epsilon minimizers for the other. The latter converge subsequentially strongly in H2 to hard minimizers (weak compactness, strong H1/point convergence, energy equality), and the bounded observation is continuous. The maximum, not the minimum, of squared hard shear forces is selected. This is pointwise in site; a uniform first-order optimized expansion across mode/site transitions is not claimed.

## 7. Geometry and scope

The local proof does not use a rectangular eigenfunction or a special aspect ratio. It also applies on any common bounded planar domain with the same proportional isotropic bending energies, an interior site set with a uniform square margin, essential restraints preserved by compactly supported changes, coercive bending space compactly embedded for G and point values, and finite uniform U and K_0. For two retained shear rows replace ell by the vector of averaged relative surface slopes and k by a positive semidefinite condensed stiffness matrix K. The proof uses only ||K||<=K_0 and Cauchy-Schwarz, with the same c_ell as the operator norm bound for the vector observation. If the membrane compliance M>=m_0 I, positive physical stiffness matrix K_phys gives K=(M+K_phys^{-1})^{-1}; the inequality K >= M^{-1}/(1+||K_phys^{-1}||/m_0) follows by matrix order and gives (42.6) with a_s=||K_phys^{-1}||/(m_0+||K_phys^{-1}||). Hard rows are limits and zero rows can use the trivial bound. For the original supports the canceled row must first be removed. These are stated hypotheses, not a solution of all arbitrary boundary conditions or planforms.

The theorem closes an unconditional quantitative **approximation** question for the hard limit, and gives exact pointwise shear sensitivity and an all-index normal saturation criterion. It does not evaluate the general optimizing coordinates, contact free boundary, or the scalar secants in finite physical operations. No previous reference stress or location bound is replaced. The companion [checks](../verification/hard_contact42_43_checks.py) test the quadratic identity, cutoff derivative bounds, matrix order and quotient estimate. They are algebraic checks, not a continuum eigenvalue calculation.
