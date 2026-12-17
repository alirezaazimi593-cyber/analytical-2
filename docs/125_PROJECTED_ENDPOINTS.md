# Stage 125 — Fixed-load projected trials are asymptotically complete at the inverse scale

[Hard envelope](119_HARD_ENVELOPE.md) · [Upper endpoint](120_FORCE_THRESHOLD.md) · [Cluster interval](117_EVALUATION.md) · [Physical concentration](122_FIXED_LOAD_CONTACT.md)

Use the original continuum model, frozen physical shear patch, Q=A_b+k ell_s²-HG, normal observation a=g(s), continuous gap cone K, hard critical set E and S=B(E), with B and the coercive A=Q+|B|²+Ma² of Stage 119. Both shear components are included with the transverse reaction released by free translation. Assume the zero-maximal-normal-flux branch of Stage 55, so delta_n=H-lambda_n=o(n^-1/2), F_* is finite, and every normalized actual winner approaches E in energy norm. No growth, spectral index, thickness ratio, simplicity, or contact topology restriction enters the following reduction.

## 1. Approximation by a finite-dimensional source and one fixed-load parameter

Let U be any fixed compact neighborhood of S in the finite-dimensional source space, containing an open neighborhood of S. Use all projections Z=Z_{x,f} of Stage 120 for x in U and f>=0. For G[Z]>0 define
$$D_n^{\rm proj}=\sup_{x\in U,\ f\ge0,\ G[Z]>0}
\frac{[-Q[Z]-n a(Z)^2]_+}{G[Z]},$$
taking zero for an empty supremum. Then for all sufficiently large n there is a uniform C with
$$\boxed{
\frac{\delta_n}{1+C\delta_n}\le D_n^{\rm proj}\le\delta_n,\qquad
n(\delta_n-D_n^{\rm proj})\longrightarrow0.
}\tag{125.1}$$
This is absolute accuracy at the inverse-coefficient scale even if that coefficient is unbounded, not just relative accuracy.

Proof. The upper bound follows from the actual Rayleigh minimum and Z in K. Take any G-unit actual winner W, set x=BW (in U eventually by strong compactness) and minimize on K the strongly convex functional
$$J_n(Y)=Q[Y]+|BY-x|²+n a(Y)^2
=A[Y]+(n-M)a(Y)^2-2x\cdot BY+|x|².$$
Let Y be its unique minimizer; take n>=M. Its variational inequality is exactly the one for Z_{x,f} with f=(n-M)a(Y)>=0, so Y belongs to the trial family, even if its load depends on n. At W the derivative of J_n divided by two differs from the actual critical residual by -delta_n G(W,.), because BW=x. For h=Y-W, the actual inequality yields
$$L_W(h)\ge-\delta_n G(W,h),$$
where L_W is the half derivative of J_n at W. The minimizing inequality at Y gives L_Y(h)<=0. Subtraction gives
$$\|h\|_A²+(n-M)a(h)^2\le\delta_n G(W,h)\le C\delta_n\|h\|_A.$$
Thus ||Y-W||_A<=C delta_n, and G[Y]=1+O(delta_n), uniformly over all winners. If delta_n>0, J_n[Y]<=J_n[W]=-delta_n implies -Q[Y]-n a(Y)^2>=delta_n, and G[Y]>0 for large n. This proves the lower bound. If delta_n=0 both bounds are immediate. Finally n delta_n²->0 by Stage 55, proving the last claim. No directional differentiability of a contact solution operator is required.

## 2. Exact interval criterion for both inverse endpoints

For each retained projection Z put y=a(Z)/sqrt(G[Z]), d=-Q[Z]/G[Z]. For c>=0 and y>0, d>0, d²>4cy² define the open interval
$$I_{x,f}(c)=\left(\frac{d-\sqrt{d²-4cy²}}{2y²},
\frac{d+\sqrt{d²-4cy²}}{2y²}\right).$$
Use the empty interval otherwise (hard stability gives d<=0 if y=0). Set T_c=union_{x in U,f>=0} I_{x,f}(c). Then n D_n^{proj}>c iff n in T_c by completing the square and the definition of a supremum. With extended nonnegative endpoints,
$$\boxed{
C_-=\liminf_n n\delta_n=\sup\{c\ge0:[N,\infty)\subseteq T_c\text{ for some }N\},\quad
C_+=\limsup_n n\delta_n=\sup\{c\ge0:T_c\text{ is unbounded above}\}.
}\tag{125.2}$$
The supremum of an empty subset of nonnegative levels is zero. To verify the first identity, for any c below the lower limit, n D_n^{proj}>c eventually; for c above it the strict test fails arbitrarily late. The same argument for the upper limit gives the second. Endpoint equality does not affect the suprema. The variable n is a real stiffness, and n->infinity denotes a continuous limit. By Stage 120, C_+=L² where L is the upper envelope of b(x) near S.

This is a new reduction from all admissible fields to a finite-dimensional family of coercive *continuum* projections. It retains all neutral modes and the actual obstacle. It is not a finite evaluation algorithm or an assertion that the union has finitely many components. Unlike a stiffness sweep, the projected family itself is independent of n; it can be studied in (x,f) coordinates.

## 3. A connectedness mechanism proving uniqueness even with an anomalous coefficient

Fix f>F_* and put O_f={x:j_f(x)<0}, an open set. For any small neighborhood U_epsilon={dist(x,S)<epsilon}, suppose a connected subset C contained in O_f intersect U_epsilon has closure meeting S. Along C the opening a(Z_{x,f}) is positive (by hard stability), continuous (Stage 120), and its infimum is zero because at each point of S the fixed-load projection equals the hard field. Hence its image is an interval containing (0,a_0) for some a_0>0. At x close to S the normalization G[Z_{x,f}] tends uniformly to one by compactness of S and continuity of the projection. For all sufficiently large n choose x in C with a(Z)=f/(n-M). The identity j_f(x)<0 implies
$$-Q[Z]-n a(Z)^2> f²/(n-M)+|BZ-x|².$$
Consequently liminf n delta_n >= f²/(1+omega_f(epsilon)), where omega_f(epsilon)->0 bounds the positive excess of G[Z] near S. If such a connected subset exists for every sufficiently small epsilon, then C_->=f².

In particular, if this connectedness property holds for fixed loads f>F_* arbitrarily close to L (or arbitrarily large when L=infinity), the coefficient is unique and equals L². If L=F_* uniqueness already follows from the Stage 50 lower bound and Stage 120. A sufficient condition for the connectedness property is that each O_f be locally definable near S in an o-minimal expansion of the real field: at any accumulation point in S, curve selection gives a continuous curve in O_f converging to the point; its small tails meet the condition. For background see van den Dries, Tame Topology and o-minimal Structures (1998), or [Marker's o-minimal geometry notes](https://homepages.math.uic.edu/~marker/orsay.pdf). Only the classical curve selection lemma is used. Definability of this fourth-order continuum contact projection is NOT established. In particular semialgebraic examples with anomalous but unique coefficient and the non-tame spike examples of Stages 85 and 121 are not contradictions.

## 4. New necessary topology and scale gaps for nonuniqueness

If C_-<C_+, choose a finite f with max(F_*,sqrt(C_-))<f<L, possible since C_->=F_*². By the preceding result, for all sufficiently small epsilon, no connected subset contained in O_f intersect U_epsilon can have closure meeting S: otherwise its normalization bound gives C_->=f²/(1+omega_f(epsilon))>C_-. Yet O_f accumulates at S by the definition of L. Thus infinitely many distinct connected components of the local negative set must accumulate at S, with none individually reaching S in closure. This is stronger than just the existence of an open singular neighborhood of hard projections.

There is also a quantitative missing-opening band. Choose c with C_-<c<f² and epsilon small enough that c(1+omega_f(epsilon))<f². At arbitrarily large n with n delta_n<c, every x in O_f intersect U_epsilon must satisfy
$$\boxed{
|(n-M)a(Z_{x,f})-f|\ge\sqrt{f²-c(1+\omega_f(\epsilon))}.
}\tag{125.3}$$
Indeed for a=a(Z), j_f<0 gives
$$n\delta_n\ge \frac{n}{G[Z](n-M)}
\{f²-[(n-M)a-f]^2\}.$$
Rearrange using G[Z]<=1+omega_f and n>M. The missing band is of relative size bounded below at every such valley stiffness. Thus genuine nonuniqueness would require infinitely separated negative neighborhoods *and* gaps in their opening scales, beyond the local pressure-collapse requirements of Stage 122.

This theorem neither proves all O_f locally definable/connected nor excludes these gaps for every unequal plate. The universal inverse-limit existence and equality to F_*² remain open on the degenerate zero-flux branch. The nonzero-flux branch has divergent inverse coefficient as before. No closed-form condition was imposed in deriving these results.
