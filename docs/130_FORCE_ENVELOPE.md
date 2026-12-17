# Stage 130 — Universal force envelope at all inverse cluster values

[Cluster interval](117_EVALUATION.md) · [Upper endpoint](120_FORCE_THRESHOLD.md) · [Hard-source flux](129_HARD_FLUX_THRESHOLD.md)

Keep the original continuum model, including normal and condensed axial shear and the free transverse translation. At a fixed physical site and fixed physical shear, put delta(n)=H-lambda_n and c(n)=n delta(n). For any G-unit actual winner W_n, N_n=n a(W_n)>=0. Write C_-=liminf c(n), C_+=limsup c(n). The first theorem below does not require the zero-flux classification, but is informative when C_+ is finite.

## 1. An exact envelope for every force cluster, not just a convergent inverse coefficient

For every t>0 reusing W_n at stiffness tn gives
$$\boxed{c(tn)\ge t\{c(n)+(1-t)N_n^2\}.}\tag{130.1}$$
No differentiability or simple mode is required. If C_+<infinity, t=1/2 shows every sequence of actual forces at n->infinity is bounded. Along a subsequence c(n)->c, N_n->N, pass to the upper endpoint in (130.1). For N>0 the right side is a concave parabola of t whose maximum on t>0 is (c+N²)^2/(4N²), attained at t=(c+N²)/(2N²) (if c=N=0 use the separate zero case). Thus
$$\boxed{(N-\sqrt{C_+})^2\le C_+-c.}\tag{130.2}$$
If N=0, (130.1) with arbitrary fixed t gives c=0, so the same inequality holds. In particular every force cluster lies in
$$[\sqrt{C_+}-\sqrt{C_+-C_-},\ \sqrt{C_+}+\sqrt{C_+-C_-}].$$
Every sequence realizing the upper stress endpoint has N_n->sqrt(C_+), for *every* selection of modes. This holds even if the lower endpoint differs. Conversely if C_+ is infinite there cannot be a uniform bound on all actual N_n: by concavity of lambda_n, its a.e. derivative equals a(W_n)^2 and integration from n to infinity would bound c(n) by that squared force bound. This establishes equivalence between finite upper endpoint and eventual uniform boundedness of normalized force. The peak statement is stronger than a secant result requiring a unique inverse coefficient.

## 2. At anomalous upper peaks the positive-force hard-source scales are exact

Assume zero maximal flux and F_*<b=sqrt(C_+)<infinity. Let n_i->infinity realize the upper stress endpoint, W_i be G-unit winners, W_i->U in E along a subsequence, and assume F=F_N(U)>0. By (130.2), N_i->b, a_i~b/n_i. Put x_i=BW_i, V_i=V_{x_i}, p_i=p(x_i), P_i=P(x_i). Stage 127 applies because b>F and F>0. Its identity (127.10) gives
$$\boxed{n_i p_i\to 2b^2,\qquad
n_i\|V_i-W_i\|_A^2\to 2Fb.}\tag{130.3}$$
The gradient satisfies sqrt(n_i) grad p(x_i)->0. The source threshold tends to b: the Stage 120 inequality n_i delta_i+(1-M/n_i)N_i²<=2b(x_i)N_i gives the lower limit, while the definition of the upper endpoint gives the upper limit.

For an actual winner, the material derivative P_{x_i}(W_i)=2N_i grad g_i(s)-delta_i times the geometric material derivative, by stationarity of the actual finite target. The last derivative is uniformly bounded in H². Since delta_i=O(1/n_i), the proof of (129.1) applies unchanged to these actual fields, with f_i replaced by N_i. Thus
$$\boxed{n_i l_i^2\log n_i\to\frac{16\pi D_r b}{F},\qquad
\frac{n_i |P_i|^2}{\log n_i}\to\frac{F b^3}{\pi D_r}.}\tag{130.4}$$
Indeed (122.1) gives l_i² log(1/l_i)~8pi D_r b/(F n_i), hence log(1/l_i)~log(n_i)/2. Substitution into |P_i|~4N_i a_i/l_i yields the second expression. In particular the sources are singular eventually and the ratio T_i of Stage 129 tends to b, not merely a lower bound. Every nearest contact direction tends to -P_i/|P_i| in the moving-vector sense. These tests are valid for all multiplicities if a peak sequence has a positive-force limit; no positive-force assumption on the other hard modes is required.

## 3. Limits

The force envelope is unconditional when C_+ is finite, including zero-force limits and arbitrary neutral degeneracies. It constrains but does not equate the endpoints. The sharper spatial and hard-source laws (130.3)–(130.4) require an anomalous finite upper peak with positive F. If no such peak exists they are vacuous. General existence of a unique inverse coefficient, and a universal bound on C_+, are not asserted.
