# Stage 179 — Energy dominance, saturation and three successive crossovers

[Similarity](178_SIMILARITY.md) · [Static response](173_MIXED_STIFFNESS.md) · [Buckling tolerances](177_TWO_TOLERANCES.md)

## 1. First two regions of the map

Work in Stage 178 variables. Select a set of commanded rows with positive definite matrix $K$ and nonzero pattern $d$ in their attainable cone. Scale the row stiffnesses by $t>0$. In the static experiment let $J(x)$ be the minimum twice sheet energy for achieved readings $x$ with the gap constraint. Include fixed uncommanded springs in this background only if that is the specified fixture. In that case the background energy includes those springs. To compare **all** springs against the sheets alone, include all springs in the commanded set, with zero commands allowed on individual rows. Define
$$
E(t)=\min_x\{J(x)+t\|d-x\|_K^2\},\quad
B_t=t\|d-x_t\|_K^2,\quad P_t=J(x_t).
$$
Use $0<J(d)<\infty$. Commands released at zero work, for example pure transverse displacement of a solitary free bolt, have no such ratio. Infeasible commands have no finite hard reference. For fixed finite layouts the minimum is attained by coercivity after rigid gauges, bounding any observed free shift by the readings. The reading vector is unique by strict convexity. $J$ is convex and lower semicontinuous by weak compactness with bounded readings and is homogeneous of degree two for nonnegative scaling. Its single-site evaluation is (172.3). For a general array one can evaluate $E(t)$ by the polynomial fields in Stage 168 with the finite work replaced by the shifted quadratic and without $G=1$. Recover $J(d)=\lim_{t\to\infty}E(t)$ by comparison with an exact lift, even for nonzero target readings.

By testing each minimizer at the other stiffness and using continuity of $x_t$,
$$
E'(t)=\|d-x_t\|_K^2,\qquad
\boxed{\phi(t)=\frac{B_t}{E(t)}=\frac{d\log E(t)}{d\log t},
\quad \frac{P_t}{E(t)}=1-\phi(t).} \tag{179.1}
$$
The minimizers in reading space stay bounded for nearby positive $t$ by comparison with zero; lower semicontinuity and uniqueness give continuity. Thus spring work dominates for $\phi>1/2$, sheet work dominates for $\phi<1/2$ and equality is the boundary. These are energy shares, not an assumption of equal scalar deflections in a vector problem. On a fixed command ray the directional stiffness is proportional to $E(t)$ with a constant normalization. Saturation to fraction $r$ means $E(t)\ge rJ(d)$; this set is a terminal interval since $E$ is monotone. Its exact threshold follows from Stage 173 using the command norm and reachable directions, or from
$$
t_r=\sup_{\|d-x\|_K>0}\frac{[rJ(d)-J(x)]_+}{\|d-x\|_K^2}
$$
over finite $J(x)$. The work boundary is a different test. For a single scalar row with stiffness $t k$ and fixed sheet stiffness $K_p$, $\phi=K_p/(K_p+tk)$, so the crossing is $t=K_p/k$ and $t_r=(r/(1-r))K_p/k$.

## 2. Complete classification of the two-channel separated case

This subsection provides an exact section through the general map. It is realized for every equal-thickness rectangle at a single site by (172.3), since $\beta=0$ there. Use a positive opening and nonzero axial command, and a diagonal spring pattern. Write $K_i>0$ for the two sheet stiffnesses, $k_i>0$ for the physical pattern in consistent scaled units, $d_i$ for the two commands. Order the rows by $p_1=K_1/k_1\le p_2=K_2/k_2$ and put
$$
z=t/p_1,\quad R=p_2/p_1\ge1,\quad
w=K_2d_2^2/(K_1d_1^2)>0.
$$
With scale $K_1d_1^2$ removed,
$$
E=\frac{z}{1+z}+w\frac{z}{R+z},\qquad
\frac{B_t-P_t}{z K_1d_1^2}=\frac{1-z}{(1+z)^2}
+w\frac{R-z}{(R+z)^2}. \tag{179.2}
$$
In this display only $E$ on the left of the first equality denotes the normalized energy. For $R=1$ the sole boundary is $z=1$. For $R>1$ all roots lie in $(1,R)$ and are the intersections
$$
w=f_R(z)=\frac{(z-1)(R+z)^2}{(R-z)(1+z)^2}.
$$
The sign of $B_t-P_t$ on that interval is the sign of $w-f_R(z)$. Direct differentiation gives
$$
\frac{f_R'}{f_R}=
\frac{(R-1)[3z^2-(R+1)z+3R]}{(R-z)(z-1)(1+z)(R+z)} .
$$
Consequently the **exact threshold for possible re-entry** is
$$
\boxed{R_c=17+12\sqrt2.} \tag{179.3}
$$
Indeed the discriminant is $R^2-34R+1$. For $1<R\le R_c$ the function increases strictly from zero to infinity (one horizontal inflection is possible). For $R>R_c$, the two turning points
$$
z_\mp=(R+1\mp\sqrt{R^2-34R+1})/6
$$
belong to $(1,R)$: the quadratic is positive at both ends and negative at $\sqrt R$ since $\sqrt R>3+2\sqrt2$. The smaller is the maximum of the first rising branch and the larger the minimum of the last rising branch. There are three distinct crossings exactly when
$$
\boxed{f_R(z_+)<w<f_R(z_-).} \tag{179.4}
$$
In increasing stiffness order the dominant work then alternates **spring, sheet, spring, sheet**. At either interval endpoint a double root adds equality without a sign change there. Outside the closed interval only one crossing occurs. At $R=R_c,w=f_R(\sqrt R)$ the unique root is triple. If either command vanishes only the remaining scalar row matters.

A simple analytical slice sets $R=q^2$, $w=q$, $q>3+2\sqrt2$. The three roots are
$$
z_1,z_3=\frac{q^2-4q+1\mp\sqrt{(q^2-4q+1)^2-4q^2}}2,
\qquad z_2=q .
$$
Indeed multiplying the right side of (179.2) by the positive common denominator gives $(q-z)(q+1)[z^2-(q^2-4q+1)z+q^2]$. The product of the outside roots is $q^2$. No special plan dimensions are used. These crossings do not indicate any decrease in measured stiffness.

## 3. Stability under coupling and structural interpretation

Three **sign changes** persist under sufficiently small perturbations of thickness ratio, site, positive patch dimensions, commands and stiffnesses around any strict three-root case. Choose four finite parameter values strictly inside the alternating intervals. At each, bounded minimizers in common normalized coordinates have subsequences converging weakly, the observations pass by compactness and indicator convergence, and testing fixed fields gives the matching upper limit. Thus the readings and energy shares converge by uniqueness. The four strict signs persist, and continuity in $t$ gives at least three crossings. This provides unequal-thickness examples without claiming that the separated cubic describes their exact boundaries.

For buckling with physical work $A+t b$ at zero mismatch use $\Lambda(t)$ from Stage 175. The corresponding one-sided logarithmic slopes are $t\min b/\Lambda$ and $t\max b/\Lambda$ over normalized winners. These are the extremal fractions of modal work in the scaled springs. If the interval straddles one half, the mode matters; no averaged mode is implied. For the actual set use $\{t b(W)/\Lambda: W\text{ wins}\}$. Static $\phi$, modal shares, and the critical-stress target are three different measurements. Neither the cubic nor the scalar factor 19 is a universal buckling threshold.
