# 199 — Four switch outputs recover the forbidden width germ

[Positive-intensity switch](194_ALGEBRAIC_OBSTRUCTION.md) · [Specialization](67_TAME_SPECIALIZATION.md) · [Width obstruction](69_SPECIAL_FUNCTIONS.md) · [Eight deformation samples](106_EIGHT_SAMPLES.md)

## 1. A restriction on explicit boundary outputs

A universal finite piecewise formula **returning the switching stiffness ratio** cannot belong to the definable scalar first-order differential towers in width of Stages 67 and 69. This strengthens the algebraic obstruction for explicit outputs. It does not exclude implicit equations, arbitrary multivariate functions, unrestricted oscillatory operations, or algorithms with unbounded branching. We use the width-root and specialization theorems as proved in those stages, with the same hypotheses. In particular, the parameter families lie in a common o-minimal expansion containing restricted analytic functions and exp. Algebraic steps and scalar steps whose width derivative is algebraic over the preceding field with that scalar adjoined are allowed. Definable primitives, exp/log compositions and regular definable branches of Lambert W fall under these rules.

There is a second version for mixed towers including linear systems, with an extra regularity requirement in Section 4. Neither assertion applies to all things one could call a special function.

## 2. Four physical input families

Use the one-bolt cut of Stage 194 with length one, variable width B, fixed unequal thickness fractions, fixed Poisson ratio and a fixed axial footprint half-width h. Fix $0<l<d<r<1/2$ and choose the center ordinates in $[5B/8,3B/4]$. Let $\delta=B/32$. Use the four transverse half-widths $j\delta$, $j=1,2,3,4$. Every footprint stays strictly inside the plate. Vary the three dimensionless stiffnesses as $(tq,t,t)$, $t>0$. Denote by $q_j(B,t)$ the unique direct crossing for the j-th problem near the weak transition. The left and right classes cover the whole center rectangle.

By Stage 194 for each B on a small open width interval, the switch exists for sufficiently small **positive** t and
$$
Q_j(B)=\lim_{t\downarrow0}q_j(B,t)=
\left[\frac{r_m\pi}{2}\frac{\sin(\pi h)}{\pi h}
\frac{\fint_{Y-j\delta}^{Y+j\delta}\Phi(v)\,dv}{\Phi(Y)}\right]^2,\qquad
Y=B/4 .
$$
Here the ordinate is centered at midwidth and $r_m$ is the thinner thickness fraction. A single compact q interval strictly enclosing the four leading ratios works after shrinking the width interval, by continuity and positivity. The smallness threshold for t may depend on B. The limit is used to prove a restriction on universal formulas, not to propose an evaluation procedure for the requested finite-stiffness boundary.

## 3. A four-sample inverse

Set $s_0=0$ and $s_j=j\sqrt{Q_j}$. The positive first shape of Stage 1 is a positive combination of $\cosh(\kappa_- v)$ and $\cosh(\kappa_+ v)$, with $\kappa_\pm=\pi\sqrt{1\pm\eta_1}$ and $0<\eta_1<1$. Integration about Y gives
$$
s_j=A\sinh(ja)+C\sinh(jb),\qquad
a=\delta\kappa_-,\quad b=\delta\kappa_+,\quad A,C>0 .
$$
Indeed each coefficient includes $\cosh(\kappa_\pm Y)/(\delta\kappa_\pm)$ times a positive common factor and the respective shape weight. The unknown normalization cancels.

This is a paired version of [Prony recovery](https://www-user.tu-chemnitz.de/~potts/paper/pronycomplex.pdf). Put $u=2\cosh a$, $v=2\cosh b$, $P=A\sinh a$, $R=C\sinh b$. From the double-, triple- and quadruple-angle identities,
$$
(m_0,m_1,m_2,m_3)=(s_1,s_2,s_3+s_1,s_4+2s_2),
\qquad m_i=Pu^i+Rv^i.
$$
The determinant $D=m_0m_2-m_1^2=PR(v-u)^2$ is strictly positive. The recurrence $m_{i+2}=S m_{i+1}-T m_i$ gives
$$
S=\frac{m_0m_3-m_1m_2}{D},\qquad
T=\frac{m_1m_3-m_2^2}{D},\qquad v=\frac{S+\sqrt{S^2-4T}}2 .
$$
In particular four limiting **layout boundary outputs alone**, without a stress or mode sample, determine
$$
\boxed{\eta_1(B)=
\frac{1}{\pi^2\delta^2}
\left[\log\left(\frac{v+\sqrt{v^2-4}}2\right)\right]^2-1 .} \tag{199.1}
$$
All branches here are positive real. Closely spaced nodes can make this inverse ill-conditioned numerically, without affecting the exact identity.

## 4. Transfer and its limits

If the proposed uniform finite expression for the positive-t boundary outputs is in the definable scalar class of Section 1, specialize t to zero **using** the residue lemma of Stage 67 with the scalar first-order extension of Stage 69 Section 4. Each $Q_j$ then belongs to a scalar first-order tower as a width germ. The substitution $B=2z/\pi$ is linear in the width variable of Stage 69. The finite compositum of the four towers, taken in the common germ field, followed by algebraic operations and the logarithm in (199.1), puts the prohibited width root in such a tower. This contradicts Stage 69. It would be invalid to infer this by arbitrary pointwise convergence of unrelated formulas.

A simpler, distinct consequence applies to fixed finite expression trees admitting **regular substitution at t=0** after any proved cancellations. Suppose the selected branches on a width subinterval for all sufficiently small t extend continuously there, and substituting zero produces expressions in the mixed towers of Stage 69 Section 3. This includes regular linear special-function calls at fixed parameters, such as Airy or Bessel solutions at regular arguments built from earlier steps. Then the same inverse contradicts the mixed-tower theorem directly. This second argument does not presume that singular parameter-dependent linear systems specialize to a mixed tower.

A genuine coupled nonlinear special function outside those classes remains possible. The theorem addresses returning an explicit cutoff value. A predicate answering just one comparison at a supplied q need not supply that value by finitely many calls. Even a formula for a smooth transition on this subfamily would be required of a universal cutoff rule, so increasing the maximum bolt count cannot avoid this obstruction.
