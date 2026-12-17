# Stage 85 — Tame convex cones, neutral fields and failure of a universal inverse coefficient from abstract hypotheses

[Earlier cluster obstruction](62_CLUSTER_OBSTRUCTION.md) · [Curvature tests](59_INVERSE_CLUSTER.md) · [Polar prices](81_POLAR_OBSTRUCTION.md) · [Plate-specific results](83_EQUAL_PLATE_INVERSE.md)

## 1. Why a definable cone is not sufficient for the proposed inverse coefficient

This is an abstract convex-cone obstruction, not a counterexample realized by the rectangular plates. It shows that even semialgebraic structure, finite hard reactions, an actual feasible neutral subspace and vanishing square-root deficit do not imply a finite inverse coefficient. It also shows that uniqueness of a finite inverse coefficient does not imply the coefficient is the squared maximal hard force. For mathematical context, see [No-Gap Second-Order Conditions via a Directional Curvature Functional](https://doi.org/10.1137/17M1140418) and [No-Gap Second-Order Conditions under n-Polyhedric Constraints and Finitely Many Nonlinear Constraints](https://journalofconvexanalysis.com/articles/jca27037/). No theorem on abstract curvature is assumed to apply automatically to the plate obstacle.

Fix f>0 and rational beta in (2/3,1]. In coordinates (x,y,t,a,z), use the closed cone defined for x>0 by
$$0\le a\le x,\quad 0\le t\le x,\quad |y|\le x,\quad
t\ge y^2/(2x)+y^4/x^3-x^{1-\beta}a^\beta,$$
with arbitrary z. At x=0 set y=t=a=0, z arbitrary. This is convex: the last function is the perspective of the convex function (u,v)->u²/2+u⁴-v^beta on v>=0, and the remaining conditions are linear. The x=0 extension is precisely the closure by the bounded ratios. Rational positive powers and these inequalities give a semialgebraic set (eliminate positive auxiliary roots, or directly use quantifier elimination).

Set G=x²+y²+t²+a²+z², Q=2xt-y²-2f xa, H=4+2f and choose any 0<k<1. The bare work A_b=HG+Q-kt² is positive definite by 2|uv|<=u²+v²; add the rank-one shear kt² and the normal penalty na². Effective shear k is realizable by an abstract scalar compliance one and physical stiffness k/(1-k). This construction models the abstract cone and quadratic work only, not the physical plate equations.

On a=0, Q>=2y⁴/x² for x>0 and zero requires y=t=0. The normalized hard critical set is
$$E=\{(x,0,0,0,z):x\ge0,\ x²+z²=1\}.$$
Its two feasible pure z directions are bilateral neutral modes. For V in E,
$$Q(V,W)=x_V(t_W-f a_W),\quad F_N(V)=f x_V,$$
since t_W>=0 and one can choose x_W=1,y_W=t_W=0,a_W>0. Thus the hard force is continuous, finite everywhere and F_*=f. Let lambda_n be the minimum quotient with finite normal penalty. Attainment is immediate on the compact normalized cone.

## 2. An exact anomalous exponent

For G-unit feasible W,
$$-Q[W]\le2x^{2-\beta}a^\beta+2f xa\le2a^\beta+2f a.$$
The deficit H-lambda_n is the maximum of -Q-na² on these trials. For beta<1 put p=beta/(2-beta). Rescale a=n^(-1/(2-beta))b. The normalized upper objective multiplied by n^p is
$$2 b^\beta-b^2+2f n^{(\beta-1)/(2-\beta)} b.$$
Its maximizers stay bounded since the negative quadratic dominates uniformly at large b. The limit maximum is (2-beta)beta^p, attained at b=beta^(1/(2-beta)). For a matching trial take x=1,z=t=0, a=(beta/n)^(1/(2-beta)) and y²=(sqrt(1+16a^beta)-1)/4. Then y²/2+y⁴=a^beta, all constraints hold for sufficiently large n, y²~2a^beta and G->1. Substitution proves
$$\boxed{H-\lambda_n\sim (2-\beta)\beta^{\beta/(2-\beta)}
 n^{-\beta/(2-\beta)}\quad(2/3<\beta<1).}\tag{85.1}$$
In particular beta=4/5 gives the explicit coefficient (6/5)(4/5)^(2/3) and exponent 2/3. Thus sqrt(n)(H-lambda_n)->0 but n(H-lambda_n)->infinity, although every hard supporting force is finite and there are feasible neutral modes.

For beta=1 the upper objective is 2(f+1)a-na², with maximum (f+1)²/n. Use the same trial with a=(f+1)/n, y²/2+y⁴=a to prove
$$\boxed{\lim_n n(H-\lambda_n)=(f+1)^2>F_*^2.}\tag{85.2}$$
Both examples are semialgebraic and have an actual rank-one shear term. They are distinct from the oscillating nonsemialgebraic example in Stage 62. The latter obstructs even uniqueness in arbitrary cones; the present examples show that tameness alone cannot imply the expected finite inverse exponent or coefficient. In a semialgebraic finite-dimensional setting the value itself is semialgebraic by quantifier elimination and thus has an extended one-sided limit after rescaling, but that limit need not be finite or given by hard forces.

## 3. Implication for the research objective

There is no physical counterexample here and no assertion that the plate problem has the anomalous law. In particular a separate plate-specific exclusion of these mechanisms is required before asserting unconditional inverse uniqueness with coefficient F_*². The examples cannot be repaired by invoking general convexity, continuity of hard reaction, or finite-dimensional definability alone. The unknown structural step at unequal thickness and degenerate continuous contact remains open.
