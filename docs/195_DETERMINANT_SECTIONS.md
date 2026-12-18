# 195 — Explicit finite matrix sections when the bilateral mode is admissible

[All-contact test](193_FINITE_OPERATOR_SWITCH.md) · [Positive-intensity slice](194_ALGEBRAIC_OBSTRUCTION.md)

This section gives finite formulas in linear Green response entries. It does not assert that those entries are algebraic in geometry. Use a fixed layout of k bolts. Take the free work A and geometric work G on membrane gauges. Form a linear observation vector L of point gaps, axial patch slips and transverse patch slips projected off the common constant vector in reading space. Use an orthonormal basis for this last $(k-1)$-dimensional subspace. The total row count is $3k-1$ for identical hardware, with diagonal weight matrix D. For arbitrary independent transverse weights one can instead eliminate the common translation by (178.3) and diagonalize the resulting nonnegative matrix. Hard rows can be imposed as linear restrictions of the base space before its spectral decomposition.

Let $\lambda_0$ be the first bilateral base stress, E a G-orthonormal column basis of its entire first eigenspace of dimension m, and $\lambda_+$ the next distinct stress. Assume a nontrivial base bending space. For $\lambda_0\le z<\lambda_+$ set
$$
R_z=(A-zG)^{-1}_{E^{\perp_G}},\quad
K_z=L R_z L^*,\quad B=LE,\quad
S(z)=(\lambda_0-z)I_m+B^T D(I+K_zD)^{-1}B .
$$
All remaining row weights are finite and nonnegative. The middle matrix equals $D^{1/2}(I+D^{1/2}K_zD^{1/2})^{-1}D^{1/2}$, including zero rows.

**Exact test.** The bilateral stress is at least z if and only if $S(z)\succeq0$. Indeed for each first-space coordinate c minimize the target form on $Ec+h$ over the complement. The unique minimizing h is
$$
h=-R_z L^*D(I+K_zD)^{-1}Bc.
$$
Substitution gives $c^T S(z)c$, and deviations add a strictly positive complementary quadratic form. This proves the test. If S is positive semidefinite and singular and some nonzero null vector reconstructs a gap of one sign everywhere, orient it to be nonnegative. Then the true unilateral first stress equals z. If no such null vector exists the true minimum is strictly higher by attainment. Thus singularity alone is not a switch certificate.

For two competing sites or arrays with such admissible modes at the same z, impose the two matrix tests and the **global** condition that no feasible layout has first stress greater than z. The latter is $\forall P\ \exists |u|=1:\ z b(P,z,u)\ge1$ from (193.1). Include the opposite-side dominance test (193.3) for a direct exchange. The matrix test does not cover arbitrary pressures or all higher spectral intervals.

## A stiffness formula for one independently varied row

This formula assumes the remaining work is exactly $s l^2$ with l and the base independent of s. For one variable physical transverse weight after translation elimination use the effective coefficient and inverse in [Stage 211](211_SATURATION_PROFILE.md). With other finite transverse weights of total B positive the coefficient of the difference from their weighted mean is $sB/(s+B)$.

Absorb all other rows into the base A and restrict the hard equalities first. With one remaining reading l, scalar stiffness s and a simple new base winner V, put $b=lV$, $a=lR_zl^*$ and $\Delta=z-\lambda_0>0$. The scalar condition is
$$
\boxed{s=\Delta/(b^2-\Delta a)}
$$
when the denominator is positive. For a zero denominator with $b\ne0$ the target is reached only in the hard bilateral limit within this spectral interval, since minimizing on the complement at fixed first coordinate enforces $l h=-b c$ at cost $b^2 c^2/a$. A negative denominator precludes a finite bilateral crossing there. The unilateral sign test remains necessary for identifying equality by this branch.

## One bolt with two finite channels

For an unequal free pair and one bolt write $K_z=\left(\begin{smallmatrix}a&h\\h&d\end{smallmatrix}\right)$, $B=(u,v)^T$, $D=\operatorname{diag}(\alpha,\beta_X)$. Here h denotes a compliance entry, not a footprint length. At an admissible crossing,
$$
\boxed{\alpha=
\frac{\Delta(1+d\beta_X)-\beta_X v^2}
{u^2+\beta_X(d u^2-2h u v+a v^2)-\Delta[a+\beta_X(ad-h^2)]}.}
$$
Use this only for nonzero denominator and nonnegative quotient. If the denominator vanishes, the undivided equality holds for all finite normal weights when the numerator also vanishes, and for none otherwise. The sign condition is checked for each weight. This follows by multiplying the scalar S equation by the positive determinant of $I+K_zD$. Stage 194 supplies a nonempty domain where admissibility is automatic.
