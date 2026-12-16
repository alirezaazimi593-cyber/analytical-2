# Stage 31 — Two-sided algebraic stress certificates and a contact test

[Geometry and stiffnesses](26_GENERAL_ONE_BOLT.md) · [Admissible upper families](24_ONE_BOLT_SERIES.md) · [Four-row calculator](../verification/cells31.py)

## 1. Scope and output

Take any fully overlapping rectangular pair of the project, in physical coordinates $0<X<L$, $0<Y<b$. Here the bolt $(x,y)$ is measured from the **lower** transverse edge (add $b/2$ to the previous centred transverse coordinate). The interior rectangular patch has half-sizes $h_x,h_y>0$. Use $t_i>0$, $D_i=Et_i^3/[12(1-\nu^2)]$, $0<\nu<1/2$, the prescribed common axial stress, simple transverse ends, free longitudinal edges, and the Stage 4 in-plane convention. No thickness ordering, spectral gap, weak spring, large width or contact topology is assumed.

Section 3 gives a finite lower and upper stress bound using no unknown plate eigenvalues, roots, membrane compliance, displacement fields or Green kernels. Sections 4–6 show how to close the gap between bounds using a sequence of finite polynomial calculations. Section 7 applies the same method to determine whether an interior point must be open on every critical ray. The sequence is not a finite expression for the exact stress or site.

## 2. Local energy and explicit observation kernels

Use twice the stored energy. For each plate introduce six independent square-integrable variables, initially dropping compatibility:

$$f=w_{XX},\quad g=w_{XY},\quad j=w_{YY},\qquad
e=u_X,\quad m=v_Y,\quad r=u_Y+v_X.$$

The elastic work $\mathcal E$ sums the integrals of

$$D_i[f^2+2\nu f j+j^2+2(1-\nu)g^2]
+\frac{Et_i}{1-\nu^2}[e^2+2\nu em+m^2+(1-\nu)r^2/2].$$

This is a positive local norm even on the relaxed fields. For scalar kernels $A,B$ acting only on $f,g,e$ respectively, the needed diagonal entries of the inverse work matrix are $1/[D_i(1-\nu^2)]$, $1/[2D_i(1-\nu)]$ and $1/(Et_i)$. This follows by inverting the two coupled blocks, without fixing the unused variables.

Define

$$
P_X(\xi)=\mathbf1_{\xi<X}-(1-\xi/L),\quad
H_X(\xi)=(X-\xi)_+-X(1-\xi/L),\quad
K_X(\xi)=\mathbf1_{\xi<X}-X/L,\quad
J_Y(\eta)=\mathbf1_{\eta<Y}-(1-\eta/b).
$$

For compatible fields the following are exact:

$$
p(X,Y)=w_X(X,Y)=\int_0^L P_X(\xi) f(\xi,Y)\,d\xi,\qquad
w(X,Y)=\int_0^L H_X(\xi) f(\xi,Y)\,d\xi,
$$
$$
w(X,Y)=\int_\Omega [H_X(\xi)f(\xi,\eta)/b+
K_X(\xi)J_Y(\eta)g(\xi,\eta)]\,d\xi d\eta.\tag{A31.1}
$$

The first line uses the end traces and holds almost everywhere. The second uses the transverse mean plus the integral of $w_Y$, with $w_Y(X,\eta)=\int K_X g$ since the transverse derivative has zero trace at both ends. This version acts continuously on the relaxed $L^2$ variables, including evaluation at a point, and will be used for every gap test.

The normal row is $N=w_1(x,y)-w_2(x,y)$ using A31.1. The physical axial slip row is

$$S=\overline{u_1-u_2}+\tfrac12\overline{t_1p_1+t_2p_2},\qquad u_i(X,Y)=\int_0^X e_i(\xi,Y)\,d\xi.$$

Use $T_y(\eta)=\mathbf1_{|\eta-y|<h_y}/(2h_y)$ and

$$V_x=(H_{x+h_x}-H_{x-h_x})/(2h_x),\qquad
A_x(\xi)=\min(1,\max(0,(x+h_x-\xi)/(2h_x))).$$

The axial row on plate $i$ has $f$-kernel $t_i V_xT_y/2$ and $e$-kernel $(-1)^{i+1} A_x T_y$. The physical transverse row includes the average relative transverse displacement and the averaged transverse slope terms. A rigid relative transverse translation cancels it for this sole connector, also for hard transverse shear. It does not change $S$ or elastic work. Thus total work is

$$\mathcal A=\mathcal E+nN^2+kS^2,\qquad n=k_n,\quad k=k_{sX}.$$

A hard row is constrained to zero and omitted from the penalties. Here $k$ is the **physical** shear stiffness; using a condensed coefficient again would count membrane flexibility twice.

## 3. Closed four-row formula for arbitrary data

Take the rows $(m_1^*,m_2^*,N,S)$, where $m_i^*=b^{-1}\int_0^b w_i(L/2,Y)\,dY$ has $f$-kernel $H_{L/2}/b$ on plate $i$. Form the $4\times4$ Gram matrix $M$ by integrating products of the row kernels against the inverse local work matrix in Section 2. This only uses piecewise affine one-dimensional factors. On any interval $[a,b']$ an exact rule for two affine factors $u,v$ is

$$
\int_a^{b'}uv=\frac{b'-a}{4}
[(u_1+u_2)(v_1+v_2)+3(u_2-u_1)(v_2-v_1)],
$$

with values at the one-third and two-thirds points. Split at every breakpoint. The rule follows by expanding about the midpoint and avoids endpoint conventions at jumps.

Apply successively to the normal and shear rows $j$ of stiffness $s$ the update

$$M\ \leftarrow\ M-\frac{M_{:j}M_{j:}}{M_{jj}+1/s}.\tag{A31.2}$$

Skip zero stiffness, take $1/s=0$ at hard stiffness, and omit a redundant hard row if its current diagonal vanishes. This is completion of a positive square or exact orthogonal restriction at a hard row. The mixed entry before these operations is

$$M_{NS}=\frac{\int_0^L H_x V_x}{2b(1-\nu^2)}
\left(\frac{t_1}{D_1}-\frac{t_2}{D_2}\right).$$

It vanishes at equal thickness or midpoint, but must generally be retained. Use $M_{11},M_{12},M_{22}$ from the updated leading block and set

$$
T=t_1+t_2,\quad d=t_1M_{11}+t_2M_{22},\quad
v=(t_1 M_{11}-t_2 M_{22})^2+4t_1t_2M_{12}^2,
$$
$$
\eta=\max_i\frac{t_i}{D_i}
\max\left(\frac{L^2}{4(1-\nu^2)},\frac{b^2}{2(1-\nu)}\right),\quad
k_a=\left(\frac1k+\frac{x^2}{ELb}\left(\frac1{t_1}+\frac1{t_2}\right)\right)^{-1}.
$$

With $k_a=0$ at zero shear, the full unilateral critical stress obeys

$$
\boxed{
\frac1{\eta/9+(2b/L)(d+\sqrt v)}
\le\lambda(x,y)\le
\frac{4Lb(D_1+D_2)+k_a[T(L-2x)/2]^2}{TbL^3/3}.
}\tag{A31.3}
$$

**Lower proof.** Project $p_i$ onto the constants on the left and right half-rectangles. Their means are $\pm 2m_i^*/L$ by the end traces. Their contribution to the geometric work $\mathcal G=\sum_i t_i\int p_i^2$ is $(4b/L)\sum_i t_i(m_i^*)^2$. The orthogonal remainder obeys the rectangle mean-zero bound

$$
\|p-\bar p\|^2\le(\Delta X^2\|p_X\|^2+\Delta Y^2\|p_Y\|^2)/\pi^2
$$

on each cell, by the cosine expansion. Here and below $\Delta X^2$ denotes the squared side length. For actual fields $p_X=f,p_Y=g$, and the bending density controls $D_i[(1-\nu^2)f^2+2(1-\nu)g^2]$. Thus the remainder is at most $\eta\mathcal A/\pi^2$. The maximum projected work divided by $\mathcal A$ on the larger independent-variable space is exactly $(2b/L)(d+\sqrt v)$ by the two eigenvalues of the weighted Gram block. Discarding all contact inequalities here can only increase that maximum. Use $\pi^2>9$ for a rational safety margin. We used the derivative inequality only on true fields.

**Upper proof.** Choose $w_1=w_2=X(L-X)$. The gap is zero, so every normal stiffness is respected. Use $u_i=c_i X,v_i=-\nu c_iY+$ constant and cancel transverse slip. Membrane work is $\sum_i Et_iLb\,c_i^2$. Minimizing this and $k[x(c_1-c_2)+T(L-2x)/2]^2$ gives the compliance $x^2(1/t_1+1/t_2)/(ELb)$. This supplies the stated $k_a$. At hard shear take the limit, equivalently impose zero slip in the two-variable minimization. Direct integration of geometric and bending work gives the remaining factors of A31.3.

## 4. Restoring compatibility without any plate eigenfunctions

For each plate use the following distributional equalities on the open rectangle. Define $I f(X,Y)=\int_0^X f(\xi,Y)d\xi$, $p$ as in Section 2, and $u=Ie$. Impose

$$p_Y=g,\qquad (Ig)_Y=j,\qquad m_X=r_Y-u_{YY}.\tag{A31.4}$$

For bending, $w=Ip$ vanishes at both ends by the zero longitudinal mean of $p$. Then $w_X=p,w_Y=Ig$ and the three Hessian entries are exactly the prescribed fields. A31.1 agrees with this representative. Conversely a compatible displacement satisfies both identities.

For the membrane, $v_X=r-u_Y$, $v_Y=m$ formally require the last equality. The following density argument suffices for the variational problem and avoids requiring pointwise membrane derivatives of independent strains. Extend $u$ oddly across $X=0$, $e,m$ evenly and $r$ oddly. The equation continues distributionally across the hinge: after reflection the test on the positive half is a difference vanishing at $X=0$. Cut it off on $0<X<\epsilon$; the sole longitudinal derivative of the cutoff multiplies an $O(X)$ test, so the resulting integral tends to zero by local integrability. No transverse boundary extension is needed. Contract arguments by a common factor $s<1$ about the hinge midpoint, scaling the composed $u$ by $1/s$ and leaving the composed strains unscaled. This preserves $u_X=e$ and the last identity on a neighborhood of the closed rectangle. Mollify with an even kernel sufficiently close to the identity, preserving oddness and $u(0,Y)=0$. The smoothed vector $(r-u_Y,m)$ has zero curl and is the gradient of a smooth $v$. The strains converge in $L^2$ by dilation and smoothing, and $u=Ie$ converges in $L^2$. If hard axial shear requires correction, add a multiple of $X$ to one axial displacement; the divisor is $x>0$ and the correction tends to zero. A transverse translation restores the transverse condition. Thus imposing A31.4 recovers the exact infimum, including hard ties. The gap does not depend on these membrane approximations.

Test A31.4 against tensor polynomials times $[X(L-X)Y(b-Y)]^2$, ordered by degree. Integration by parts puts every derivative on the test and every longitudinal integral on its adjoint kernel. All resulting row kernels are polynomial. The vanishing factor and its first derivatives prevent boundary terms. Every smooth compactly supported test can be divided by the factor and approximated with its first two derivatives by polynomials, then multiplied back. The polynomial tests therefore exhaust the distributional equalities.

## 5. Convergent finite lower certificates

At level $j$ keep the first $j$ compatibility tests for each identity, a nested finite set of nonnegative point gaps with dense union using A31.1, the actual bolt terms, and the same hard equalities as above. Project each $p_i$ onto cell constants on a dyadic rectangular partition (alternate equal longitudinal and transverse splits) with maximum side lengths $h_X,h_Y\to0$. Include one extra family of **linear** compatibility rows. For every transverse split at any level up to the current level, on each parent $C=[a_1,a_2]\times[c,d]$ impose
$$
\int_C p\,\partial_Y \psi(Y)=-\int_C g\,\psi(Y),
\qquad \psi(Y)=\min(Y-c,d-Y).
$$
These are necessary for real fields and use piecewise polynomial kernels. The longitudinal counterparts already hold because $p_X=f$. Let $B_j$ be the maximum projected geometric work over relaxed fields with $\mathcal A\le1$. Define

$$
\epsilon_j=\frac19\max_i(t_i/D_i)
\max\{h_X^2/(1-\nu^2),h_Y^2/[2(1-\nu)]\}.
$$

Then the reciprocal of $B_j+\epsilon_j$ is a lower stress bound. Take the running maximum of these bounds for monotonicity.

**Finite evaluation.** Every observation, equality, gap and projected average is a bounded row in the local energy norm. Project onto their finite Riesz span: dropping its orthogonal complement fixes every row and only lowers work. Integrate the row Gram matrix using piecewise polynomial integrals. Remove dependent columns by rank tests. In these coordinates the problem uses a positive energy matrix, a positive semidefinite projected work matrix, homogeneous equalities and linear inequalities. A finite test for $B_j\le b_0$ is nonnegativity of $b_0\mathcal A-\mathcal G_j$ on this cone. Intersect with each coordinate orthant, then normalize nonzero vectors by the sum of absolute coordinates, which is linear on the orthant. The section is a compact polytope. Enumerate faces and solve tangential stationarity of the quadratic on each affine hull, a linear system. Check feasibility in the face. On a singular stationary affine family the value is constant since the gradient annihilates all tangent directions; a feasible representative suffices. Include vertices and ignore empty sections. Every negative minimum is detected on the face containing it in relative interior. Bisection with rational thresholds gives arbitrarily fine one-sided bounds using rational operations for rational inputs. Equivalently enumerate generalized eigenvalues on the homogeneous faces and check their eigenspaces for a feasible nonzero vector. These arbitrary-degree roots are not generally radical expressions.

**Convergence proof.** A sequence of maximizing relaxed fields is bounded in the product $L^2$ space. Extract a weak subsequence. Every fixed equality and sampled inequality passes to the limit, and continuity of the A31.1 point kernels in $L^2$ gives the full gap cone. The fine projected slopes converge strongly along this subsequence. In detail let $P_l$ denote averaging on partition $l$. A transverse half-cell difference is the integral of $p\,\psi'$ above. By the extra row and Cauchy–Schwarz, its square divided by parent area is at most $(d-c)^2\int_C g^2/12$. The left side is precisely the squared norm of the new Haar detail on that parent. Longitudinal splits have the same bound using $f$. Since consecutive details are orthogonal and squared lengths decrease geometrically every two splits, the tail $\|(P_j-P_l)p\|_2$ tends uniformly to zero as $l\to\infty$ for all $j\ge l$ on the respective relaxed unit balls. For fixed $l$ the averages converge by weak convergence. The limit's own cell averages converge to its slope in $L^2$. This proves the claimed strong convergence. Weak lower semicontinuity gives limiting work at most one. Section 4 then gives $\limsup B_j\le1/\lambda$, and the cell error bound gives the reverse limiting inequality. This argument uses the split rows; compactness would not follow merely from bounded $f$.

## 6. Optimal location and stress

Apply the lower construction at dyadic site grid points and take their largest lower bound. Keep old points and improve their levels. Every fixed grid point eventually has arbitrarily accurate lower values. Site continuity and grid density give convergence to the global optimum without assuming uniform convergence of the lower hierarchy. Use Stage 24 R1 on the whole rectangle for descending upper bounds. Thus for any positive stress tolerance the two bounds eventually certify the optimum to that tolerance. In this statement exact inputs and exact arithmetic or enclosing arithmetic are understood. The proof gives no useful universal cost bound.

Discard any closed site box whose R1 upper bound is strictly below the current global lower value. For nested recovery use all dyadic boxes, revisiting each at increasing precision. Every site strictly below optimum has a neighborhood eventually excluded by continuity; use the adjacent boxes too at grid boundaries. No optimum is lost. No finite tie-breaking rule is assumed. The midpoint trial of Section 3 is common to both plates and can be evaluated at any site; it need not be optimal.

## 7. A zero-gap diagnostic that retains mode ties

Let $\lambda_z$ be the same constrained infimum with **one additional test equality** $g(z)=0$ at the query point, with no added work or physical connector. Then

$$
\boxed{\lambda_z>\lambda\quad\Longleftrightarrow\quad
g(z)>0\text{ on every nonzero critical field}.}\tag{A31.5}
$$

The subset infimum is attained by compactness, since a common field remains feasible and point evaluation is continuous. Equality means exactly that some critical field has zero gap there. The lower hierarchy simply appends the query row. Hence a strict lower bound for $\lambda_z$ exceeding an admissible upper bound for $\lambda$ proves opening in **every** mode. Conversely if all modes open there, a strict certificate eventually appears. This remains true at a hard pin, where querying the pin itself always gives equality. For upper sequences with distinct prescribed zeros, the Stage 5 cutoff proof uses disjoint disks and the product of the squared-distance factors. Repeated points are imposed once.

This detects the union of contact sets over all critical rays by its complement. It does not conflate zero gap with positive pressure, and does not decide equality after a fixed finite number of steps. A ray-specific reconstruction remains available in Stage 27.

## 8. Reproduction and limits

Run **python verification/cells31.py** with assertions enabled. The provided calculator implements **Section 3 only**. Pass rational inputs to **certificate** in the order $L,b,E,\nu,t_1,t_2,x,y,h_x,h_y,n,k$. Use None for a hard spring. It returns $r,s,U,M_{NS}$ with lower stress $1/(r+\sqrt{s})$ and upper stress $U$. The 243 exact rational comparisons check ordering of the bounds, shear monotonicity of the lower bound, transverse reflection and the normal/shear cross term on the tested family. These are consistency checks, not independent continuum solutions. The refining hierarchy is a mathematical construction. Its full face enumeration has not been implemented here. Neither a finite closed optimal site nor a finite evaluation of the general free boundary is claimed.
