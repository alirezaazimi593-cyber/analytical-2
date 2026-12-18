# 201 — Can a nonlinear Painlevé call supply the missing width dependence?

[Width data](66_LIOUVILLE_BARRIER.md) · [Mixed towers](69_SPECIAL_FUNCTIONS.md) · [Four switch inverse](199_FOUR_SWITCH_OBSTRUCTION.md)

## 1. Result and hypotheses

Let $z=\pi B/2$, $D=d/dz$, and $y=\eta_1$ of Stage 1. Work with complex differential germs with constants $\mathbb C$, closing fields algebraically between calls. In addition to the mixed steps of Stage 69, allow a finite number of steps of the following type in any order.

Over the current algebraically closed differential field K, adjoin algebraically independent coordinates $X=(X_1,\ldots,X_s)$ with $DX=F(X)$ polynomial over K. Assume **no irreducible nonconstant polynomial** $p\in K[X]$ divides $Dp$, where D also differentiates coefficients. The hypothesis is over the current field, not just the original rational field. Algebraically redundant calls can be omitted.

**Theorem.** Such a tower cannot contain y. In particular one may interleave arbitrary fixed first Painlevé transcendents and their derivatives at nonconstant arguments from earlier steps, on regular local branches. This is a statement about the width germ. The transfer to positive-stiffness switch **outputs** in Section 5 requires a separate specialization condition.

## 2. Descent for algebraic solutions of a linear system

Write $R=K[X]$, $L=K(X)$. If a finite column h algebraic over L satisfies $Dh=Ah$ with matrix A over R, then every entry is in R.

Here is a proof. At an irreducible polynomial p, differentiating any rational function with a pole of order m strictly increases its pole order to $m+1$. Indeed in the localization it is $p^{-m}u$ with u a unit, the localization is stable under D, and $Dp$ is a unit. Hence a rational vector solving a polynomial linear system has no pole: take an entry of largest pole order. It therefore belongs to R.

Take the finite separable field $E=L(h)$. Derivation commutes with all embeddings into the algebraic closure by uniqueness of extension. For every fixed j the entries of $h^{\otimes j}$ solve a linear system over R by the product rule. Taking field traces entry by entry yields a rational solution. Thus the traces of every power of each entry are polynomials. Newton identities through $[E:L]$ imply that each entry is integral over R. In particular $S=R[h]$ is a finite R-algebra, stable under D.

At any height-one prime $(p)$, $S_{(p)}$ is finite free over the discrete valuation ring $R_{(p)}$ by torsion freeness. For a column e of basis elements write $De=Me$ over this ring. The trace matrix $T_{ij}=\mathrm{Tr}_{E/L}(e_i e_j)$ has
$$
DT=MT+TM^{\mathsf T},\qquad D\det T=2\operatorname{tr}(M)\det T .
$$
Its determinant is nonzero by separability. A positive p-order would drop by one under D, impossible in this equation. Hence the determinant is a unit. By the [trace discriminant criterion](https://stacks.math.columbia.edu/tag/0BVH) this algebra is étale there. The normalization of R in E agrees with it over each such localization because finite étale extensions of a regular ring are normal. Normalization is finite for a polynomial ring in a finite extension. By [purity of the branch locus](https://stacks.math.columbia.edu/tag/0BMB) the normalization is étale everywhere. Affine space over an algebraically closed field of characteristic zero has no nontrivial connected finite étale cover ([étale fundamental group notes, p. 30](https://bpb-us-e1.wpmucdn.com/blogs.uoregon.edu/dist/3/16635/files/2023/06/Etale.pdf#page=30)). Thus $E=L$ and integrality gives the assertion.

## 3. Apply descent to the two plate exponentials

Consider the first step where y would enter. The algebraic initial case and the two earlier step types are excluded by Stages 66 and 69; those last-step arguments apply over the current field K. Suppose it is a new polynomial step. In the algebraic closure of L, Stage 66 supplies
$$
g_1=2z\sqrt{1-y},\quad g_2=2z\sqrt{1+y},\quad
DE_i/E_i=Dg_i,\qquad g_1^2+g_2^2=8z^2 .
$$
Use relative differentials over K, with the connection $\nabla(a\,db)=Da\,db+a\,d(Db)$. Each $\omega_i=dg_i-dE_i/E_i$ is horizontal by the logarithmic derivative identity. In the basis $dX_j$ its coefficient column solves $Dh=-(\partial F/\partial X)^{\mathsf T}h$. Section 2 puts these coefficients in R.

For every automorphism $\sigma$ of the algebraic closure over L it follows that
$$
d(\sigma g_i-g_i)=d\log(\sigma E_i/E_i).
$$
An exact differential equal to a logarithmic differential has primitive algebraic over the base. Indeed if the primitive were transcendental, include it in a transcendence basis, freeze the other basis elements over their algebraic closure and work on a complete smooth curve in a finite extension of the remaining one-variable field. A nonconstant primitive has a pole whose differential has order at least two, while a logarithmic differential has at most simple poles. Hence $\sigma g_i-g_i\in K$. Iterating the same automorphism through the finite orbit of $g_i$ forces the difference to vanish in characteristic zero. Thus $g_i\in L$.

In a finite extension containing $E_i$ take the norm down to L. For some positive integer m and $f\in L^\times$ this gives $m Dg_i=Df/f$. At each irreducible p the right side has at most a simple pole, whereas a pole of $g_i$ would produce at least a double pole. Consequently $g_1,g_2\in R$. The product
$$
(g_1+\mathrm i g_2)(g_1-\mathrm i g_2)=8z^2\in K^\times
$$
makes both factors units of the polynomial ring, hence elements of K. This puts y in K before the step, a contradiction.

## 4. A genuinely nonlinear example

For a nonconstant earlier argument $s\in K$ set $\partial=D/(Ds)$. Adjoining a branch of Painlevé I and its argument derivative gives
$$
\partial X_1=X_2,\qquad \partial X_2=6X_1^2+s .
$$
Use the precise differential-field dichotomy for Painlevé I in [Nagloo, Fact 4.3.2](https://etheses.whiterose.ac.uk/id/eprint/6813/1/Naglo_JCR_Mathematics_PhD_2014.pdf#page=53): over a differential field containing $\mathbb C(s)$ a solution is algebraic or generates a differential field of transcendence degree two. In the algebraic case the call adds nothing after algebraic closure. Otherwise the two coordinates are independent. If p divided $Dp$, the fraction field of $K[X_1,X_2]/(p)$ would carry the induced derivation $\partial$ and a solution pair of transcendence degree one. Its first coordinate cannot be algebraic over K, since then so would its derivative be. This contradicts the dichotomy. The new step therefore satisfies Section 1. A constant argument contributes constants on a defined branch.

## 5. Consequence for bolt switching

Suppose an explicit universal cutoff formula returns the four positive-intensity ratios of Stage 199 and admits regular substitution at zero intensity on a common width interval, with the resulting expressions in this enlarged tower. The four-sample inverse (199.1) uses only algebraic operations and a logarithm. It would put y in the enlarged tower, contradicting Section 3. Thus adding regular fixed Painlevé I calls to the regular mixed formula class of Stage 199 does not solve that problem.

There is **no** inference here about arbitrary singular intensity dependence, calls whose initial data vary outside the tower, all higher Painlevé equations, unrestricted nonlinear systems, or an implicit membership test. In particular the polynomial system of Stage 69 need not satisfy the no-invariant-divisor condition. The proof is an obstruction for a specified function class, not a finite evaluation of the general boundary.
