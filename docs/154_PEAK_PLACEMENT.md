# Stage 154 — A single auxiliary force detects every upper peak

[Force selection](130_FORCE_ENVELOPE.md) · [Scale curves](151_HARD_RESPONSE.md) · [Boundedness](152_FORCE_BOUND.md) · [Scale matching](153_INVERSE_SCALES.md)

The general rectangular plate model, physical normal and shear rows and zero maximal hard flux assumptions are those of Stage 151. Consider the remaining finite anomalous possibility $F_*<b=\sqrt{C_+}<\infty$. The following test is independent of a presumed finite number of mode branches or a parameterization of the contact curve. It reduces the scale condition to a single prescribed auxiliary force $b$. This is an alternative to the pinned-field test (153.7).

## 1. A set of logarithmic scales

Use fixed reference units in logarithms. For $x$ near $S$ let $Z(x)=Z_{x,b}$ be the one coercive projection at prescribed load $b$, $a_x=a(Z(x))$, and $j(x)=j_b(x)$. For $\varepsilon>0$ form the closed subset of the real line
$$
\Lambda_\varepsilon=
\overline{\{\log(b/a_x):\ \operatorname{dist}(x,S)<\varepsilon,\quad
 a_x>0,\quad |j(x)|\le\varepsilon a_x\}} .
$$
Use distance to the empty set equal to infinity. For **each** sequence $n_i\to\infty$,
$$
\boxed{
c(n_i)\to b^2\quad\Longleftrightarrow\quad
\operatorname{dist}(\log n_i,\Lambda_\varepsilon)\to0
\quad\text{for every }\varepsilon>0 .
}
\tag{154.1}
$$
No tests at a moving load $\widehat f_i$ or actual spring solves occur in the right side.

For necessity take any subsequence and any normalized winners there. By the extraction in Stage 153 Section 5 a further subsequence of $x_i=BW_i$ has a finite matching record, with $\alpha=R(b)$ and $y=b/w(b)$. Stage 151 at the single fixed load $b$ gives
$$
n_i a_{x_i}\to b,\qquad n_i j(x_i)\to0.
$$
These limits hold along the whole sequence by the subsequence argument. Since $b>0$ they imply membership to arbitrary tolerance and the logarithmic distance tends to zero. This step uses the varying-source contact analysis: a small projection error in bending norm alone would not control an opening multiplied by $n_i$.

Conversely choose a diagonal sequence of tolerances decreasing to zero slowly enough that the distances vanish. Approximate the points of the closures by defining sources. These satisfy $n_i a_{x_i}\to b$ and $n_i|j(x_i)|\to0$, and $G[Z(x_i)]\to1$ by projection continuity on the compact hard set since $b>F_*$. Reuse this field in the Rayleigh quotient. The exact inequality
$$
c(n)\ge
\frac{b^2-(n a_x-b)^2-n j(x)+n|BZ(x)-x|^2+nM a_x^2}{G[Z(x)]}
\tag{154.2}
$$
follows by expanding $j(x)$. Dropping the two last nonnegative terms proves sufficiency. By Stage 130 every actual normalized force tends to $b$ on these same peak sequences.

## 2. Translation of the sets and quantitative missing scales

Consequently $C_-=C_+$ exactly if for every sufficiently small $\varepsilon>0$, the translates $\Lambda_\varepsilon-T$ converge to $\mathbb R$ in the Attouch–Wets topology as $T\to\infty$. In this case that means convergence of distance functions uniformly on every bounded interval. Indeed the condition at the point zero is precisely (154.1) for all labels. If it holds as $T\to\infty$, it holds uniformly on any interval $[-L,L]$ since the shifted labels are at least $T-L$. A failure therefore gives a fixed positive tolerance and arbitrarily late gaps of fixed positive logarithmic width. The use of local distance functions is related to [Royset, Set-Convergence and Its Application](https://arxiv.org/abs/2002.09774) and [Stability and Error Analysis for Optimization and Generalized Equations](https://doi.org/10.1137/19M1251424). The equivalence here follows from the plate projection calculation above.

There is a sharper one-sided estimate than using the absolute log distance. Put
$$
d_*=\lim_{\varepsilon\downarrow0}\limsup_{T\to\infty}
\inf_{s\in\Lambda_\varepsilon}|e^{T-s}-1|,
$$
with the extended-value conventions. The limit exists by nesting. When $d_*<1$,
$$
\boxed{C_-\ge\max\{F_*^2,b^2(1-d_*^2)\}.}
\tag{154.3}
$$
For a sequence approaching the lower endpoint, diagonalize as before to obtain $|n_i a_{x_i}/b-1|\le d_*+o(1)$ and $n_i|j(x_i)|=o(1)$. Apply (154.2). Thus if $C_-<b^2$, then $d_*\ge\sqrt{1-C_-/b^2}$. For any $0<d<\sqrt{1-C_-/b^2}$ there is a fixed small tolerance and arbitrarily large $T$ such that no selected scale lies in
$$
[T-\log(1+d),\,T-\log(1-d)] .
$$
This is an explicit gap in the source data. It does not presuppose that the pressure is compact or that every hard force is positive.

As one sufficient case, if for each small tolerance the defining sources contain a connected subset with $a_x$ tending to zero along some sequence in it, then that subset covers a terminal interval of logarithmic scales by continuity. Even a disconnected sequence with ordered consecutive opening ratios tending to one suffices. In contrast, unboundedness of $\Lambda_\varepsilon$ alone only witnesses peaks.

## 3. Consequence for simultaneous placement of the point and the patch

Consider actual winners at the fixed physical site along $c(n_i)\to b^2$ as above. Extract their matching record with $x_i=BW_i$. Let $P_{N,i}=2N_i\nabla g_{W_i}(s)$ be the normal contribution to the placement derivative and $q=\lim P(x_i)/|P(x_i)|$. Then
$$
\boxed{\sqrt{\frac{n_i}{1+k_i}}\,P_{N,i}
\longrightarrow \sqrt{b/w(b)}\,q .}
\tag{154.4}
$$
Indeed $N_i\to b>F$ by Stage 130. If the nearest zero is below the spring scale along a subsequence, (126.3) gives $|P_{N,i}|\sim4N_i a_i/l_i$ and (127.1) gives a projection error $O(\sqrt{a_i})=o(a_i/l_i)$. The material slope discrepancy from the geometric derivative is $O(\delta_i)=O(1/n_i)$. Thus the flux difference is little-oh of $|P_{N,i}|$ by Stage 129's Lipschitz bound. On comparable scales (149.3) and the physical gradient formula give the same relative agreement since the cell slope is nonzero. These exhaust the extracted scales by Stage 78. Now $n_i|P(x_i)|^2/(1+k_i)=n_i t_i\to b/w(b)$ by (153.7).

At an interior optimum with a single active slope at those stiffnesses, the shear contribution
$$
S_i=2F_{X,i}\nabla_s\ell_s(W_i)-F_{X,i}^2\nabla_s M_x,\qquad
F_{X,i}=k\ell_s(W_i)
$$
has the opposite scaled limit by Stage 146. With zero axial shear, or with this shear contribution of smaller order than $\sqrt{(1+k_i)/n_i}$, such a stationary peak is impossible. At an interior tie a convex combination of at most three active sums vanishes. If all selected modes have diverging or unequal scale factors, the combination must be taken in physical units before any common rescaling. At a boundary the normal cone of the permitted site rectangle enters instead. These are tests at a fixed candidate site. For global placement across the entire plate use the exact optimizing set in [Stage 116](116_FIELD_AND_CONTACT.md).

## 4. What is decided by these tests

The upper coefficient, finiteness of the normalized force bound, the predicted inverse law and the equality of the two endpoints all have necessary and sufficient tests in Stages 152–154. Stage 153 Section 4 supplies the additional cutoff for a divergent upper endpoint. These tests use the actual pinned fields or a fixed-load projection, and may require infinitely many scales. Neither the absence of the missing intervals above nor the unconditional validity of (152.1) or (152.3) has been established for every unequal rectangle. No numerical maximizing coordinate is inferred from a local pressure law.
