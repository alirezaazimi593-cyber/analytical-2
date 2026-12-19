# 259 — Exact contact cost with pins on contact, arc ends and junctions

[Isolated sets](249_CONTACT_COST.md) · [Pin force](258_PIN_CONTACT.md) · [Consequences](260_ATTACHED_RELEASE.md)

## 1. Contact class

Use the support, lift and finite-pressure assumptions of Stage 249, replacing the separated geometry there by the following. All internal contact under discussion stays compactly inside the overlap. Keep the positive exterior margin or the supported-boundary alternative of that stage.

* D is a compact contact set, possibly empty, with finite positive pressure measure $\mu$ of full support on D. Permit any D with a uniform lower area fraction $|D\cap B_r(x)|\ge\theta r^2$ for $x\in D$ and sufficiently small r. No smooth boundary is necessary.
* The remaining pressed curves are disjoint smooth open arcs and closed loops off a finite set V of exceptional points. Include every pin, arc endpoint and junction in V. Arcs may meet each other or D at V, even tangentially. Assume finitely many arcs and loops with compact closures and ordinary disjoint tubes on compact subarcs away from V and D. Split a loop at a pin if needed. On compact subarcs the Stage 249 quadratic opening holds uniformly with continuous $\kappa>0$ and positive continuous pressure density $\rho$. The line measure is finite. Density and curvature need no uniform positive lower bound at an endpoint.
* The gap zeros are exactly D, the curves and V in the interior. Each vertex not in the closure of a pressed set is a hard pin. The residual is the sum of area-set and line pressures, with no atom at V. At a pin reached by other zeros assume the zero least reaction of Stage 258. That stage proves it under its local hypotheses. The no-atom condition at other interior vertices follows by the same positive-atom argument when its local equation holds without a pin load.

Let Y be the normalized linear variation space of Stage 249. Thus $RZ=0$, $G(U,Z)=0$ and the continuous gap of Z vanishes on D and the curves, hence also at V. Allow the extended cost
$$
 B[Z]=\int_{\Gamma\setminus V} (\rho/\kappa)|\partial_\nu g_Z|^2\,ds\in[0,\infty].
$$
Then the lower and recovery formulas (249.1)–(249.2) hold with this B. In particular there is **no additional point cost** at these vertices. For the affine first-order recovery of Stage 256 require the prescribed normal variations to vanish on the attached pins. Nonzero first-order readings there would contradict continuity and the zero variation on the pressed set.

The proof below supplies the needed approximation instead of presupposing density for a rough contact set. The general question of approximation away from closed sets is related to [Hedberg's Sobolev spectral synthesis work](https://doi.org/10.1007/BF02392874).

## 2. A cutoff that works before smoothing the variation

If $u\in H^2$ locally in two dimensions and $u(0)=0$, there exist smooth radial $0\le\chi_m\le1$ vanishing on $B_{2^{-2m}}$, equal to one outside $B_{2^{-m}}$, such that $\chi_m u\to u$ strongly in $H^2$ on the disk. Use a fixed smooth transition in log radius divided by m, so derivatives of order $k=1,2$ cost at most $C/(m r^k)$ on the transition.

Here are the estimates at the critical dimension. Put $r_j=2^{-j}$ and let $a_j$ be the mean gradient on $r_j/2<|x|<r_j$. Poincaré on consecutive annuli gives
$$
 |a_{j+1}-a_j|\le C\|D^2u\|_{L^2(r_j/4<|x|<r_j)} .
$$
The squares are summable. Splitting the telescoping sum into a fixed prefix and a tail of arbitrarily small square norm shows $|a_j|=o(\sqrt j)$. On $B_{r_j}$ subtract the affine polynomial with mean gradient $b_j$ and mean value equal to the mean of u. Poincaré and the scaled $H^2$ point embedding give
$$
 |b_j-a_j|\le C\|D^2u\|_{2,B_{r_j}},\qquad
 \sup_{B_{r_j}}|u-b_j\cdot x|\le C r_j\|D^2u\|_{2,B_{r_j}},
$$
using $u(0)=0$ to control the constant. Thus $r_j^{-1}\|\nabla u\|_{2,B_{r_j}}+r_j^{-2}\|u\|_{2,B_{r_j}}=o(\sqrt j)$. Squaring the cutoff product terms in the Hessian and summing gives $m^{-2}\sum_{j=m}^{2m}o(j)=o(1)$. Terms with no cutoff derivative tend to zero on the shrinking disk and lower derivatives follow from the same estimates. The finite product over V works in disjoint disks. Along a pressed arc $u=0$ implies $\partial_\nu(\chi_m u)=\chi_m\partial_\nu u$, so convergence also holds in the weighted B seminorm whenever it is finite. This last property is important if $\rho/\kappa$ grows near an endpoint.

## 3. Removing a rough area set

Let $u=g_Z$ after the vertex cutoff. Since $u=0$ on D, its first and second weak derivatives vanish almost everywhere on D by the Sobolev level-set property applied twice. Cover the $2r$ neighborhood of D by balls of radius $4r$ with centers in D and bounded overlap, using a maximal r-separated family. On each ball the zero sets of u and its first derivatives have a fixed positive volume fraction. Ordinary Poincaré after bounding the mean by the zero-set fraction, applied twice, gives on that ball
$$
 r^{-2}\|u\|_2+r^{-1}\|\nabla u\|_2\le C\|D^2u\|_2 .
$$
Use a smooth cutoff zero on the r-neighborhood and one outside the $2r$ neighborhood, with derivatives $O(r^{-k})$ obtained by mollifying the indicator of the complement of the $3r/2$ neighborhood. The product error in $H^2$ is bounded by a constant times $\|D^2u\|_{2,\{\mathrm{dist}(x,D)<5r\}}$ plus vanishing lower norms. It tends to zero since the Hessian vanishes almost everywhere on D. With the vertex cutoff held fixed, the remaining nonzero curve traces of the gradient stay a positive distance from D. Choose r sufficiently small before advancing the vertex cutoff. This preserves convergence in B as well.

## 4. Lower bound and recovery

For the lower bound a bounded scaled pressure cost forces the limiting gap variation to vanish on the entire pressure support, as in Stage 249. On each finite collection of disjoint compact subarcs use the translated normal tests of (249.1). Nonnegative omitted pressure work permits exhaustion of all arcs, giving B, including infinity.

For the upper bound apply Sections 2–3 to the gap variation only, lifting differences on one sheet. On the remaining compact curve pieces smooth and restore the zero trace by the local extension of Stage 249, with a partition in arclength supported away from the deleted neighborhoods. Approximate strongly in $H^2$ and in B there since the weight is bounded on each fixed compact piece. Restore all shear readings by membranes. For a fixed approximant its gap vanishes near D and V. Along each arc add $h^2 b$ times a smooth nonnegative tubular cutoff, with b a smooth nonnegative upper approximation to the squared normal derivative divided by $2\kappa$. Make b strictly larger wherever the approximant may be nonzero near the arc, and taper to zero only in a collar where that gap variation already vanishes identically. The integrated excess can be made arbitrarily small. The completing-square proof of Stage 249 works on the remaining compact tubes. No curvature estimate at the deleted endpoints is used.

To impose prescribed $h^2 z_i$ normal values with $z_i\ge0$, add positive unit bumps at the centers multiplied by these amplitudes. Choose their supports inside the deleted disks and tending to zero with the approximation index. Their residual work after scaling tends to zero by absence of atoms, even when a bump overlaps pressure. The supports may be held fixed for each approximant and h taken so small that h times each lift norm tends to zero in the diagonal sequence. Membrane correction then sets the desired signed shear readings before normalization. This proves (249.2) for every finite B and fixed z, and for bounded varying z by the same choices. For first-order affine readings at isolated pins use fixed lifts in pressure-free disks. At attached pins use zero first-order readings and the preceding approximation. These constructions preserve zero hard readings exactly.

Neither the area fraction hypothesis nor the arc description is inferred for an arbitrary unknown free boundary. The argument includes contact at the pin and at junctions but does not permit an unaccounted positive-pressure singular set.
