# 220 — Which components really have to stiffen?

[General domains](210_GENERAL_DOMAIN.md) · [Distribution limit](219_GENERAL_DENSITY.md) · [All regimes](218_GENERAL_BOND_TEST.md)

## 1. Local tests on a bonded winner

Use the model of Stage 210 and a normalized bonded minimizer U with stress H. Write $Q=A-HG$ and use its bilinear polarization. Choose any smooth nonnegative bump $\psi$ compactly supported in O. Only the bump and its derivatives are required to vanish outside this interior region.

* For shear component i, vary only the first membrane by $\psi e_i$, calling this field V. If $b=|Q(U,V)|>0$, the necessary estimate for all placements is
$$
 H-\lambda(P)\ \ge\ \frac{b^2}{A[V]+\|\psi\|_\infty^2\sum_j\beta_{ji}}. \tag{220.1}
$$
Choose the sign reducing work and minimize the scalar quadratic. Neither gap nor geometric work changes. The same test works on the second membrane.
* For the normal component, take $V=(t_2\psi/T,-t_1\psi/T)$ in the two deflections, $T=t_1+t_2$, leaving membranes fixed. Both shear components are unchanged. On O the bonded displacements agree, so $G(U,V)=0$. If $b=|Q(U,V)|>0$, reverse U if needed, then take a **positive** increment. The denominator increases, hence
$$
 H-\lambda(P)\ \ge\ \frac{b^2}{A[V]+\|\psi\|_\infty^2\sum_j\alpha_j}. \tag{220.2}
$$
This follows by taking the increment $b/(A[V]+\|\psi\|_\infty^2\sum\alpha_j)$ and using nonnegativity of the actual work. The variation has positive gap and is admissible. On the shear-compatible section of Stage 219 apply the same identity with $\int\psi^2d\mu$ in place of the sampled sum. Taking increments tending to zero proves $b_*=\infty$ whenever this test is nonzero.

Both tests require only a single winner with a nonzero pairing. The estimates use zero lower bound if the tested total is infinite.

## 2. A local differential criterion on partial overlaps

For a common material, let w be the common bonded deflection on O. There the thickness-weighted mean membrane is stationary under compact common membrane variations. Splitting into that mean and the relative membrane therefore gives the shear pairing on plate one as
$$
 Q(U,V_i)=\frac{Et_1t_2}{2(1-\nu^2)}
 \langle\partial_i\Delta w,\psi\rangle .
$$
Integration by parts on interior tests suffices, irrespective of boundary stresses. The normal pairing is
$$
 Q(U,V_N)=\frac{t_2D_1-t_1D_2}{T}\langle\Delta^2 w,\psi\rangle .
$$
Indeed the divergence twice of the isotropic curvature tensor is the biharmonic operator. Varying the common deflection by a compact bump and adjusting the relative membrane by minus half T times its gradient gives $D_T\Delta^2 w+HTw_{XX}=0$ inside O with $D_T=ET^3/[12(1-\nu^2)]$. Consequently unequal thickness and nonzero $w_{XX}$ somewhere suffice for normal necessity. For each shear component nonzero $\partial_i\Delta w$ somewhere suffices. These tests need no rectangular edge formulas and can use distinct minimizers. A nonzero distribution pairs nontrivially with some nonnegative smooth test by taking differences.

## 3. A sharp general-shape corollary

Suppose there is at least one nonzero shear pairing and, for each component whose total is to be proved necessary, the corresponding test in Section 1 succeeds. Apply the cutoff construction of (212.6) to the nonzero shear test. For clarity, its proof needs the membrane variation pairing to be a bounded volume density on the chosen support. This holds in Section 2 by interior elliptic regularity. More generally assume this local property here. A minimum of logarithmic cutoffs annihilates the tested component on every patch, while its lost pairing is bounded by the density bound times the area of the outer disks. Thus with k sites and $R=\rho/\sqrt k>a$,
$$
 H-\lambda(P)\ge c_1/(1+c_2 k/\log(R/a))
$$
for positive fixed constants. If an interior open set is missed by all patches and admits a nonzero shear test there, (220.1) with zero actual spring cost gives a fixed loss.

Take uniform setback e from the complement as in Stage 219. Assume each positive-width interior boundary strip contains a compact shear test with nonzero pairing. This holds, for example, if some $\partial_i\Delta w$ is not identically zero on a connected component reaching the boundary, by interior analyticity on that component. A subsequence with e bounded below would miss one fixed such patch of the plate since $a\to0$. It follows that $e\to0$ is necessary. The cutoff inequality excludes bounded counts. The disk cap then gives $K\to\infty$ and $\log^+(1/a)=o(K)$ as in Stage 213. Each nonzero row test forces its total to diverge.

If **both shear tests and the boundary strip assumption** hold, the geometric and shear conditions of Stage 219 are therefore necessary. Together with $b\ge b_*$ for every finite joint cluster triple they are sufficient and necessary. If also the normal test succeeds, this reduces to
$$
 \boxed{e\to0,\quad K\to\infty,\quad
 K\min(\alpha,\beta_X,\beta_Y)\to\infty,\quad
 \log^+(1/a)=o(K).}
$$
No restriction to equal outlines or to a given aspect ratio is required. For unequal materials use the original bilinear tests and the stated local density assumption. For unilateral boundary exclusions varying by edge, test any persistent missed region separately. Outside these hypotheses the direction tests of Stage 218 remain equivalent to convergence.

## 4. A connected counterexample to unconditional transverse necessity

Use two identical outlines $(0,1)\times(0,B)$ with the original axial end traces, common isotropic material and arbitrary positive thickness fractions. Impose **periodic transverse traces** on the sides in the transverse coordinate, including first derivatives of bending. This changes the lateral supports of Stage 212 and leaves interior variations unrestricted. Use normalized units. Enforce zero gap and zero axial slip throughout but leave transverse slip completely free.

The common w obeys $w_\xi(0,\eta)=0$ by the axial slip trace. Decompose fields into their transverse mean and mean-zero part. Orthogonality splits all work and G and preserves the linear constraints. In the mean sector the minimum is exactly the one-dimensional bonded stress H₀: the required axial membrane difference is $-w_\xi/2$, its weighted mean may be zero, and transverse constants cost nothing. That minimizing lift already meets transverse bonding. H₀ is finite and independent of B by cancellation of the width.

For the mean-zero sector the bending work alone is at least
$$
 2(1-\nu)(d_1+d_2)(2\pi/B)^2 G
$$
by periodic Poincaré on $w_\xi$, with $d_i=r_i^3/[12(1-\nu^2)]$. Choose B small enough that this exceeds H₀. Thus even with transverse slip unconstrained the exact limiting stress is H₀, equal to the full bond stress by inclusion and the same mean trial. Dense interior grids with fixed positive normal and axial stiffness, shrinking proportional footprints and **zero transverse stiffness** converge to this stress by the compactness and sampling proof of Stage 212 applied only to g and axial slip. Positive transverse weights tending to zero arbitrarily rapidly work by squeezing. Hence a requirement of divergent transverse total for all supports would be false even on connected domains. This example explains the component hypotheses, without changing the original free-side result.
