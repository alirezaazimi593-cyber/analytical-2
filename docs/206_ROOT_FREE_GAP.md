# 206 — A positive spectral separation using only elementary calls at every unequal thickness

[Scalar dispersion](01_ZERO_CONNECTORS.md) · [Earlier finite test](204_FINITE_PAIR_EXCLUSION.md) · [Direct comparison](207_SHARED_WORK.md)

Stage 204 required $L_+>U_0$. That can fail just because the thicknesses are close or the sheet is wide. Here we remove that preliminary restriction. This is a bound for the **unconnected** spectrum used to control connected competitors. It does not separate all connected stresses.

## 1. Explicit constants

Use $L=1$ in normalized coordinates, $B=b/L$, $0<r_1<r_2$, $r_1+r_2=1$, $0<\nu<1/2$. Set
$$
a_i=\frac{r_i^2}{12(1-\nu^2)},\quad h=1-\nu,\quad
s=\sqrt{1-\nu^2},\quad z=\pi B/2,\quad U_0=a_1\pi^2,\quad L_0=s^2 U_0.
$$
Define
$$
e_1=\left(\frac{s-h}{1+h}\right)^2\frac{\tanh z}{z},\qquad
e_2=\frac{\tanh^2 z-\tanh^2(z/2)}{(1+\sqrt2 z)(4+2z^2)},\qquad e=\min(e_1,e_2).
$$
For large z the positive numerator can equally be evaluated as
$\sinh(3z/2)\sinh(z/2)/[\cosh^2 z\cosh^2(z/2)]$.

Let $\lambda_T$ be the first free stress and $\lambda_+$ the next distinct free stress of the pair. Then
$$
\boxed{
\lambda_+-\lambda_T\ge
D=U_0\min\{s^2(a_2/a_1-1),\ 4s^2-1,\ 2s e\}>0 .
} \tag{206.1}
$$
In particular $\lambda_+\ge L_0+D$ and $1-\lambda_T/\lambda_+\ge D/(U_0+D)$. The gap need not be bounded away from zero across the entire parameter domain.

## 2. Proof for a wide plate as well as a narrow one

The first harmonic of the thin sheet has root $s<\eta<1$. Its stress is $U_0\eta^2$. Write $p=\sqrt{1-\eta}$, $q=\sqrt{1+\eta}$ and
$$
F(\eta)=\left(\frac{\eta-h}{\eta+h}\right)^2,\qquad
E(\eta)=\frac{p\tanh(zp)}{q\tanh(zq)},\qquad
O(\eta)=\frac{p\coth(zp)}{q\coth(zq)}.
$$
The first root satisfies $F=E$. There is no later even root below one by monotonicity. Since $E\le z(1-\eta)/\tanh z$ and $F\ge[(s-h)/(1+h)]^2$, the distance to one is at least $e_1$. Higher roots at or above one are thereby covered without using a repeated-root basis.

For the odd sector set $f(u)=\sqrt u\coth(z\sqrt u)$, $f(0)=1/z$. Then $1/z\le f(u)\le\sqrt u+1/z$ and $0\le f'(u)\le z$. Indeed at $x=z\sqrt u$ the derivative divided by z is
$$
\frac{\sinh x\cosh x-x}{2x\sinh^2 x}
=\frac{\int_0^x 2\sinh^2 t\,dt}{2x\sinh^2 x}\le1 .
$$
The endpoint follows by continuity. Thus $O=f(1-\eta)/f(1+\eta)$ has $|O'|\le 2z^2$, using $O\le1$. Also $0\le F'=4h(\eta-h)/(\eta+h)^3\le4$ since $\eta+h>1$. At the first even root, $p<1/2$ and $q>1$, hence
$$
O-F=O\left(1-\frac{\tanh^2(zp)}{\tanh^2(zq)}\right)
\ge \frac{\tanh^2 z-\tanh^2(z/2)}{1+\sqrt2 z}.
$$
Any later odd crossing below one therefore has parameter increment at least $e_2$ by the mean-value theorem. Squared roots differ by at least $2s e$. Longitudinal indices at least two have stress at least $4s^2 U_0$ by Stage 1. The thick sheet has the same first shape and stress $(a_2/a_1)\lambda_T$. These alternatives give (206.1).

## 3. Constants for use with arbitrary arrays

Use the explicit $L_+$ of Stage 204 even if its original test fails. Set
$$
L_c=\max(L_+,L_0+D),\qquad
\gamma=\max\{1-U_0/L_+,\ D/(U_0+D)\}>0 .
$$
Both are certified lower bounds on their respective quantities $\lambda_+$ and $1-\lambda_T/\lambda_+$. In Stage 204 Section 2 replace $L_+$ by $L_c$ and its old $\gamma$ by this one. The proof there uses only these two inequalities, so it now applies for every unequal pair with a positive normal test weight. Stage 207 also uses them when the resulting individual intervals overlap. The transcendental operations above are finitely many elementary hyperbolic calls. No root of a dispersion determinant or integer search enters the constants.
