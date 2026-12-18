# 200 — A finite all-count section without an integer search

[Model](178_SIMILARITY.md) · [Free modes](01_ZERO_CONNECTORS.md) · [Packing](187_DIMENSIONLESS_ATLAS.md)

## 1. Which layouts can be discarded exactly?

Use identical bolts and the basic closed setback and pitch rules. Let $F_k$ be the nonempty feasible family of k centers and $\lambda_0$ the unbolted stress. This section computes exactly when a layout gives **zero gain**, and when a whole family is tied at the free stress. It also gives exact optimal sets when there is at most one unlabelled positive-gain layout. It does not order two distinct positive-gain competitors.

Take $x=\xi$ and $y=\eta-B/2$ in normalized coordinates. Set the flags $N=[\alpha>0]$, $X=[\beta_X>0]$, $Y=[\beta_Y>0]$, counting infinity as positive. For a layout define the two predicates
$$
M(P):\ \forall j,\ x_j=1/2,\qquad
T(P):\ \forall i,j,\ \sin(\pi x_i)D(y_i)=\sin(\pi x_j)D(y_j),
$$
where $D(y)=[\Phi(y+h_y)-\Phi(y-h_y)]/(2h_y)$ and $\Phi$ is the centered positive free shape. Put
$$
Z(P)=(\neg X\lor M(P))\land(\neg Y\lor T(P)).
$$
Then for any positive thicknesses and any finite or hard intensities,
$$
\boxed{
\lambda(P)=\lambda_0\quad\Longleftrightarrow\quad
\begin{cases}
\neg N\ \lor\ Z(P),&r_1=r_2,\\
\neg N\ \land\ Z(P),&r_1\ne r_2 .
\end{cases}} \tag{200.1}
$$

Proof. Every spring work is nonnegative. Attainment at the base stress requires a free winner satisfying every active row with zero reading. Conversely such a winner proves equality, even for hard constraints. For unequal plates the oriented free mode opens at every center, so an active normal row precludes equality. Its averaged axial slope is a nonzero constant times $\cos(\pi x_j)$ times a strictly positive transverse average. Its transverse readings are a common nonzero multiple of $\sin(\pi x_j)D(y_j)$, up to a single freely chosen shift. This gives exactly Z. For equal plates the free amplitudes $(a_1,a_2)$ share one shape with $a_1\ge a_2$. With no normal stiffness choose opposite amplitudes so the entire bending slip vanishes. With any normal stiffness the two amplitudes must coincide and be nonzero, giving Z again. No positive membrane strain can occur at the free stress. The permitted free membrane motions after the axial trace have only constant transverse components.

## 2. Purely finite geometric decisions

The following cases require neither the free width root nor a stress calculation.

* If $X$ holds and $Y$ does not, Z is exactly M.
* If both hold and $k=1$, Z is M. For $k\ge2$ it is impossible: M forces all centers onto one transverse line, and T then forces identical ordinates because D is strictly increasing. Indeed each positive cosine-hyperbolic term in $\Phi$ contributes a positive multiple of a hyperbolic sine to D. Positive pitch excludes coincidence.
* If neither holds, Z is automatic. With transverse shear alone it is automatic for a single bolt. For several bolts at common x, T is equivalent to equality of ordinates. For a common y it holds exactly when $y=0$ or all abscissas have the same distance from midlength. A pair of ordinates of strictly opposite signs precludes T. In the remaining transverse-only Z tests for general layouts, (200.1) still involves the width shape; no claim of a root-free evaluation is made there.

In particular for all three stiffnesses strictly positive the following table is exact even when some are hard.

| Thickness and count | Layouts at zero gain |
|---|---|
| Unequal, any positive count | None |
| Equal, one bolt | Precisely the midlength sites |
| Equal, two or more bolts | None |

The entries are independent of the positive stiffness magnitudes. A change in gain from zero to positive is distinct from an exchange between two positive optima.

## 3. Exact winner labels and their geometric boundaries where this suffices

In the purely geometric cases write $Z_0(P)$ for the right side of (200.1) after the substitutions above. Let $F$ be one count or a finite disjoint union of allowed counts through n. With $F\ne\varnothing$ define
$$
E=\{P\in F:\neg Z_0(P)\}.
$$
If E is empty then every feasible layout is optimal. Otherwise no $Z_0$ layout is optimal. If E consists of one orbit under identical-bolt permutations and actual geometric symmetries of the model, that orbit is the full optimizer set. These assertions follow from attainment and strict gain, without evaluating a single positive stress. In a permutation-only test, use the finite disjunction over all permutations at the same count. Reflection about midwidth is available for symmetric transverse rules and data. Do not assume longitudinal reflection with the asymmetric axial support.

For fixed n and polynomial geometry rules, emptiness of E and its one-orbit test are real polynomial decisions:
$$
\neg\exists P\in E,\qquad
(\exists P\in E)\land
\neg\exists P,Q\in E:\ Q\notin{\rm Orbit}(P).
$$
They terminate by real quantifier elimination over exact algebraic input or symbolically with real inputs as parameters. On any slice where these alternatives exhaust the feasible designs the optimal labels are thus semialgebraic, and so are their boundaries by the real ball test. For arbitrary n the operations grow with n, with no trial-degree search. Outside these alternatives the test can still discard exactly the zero-gain sites.

For example let the permitted rectangle have positive sides w,h and take $k=2$, $p=\sqrt{w^2+h^2}$. The only admissible unlabelled layouts are the two diagonals, by equality in the coordinate difference bounds. If the transverse setbacks are symmetric, midwidth reflection interchanges them. Hence both are optimal for every stiffness and thickness ratio, even when neither is at zero gain. For the basic segment case with length w and $p=w/(k-1)$, $k\ge2$, summing the ordered gaps forces the unique equally spaced layout at that count. These are exact boundary faces of the design family. No inference about the adjacent interior optima is required or implied.
