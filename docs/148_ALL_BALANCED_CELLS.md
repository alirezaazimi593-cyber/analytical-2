# Stage 148 — Complete solution of the balanced cell for given far matrix and slope direction

[Positive matrix](135_POSITIVE_CURVATURE_CELL.md) · [Slit](136_DIPOLE_AND_ZERO_CURVATURE.md) · [Rank one](142_RANK_ONE_CLASSIFICATION.md) · [Rigidity](147_DIFFERENCE_RIGIDITY.md) · [Return to the plates](149_PIN_REPAIR.md)

## 1. Classification

Let $A$ be any real symmetric positive semidefinite two-by-two matrix and $q$ any unit vector. There is exactly one pair $(u,\nu)$ with the following properties:

* $u\in H^2_{\rm loc}(\mathbb R^2)\cap C^1$, $u\ge0$, $u(0)=1$ and $\nabla u(0)/|\nabla u(0)|=q$.
* $\nu$ is a probability on the zeros of $u$, $\Delta^2u=\nu-\delta_0$.
* $u(Rz)/R^2\to z^TAz$ locally uniformly.

The solution depends continuously on $(A,q)$ in local $H^2$ and $C^1$ for the field and weakly for the probability. Equivalently, prescribing any **nonzero slope vector** instead of just its direction and allowing the positive opening to be determined also gives exactly one solution.

These are the balanced cells of Stages 132–133. To see that the hypotheses suffice for their representation, form the compensated integral of (132.6) with the given probability. Its local norms are finite by the bounded distant-source kernel and its growth is $O(R^2\log(2+R))$ by the estimates there. The biharmonic difference is a polynomial of degree at most two by interior estimates. Its affine part is fixed by the value and gradient at zero. Thus (133.1) applies and the log moment can be folded into $A$ as in Stage 141. In particular the unit-opening slope is always nonzero by (136.2).

## 2. Compactness across all degeneracies

For $A$ in a bounded set the normalized slopes satisfy
$$
0<\sqrt{(2-\mathrm e/2)/\pi}\le |b|\le C(1+\|A\|).
\tag{148.1}
$$
The lower bound is Stage 136. For the upper, evaluate
$$
u(z)=1+b\cdot z+z^TAz+\int P(z,w)\,d\nu(w)
$$
at both signs of each unit coordinate vector. The potential there is bounded absolutely by a universal constant: the kernel is bounded on bounded source sets and grows at most logarithmically in distant sources, and the uniform power tail (133.1) controls that logarithm. Nonnegativity bounds each component.

For any sequence with $A_i\to A$ and $q_i\to q$ the probabilities are tight by the same uniform estimate. Extract weakly convergent probabilities and convergent slopes. On compact field disks the $C^1$ and $H^2$ norms of $P(\cdot,w)$ are bounded by $C_K(1+\log^+|w|)$, by Taylor expansion at distant sources. The tails in these norms vanish uniformly on integration. On bounded source sets use continuity into both spaces and a finite partition of unity to pass the integral strongly. Hence the limiting field has the specified opening, sign and slope direction by (148.1). Local uniform convergence passes support on the zeros, distributional convergence gives the equation, and (133.4) or the compensated integral gives precisely $A$. This proof does not require convergence of first or second moments.

## 3. Existence, uniqueness and the evaluation order

For $A\succ0$, (135.3) gives $b=-2Ad$ where $d$ is the barycenter. At unit opening take the unique solution of Stage 135 with barycenter direction $-A^{-1}q/|A^{-1}q|$. For singular $A$ take $A_j=A+j^{-1}I$ and the same prescription with $A_j$. Compactness gives existence, without assuming the means stay bounded.

For uniqueness first match slopes on the same ray by scaling one solution to $u_L(z)=L^2 u(z/L)$, $\nu_L=(z\mapsto Lz)_\#\nu$. Its opening becomes $L^2$, its slope becomes $Lb$ and the far matrix is unchanged. For positive definite $A$ use uniqueness at the resulting fixed mean. For singular $A$ with $\Pi_{\ker A}b\ne0$ use Stage 147. When $A=0$, compare each solution separately to the very same rotated and rescaled explicit slit. If the projection is zero, Stage 145 forces rank one and the two unit-opening solutions of Stage 142. Their slopes have opposite signs by the dipole identity, so a given direction chooses just one. In every comparison of equal slopes giving identical solutions the openings coincide, hence the scaling between initially unit openings was one. Conversely for prescribed $b\ne0$ scale the unique normalized solution of direction $b/|b|$ by $|b|/|\nabla u(0)|$.

This proves uniqueness, so every subsequential limit in Section 2 is the same. Continuity and convergence of the entire positive-matrix approximation follow. For a convergent evaluation, at each $j$ use the exact barycenter $d_j=-A_j^{-1}q/2$. On a square containing it in the interior minimize the Stage 135 energy on successively finer nested grids with the three equality constraints (mass and two coordinates of the mean). First take the grid limit, then increase the square to the plane. Use (135.3)–(135.5) to reconstruct and normalize that solution. Finally send $j$ to infinity. The order matters because support may escape and the mean of the limit may fail to exist. This is an analytical construction by convergent limits with no preassigned contact set.

## 4. Explicit subfamilies and a check on the full zero-curvature case

For $A=0$ every normalized solution is exactly the rotated Stage 136 slit with pressure ray $e=-q$. The same holds after adding $z^TAz$ for rank one with $Aq=0$, because that polynomial is biharmonic, nonnegative, vanishes on the entire ray and does not change the slope at zero. In these cases the first zero and the full radial pressure law are
$$
l_0=\sqrt{6\pi},\qquad
T(R)=\begin{cases}
1 & 0\le R\le l_0,\\
\frac2\pi\arctan\sqrt{l_0/(R-l_0)} & R>l_0 .
\end{cases}
$$
The field is given by (U1)–(U2) of Stage 11 after dilation by $\sqrt{F_0}$ in the argument as in Stage 136. The slope magnitude is $l_0/(2\pi)$ from (145.1) and the tail, also by differentiation of (U1). In particular prescribing unit opening and $A=0$ leaves only the orientation free. For rank one with a nonzero component of the slope both along and across the flat axis, the continuation in Section 3 specifies the full solution.

The parameters $A,q$ are data for the local problem. This theorem does not by itself determine them for every global minimizing sequence. In particular the hard contact field, mass imbalance and mode selection at a given site enter the physical matching separately.
