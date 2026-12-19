# 261 — A moving-mode lower bound without tracking the moving pressure support

[Earlier moving growth test](237_MOVING_GROWTH.md) · [Junction cost](259_JUNCTION_COST.md) · [Modulation](262_MODE_FAMILIES.md)

## 1. One fixed array, a moving nearest mode

Let $U_i\to U$ strongly in the compact set E of normalized rigid winners at a fixed array. Write $Q=A-HG$. Assume bounded reactions $r_i$ and supports $\Lambda_i=Q(U_i,\cdot)+r_i\cdot R\ge0$ on K, converging in dual norm to the corresponding support at U. It suffices that $r_i\to r(U)$. Let $W_i=U_i+h_i Z_i\in K$, $G[W_i]=1$, $h_i\downarrow0$, $Z_i\rightharpoonup Z$. We allow $RZ_i\to z$ with nonzero entries. Consider
$$
 E_i=\frac{Q[W_i]+2r_i\cdot RW_i}{h_i^2}
 = Q[Z_i]+2\Lambda_i(W_i)/h_i^2 .
$$
Along a subsequence realizing a finite liminf, $G(U,Z)=0$, $RZ=z$, $\Lambda_U(Z)=0$. On compact interior neighborhoods the limiting gap variation vanishes on the pressure support of U. Indeed local positive measures converge weakly on compactly supported continuous tests by distributional convergence and uniform bounds from a positive cutoff. Their integrals of $|g_{Z_i}|$ against any such nonnegative cutoff of size at most one tend to zero. On the pressure support of $U_i$ the gap variation is nonnegative, and the localized integral is bounded by $\Lambda_i(W_i)/h_i$ by splitting the test as in Stage 258. Uniform gap convergence proves the assertion. This argument makes no assertion about tangents to the moving support.

## 2. Interior transport and regularity from stationarity

Use any smooth vector field V compactly supported in the interior overlap away from the finite centers and all footprint boundaries. Put $T_h=I+hV$ and let $S_h$ transport both deflections by $T_h^{-1}$ and leave membranes unchanged. It preserves K and **every** reading exactly. For slip this follows because the change of deflection has compact support off the patch boundaries and its integrated gradient on each patch vanishes. The transported form $Q_h=Q[S_h\,\cdot]$ has derivatives of all orders in bilinear form norm by the material change of variables. Denote the first two by $Q'_V,Q''_{VV}$.

For every normalized rigid winner Y we have $Q'_V[Y]=0$ by two-sided hard feasibility. Moreover
$$
 Q[S_h Y-Y]=Q_h[Y]-2\Lambda_Y(S_h Y)\le Q_h[Y]=O(h^2)
$$
uniformly on E. The same holds by hard first variation if only the inequality on hard fields is used. Since $G[S_hY-Y]=O(h^2)$ by the $H^2$ bound and $R(S_hY-Y)=0$, coercivity gives $\|S_h Y-Y\|_X=O(|h|)$. Its distributional derivative $L_VY=(-V\cdot\nabla w_1,-V\cdot\nabla w_2,0,0)$ in bending-first order therefore lies in X. Choosing V constant on smaller balls yields local $H^3$ regularity there for the deflections, uniformly for the rigid modes. For each fixed Y this also implies strong differentiability of $S_hY$ in X by smooth approximation on the transport support. The argument avoids assuming any uniform fourth derivative across a moving contact boundary.

## 3. Exact comparison

For each i, since $\Lambda_i(S_{h_i} W_i)\ge0$,
$$
 E_i\ \ge\
 \frac{Q[W_i]-Q_{h_i}[W_i]}{h_i^2}
 +Q\left[\frac{S_{h_i}W_i-U_i}{h_i}\right].
$$
The second argument is bounded by Section 2 and converges weakly to $Z+L_VU$. This follows by distributional differentiation using strong convergence of $U_i$ and boundedness of the difference quotient from $H^2$ to $H^1$ on the bending components. For the first term $Q'_V[U_i]=0$ exactly. Weak lower semicontinuity with compact G gives the general bound
$$
 \boxed{\liminf E_i\ge
 \sup_V\{Q[Z+L_V U]-2Q'_V(U,Z)-\tfrac12Q''_{VV}[U]\}.} \tag{261.1}
$$
This test uses the fixed limit state. It is valid without a smooth pressure decomposition. With $V=0$ it includes $Q[Z]$. The supremum is a quadratic optimization over interior vector fields, with the linear part involving Z. A dense collection in the smooth compact support topology suffices.

## 4. Recovering the line cost at the limit alone

Suppose U satisfies Stage 259 and the pressed arcs meet the footprint boundaries in a set of zero arclength. For (261.1) choose V supported on compact tubes about regular subarcs avoiding the pins, vertices, D and the boundaries. In the following formulas put $w=V\cdot\nu$ on the arcs. For smooth local Z,
$$
 Q'_V(U,Z)=Q(L_VU,Z)+\Lambda_U(L_V Z)
 =Q(L_VU,Z)-\int \rho w\,\partial_\nu g_Z\,ds
$$
when $g_Z=0$ on the curve. For general Z first differentiate on smooth approximants and use the full integral $-\int\rho V\cdot\nabla g_Z$, continuous by the local trace theorem. Its tangential part vanishes by the zero trace of $g_Z$. Also
$$
 \tfrac12 Q''_{VV}[U]=Q[L_VU]+\int \rho\kappa w^2\,ds .
$$
Indeed expand $Q[S_h U]$ around U. The quadratic difference uses strong differentiability. The linear part is twice the pressure work of the transported gap, whose value on the reference curve is $h^2\kappa w^2/2+o(h^2)$ uniformly by the opening expansion. No physical second derivative of the moving field in X is needed.

After cancellation the quantity on the right of (261.1) for these transports becomes
$$
 Q[Z]+\int \rho(2w\partial_\nu g_Z-\kappa w^2)\,ds .
$$
Arbitrary smooth normal velocities on compact subarcs are allowed. Approximation and exhaustion prove
$$
 \boxed{\liminf E_i\ge Q[Z]+B[Z].} \tag{261.2}
$$
In particular this recovers the full cost even if the approaching pressure curves move and the moving geometry has no prescribed convergence rate. If the limit pressure is more general, (261.1) still holds. No equality with the full second-order obstacle cost on arbitrary singular sets is inferred.
