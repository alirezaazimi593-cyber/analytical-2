# 286 — Certified near-optimal layouts on 1000 by 500 mm plates

[Persian results](286_FA.md) · [Interval evaluation](../verification/example_286.py) · [Array model](166_TWO_TO_MANY.md) · [Exact optimizer sets](283_BLOCK_LIMITS.md)

## Data and decision

Take the full overlap $0<X<1000$, $0<Y<500$ mm, thicknesses 2 and 3 mm in that order, $E=200000$ MPa and $\nu=0.30$. Use the Stage 166 end traces, common longitudinal compressive stress, free sides and frictionless unilateral gap. Measure all coordinates from the lower left. Use a centered 20 by 20 mm square slip patch and a point normal reading. The assumed spring stiffnesses per fastener in N/mm are $k_N=1000$, $k_X=k_Y=100$. Prescribe center clearance 30 mm from every boundary and pitch at least 60 mm. These choices define a mathematical example. They are neither code detailing limits nor measured fastener properties. The linear bifurcation loads do not predict joint failure or design resistance.

Let $P_N$ denote the listed layout, $\Lambda_N$ the supremum of first buckling stress over **all** admissible N-point layouts, including asymmetric ones. Each row gives $L_N<\lambda(P_N)\le\Lambda_N<U_N$ in MPa. The final column bounds $100(1-\lambda(P_N)/\Lambda_N)$ from above.

| N | Points (X,Y) mm | $L_N$ | $U_N$ | Shortfall below |
|---|---|---:|---:|---:|
| 1 | (500,250) | 1.1672 | 1.176005 | 0.75% |
| 2 | (500,115), (500,385) | 1.1714 | 1.176595 | 0.45% |
| 3 | (300,125), (700,125), (500,375) | 1.1734 | 1.177184 | 0.33% |
| 4 | (350,100), (350,400), (650,100), (650,400) | 1.1744 | 1.177773 | 0.29% |

The total axial load in kN is 2.5 times the stress in MPa. The unconnected value is about 0.671666 MPa. The central single fastener exceeds 99% of the best stress across all four counts because $1.1672>0.99(1.177773)$. Thus **one is exactly the least count for this 99% target**, even if zero is allowed. The target is relative to the best of one through four at the assumed shear stiffness. It does not refer to a continuously bonded sheet. The intervals overlap, so they do not prove an ordering of the actual four stresses. No listed coordinate is asserted to be an exact maximizer.

## Upper bound for every position

Write $q=\pi/1000$, $D=E/[12(1-\nu^2)]$ and $D_t=Dt^3$. Take the first free scalar mode $\phi=\sin(qX)\Phi(q(Y-250))$ from [Stage 1](01_ZERO_CONNECTORS.md), normalizing $\Phi(\pi/4)=1$. Denote its minimum by $m_0=\Phi(0)$ and maximum absolute dimensionless derivative by $m_1=\Phi'(\pi/4)$. Both facts follow from the positive cosh coefficients. Its thin sheet stress is $\sigma_0=4Dq^2\eta^2$. The positive free first mode on the thin sheet alone realizes the disconnected minimum.

Take $w_1=w_2=\phi$ and zero membranes. All normal springs and the gap cost vanish. Both slip readings come from the patch mean of $2.5\nabla\phi$. Each squared gradient mean is bounded in total by $q^2(1+m_1^2)$. The geometric denominator is at least $5q^2(1000)(250)m_0^2$. Thus

$$
\Lambda_N\le \frac74\sigma_0+
\frac{100(2.5)^2 N(1+m_1^2)}{5(1000)(250)m_0^2}.
$$

The first term follows from $(2^3+3^3)/(2+3)=7$. This trial allows arbitrary normal stiffness, including infinity. Transverse translation could further lower the trial work. For one bolt minimization eliminates the transverse slip exactly. For several it eliminates only a common shift.

## Lower bound using a single weighted opening

At $s=L_N$ drop shear work and membrane variables and relax the gap sign. Each change can only reduce the minimum. Use the weight vectors in row order

$$
f=(1),\quad (1/2,1/2),\quad (0.285,0.285,0.430),\quad (1/4,1/4,1/4,1/4).
$$

They are comparison weights, not measured physical forces. Put $l(w)=\sum f_j(w_1-w_2)(P_j)$. Cauchy–Schwarz bounds the normal work below by $k_N l(w)^2/\|f\|^2$. Write Q for the free bending work minus s times geometric work.

Q has precisely one negative direction and no kernel. Indeed in longitudinal harmonic m with $k=mq$, completion of the bending square gives the lower terms

$$
D_t\int\{(W''-\nu k^2W)^2+2(1-\nu)k^2(W')^2+
[(1-\nu^2)k^4-sk^2/(Dt^2)]W^2\}\,dY
$$

apart from the common sine integral. These are positive for the thick plate and $m\ge2$ on the thin plate. For the thin first harmonic impose zero transverse mean. Poincaré adds $2(1-\nu)q^2(\pi/500)^2$ to the last coefficient, making it positive. This is just one linear restriction. The free first mode supplies a negative direction, proving the assertion by the codimension bound.

Consequently a sufficient strict test is

$$
l Q^{-1}l^*+\|f\|^2/k_N<0 .
$$

Indeed $v=Q^{-1}l^*$ is then negative for Q, so its Q-orthogonal complement $\ker l$ is positive. The added square makes the v direction strictly positive as well. Compactness of geometric work gives the strict stress bound.

## Exact series and truncation certificate

For each t and m let $z=kY$, $w=500k$, $e=\sqrt{s/(Dt^2)}/k$, $a=\sqrt{1-e}$, $b=\sqrt{1+e}$, $p_j=f_j\sin(kX_j)$. Apply the kernel

$$
G(z)=\frac{\exp(-a|z|)/a-\exp(-b|z|)/b}{4e}
$$

to the sources at $kY_j$. Its third derivative has unit jump. Add four homogeneous functions $\exp(r(z-u))$ with $(r,u)=(a,w),(b,w),(-a,0),(-b,0)$ to impose $W''-\nu W=W'''-(2-\nu)W'=0$ at both ends. Imaginary a is allowed by continuation. Uniqueness gives a real result. The contribution to the tested compliance is

$$
\frac{2}{1000D_t k^3}\sum_j p_j W(kY_j).
$$

Sum over both sheets and all m. The two gap signs disappear upon squaring. Even m vanish by reflection of the weighted layouts about $X=500$. Only the lower certificate uses this symmetry. Candidate coordinates were selected by comparing simple symmetric layouts with this analytical compliance and rounding the coordinates and weights. The validity of the proof does not depend on the search.

For $m>65$ the dimensionless energy controls $0.9\int W^2+1.4\int(W')^2$ by the completed square. On a unit subinterval extending to either side available at the observation point, the fundamental theorem and Cauchy–Schwarz give $|W(z)|^2\le2\int(W^2+(W')^2)$. The squared dual norm of the summed load is therefore at most 2.3 since $\sum|p_j|\le1$. Including all omitted harmonics, the compliance tail is bounded above by

$$
\frac{2(1/8+1/27)}{1000D q^3}\frac{2.3}{2(65)^2}
<0.000155332\ {\mathrm{mm/N}}.
$$

Run the linked script with mpmath 1.3.0. It brackets the free mode by interval determinant signs, solves the four boundary equations with interval arithmetic, and includes the tail. The finite signed sums including normal compliance are below $-0.00036570,-0.00034763,-0.00021713,-0.00022929$ mm/N respectively. All four strict tests survive the tail. The same lower bounds still hold if the individual normal stiffness is reduced uniformly to **827, 723, 851, 774 N/mm** respectively, by changing only $\|f\|^2/k_N$. These are sufficient levels, not identified minima. With both shear stiffnesses fixed at 100 the upper bounds remain valid for any further normal stiffening.

For an exact analytical representation of all maximizers take the nested retained sets of 283 with the data above and layout inequalities $30\le X_i\le970$, $30\le Y_i\le470$, $|P_i-P_j|^2\ge3600$. The finite error certificates here do not evaluate that infinite intersection to unique coordinates.
