# Stage 93 — Exact finite-contact reduction and a contact-cardinality theorem

[General model](26_GENERAL_ONE_BOLT.md) · [Local pressure](25_FORCE_SIGNS_AND_CONTACT.md) · [Pinned cutoff](59_INVERSE_CLUSTER.md) · [Neutral reduction](87_NEUTRAL_ZERO_SET.md) · [Finite certificate](94_COPOSITIVE_CONTACT.md)

## 1. Scope and precise hypotheses

Keep the full original coincident rectangular Kirchhoff–Love plates with arbitrary positive dimensions and thicknesses, common prescribed stress, simply supported transverse ends, free longitudinal edges, nonnegative gap g=w_1-w_2, interior point normal connector and positive-area interior rectangular shear footprint. Both physical shear components enter the original energy; free relative transverse translation releases the transverse row. Effective axial shear is k=(M_x+1/k_sX)^(-1), with endpoints 0 and 1/M_x. Work is twice energy.

Let X_n be the full bending space when n=k_n is finite, or its linear subspace g(s)=0 at hard normal. Put
$$A_n[W]=\sum_i D_i B[w_i]+k\ell_s(W)^2+n g_W(s)^2,\quad Q_\tau=A_n-\tau G,$$
omitting the normal term on X_infinity. Write K_n={W in X_n:g_W>=0}. At a proposed stress tau, consider a nonzero feasible field V with the following geometric property. Its zeros for 0<X<L, including the transverse free edges, are precisely a finite collection of **interior** points. At hard normal this list includes the pin; denote the ordinary points, excluding the hard pin, by z_1,...,z_m. At finite normal all listed zeros are ordinary, even if one equals the bolt. The simply supported end traces are necessarily zero. Set d(X)=min(X,L-X).

Require the following end-opening margin: there is a finite exceptional set B on the supported ends (possibly empty, including corners if necessary), and for every sufficiently small epsilon>0 a c_epsilon>0 such that
$$g_V(X,Y)\ge c_\epsilon d(X)$$
at all 0<X<L outside epsilon-neighborhoods of the listed zeros and B. This is an assumption on V, not an asserted universal property of a critical gap. It excludes other free-edge contact and uncontrolled intervals of zero inward opening at supported ends. It does not impose a local growth rate at the ordinary contact points or hard pin, or a particular numerical geometry.

## 2. A finite-contact critical field is a bilateral eigenfield

Suppose first that tau is the actual first unilateral stress and V is a corresponding field with the geometry in Section 1. Then
$$\boxed{Q_\tau(V,T)=0\quad\text{for all }T\in X_n.}\tag{93.1}$$
At hard normal this is an equation on the pinned linear space, not on the full unpinned space; a signed point reaction may be present in the latter.

Proof. Let L:T->(g_T(z_j))_{j=1}^m. For T in ker L, approximate in H² by smooth bending fields with the essential end traces, correcting their finitely many point observations with fixed compact smooth relative lifts so that the ordinary zero observations and hard pin are exact. Remove their relative gap in shrinking neighborhoods of these points by the pinned logarithmic cutoffs of Stage 59. Also remove the gap near the finite exceptional end points B. The same cutoff estimate applies there: smooth gap traces vanish at the point, and the product Hessian bound on a partial disk is bounded by the full-disk estimate; the essential end trace is preserved. For general H² fields perform the smooth approximation first and take a diagonal sequence. The modification acts only on the relative part, for example use the lift (D_2,-D_1)/(D_1+D_2) times the gap modification. All cutoffs converge in bending norm and preserve the hard point.

For each resulting smooth T_j, V+epsilon T_j and V-epsilon T_j are feasible for sufficiently small epsilon. Indeed the gap perturbation is zero near the exceptional points and contact zeros, and elsewhere |g_Tj|<=C_j d(X) by smoothness and the end traces. Apply the margin of Section 1. The two signs in the critical variational inequality give Q_tau(V,T_j)=0. Thus the continuous residual Q_tau(V,.) vanishes on ker L. It is a finite sum of point evaluations at z_j because these evaluations are independent, as compact smooth relative lifts verify. The coefficients are nonnegative by one-sided nonnegative bump tests. The local no-positive-atom proof in Stage 25 Section 3, which uses only the local equation and not its stress interval, excludes every such coefficient. This proof includes the shear footprint sides/corners and finite-normal closed point (its normal spring force is zero there). Hence the residual is zero. No free-edge pressure assertion beyond the stated margin is needed.

## 3. Exact global reduction at the target, not a discretization

More generally, assume V has the stated geometry, is feasible, and satisfies (93.1) at a proposed tau (without assuming that tau is the unilateral first stress). Then
$$\boxed{Q_\tau\ge0\text{ on }K_n
\quad\Longleftrightarrow\quad Q_\tau\ge0
\text{ on }\{T\in X_n:g_T(z_j)\ge0,\ 1\le j\le m\}.}\tag{93.2}$$
The reverse direction is inclusion. For the forward direction take T in the relaxed cone. Approximate smoothly with the correct finite observations, and add arbitrarily small nonnegative compact relative bumps at the ordinary points to make those observations strictly positive. If hard normal, remove its pinned gap near s by the same logarithmic cutoff; remove the gap near B as before. Each approximant has nonnegative gap near all the listed points and B, and has bounded gap/d(X) on the rest. By the margin, adding cV with sufficiently large c>=0 makes it feasible everywhere. Since Q_tau(V,.)=0, Q_tau[T_j+cV]=Q_tau[T_j]. Original stability implies the latter is nonnegative. Pass to the strong limit. The possibly divergent amplitudes c are not used in the convergence.

Therefore for a candidate bilateral null mode with the margin and finite zero set, checking that it is the **first** unilateral mode is precisely a finite-point copositivity test; stationary equilibrium alone is not enough. Stage 94 gives a finite matrix for this test using the free spectrum and finite observation Green matrix, including all poles. The contact locations must come from the candidate's actual zero set; replacing unknown contact by arbitrary chosen sample nodes is not justified by this theorem.

## 4. Sharp contact cardinality restriction

Let q be the strictly negative index of Q_tau on X_n. If the candidate is critical, then
$$\boxed{q=0\quad(m=0\text{ or }1),\qquad q\le m-1\quad(m\ge1).}\tag{93.3}$$
Indeed on every negative subspace the ordinary contact map L must be injective, since ker L lies in the relaxed cone. Thus q<=m. If q=m>0, the map from a q-dimensional negative subspace is onto R^m, giving a negative vector whose evaluations are all positive, contradicting (93.2). This proves the claimed bound. In particular with at most one ordinary point the first unilateral stress equals the first bilateral connected stress (on the pinned linear space at hard normal). The bound is sharp as an abstract quadratic-cone statement: the m-by-m all-ones matrix minus identity is nonnegative on the positive orthant and has m-1 strictly negative eigenvalues. No physical realization of that example is asserted.

Let q_0 be the number of free pair levels strictly below tau, counting multiplicity. On their negative eigenspace impose both connector observations to be zero when their stiffness is nonzero (including the hard pin); at most r<=2 independent linear restrictions are needed under the original in-plane convention. Then q>=max(0,q_0-r) by this subspace test. Hence if q_0>r the number of ordinary isolated zeros in a finite-contact critical field satisfying the margin is at least q_0-r+1. If tau is not in the bilateral connected spectrum, a critical field cannot have this finite-contact geometry. In particular interior pressure with nonzero mass cannot be supported on a finite or countable set of ordinary points, by the local nonatomicity theorem.

## 5. All-index inverse consequence at hard normal

Suppose a hard critical V has the finite-contact geometry and margin above, with any number of ordinary points. By (93.1), Q_H(V,T)=0 for every pinned T. Its pin is isolated. The exact local-release certificate of Stage 70 Section 4 now applies: choose a disk of radius R excluding other contact points and strictly inside the patch. Then d_R=0, and the Stage 72 inverse theorem gives
$$\boxed{n(H-\lambda_n)\to F_*^2,\qquad ng_{W_n}(s)\to F_*,}\tag{93.4}$$
for every normalized finite winner, at arbitrary spectral index and any neutral multiplicity, with fixed physical shear. In fact Stage 70 gives finite supporting reactions on all hard critical fields in this case, even if some have other contact topologies; a single certified hard field suffices. This is a new geometric sufficient regime, not proof that every hard field meets the hypothesis. If m=0 or 1, (93.3) also gives the bilateral positive-semidefinite certificate directly.

The unconstrained general unequal-thickness zero-flux inverse coefficient, curve/area contact and exact general maximizing site remain unresolved. No new reference value is claimed. These arguments use the classical point-cutoff and local residual facts already stated in the repository; they do not depend on a conjectural finite partition of the obstacle.
