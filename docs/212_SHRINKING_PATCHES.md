# 212 — When dense bolts actually reach the bonded stress

[Bonded lift](167_CONTINUOUS_BOND.md) · [Earlier sufficient estimate](169_DENSE_LIMIT.md) · [Scaling](178_SIMILARITY.md) · [Count tests](213_COUNT_CERTIFICATES.md)

## 1. A two-sided limit criterion

Use the normalized problem (178.2), arbitrary fixed $B>0$, $0<\nu<1/2$, positive thickness fractions and the original supports. Use N sites with a partition into cells of area comparable to $1/N$ and diameter at most $C h$, $h=N^{-1/2}$. Centers lie in their cells. The footprints are contained in the plate, lie in balls of radius $a_N\le C h$ around the centers and have area at least $c a_N^2$. All comparison constants are uniform. Equal spacing, equal cell areas, symmetry, disjoint patches and periodicity are unnecessary. Impose the actual edge and pitch rules at each N. A sequence with fixed strictly positive pitch cannot satisfy these hypotheses as N tends to infinity.

Let identical bolts at each N have weights $\alpha_N,\beta_{NX},\beta_{NY}$, possibly zero or hard. Let $\Lambda_B$ denote the dimensionless perfectly bonded stress. Define the three shear requirements
$$
 N\beta_{NX}\to\infty,\qquad N\beta_{NY}\to\infty,\qquad
 \frac{\log^+(h/a_N)}{N}\to0. \tag{212.1}
$$

**Unequal sheets.** The exact criterion is
$$
 \boxed{\Lambda_N\to\Lambda_B\quad\Longleftrightarrow\quad
 (212.1)\ \text{and}\ N\alpha_N\to\infty.} \tag{212.2}
$$
Here $\Lambda_N$ is the stress of the specified array. The necessary bounds below also hold for freely optimized layouts. Sufficiency for an optimum only requires one qualifying feasible array at each N.

**Equal sheets.** Keep (212.1). The normal requirement changes. Let $\mu_N=N^{-1}\sum_j\delta_{s_j}$. For every joint subsequential limit $(a,\mu)$ of $(N\alpha_N,\mu_N)$ in the compactified half-line and weak probability topology, require
$$
 a\ge a_*(\mu)=
 \sup_{g\ge0,\ m[g]=1}
 \frac{[\Lambda_B-A_g[g]]_+}{\int g^2\,d\mu}. \tag{212.3}
$$
Use $m[g]=\int g_\xi^2/4$, $A_g[g]=\int Q_\nu(\nabla^2 g)/[192(1-\nu^2)]$ and the end-zero gap space. Conditions (212.1) and (212.3) together are necessary and sufficient. For uniform limiting density the denominator is $\int g^2/B$. The threshold is finite. This distinction concerns stress equivalence. It does not claim that all tied gap fields vanish.

The logarithm is the two-dimensional energy cost of changing a membrane field near a very small footprint. Related methods include [Jing, Lu and Prange on dilute perforations](https://arxiv.org/abs/2409.16960) and the common observation approach discussed in [Stage 169](169_DENSE_LIMIT.md). The proofs below use the actual patch averages and unilateral trial cone. No priority claim is assumed.

## 2. Why logarithmic shrinkage is allowed

For scalar $v\in H^1$ define $P_Nv$ on each cell by its footprint mean. Then
$$
 \|v-P_Nv\|_2^2\le C h^2(1+\log^+(h/a_N))\|v\|_{H^1}^2. \tag{212.4}
$$
Extend to the plane by a bounded extension. Around each site take a disk of radius $R=C' h$ containing cell and patch with $R\ge 2a_N$. Compare the footprint mean first to the mean on the annulus $a_N/2<r<a_N$. By disk Poincaré and the area lower bounds the squared difference is controlled by a constant times the disk gradient energy. Double the annular radii successively until the outer radius is between $R/2$ and R. Each squared difference of adjacent means is bounded by the gradient energy on their union times a scale-independent constant, by Poincaré on a rescaled fixed annulus. These unions overlap at most twice up to null boundaries. Cauchy–Schwarz therefore costs one factor proportional to the number of scales. Comparison of the final mean to the field on the cell costs at most $C R^2$ times the disk gradient energy by disk Poincaré. Multiply mean differences squared by cell area and sum. The outer disks have bounded overlap since cells of area at least $c h^2$ attached to disks containing any given point all lie in a common disk of radius $O(h)$. This proves (212.4). Subtract the global mean first to replace the right norm by a constant times the gradient seminorm.

For normalized winners elastic work is bounded by the bonded trial. The full slip field S has bounded gradient by coercivity in individual gauges. Its unknown constant does not affect (212.4). The squared sampled component norm is bounded by $C\Lambda_B/(N\beta_{Ni})$ (zero for hard rows). Thus (212.1) forces S to zero strongly in $L^2$, controlling the relative translation as well. Gaps converge uniformly along weakly converging bending subsequences. Their sampled squared norm is at most $C\Lambda_B/(N\alpha_N)$, so divergent total normal stiffness forces zero gap. Compactness preserves geometric normalization. Lower semicontinuity and the bonded trial prove sufficiency in (212.2).

The same sampling proof works on bounded extension domains with the stated covering and area bounds, or using cells on O with extension of S from the two plates. This gives sufficiency for [Stage 210](210_GENERAL_DOMAIN.md). Necessity below uses the bonded field and original supports explicitly.

## 3. Neither shear component is dispensable

Take a normalized bonded minimizer w with the lift of Stage 167. Both components of $\nabla\Delta w$ are nonzero somewhere. Indeed if $\partial_\xi\Delta w=0$, the interior plate equation makes $w_{\xi\xi}$ a function of the transverse variable alone. Integrating twice and using the clamped trace at zero and the zero displacement at one gives zero. If $\partial_\eta\Delta w=0$, the same equation makes $w_{\xi\xi}$ independent of the transverse variable. The two displacement traces make w independent of it as well. Testing with separated smooth functions compactly supported in the axial direction and with arbitrary transverse end derivatives gives the free-side moment $\nu w_{\xi\xi}=0$ (take transverse mean zero and nonzero difference of end derivatives). This too contradicts normalization.

For either component i choose a smooth nonnegative interior bump $\psi$ where that derivative has fixed nonzero sign. Vary only $U_{1i}$ by a signed multiple of $\psi$. The absolute elastic cross term is
$$
 b_i=\frac{r_1r_2}{2(1-\nu^2)}
 \left|\int\psi\,\partial_i\Delta w\right|>0 .
$$
Let $Q_i(\psi)$ denote the pure membrane work of the variation. The gap, G and other shear component are unchanged. Minimizing the scalar quadratic gives the uniform bound
$$
 \Lambda_B-\Lambda_N\ge
 \frac{b_i^2}{Q_i(\psi)+\|\psi\|_\infty^2\sum_j\beta_{ji}} . \tag{212.5}
$$
Thus each total must diverge. This argument also covers arbitrary positions and nonidentical finite weights for that component.

## 4. A limitation even for arbitrarily stiff bolts

Use the same bump and set $I=|\int\psi\,\partial_i\Delta w|$, $M=\|\psi\,\partial_i\Delta w\|_\infty$. Choose fixed $\rho>0$ with $\pi\rho^2 M\le I/2$. Put $R=\rho/\sqrt N$. If $a_N<R$, at each center form a radial cutoff equal to zero through $a_N$, one beyond R, with intermediate value $\log(r/a_N)/\log(R/a_N)$. Let $\chi$ be the minimum of all cutoffs. Then
$$
 \int|\nabla\chi|^2\le\frac{2\pi N}{\log(R/a_N)}.
$$
Indeed a finite minimum uses one active gradient almost everywhere and each full annulus has energy $2\pi/\log(R/a_N)$. Overlap of disks is harmless. The union of outer disks has area at most $\pi\rho^2$. Replacing $\psi$ by $\chi\psi$ therefore retains at least half the cross term and kills **all** patch readings of the variation, even hard ones. With $C_1=r_1/(1-\nu^2)$,
$$
 \boxed{\Lambda_B-\Lambda_N\ge
 \frac{b_i^2/4}{2C_1\big(\|\nabla\psi\|_2^2+
 2\pi\|\psi\|_\infty^2 N/\log(R/a_N)\big)}.} \tag{212.6}
$$
On any subsequence where $\log^+(h/a_N)/N$ stays above a positive constant the right side stays positive for large N. This proves the last necessity in (212.1). In particular $a_N=h\exp(-cN)$ with fixed $c>0$ prevents stress convergence even with all bolts hard. Every algebraic shrinkage $a_N=h^q$, $q\ge1$, passes this part of the test.

## 5. The normal channel and the change at equal thickness

Keep $r_1W_1+r_2W_2=w$ by taking $W_1=w+r_2 t\psi$, $W_2=w-r_1 t\psi$, $t\ge0$ and $\psi$ a nonnegative smooth interior bump. Keep the bonded membranes. All shear slips remain zero. The linear cross term in G vanishes, with quadratic coefficient $r_1r_2\int\psi_\xi^2$. The bending cross coefficient is
$$
 b=(r_2d_1-r_1d_2)\int\psi\,\Delta^2 w,\qquad
 d_i=r_i^3/[12(1-\nu^2)].
$$
At unequal thickness this is nonzero for some bump by the interior equation and end traces. Reverse the bonded lift if needed to make it negative, keeping the gap positive. Write $Q=(r_2^2d_1+r_1^2d_2)\int Q_\nu(\nabla^2\psi)$. Choosing $t=|b|/(Q+\|\psi\|_\infty^2\sum_j\alpha_j)$ decreases the numerator by at least $b^2/(Q+\|\psi\|_\infty^2\sum_j\alpha_j)$ and increases the denominator. Thus
$$
 \Lambda_B-\Lambda_N\ge b^2/(Q+\|\psi\|_\infty^2\sum_j\alpha_j). \tag{212.7}
$$
This proves normal necessity independently of packing.

At equality of thicknesses the [sector split](202_ARRAY_PLATEAU.md) is exact. The common sector tends to the bonded stress by Section 2 applied with g identically zero. In the gap sector each limit measure is comparable to area since cell areas are between $c/N$ and $C/N$ and continuous functions have vanishing oscillation on the cells. At finite a the sector limit is the minimum of $A_g+a\int g^2d\mu$ on $m=1,g\ge0$. The lower inequality follows by uniform convergence of bounded-energy gaps and weak measure convergence. A fixed trial proves the upper inequality. At infinite a a bounded sector subsequence would force zero gap contrary to compact normalization. For finiteness of (212.3), fields with $A_g\le\Lambda_B$ and $m=1$ have a uniform positive lower bound on their squared $L^2$ norm by compactness, or by integration by parts in $\xi$. The threshold can be evaluated on a dense normalized nonnegative gap family by continuity of each quotient. Taking the smaller sector stress proves the exact equal-sheet criterion.

## 6. Bounded hardware per area

If (212.4)'s coefficient tends to zero and each total weight tends to a finite constant, every subsequence with $\mu_N\to\mu$ has the elastic layer limit with the corresponding constants multiplying $\int g^2d\mu,\int S_X^2d\mu,\int S_Y^2d\mu$. For shear, replace each atom by uniform probability on its cell with mass $1/N$. These densities are uniformly bounded and converge weakly against continuous functions, hence against $L^1$ by density. The sampled slips converge strongly in area $L^2$ by (212.4) and compactness in fixed gauges. Their means and second moments therefore converge against these densities. Minimize the transverse shift by the variance formula, valid also at zero weight. Gap samples converge uniformly to the limiting gap in the cell representation. This proves the lower bound for bounded normalized winners. The same estimates on fixed trials prove recovery. This separates finite layer equivalence from perfect bonding.
