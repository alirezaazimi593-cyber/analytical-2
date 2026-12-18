# Stage 181 — Measuring finite cooperation through mode switches

[Cooperation](180_COOPERATION.md) · [Decision map](183_DESIGN_MAP.md)

## 1. Four stress readings and a sharp bound

Fix a feasible layout and two physical upgrade patterns as in Stage 180. Here $F(x,y)$ is normalized stress. It is concave as a minimum of affine functions of nonnegative intensities. It is locally Lipschitz even at the axes: bounded-energy representatives have bounded readings and any initially free transverse constant can be restricted to a common bounded interval by the weighted mean argument of Stage 175. Optimizing site first can destroy concavity.

On the open positive quadrant form $M=D^2(-F)$ in distributions. This is a positive semidefinite matrix of locally finite measures. Each directional second difference of a convex function is nonnegative, so the second derivative in any direction is a positive distribution and hence a measure. Polarization gives the off-diagonal entry. For $R=(a,b)\times(c,d)$ in that quadrant let
$$
\begin{aligned}
L_x&=\int_c^d [F_x^+(a,y)-F_x^-(b,y)]\,dy,\\
L_y&=\int_a^b [F_y^+(x,c)-F_y^-(x,d)]\,dx,\\
I_R&=F(b,d)-F(a,d)-F(b,c)+F(a,c).
\end{aligned}
$$
The superscripts are right and left derivatives, computable by extreme modal works as in Stage 175. Then
$$
\boxed{M(R)=\begin{pmatrix}L_x&-I_R\\-I_R&L_y\end{pmatrix},
\qquad |I_R|\le\sqrt{L_x L_y}.} \tag{181.1}
$$
If one package has no loss of marginal return through its own sweep on almost every parallel slice, the interaction is zero.

For the diagonal entries integrate the one-dimensional second derivative measures along slices using Fubini on smooth tests. Open endpoints give exactly the indicated inward derivatives. For the mixed entry, approximate each open interval indicator by a continuous piecewise linear tent rising from zero to one over a width $\delta$ inside the interval and falling symmetrically at the opposite end. Testing the distribution with their product gives the signed combination of four corner averages of $-F$. Piecewise linear tests here follow by smoothing for fixed $\delta$; the mixed test derivative is the product of the first derivatives. Dominated convergence for the finite measure and continuity of $F$ prove the formula. If $a=0$ or $c=0$, exhaust from within using positive lower endpoints. The diagonal masses stay bounded by Lipschitz continuity, and the mixed variation is at most half the trace measure by positivity. This proves the same formula by one-sided limits. Taking $a=c=0$ gives exactly $\mathcal C(b,d)$ of Stage 180.

The constant one is sharp if two independent increments are applied to the same normal row. Then $F(x,y)=f(x+y)$, $M$ has all entries equal and a rectangle with a nonzero drop exists by the strict tangent result of Stage 180. This sharpness statement allows coincident increments on one existing bolt.

## 2. Distinguishing smooth changes from switches

Where $F$ is twice continuously differentiable the local interaction density is $F_{xy}$. Suppose locally $F=\min(F_1,F_2)$ for smooth branches with transverse crossing, $h=F_1-F_2$, $\nabla h\ne0$ on $h=0$. In addition to ordinary integrals on the two open sides the interaction has the term
$$
\boxed{-\int_{R\cap\{h=0\}}\frac{h_x h_y}{|\nabla h|}\,d\mathcal H^1.} \tag{181.2}
$$
Indeed $F=F_2+\min(h,0)$, so the gradient is $\nabla F_2+\mathbf1_{h<0}\nabla h$. Integration by parts across the smooth boundary gives the displayed singular contribution. Opposite differences in the two branch sensitivities contribute positively, equal signs negatively. Four corner stresses include this term automatically. Integrating only classical derivatives inside regions of constant mode can miss the entire interaction. No smooth-branch hypothesis is needed for (181.1).

## 3. Mixed Monge–Ampère measures and the price of a switch

Use the Aleksandrov Monge–Ampère measure $\mathrm{MA}(v)$ of $v=-F$ in the two intensity coordinates. Its mass on a Borel set is the area swept by its subgradients. With the normalization
$$
2\mathrm{MA}(v,q)=\mathrm{MA}(v+q)-\mathrm{MA}(v)-\mathrm{MA}(q)
$$
put $q_\pm(x,y)=(x\pm y)^2/2$. Then
$$
\boxed{I_R=\mathrm{MA}(v,q_+)(R)-\mathrm{MA}(v,q_-)(R).} \tag{181.3}
$$
For smooth convex $v$ the determinant expansion gives $2\mathrm{MA}(v,q_\pm)=v_{xx}+v_{yy}\mp2v_{xy}$ in densities. Approximate $v$ by convolution on compact interior neighborhoods. Local uniform convergence gives weak convergence of the Aleksandrov measures and of the distributional Hessians, hence equality as measures, before evaluating on $R$. The mixed expression uses the polarization framework of [Colesanti, Ludwig and Mussnig, The Hadwiger theorem on convex functions III](https://arxiv.org/abs/2111.05648). For localization extend from a smaller compact convex neighborhood by the supremum of its bounded supporting planes, preserving the function on the interior. The measure identities there are local. The two nonnegative measures need not be ordered.

For the **unmixed** measure at an interior point $z=(x,y)$ let
$$
D_z=\operatorname{conv}\{(b_P(W),b_Q(W)):W\text{ wins at }z\}.
$$
Then
$$
\boxed{ \mathrm{MA}(-F)(\{z\})=\operatorname{area}(D_z).} \tag{181.4}
$$
Each active vector supports the concave stress from above and the directional derivative is the minimum of its dot products over active vectors by compactness. Separation excludes any supergradient outside the closed convex hull. Thus $\partial(-F)(z)=-D_z$. For every linear price vector $p\in D_z$, $z$ maximizes $F(w)-p\cdot w$ over the quadrant; conversely any such price lies in $D_z$. For an interior price of a full-dimensional $D_z$, a ball of supporting prices gives strict linear decrease away from $z$, hence uniqueness. This is a region of prices with the same optimal investment. Two distinct sensitivity vectors alone yield zero area even if their switch contributes a nonzero line term in (181.2).

Compute the area by intersecting half-planes $u\cdot p\ge F'(z;u)$ in a nested dense list of unit directions starting with both signs of the coordinate axes. The bounded polygons decrease to $D_z$ by continuity in direction. Their areas converge by continuity from above. Each derivative is an ordered limit of continuum stress differences. The four-corner formula needs neither this reconstruction nor contact differentiation.
