# 243 — Row changes, symmetry, pitch regularity and relocation

[Full tuple recovery](242_COORDINATE_FORMULA.md) · [Design parameters](188_TRANSITION_SETS.md) · [Two-site application](245_TWO_SITE_SWITCH.md)

## 1. Minimum number of parallel rows, including free orientation

A row means centers in a closed strip of **total** width w, with $w=0$ for exact collinearity. Specify the set D of allowed unit normals, compact and nonempty. Longitudinal rows use one transverse normal. Without prescribing direction every pair is collinear, so a two-bolt row transition must name the orientation. For n positive and $1\le j\le n$ put
$$
 b_j(P)=\min_{\nu\in D,\ \pi}
 \max_{I\in\pi}\ \max_{a,b\in I}|\nu\cdot(s_a-s_b)| ,
$$
where $\pi$ runs over partitions into at most j nonempty blocks. Then $b_j\le w$ is equivalent to coverage by at most j such strips. Necessity follows by assigning each point to one covering strip and sufficiency by centering each strip at the midpoint of its extreme projections. The minimum is attained, and $|b_j(P)-b_j(Q)|\le2\max_i|s_i-s_i'|$ by moving the same partition. For fixed normal, sorting projections and greedily covering from the smallest uncovered projection through w above it gives the minimum count. Moving the first strip's left edge to that projection cannot lose any still-needed point. Induct on the remainder.

For D the full unit circle this minimum needs only a finite list of angles for each P. For a fixed partition take the finite vectors d consisting of both signs of all within-block differences, including zero. Minimize $\max_d d\cdot\nu$ on the circle. At a tie between distinct active vectors $\nu$ is perpendicular to their difference. At a unique active nonzero vector a stationary normal is parallel to it. Include both signs in both lists and any one normal for all-zero data. These cases exhaust the minimum since zero can be uniquely active only if all vectors vanish. A finite union of closed angle intervals adds their endpoints and filters the list. The union over partitions is finite even though the strip locations and angles were continuous.

## 2. Which patterns are possible or forced?

For a compact nonempty X, its optimum M and O of Stage 242, define
$$
 m_O(q)=-\lim_{a\to\infty}\mathcal L_X(-a(M-V)-q),\qquad
 M_O(q)=-m_O(-q).
$$
These are the least and greatest q on O. Use one fixed positive count, or first restrict to the selected counts. Then
$$
 j_{\min}=\min\{j:m_O(b_j)\le w\},\qquad
 j_{\max}=\min\{j:M_O(b_j)\le w\}.
$$
They are respectively the fewest and the largest numbers of strips needed by globally optimal arrays. They coincide exactly when the row count is forced. For variable counts extend by $b_j=0$ at $j\ge n$ and handle zero bolts separately. At a target use the replacement in Stage 242 Section 3. In particular the first width at which some optimum fits j rows is $m_O(b_j)$, whereas the width for **every** optimum is $M_O(b_j)$. Both include equality. Evaluating the tests at variable stiffness gives the full sets of parameter values for each case, without assuming a single monotone transition.

For a physical symmetry group of the geometry, load, supports and hardware law, take the maximum over group elements of the minimum matching distance from a decorated array to its transformed copy. Use a compact group acting continuously and include package labels, stiffness transformation and any component permutations. Denote the resulting continuous defect by q. A symmetric optimum exists exactly when $m_O(q)=0$. Symmetry is forced exactly when $M_O(q)=0$. If $m_O(q)>0$, every optimizer breaks that symmetry and group images give further optimizers. This conclusion requires actual invariance. A geometric reflection interchanging unlike membrane supports need not be a symmetry.

For equal hardware define a uniform longitudinal train by requiring a common transverse coordinate and equal consecutive sorted axial spacings. Its distance function vanishes on this closed class (use the whole ambient train class, then require the design itself to be feasible). Use the same min and max tests. For any prescribed pitch simply replace the spacings by that pitch. For parallel regular rows use a finite union over label partitions and within-row orders with the required equalities. This distinguishes the existence of a regular optimum from the optimality of every regular array. For a particular array use (242.1).

## 3. The least movement on adding bolts

For two feasible counts $n<m$ and their compact position optimum sets $O_n,O_m$, define
$$
 d(P,Q)=\min_{\iota:\{1,\ldots,n\}\hookrightarrow\{1,\ldots,m\}}
              \max_i |s_i-q_{\iota(i)}|.
$$
Use positions alone when stiffness can be reassigned. Include additional matching coordinates when hardware is frozen. For all compatible labels the minimum over the finite list is continuous. If labels rule out every injection, report incompatibility on that component. The least possible relocation from an optimal initial design is
$$
 d_-=\min_{P\in O_n,Q\in O_m}d(P,Q).
$$
Apply the preceding scalar formula on the product with loss $(M_n-V_n)+(M_m-V_m)$. A specified P can be retained exactly when $d(P,O_m)=\min_{Q\in O_m}d(P,Q)=0$. Every initially optimal choice can be retained in some m-optimum exactly when $d_+=\max_{P\in O_n}d(P,O_m)=0$. The inner minimum is continuous in P by the uniform distance bound of matching, so both limits are legitimate. A positive $d_-$ forces movement even with perfect foresight. The case $d_-=0<d_+$ quantifies a tie where the initial choice matters. Multiple installation stages require the same positions to be used across all transitions. Minimize the largest consecutive displacement over the product of all optimum sets, with sequential injections. The zero test avoids incorrectly combining pairwise witnesses with incompatible middle layouts.

## 4. An interval certificate in a stiffness parameter

For a fixed compact nonempty subclass C and continuous stress let $D=M_X-M_C\ge0$. If hardware varies along a finite path with common stress Lipschitz bound K in its parameter, then $D(s)>0$ excludes C for $|s'-s|<D(s)/(2K)$, with constant paths understood separately. One bound K is the sum of the individual stiffness Lipschitz constants times uniform bounds on squared readings from Stage 241. For a countable dense list of parameter samples the union of such open intervals equals the strict exclusion set, by continuity. The complement includes every tie. This applies to row caps, symmetry and regularity classes. An empty subclass is excluded by geometry. It does not label a tangency as an exchange of strict winners.
