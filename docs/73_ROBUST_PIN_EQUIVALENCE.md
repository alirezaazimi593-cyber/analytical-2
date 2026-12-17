# Stage 73 — Uniform robust-pin equivalence of a finite normal spring

[Hard-pin classification](54_PIN_DICHOTOMY.md) · [Moving comparison](55_MOVING_HARD_COMPARISON.md) · [Independent normal slope](49_SPLIT_SITE_FORCE.md) · [Quadratic ties](74_QUADRATIC_SITE_TIES.md)

## 1. The theorem

The next result is uniform through changes of the critical mode, rather than a pointwise expansion whose coefficient is evaluated only on the exactly active hard modes at the current site. Keep arbitrary fixed positive rectangular dimensions and thicknesses, the original simply supported transverse ends/free longitudinal edges, common prescribed prestress, nonnegative gap, interior normal point and positive-area shear footprint. Let S be the compact permitted site rectangle with positive clearance as in the repository. Include all physical shear stiffnesses, zero and hard included, with the original relative transverse translation eliminated. Denote the effective axial shear by k(s)=(M_x(s)+1/k_sX)^(-1), with the usual endpoint conventions.

Introduce H(p;s,k_sX), the exact hard-normal first stress with the normal point at p and shear footprint centered at s. This independent displacement is a mathematical comparison for the *same* one bolt, not an additional bolt or a new permitted physical design. Write H_s=H(s;s,k_sX), and lambda_n(s,k_sX) for the actual finite-normal coincident bolt. Put epsilon=n^(-1/2), gamma=sqrt(2 pi D_r/3), D_r=D_1 D_2/(D_1+D_2). Then

$$\boxed{\sup_{s\in S,\ k_{sX}\in[0,\infty]}
\left|\lambda_n(s,k_{sX})-
\min_{|p-s|\le\gamma/\sqrt n}H(p;s,k_{sX})\right|
=o(n^{-1/2}).} \tag{73.1}$$

The ball is not clipped to S: its points are strictly interior to the plate and the same footprint for all sufficiently large n, by the clearance. The physical bolt site s remains in S. The result holds for any fixed geometry in the model, with constants allowed to depend on that geometry and patch. It also permits n-dependent shear stiffness without a rate of convergence to its endpoint. The robust optimization interpretation is related to worst-case design, e.g. [Caubet et al., Shape Optimization Under a Constraint on the Worst-Case Scenario](https://doi.org/10.1137/24M1648818); no result on compliance shape optimization is substituted for the proof below.

In particular,
$$\boxed{\max_{s\in S}\lambda_n(s,k_{sX})=
\max_{s\in S}\min_{|p-s|\le\gamma/\sqrt n}H(p;s,k_{sX})
+o(n^{-1/2}).} \tag{73.2}$$
Both actual and robust maximizing sites are o(n^-1/2)-optimal in stress for the other objective. This does not imply a coordinate distance rate or existence of a single leading reoptimized coefficient for arbitrary flat ties. It resolves the uniform comparison itself, without a sharp-maximum assumption. The independently shifted hard problem still requires continuum evaluation.

## 2. A corrected hard functional

Choose a single smooth cutoff translated to each s, equal to one near s and supported inside the footprint and plate with a uniform margin. At fixed s let A_s be bending plus condensed axial shear, G geometric work, Q_s=A_s-H_s G. Use G-unit fields. For *any* field V, define P_s(V) as the two-vector of material derivatives of Q_s under the inner translation of the normal point and both fields, leaving the shear footprint fixed. This is the explicit quadratic integral in Stage 49 (including the geometric variation). For noncritical fields its value depends on the fixed cutoff, which is not changed in this definition. For hard critical fields it equals the independent normal flux and is cutoff independent. It is continuous in the strong bending norm and bounded by C||V||_H2² uniformly in the parameters considered here.

Define
$$L_\epsilon(s)=\inf_{V\in K_s^H,\ G[V]=1}
\{A_s[V]-\epsilon\gamma|P_s(V)|\}. \tag{73.3}$$
Here K_s^H is the hard nonnegative-gap cone. This is an all-trial correction, not a minimum restricted to the exactly critical hard set. The coercivity of A_s uniformly in s and shear shows that near minimizers are bounded, H_s-C epsilon<=L_epsilon<=H_s, and their Q_s values are O(epsilon). In all arguments approximate minimizers with error o(epsilon) suffice.

We prove uniformly that lambda_n=L_epsilon+o(epsilon). To make uniformity precise, take an arbitrary sequence n_j->infinity, s_j in S, physical shear k_j in [0,infinity]. Pass to a subsequence on which s_j converges and k_j converges in the compactification k_j/(1+k_j) in fixed units. Inner transport fixes the hard cone; the condensed shear and transported forms converge in bounded operator norm. Uniform coercivity, Rellich compactness and equality of limiting energies give strong bending convergence along further subsequences for G-unit hard or finite critical fields and for G-unit hard trials with Q_s=o(1). The hard values converge by transport and Rayleigh comparisons. For finite critical fields, the penalty forces the opening to zero in the limit, and the same energy comparison makes their bending convergence strong. All moving gaps and L² local forcings may be centered by translating the disks to the origin. The margin is uniform.

## 3. Lower comparison retaining the hard energy excess

Suppress j. Let W be a G-unit actual finite winner and V the unique hard convex projection of Stage 55, minimizing A_s[V]-2H_s G(W,V) on K_s^H. Put h=W-V, T=A_s(V,.)-H_s G(W,.). The variational inequality gives T>=0 on the hard cone, T(V)=0, and
$$Q_s[W]=Q_s[V]+2T(h)+A_s[h]+H_s G[h]. \tag{73.4}$$
Moreover V converges strongly to the same limiting hard critical field W_0 (test the two projection inequalities, after transport). The local gap of V satisfies the moving equations of Stage 54 with bounded strongly converging L² forcing, regardless of whether V is a critical field. For any compact cutoff equal to one near the pin, T((1-chi)h)>=0 by (55.5).

Use r=sqrt(D_r/n)=sqrt(D_r) epsilon. The moving blow-up of V is the degree-3/2 slit of amplitude A fixed by the limiting flux, or zero. Apply the estimates (55.4)--(55.6), retaining rather than dropping Q_s[V]. In detail, the inequality Q_s[W]+n a(W)²<=0, positivity of Q_s[V] and the local cutoff bound on T give bounded ||h||_H2/sqrt r and a(W)/r^1.5. The rescaled relative difference has bounded local H² by the affine estimate, a weak limit w, point value x>=0 and nonnegative total gap AS+w. Exhaustion of cutoff residuals and nonnegative bending energies gives
$$\limsup\frac{H_s-\lambda_n+Q_s[V]}{D_r r}
\le \sup_{x\ge0}\{\mathcal C_\infty A^{4/3}x^{2/3}-x^2\}.$$
Here C_infty=9pi/2^(5/3) from Stage 11. The bound also holds when A=0, with right side zero. This is exactly the same compactness argument as Stage 55, with the additional nonnegative excess Q_s[V] on the left. The supremum equals the limiting flux coefficient after multiplication by D_r^1.5, namely gamma |P_N(W_0)|. Thus Q_s[V]=O(epsilon), and
$$\lambda_n\ge H_s+Q_s[V]-\epsilon\gamma|P_N(W_0)|+o(\epsilon)$$
in the sequential lower-limit sense. Since G[V]->1 and P_s(V/sqrt(G[V])) converges to P_N(W_0), the normalized V is a competitor in (73.3); its Q_s value differs by o(epsilon) from Q_s[V]. This proves the required lower bound relative to L_epsilon.

## 4. Upper comparison from near-critical hard trials

Take a G-unit hard trial W with corrected objective within o(epsilon) of L_epsilon, along the sequence above. It has Q_s[W]=O(epsilon). Use the same hard convex projection V with source H_s G(W,.). Now W itself is hard feasible, so T(h)>=0 in (73.4). Consequently Q_s[V]<=Q_s[W] and ||h||_H2=O(sqrt(epsilon)). Both W and V tend strongly to a hard critical W_0. Normalize V if desired; the Q_s value changes only by o(epsilon).

The local residual of V is T, with the Stage 54 moving blow-up AS. At scale r add a compact relative cell perturbation r^1.5 w((z-s)/r) to V, keeping the stiffness-weighted common displacement fixed, as in Stages 49 and 55. For A>0 choose a cell with the penalized objective within any prescribed error of its exact maximum, using compact density and a small nonnegative margin on its support. The local uniform blow-up convergence gives feasibility, and the correction has compact support inside the footprint. Its averaged shear derivative is exactly zero. The normal penalty is D_r r x² where x is the rescaled opening. The true Q_s cross work is T on the perturbation plus H_s G(W-V,perturbation). The latter is o(r) because the perturbation has gradient L² norm O(r^1.5) and the original fields are bounded. The local forcing contribution is likewise o(r); the denominator changes by O(r^1.5). Hence recovery gives
$$\lambda_n\le H_s+Q_s[V]/G[V]-\epsilon\gamma|P_N(W_0)|+o(\epsilon)$$
in the sequential upper-limit sense (first fix compact cell and margin, then approximate the maximum). If A=0 use V itself. Since Q_s[V]/G[V]<=Q_s[W]+o(epsilon) and the two flux probes have the same limit, this proves lambda_n<=L_epsilon+o(epsilon). The subsequence argument on the compact site and shear parameters proves uniformity. This proof did not assume continuity of the *maximum over exactly active* fluxes at moving sites.

## 5. Identification with the independently shifted hard problem

For |d|<=gamma transport V to the independent point p=s+epsilon d by the fixed inner cutoff. This is a bijection of hard cones. Its support is inside the unchanged footprint, so its integrated longitudinal derivative and membrane compliance do not change. On G-unit bounded fields the transported quotient is
$$A_s[V]+\epsilon P_s(V)\cdot d+
\epsilon(H_s-A_s[V])\,\dot G_d[V]+O(\epsilon^2).$$
The uniform Taylor remainder follows from the material integral formulas (Stage 37); the support is fixed on each local coordinate system, and the field is not differentiated more than twice. Any near minimizer of either transported quotient or corrected functional has Q_s=O(epsilon) by coercivity and the uniform form perturbation bounds. The extra geometric term is then O(epsilon²). Taking the infimum over hard trials and |d|<=gamma commutes, and min_d P_s(V) dot d=-gamma |P_s(V)|. Therefore the robust hard minimum differs from L_epsilon by O(epsilon²), uniformly. This proves (73.1) and (73.2).

A finite two-branch illustration explains why the all-trial correction is needed. Let H(p;s)=min(1,1+p) locally in one coordinate, and take s=epsilon/2 and displacement radius epsilon. The hard coincident value is 1 with only the constant branch active, so its pointwise active-only correction is zero. But the robust value is 1-epsilon/2. This is an abstract illustration of changing ties, not a physical plate counterexample.

## 6. Scope

This gives a single uniform hard-only design objective to the leading normal-compliance order, including unequal-loss ties and moving shear. It is not a finite exact equality at n<infinity; the error is little-oh of n^-1/2, not a quantitative higher-order bound. It cannot determine the inverse coefficient when every hard normal flux is zero. The finite-stiffness global contact geometry and exact maximizing coordinates still require evaluation of a continuum response. Novelty priority in structural mechanics has not been established.
