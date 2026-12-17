# Stage 66 — A differential-algebraic obstruction to finite evaluation

[Free dispersion](01_ZERO_CONNECTORS.md) · [Earlier width obstruction](32_WIDTH_OBSTRUCTION.md) · [Positive active springs](67_TAME_SPECIALIZATION.md) · [Checks](../verification/liouville66_68.py)

## 1. Statement

The first free plate stress as a function of width on **any** open positive width interval is not Liouvillian over $\mathbb C(z)$, where $z=\pi b/(2L)$. This excludes algebraic operations, arbitrary nested exponentials and logarithms, trigonometric and inverse trigonometric branches, primitives, exponentials of primitives, and algebraic extensions at arbitrary finite depth. It does not exclude arbitrary non-Liouvillian special functions. Stage 32 covers a different class including general linear differential equations of bounded form. Neither class contains the other in full.

A direct consequence is that even the one-bolt fixed-site stress with *strictly positive finite* normal and physical shear stiffnesses has no universal piecewise Liouvillian formula. Take equal thicknesses and a midlength point with a symmetric positive-area patch. The common first shape has zero gap and zero average axial slope. Transverse relative translation cancels the other shear row. Nonnegative connector energy bounds the stress below by the free stress, attained by this trial. Both springs are present but inactive on this mode. Stage 67 gives a separate obstruction with both rows carrying force, and for optimal stress and location.

The method is a commuting derivation on the last transcendental generator of a Liouvillian tower. For related approaches see [Bronstein et al. on Rosenlicht's result and Lambert W](https://doi.org/10.1080/10652460802332342) and [Khovanskii and Tronsgard, 2026](https://www.mathnet.ru/eng/im9686). No assertion about a transcendence conjecture or the arithmetic nature of a particular evaluated stress is needed.

## 2. Recover both exponentials algebraically from the differential field of the root

Let $D=d/dz$, $h=1-\nu$, $y=\eta_1$, $u=z\sqrt{1-y}$, $v=z\sqrt{1+y}$. By Stage 1 the physical branch is simple, real analytic and $h<y<1$. Define
$$
M(y)=\sqrt{\frac{1-y}{1+y}}\left(\frac{y+h}{y-h}\right)^2,\qquad
A=\tanh u,\quad B=\tanh v .
$$
Equation (Z1) gives $B=MA$. The function $y$ is nonconstant: for fixed $y$ the ratio $\tanh v/\tanh u$ has distinct limits at zero and infinity, so cannot be constant on an interval. Moreover $M_y/M=-1/(1-y^2)-4h/(y^2-h^2)$ is strictly negative. Differentiating gives
$$
\boxed{(M^2Dv-MDu)A^2+(DM)A+MDu-Dv=0.} \tag{66.1}
$$
This polynomial is nonzero since $DM$ is not the zero germ. Thus in **any** algebraically closed differential field of germs containing $z,y$ one already has $A,B$ and hence
$$
E_1=(1+A)/(1-A)=\exp(2u),\qquad
E_2=(1+B)/(1-B)=\exp(2v).
$$
In purely differential language these are nonzero elements satisfying $DE_i/E_i=Dg_i$ with $g_1=2u,g_2=2v$. Crucially,
$$
g_1^2+g_2^2=8z^2. \tag{66.2}
$$
Simply observing that $y$ solves a transcendental equation would not establish non-Liouvillianity.

## 3. Last-generator lemma

Take an algebraically closed differential field $K$ of characteristic zero containing the complex constants, and a transcendental $t$ with $Dt\in K$ or $Dt/t\in K$. Work in $L=\overline{K(t)}$ with no new differential constants. Suppose $E\ne0$ and $g$ in $L$ satisfy $DE/E=Dg$. Then

* in the primitive case $g=c t+b$, with $Dc=0$, $b\in K$,
* in the exponential case $g\in K$.

Here is a proof. Use a second derivation $\partial$ annihilating $K$, with $\partial t=1$ or $t$ respectively. It commutes with $D$ on $K(t)$ by the tower rule. Its commutator is a derivation and remains zero on the algebraic closure by separability. Consequently
$$
D(\partial g-\partial E/E)=0,\qquad \partial g-\partial E/E=c .
$$
Work on the smooth complete algebraic curve of the finite extension $K(t,g,E)/K(t)$ over $K$, using the differential $d$ **relative to $K$**. Evaluation on the nonzero derivation $\partial$ distinguishes rational one-forms since the space has dimension one. In the first case $d(g-ct)=dE/E$ and in the second $dg=dE/E+c\,dt/t$. A logarithmic differential has at most simple poles: write a nonzero function locally as a parameter to an integer power times a unit. The differential of a function with a pole of order $m>0$ has a pole of order $m+1$. Thus the function on the left has no poles and is constant on the complete curve, hence in $K$. This establishes both cases, with no bound on algebraic degree.

## 4. Contradiction

Assume a Liouvillian representation, taking algebraic closures between steps. One can work locally with complex germs and their algebraic extensions. The $D$-constants are $\mathbb C$; algebraic extension of an algebraically closed constant field adds no constants, as follows by differentiating a monic minimal polynomial of a constant. Start with $\overline{\mathbb C(z)}$. If $y$ belongs to this field, then so do $g_i,E_i$ by (66.1). On a common finite curve over $\mathbb C$, $dg_i=dE_i/E_i$, so both $g_i$ are constant by the pole argument. This contradicts (66.2).

Otherwise stop at the first transcendental step after whose algebraic closure $y$ is present. Both exponential pairs are already there by Section 2; no additional exponential generators may be needed. The exponential case of Section 3 puts both $g_i$ in the preceding field $K$, which gives $y$ there as well. In the primitive case write $g_i=c_i t+b_i$. Since $8z^2\in K$, (66.2) gives
$$
c_1^2+c_2^2=0,\qquad c_1 b_1+c_2 b_2=0,\qquad b_1^2+b_2^2=8z^2.
$$
Over complex constants one must allow isotropic vectors. If $c\ne0$, its orthogonal complement in dimension two is its own span. Then $b$ is proportional to $c$ over $K$, contradicting the nonzero last equation. Thus $c=0$, again putting $y$ in $K$. This contradicts minimality. The first stress equals a nonzero constant times $y^2$, so a Liouvillian stress would give a Liouvillian $y$ by algebraic extraction.

The argument also works in a field of one-sided differentiable germs with constants $\mathbb C$ and local algebraic closure. Only the differential identities, constant field and the nonvanishing of $DM$ enter it. This version is used in Stage 67.
