# 194 — A purely algebraic universal switch formula is impossible

[Free shape](01_ZERO_CONNECTORS.md) · [Similarity](178_SIMILARITY.md) · [Weak sections](189_WEAK_PHASES.md) · [Operator alternative](193_FINITE_OPERATOR_SWITCH.md)

## 1. Statement and scope

Even for one bolt in a positive-area **rectangular** center domain, the exact direct switch set between two position windows need not be semialgebraic in the physical inputs. Therefore no universal description by finitely many arithmetic operations, polynomial tests, algebraic roots and finite-dimensional real polynomial quantifiers exists. Constants may be arbitrary fixed real numbers. This includes piecewise algebraic expressions with finitely many pieces. It does **not** rule out transcendental special functions, unbounded case enumerations or the continuum operator of Stage 193.

We prove the assertion for actual positive spring intensities. Nonalgebraicity of a leading approximation by itself would not suffice.

## 2. An admissible slice

Use normalized dimensions and fix unequal sheets, B and material. Take a center rectangle
$$
[l,r]\times[y_0,y_1],\qquad 0<l<d<r<1/2,\qquad B/2<y_0<y_1<B .
$$
These are ordinary asymmetric setbacks. Take fixed $0<h_y<\min(y_0,B-y_1)$ and vary the axial patch half-width $h\in[h_0,h_1]\subset(0,\min(l,1-r))$ with $h_0<h_1$. Compare the compact left class $x\le d$ and right class $x\ge d$. They cover the entire admissible rectangle. Strict left victory means **all** global maximizers have $x<d$, and likewise for the right.

Use positive weights $(\alpha,\beta_X,\beta_Y)=(t q,t,t)$ with $t>0$ and q in a compact positive interval specified below. The transverse translation eliminates only the single transverse reading. Use the free normalized shape $\phi=\sin(\pi x)\Phi(y)$ of Stage 1 with $\Phi$ centered in the normalized rectangle. Define
$$
P(y)=\fint_{y-h_y}^{y+h_y}\Phi,\quad
D(h,y)=\tfrac12 r_m\pi\,\frac{\sin(\pi h)}{\pi h}P(y),\quad
m=q\Phi(y)^2\sin^2(\pi x)+D(h,y)^2\cos^2(\pi x),
$$
where $r_m$ is the thinner fraction. Write
$$
q_0(h)=D(h,y_1)^2/\Phi(y_1)^2.
$$
Choose $0<q_-<\min q_0\le\max q_0<q_+$. We will use uniform derivative estimates on this box. By Stage 1 both $\Phi$ and its derivative are strictly positive on the chosen ordinate interval. The derivative of P is positive there by evenness and strict increase away from the middle.

## 3. A regularity check for the actual plate

In fixed membrane gauges let $A$ be the free work, G geometric work, $\lambda_0$ the simple lowest free stress and V the oriented unit winner. Put $L=(g(s),S_X)$ for the two linear readings and $D_q=\operatorname{diag}(q,1)$. On the $G$-orthogonal complement of V let $R_z$ be the inverse of $A-zG$, restricted to that complement. In a fixed small closed interval around $\lambda_0$ this form is uniformly coercive there by the next distinct stress. Define $K_z=L R_z L^*$ on restricted tests and $b=LV$. The bilateral first eigenfield rescaled to free coefficient one satisfies
$$
W=V-t R_z L^*D_q u,\qquad
u=(I+t K_zD_q)^{-1}b,\qquad
z=\lambda_0+t b^T D_q u . \tag{194.1}
$$
Indeed the trial V and free lower bound place the first root in this interval for small t. The complement alone cannot realize it, and testing the eigen-equation against the complement and V gives the formulas. Inverses are bounded uniformly for small t. Signs of the axial slip may depend on the thinner sheet and disappear from m.

Here are details ensuring that derivatives and inactivity of the obstacle may be used. In bending, expand in the longitudinal sine basis of the end-zero space. The bending and G forms are diagonal by longitudinal frequency, including the mixed Hessian term. Removal of V affects only the first block. For longitudinal index j the complementary energy controls, up to uniform constants,
$$
j^4\|v\|_2^2+j^2\|v'\|_2^2+\|v''\|_2^2
$$
for each transverse coefficient v, by bending coercivity and the complementary spectral gap. The sine expansion is valid in the energy norm by odd extension through the end traces. The one-dimensional bound
$\|v\|_\infty^2\le C(\|v\|_2^2+\|v\|_2\|v'\|_2)$
and its version for $v'$ bound value and derivative in each unit block by $Cj^{-3/2}$ and $Cj^{-1/2}$. The axial patch slope is a difference of two edge averages of v divided by $2h$, with bounded sine factors. Thus both bending readings have block dual norms $O(j^{-3/2})$, and their first center derivatives have norms $O(j^{-1/2})$. Constants are uniform since $h\ge h_0$. A z derivative of the inverse inserts a bounded geometric form between two bounded inverses in the energy metric, so it preserves these orders.

Consequently the block terms of $K_z$ are $O(j^{-3})$ and their first site derivatives $O(j^{-2})$, also after one or two z derivatives. Each bending response column has uniformly summable first spatial derivatives by the same product bounds. The membrane part of the axial average is continuously differentiable in center in the dual of the gauged membrane space. Indeed moving a patch average pairs the translated indicator with a first weak derivative of the field. Translation continuity of the indicator in $L^2$ gives operator-norm continuity of this derivative by Korn's bound and integration along the translation. This proves the required uniform site and mixed z bounds without differentiating an arbitrary point reading on the full bending space.

The gap correction in (194.1) is therefore $O(t)$ in $C^1$ and zero at both ends. Since $\phi\ge c\min(x,1-x)$ on the plate, the oriented bilateral field is feasible throughout for all sufficiently small positive t, uniformly on the input box. Its eigenvalue is the actual unilateral minimum. The last scalar equation has derivative in z bounded away from zero after moving its right side to the left. Implicit differentiation, using the bounded inverse in (194.1), gives
$$
z=\lambda_0+t m+O(t^2)
$$
uniformly also after a first site derivative, a q derivative, or one of each. To see the order, $u-b=-t K_zD_q u$ and its listed total derivatives are $O(t)$ by the scalar equation and the uniform mixed bounds. There is no approximation of the switch set by silently dropping the remainder.

## 4. A genuine direct switch for every small positive intensity

The positive lower bound on $m_y$ forces every maximizer to have $y=y_1$. Along that edge
$$
z_{xq}=t\pi\Phi(y_1)^2\sin(2\pi x)+O(t^2)>0
$$
uniformly for small t. Thus $z(x_2,q)-z(x_1,q)$ increases strictly in q for $x_2>x_1$. Adding the two maximizing inequalities proves that **every** maximizer at a lower q lies at or to the left of every maximizer at a higher q. The dependence on t and h is suppressed in this paragraph.

A tie of the two class maxima means either d itself is a global maximizer or global maximizers straddle d. In the first case $z_x(d,q)=0$, possible at most once by $z_{xq}>0$. If any tie has a maximizer strictly right of d then all higher q are strict right victories. Likewise a maximizer strictly left precludes lower ties. Two distinct tied q would require d to be a maximizer at both, which is impossible. At $q_-$ the derivative $z_x$ is negative throughout and at $q_+$ it is positive throughout, by the choice of endpoints. Continuity of the two class maxima now gives exactly one tied value $q_c(t,h)$ with strict winners on opposite sides. This is a direct switch as defined in Stage 188, including a possible continuous passage of an optimum across the cut.

More precisely $z_x=t\pi\Phi(y_1)^2\sin(2\pi x)(q-q_0(h))+O(t^2)$. The sine is bounded below by a positive constant on the entire interval. Thus
$$
|q_c(t,h)-q_0(h)|\le C t . \tag{194.2}
$$
The tied graph is the direct boundary in the small positive t box by continuity and the strict sign change. The only extra points of its closure at $t=0$ have exactly $q=q_0(h)$, by uniformity and continuity.

## 5. Contradiction to a finite algebraic rule

If a universal real-algebraic direct switch rule existed, its restriction under $(\alpha,\beta_X,\beta_Y)=(tq,t,t)$ would be semialgebraic. By [Tarski–Seidenberg elimination](https://lall.stanford.edu/ee464/lectures/positivstellensatz.pdf), closure and taking the section at zero preserve semialgebraicity (closure has a real quantified ball test). Therefore the graph on the open h interval of
$$
q_0(h)=C_0\left(\frac{\sin(\pi h)}{\pi h}\right)^2,\qquad C_0>0
$$
would be semialgebraic. A graph of empty interior described by finitely many polynomial signs lies in the zero set of a nonzero polynomial: discard identically zero polynomials and take the product, since away from their zeros all signs are locally constant. Hence $P(h,q_0(h))=0$ on the interval. This real analytic identity extends along the entire positive real axis. Remove all factors of the second variable from P, which is allowed on the original interval where $q_0>0$. The remaining polynomial satisfies $P(h,0)\not\equiv0$ yet $P(j,0)=0$ at every positive integer j. This is impossible.

The proof uses the positive-stiffness switch graph, not a convention for winners at the zero-stiffness origin. Only the analytic identity is extended beyond the physical patch interval. The obstruction concerns a universal formula including footprint dimensions among the physical inputs. It does not exclude special fixed-geometry formulas or analytic representations in a larger function class.
