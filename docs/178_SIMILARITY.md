# Stage 178 — Exact similarity variables for the array and its stiffness measurements

[Manuscript](STIFFNESS_SATURATION.md) · [Full physical model](166_TWO_TO_MANY.md) · [Static measurements](172_SHEET_STIFFNESS.md)

## 1. Similarity without a slenderness expansion

Take the original overlapping rectangular plates with length $L$, width $b$, common elastic modulus $E$ and Poisson ratio $0<\nu<1/2$. Put
$$
T=t_1+t_2,\quad r_i=t_i/T,\quad B=b/L,\qquad
(X,Y)=L(\xi,\eta),\quad w_i=L W_i,\quad \mathbf u_i=T U_i .
$$
Use $\Omega_*=(0,1)\times(0,B)$. The amplitude convention is arbitrary since this is a homogeneous buckling problem. Use the dimensionless data
$$
\boxed{\alpha_j=\frac{n_jL^2}{ET^3},\quad
\beta_{jX}=\frac{k_{jX}}{ET},\quad
\beta_{jY}=\frac{k_{jY}}{ET},\qquad
\Lambda=\frac{\lambda L^2}{ET^2}.} \tag{178.1}
$$
Divide centers, pitch, edge clearances and footprint dimensions by $L$. The dimensionless footprint is $A_j$. Free longitudinal edges are natural. The prescribed traces are $W_i=0$ at $\xi=0,1$ and $U_{iX}=0$ at $\xi=0$. The two independent transverse constants leave one common gauge and one physical relative translation.

Write $\mathcal B_\nu(H)=(1-\nu)|H|^2+\nu(\operatorname{tr}H)^2$ for a symmetric matrix. With all derivatives in the scaled rectangle, set
$$
\begin{aligned}
\mathcal E_*&=\sum_i\int_{\Omega_*}\frac{r_i^3\mathcal B_\nu(\nabla^2 W_i)/12+
 r_i\mathcal B_\nu(\operatorname{sym}\nabla U_i)}{1-\nu^2},\\
G_*&=\sum_i r_i\int_{\Omega_*} W_{i,\xi}^2,\quad g=W_1-W_2,\qquad a_j=g(s_j),\\
S_j&=\frac{1}{|A_j|}\int_{A_j}\left[U_1-U_2+\tfrac12(r_1\nabla W_1+r_2\nabla W_2)\right],\\
\Lambda(P)&=\min_{g\ge0,\ G_*=1}
\left\{\mathcal E_*+\sum_j\left(\alpha_j a_j^2+
\beta_{jX}S_{jX}^2+\beta_{jY}S_{jY}^2\right)\right\}.
\end{aligned} \tag{178.2}
$$
Zero rows are omitted. Infinite rows impose equality with zero reading. This follows by dividing twice energy by $ET^3$ and geometric work by $TL^2$. It uses no additional approximation to Kirchhoff–Love theory. In particular the entire dimensionless critical spectrum of minimizing fields, stress ratios, optimal normalized layouts and count tests are invariant at fixed $(r_1,B,\nu)$, normalized layout rules and scaled stiffness list. There is no separate absolute thickness parameter in this model once those groups are fixed. Thickness remains essential to the conversion back to physical stiffness.

For the amplitude in (178.2), physical spring forces are $(ET^3/L)\alpha_j a_j$ and $ET^2\beta_{j\gamma} S_{j\gamma}$. Divide both by $\sqrt{TL^2}$ for the original $G=1$ normalization. At hard rows take the corresponding reactions, as in Stage 166, before scaling. The total critical load is $bT\lambda$. A change in physical amplitude multiplies every modal force by the same factor.

## 2. Two controls that must be scaled differently

If all thicknesses are multiplied by $c>0$ at fixed plan and modulus, maintaining similarity requires multiplying physical normal stiffness by $c^3$ and both physical shears by $c$. The physical stress then scales by $c^2$. Under uniform geometric scaling by $c$ (also pitch and footprints), all physical stiffnesses scale by $c$ and the stress stays unchanged. Consequently comparing hardware using the same raw normal/shear stiffness ratio at different slendernesses generally compares different dimensionless designs.

In static mismatch tests use the displacement scale matrix $D=\operatorname{diag}(L,T,T)$ at each fastener. A physical symmetric stiffness block $K$ becomes $D^TKD/(ET^3)$, and commands become $D^{-1}d$. This also covers mixed normal–shear input blocks. A physical ratio of work contributions is invariant under this congruence. Comparing the Euclidean norms of a normal and a shear command without specifying the length convention need not be invariant.

## 3. Exact transverse release at every count

For each field first fix the individual transverse means at zero and denote the relative transverse readings by $u_j$. Restore their free difference $z$. For finite weights $b_j=\beta_{jY}$ with $b_\Sigma=\sum_j b_j>0$,
$$
\boxed{\min_z\sum_j b_j(u_j+z)^2
=\sum_j b_j(u_j-\bar u)^2
=\frac1{b_\Sigma}\sum_{i<j} b_i b_j(u_i-u_j)^2,\qquad
\bar u=\sum b_ju_j/b_\Sigma.} \tag{178.3}
$$
Completing the square gives $z=-\bar u$. Zero total weight gives zero work. If hard transverse rows are present their readings must all agree before the shift; that common reading fixes $-z$. This is a complete graph of differences **for the translation minimization only**. All membrane and bending fields still minimize together. In particular $\sum F_{jY}=0$ follows from stationarity. The rank is $m-1$ for $m\ge1$ positive finite transverse rows in reading space.

For two disjoint groups with positive total weights $b_A,b_B$, their combined transverse work at the same field equals their separately minimized works plus
$$
\frac{b_A b_B}{b_A+b_B}(\bar u_A-\bar u_B)^2 .
$$
This extra nonnegative term is exact before reoptimization. It does not imply that the critical stress is superadditive. Stages 180–181 distinguish this contribution from relaxation and mode changes.

## 4. Analytical evaluation

Use the nested positive gap spaces, hard point factors, polynomial membrane correction and independent strain lower hierarchy of [Stage 168](168_MINIMUM_COUNT.md) with $L=E=T=1$, $t_i=r_i$, width $B$. This gives the exact stress from two ordered limits of finite polynomial problems for distinct sites with independent active patch means, including translations of the same positive-area rectangle. Arbitrary layouts in this series respect the full sign constraint. No equality of the two sheets, contact partition, number of free harmonics, or simple eigenvalue is required. A change of $N$ changes the list of observations, not the scaling rules.
