# 198 — A strict plate test with integer witnesses and no infinite digit comparisons

[Polynomial fields](196_SCALAR_CONTACT.md) · [Placement logic](197_SCALAR_SWITCH.md) · [Row independence](166_TWO_TO_MANY.md)

Here is a second construction of the same predicate $\mathsf B(P,z)$. It avoids encoding arbitrary real coefficient tuples. For a fixed number of bolts and hard mask it has a finite **existential integer** form with polynomial comparisons in the exact real input data, including at equality. Existence of a witness certifies strict failure of the target. Its absence is not generally certified by a finite search.

## 1. Repair the hard rows before rounding the input data

Use the Stage 196 field template. Permit arbitrary rational coefficients (nonnegative for the Bernstein gap). For each hard shear component select as many polynomial membrane columns as hard rows of that component. Use monomials in the first plate only, with a factor x for axial columns. Let H be their hard shear reading matrix, and h the vector of all hard shear readings of the provisional field. The columns have no bending part. Use the corrected field
$$
W_{\rm corr}=W_{\rm raw}-\sum_j V_j(H^{-1}h)_j,\qquad \det H\ne0. \tag{198.1}
$$
With no hard shear rows omit this step. Normal readings, geometric work and the gap cone are unchanged. The column coefficients after correction need not be rational.

Such columns exist by Stage 166 and polynomial density, since a proper linear image in the finite row space has a nonzero annihilator. At a strictly failing real polynomial trial fix any such columns. Approximate the raw coefficients by rationals within the same orthant. As h tends to zero, the correction tends to zero, so both strict tests persist. This proves that **some finite rational raw trial and finite monomial column list** suffice despite arbitrary real geometry and exact hard equalities. Conversely any passing trial is admissible.

## 2. Geometry enters only through strict polynomial signs

Let y collect the real normalized inputs, sites and z, with finite weights in the chosen mask. Include B, material fractions and patch dimensions. For a fixed rational witness all entries are rational functions of y by the monomial rules of Stage 196. No square root is needed. Denominators before inversion are nonzero on the physical domain. The remaining conditions are $\det H\ne0$, $G>0$, and $zG-A-\sum w_jL_j^2>0$. Express each as strict positivity of an integer polynomial by clearing denominators with their squares and using the squared determinant numerator for invertibility. Thus the passing region of each witness is relatively open even when the geometry is not rational. There are no polynomial equality requirements on the rounded hard readings because the correction was built into the formulas.

Represent y by $y_i=a_i/b_i$ only if the inputs really are rational. In the general case use integers $p_i$ and a common positive denominator q satisfying
$$
p_i<qy_i<p_i+2 .
$$
The resulting closed rational box has endpoints $p_i/q,(p_i+2)/q$. Certify strict polynomial positivity throughout this box by rational interval arithmetic on expanded powers or by interval multiplication with outward endpoints. Make the numerator and denominator polynomials first, then use interval arithmetic. Do not divide interval expressions through zero. Soundness is immediate by inclusion. Completeness follows because at a passing y all finitely many polynomial signs have positive margins and the interval widths of fixed polynomial expressions go to zero as the box shrinks. Arbitrarily small such boxes contain y strictly, including rational boundary values. This proves that $\mathsf B(P,z)$ is exactly membership in a computably enumerable union of rational open boxes relative to the fixed admissible mask. Feasibility, material assumptions and hard mask selection remain separate tests.

An individual certificate consists of the integer box, degree, rational coefficient arrays, selected monomials and the interval sign tests. Its arithmetic verification is finite. For real inputs only the displayed strict box comparisons involve the actual real numbers. No digit of an arbitrary trial field is queried.

## 3. A fixed existential normal form

For a prescribed count and mask enumerate all rational boxes and rational witnesses, accepting the tuples $(p^+,p^-,q)$ for which the checks in Section 2 pass for some witness, with $p=p^+-p^-$. This defines a computably enumerable relation on nonnegative integers. By the Davis–Putnam–Robinson–Matiyasevich theorem (see [Jones, Universal Diophantine equation](https://www.cambridge.org/core/journals/journal-of-symbolic-logic/article/abs/universal-diophantine-equation/113EBF3D928DFC6011C52BECAE81A087)), there is an integer polynomial D with a fixed finite tuple of auxiliary natural numbers u such that
$$
\boxed{\mathsf B(P,z)\ \Longleftrightarrow\
\exists p^+,p^-,q,u\in\mathbb N_0:\quad
q>0,\quad D(p^+,p^-,q,u)=0,\quad
p_i^+-p_i^-<qy_i<p_i^+-p_i^-+2\quad(\forall i).}
$$
The index i runs only over the fixed input dimension. For a finite maximum count take a finite disjunction over masks and counts. D depends on the verifier, not the actual geometry. This is an existence theorem for a compressed polynomial, not a printed coefficient list for D. Sections 1 and 2 give the verifier directly. Stage 197 gives an explicit fixed formula generator independent of this theorem.

The special function $\operatorname{rgamma}(-x)=1/\Gamma(-x)$, understood by entire extension, vanishes exactly at $x=0,1,2,\ldots$ on the real line ([DLMF §5.2](https://dlmf.nist.gov/5.2#i)). Thus every integer constraint in the box can equivalently be a real scalar reciprocal-gamma zero test. Substitution into (197.1) and (197.2) eliminates the contact projection and the digit predicates simultaneously. Hard conditions are imposed through a finite mask and (198.1), not by treating infinity as an arithmetic number.

## 4. Boundary of the result

The strict predicate has only existential integer witnesses at a specified field-test input. The switch formula also uses negation, comparisons across continuous layouts and the neighborhood predicate. An unbounded integer quantifier is not a finite loop. The reciprocal gamma zeros implement arithmetic indexing, not a new solution of the plate differential equation by gamma functions. There is no conclusion that the boundary can be evaluated with a bounded number of special-function calls or that this particular decision problem is undecidable.
