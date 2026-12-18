# Stage 141 — Pressure tails, a sharp half-order obstruction and a localized virial law

[Balanced cells](132_BALANCED_SPRING_CELL.md) · [Uniform tail](133_PRESSURE_TAIL.md) · [Slope and slit](136_DIPOLE_AND_ZERO_CURVATURE.md) · [Rank one](142_RANK_ONE_CLASSIFICATION.md)

Work with the whole-plane unit-opening cells of Stages 132–133. Write $A=A_\infty$, $b=\nabla u(0)$, $T(R)=\nu\{|z|>R\}$ and $\Gamma(z)=|z|^2\log|z|/(8\pi)$ with continuous value at zero. The pressure is a probability supported on zeros, away from zero. Its log moment is finite. Absorbing the compensator into $A$ gives

$$
u(z)=1+b\cdot z+z^TAz+\int P(z,w)\,d\nu(w),
\quad P=\Gamma(z-w)-\Gamma(w)-\Gamma(z)+z\cdot\nabla\Gamma(w).
$$

This expression uses the cancellation inside the integral. It never integrates the individual unbounded terms separately. All constants below use the unit source normalization.

## 1. A cancellation in the gradient

Put $L=\nabla_z P$ and $H=(z\cdot\nabla_z-1)P$. Direct differentiation gives

$$
L(z,w)=-L(w,z),\qquad H(z,w)+H(w,z)=-z\cdot w/(4\pi).
$$

Indeed $L=\nabla\Gamma(z-w)+\nabla\Gamma(w)-\nabla\Gamma(z)$, and the Euler identity for the logarithmic kernel gives the second formula. Under simultaneous dilation $P,H$ have degree two and $L$ degree one. For $0<r=|z|\le s=|w|$,

$$
|L|\le C r(1+\log(s/r)),\qquad
|P|+|H|\le C r^2(1+\log(s/r)). \tag{141.1}
$$

Scale to $s=1$. For $r\le1/2$ apply Taylor's formula at $-w$ to the smooth translated kernel, retaining the explicit singular term at $z$. For $1/2\le r\le1$ use continuity on the compact product, including coincidence. These estimates and the log moment justify differentiation locally.

Let $B_R$ be closed, $m_R=\nu(B_R)$ and $d_R=\int_{B_R}z\,d\nu$. On pressure points both $u$ and its gradient vanish. Integrate the gradient and the Euler difference over $B_R$, symmetrizing only the bounded square. With $E_R=\{(z,w): |z|\le R<|w|\}$ and product measure understood this gives

$$
m_R b+2Ad_R=-\iint_{E_R}L,\qquad
\int_{B_R}z^TAz\,d\nu=m_R+\frac{|d_R|^2}{8\pi}-\iint_{E_R} H. \tag{141.2}
$$

In particular if $\int |z|\,d\nu<\infty$ then $b=-2Ad$ and $\int z^TAz\,d\nu=1+|d|^2/(8\pi)$, even with infinite second moment. Indeed on the cross region $|H|\le C rs$ and $|L|\le C\sqrt{rs}$. More generally a finite half moment alone makes the gradient identity converge, with $\int|Az|\,d\nu<\infty$ by the contact equation and absolute integrability of $L$ on the full product.

## 2. Sharp threshold at zero curvature

For $p=1,2$ write $h_p(t)=t^{p/2}T(t)$. The cross integrals of $L,H$ respectively have magnitude bounded by

$$
C_p\sum_{j,k\ge0}(1+j+k)2^{-p(j+k)/2}
h_p(2^{-j-1}R)h_p(2^k R).
$$

Use $2^{-j-1}R<r\le2^{-j}R$ and $2^kR<s\le2^{k+1}R$ in (141.1). If the limsup of $h_p$ at infinity is finite, the function is globally bounded. Truncating the summable series then taking limsups bounds the cross term in limsup by a universal constant times $(\limsup h_p)^2$.

Consequently for any orthogonal projection $\Pi$ onto $\ker A$,

$$
|\Pi b|\le C(\limsup_{R\to\infty}\sqrt R\,T(R))^2.
$$

At $A=0$ Stage 136 gives $|b|\ge\sqrt{(2-e/2)/\pi}>0$. Thus **every zero-curvature cell** has $\limsup\sqrt R\,T(R)$ bounded below by an absolute positive constant. Every moment of order at least $1/2$ diverges, since a finite half moment would give $\sqrt R\,T(R)\to0$. The slit of Stage 136 attains this exponent and has all positive moments below it. This is a limsup bound, with no assertion of regular variation.

For rank one the same lower bound with $|\Pi b|$ applies if the slope has a component in the flat direction. There are actual examples in the local equation for every $\kappa>0$. Rotate the slit to the positive $y$ axis and add $\kappa x^2$ to its opening. This is biharmonic, nonnegative and zero on the pressure ray, leaves the opening and slope at the origin unchanged and gives $A=\operatorname{diag}(\kappa,0)$. Thus rank one by itself cannot force a finite first moment. The next stage treats the complementary decay condition $T(R)=O(1/R)$, without postulating symmetry.

These are local statements. Realization by a sequence of global plate minimizers is a separate matching question.
