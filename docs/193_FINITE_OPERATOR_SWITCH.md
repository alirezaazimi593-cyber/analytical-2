# 193 — A fixed-size operator formula for placement switches

[Scaling](178_SIMILARITY.md) · [Cell inequality](33_CRITICAL_FIELD_COORDINATES.md) · [Placement labels](192_LAYOUT_LABELS.md) · [Algebraic obstruction](194_ALGEBRAIC_OBSTRUCTION.md)

The formulas below use no degree sequence, mesh refinement, series or penalty limit. They use a **continuum metric projection** as an operation. This is a finite expression in operators with finite-dimensional outer tests. It is not a finite scalar evaluation of the projection from geometry. Stage 194 explains why a purely real-algebraic replacement of all operations is impossible.

## 1. One common size for all counts, sites and stiffnesses at a given geometry

Use $(\xi,\eta)\in(0,1)\times(0,B)$ and the normalized model (178.2). For each $1\le k\le n$ the admissible centers obey
$$
e_L\le x_j\le1-e_R,\quad e_B\le y_j\le B-e_T,\quad
(x_i-x_j)^2+(y_i-y_j)^2\ge p^2 .
$$
All lengths here are divided by L and the center margins exceed the corresponding patch half-sizes. Exclude empty counts. Let $A_P$ be the full quadratic work, with $P$ including sites and stiffnesses. Use fixed membrane gauges, eliminating the scalar relative translation by (178.3). If hard transverse rows occur, require their unshifted readings to coincide and subtract that common reading from the finite rows. Other hard readings vanish. Work on the closed linear space of these hard conditions and let K denote its closed convex cone with $W_1-W_2\ge0$ throughout. Thus $A_P$ is coercive and includes the normal and both shear channels. Write $G=G_*$ and $D_i=r_i^3/[12(1-\nu^2)]$.

There is a count-independent upper test. Set both deflections equal to $w=\xi^2(1-\xi)$ and take $U_1=-r_2\nabla w/2$, $U_2=r_1\nabla w/2$ before gauges. The axial traces vanish at zero, and all openings and slips vanish. The bending and membrane coefficient is
$$
(r_1^3+r_2^3)/12+r_1r_2/4=1/12 .
$$
Since $\int_0^1(w'')^2=4$ and $\int_0^1(w')^2=2/15$, every first stress is at most $U=5/[2(1-\nu^2)]$. This upper test need not be optimal.

Set $K_0=\max_i r_i/D_i$ and choose
$$
m_x=\max(2,\lceil\sqrt{2UK_0/[9(1-\nu^2)]}\rceil),\qquad
m_y=\max(1,\lceil B\sqrt{2UK_0/[18(1-\nu)]}\rceil).
$$
Take exactly $m_x m_y$ equal rectangles. Define $CW$ by the $d=2m_xm_y$ entries $\sqrt{r_i|Q|}\operatorname{avg}_Q W_{i,\xi}$ for cells Q. The rectangular Poincaré estimate (AA1) of Stage 33 uses only free bending and gives
$$
0\le R=G-|C|^2\le A_P/(2U).
$$
The cells give an exact split, not a replacement of the fields by cell means. The entire remainder R stays in the following operator.

## 2. A single scalar sign test

For $0<z\le U$ set $M=A_P-zR$. It satisfies $M\ge A_P/2$. In the M inner product define
$$
\boxed{
b(P,z,u)=\left\|\Pi_K^M(M^{-1}C^*u)\right\|_M^2,\qquad
F(P,z)=z\max_{|u|=1} b(P,z,u)-1 .
} \tag{193.1}
$$
The inverse denotes the Riesz solution on the hard linear space. Equivalently the projected field Y satisfies $Y\in K$, $M(Y,V)\ge u\cdot CV$ for all $V\in K$, and $M[Y]=u\cdot CY$. These simultaneous conditions have a unique solution by coercivity and convexity. They retain the whole plate obstacle. No direction of the normal reaction, contact boundary or eigenmode is supplied as data.

By [Moreau's polar decomposition](https://arxiv.org/abs/1810.04206), maximizing $u\cdot CW$ over $W\in K$, $M[W]\le1$ gives $\sqrt{b}$. Indeed the polar component pairs nonpositively with K and the normalized projection attains equality when nonzero. Otherwise take zero. Maximizing next over u gives
$$
F(P,z)+1=z\max_{W\in K,\ M[W]\le1}|CW|^2 .
$$
The maximum is attained by weak compactness. Since $A_P-zG=M-z|C|^2$, the signs $-,0,+$ of F correspond respectively to $\lambda(P)>z$, $=z$, $<z$. For equality, a maximizing field with $z|CW|^2=1$ has positive geometric work and saturates the unit M constraint. Conversely a critical ray at equality realizes the maximum by scaling. The sign test also covers repeated modes. On the compact sphere the projected response is Lipschitz in u because the metric projection is nonexpansive. No assumption about differentiability in P is needed.

## 3. Eliminate the eigenstress from the competition

For a nonempty compact class C write
$$
\mathcal A_C(z):\ \exists P\in C,\ \forall |u|=1,\quad z b(P,z,u)\le1 .
$$
This means the class can reach z. For two nonempty compact classes define
$$
\boxed{
W(C>D):\ \exists\,0<z\le U,\quad
\mathcal A_C(z)\ \land\
[\forall Q\in D,\ \exists |v|=1:\ z b(Q,z,v)>1].
} \tag{193.2}
$$
This means strict global superiority over D. Necessity follows by choosing the higher attained class value and sufficiency by attainment on D. For a single feasible class against an empty one declare victory, and for an empty candidate declare failure. For more than two labels D is the union of all other alternatives. Counts form a finite disjunction. For a given P, membership in the global optimizer set is simply the negation of $W(X>\{P\})$ with X the full design universe. For a compact subclass C, participation is $C\ne\varnothing$ and the negation of $W(X>C)$. Thus no root search for an unknown optimized stress appears in the logical formula.

For any parameter slice S of interest let $E_C$ be the strict winning region of C on S, using (193.2). Use compactified stiffness coordinates $q_i=w_i/(1+w_i)$ with hard value one. Geometry and the fixed finite list of stiffness masks enter through Stage 187. Define the ordinary Euclidean distance to a set, capped at one with empty distance one. The exact direct transition equation on S is
$$
\boxed{\operatorname{dist}_1(\theta,E_C)^2+
       \operatorname{dist}_1(\theta,E_D)^2=0.} \tag{193.3}
$$
Equivalently there is **no** positive-radius relative ball around the query missing either strict region. This is one finite quantified predicate using (193.2), with no assumption that a tie exchanges the winner. On bounded geometry blocks take a common cell size from the upper bounds on $B,U,K_0,(1-\nu)^{-1}$ for all nearby parameters. Local blocks suffice for boundary tests on the full admissible domain.

For separated open layout windows use $W(X>X\setminus O)$ for all winners in O. For precise active constraints use the optimizer membership predicate directly: require existence of a winning P satisfying equality on every listed margin and strict positivity on all remaining margins. Call that region H. Replace the two sets in (193.3) by H and its relative complement for the active-pattern boundary. This also detects continuous movement into a pitch or edge constraint. No infinite chain of slack labels is required in this operator formulation. A fixed-site label alone generally does not define an open winning region when optima move continuously.

## 4. What is and is not finite

At one geometry all directions in (193.1) have the same explicit finite dimension for all layouts and all hardware intensities. Formulas (193.2)–(193.3) use only finite-dimensional quantifiers **if** the scalar projection response b is admitted as a primitive. A sphere quantifier is not a finite list of sphere samples. Evaluating the primitive still requires a continuum convex plate solution. In particular this does not convert the practical hierarchy of Stages 190–192 into a finite arithmetic solver. Nor is the operator an established scalar special function. The distinction is essential to the scope of the result.
