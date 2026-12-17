# Stage 103 — A finite outer enclosure of every winning displacement

[Independent strains](31_STRAIN_CERTIFICATES.md) · [Coordinates](33_CRITICAL_FIELD_COORDINATES.md) · [Witnesses](63_FINITE_ENVELOPES.md) · [Selections](64_SINGLE_INDEX.md) · [Contact disks](104_CONTACT_DISKS.md)

Use the fixed-site full strain formulation of Stage 63, retaining both physical shear rows before the free transverse translation is eliminated. This construction needs neither the critical stress nor the active direction as input. It encloses the set of fields, so no uniqueness of a normalized deformation is assumed. The normalization is $\|CV\|=1$ for the coarse slope map $C$, with $R=G-\|C\cdot\|^2$. The full work $A$ includes finite normal and axial shear springs, and hard rows are imposed as equalities. Use $Ue\le1/2$ as there.

## 1. A dual vector is also a displacement estimator

Let $\tau=u_j$ be the Stage 63 upper stress, $\lambda\le\tau\le U$, and $\theta$ a unit direction. Choose any finite upper witness at this stress, in Stage 63 notation
$$
b=\sqrt\tau\,\theta^T C+v^T E_m+w^T D_m,\quad w\ge0,\quad
Z=B_m^{-1}b^*,\qquad T=bZ.
$$
Here $E_m$ contains hard and compatibility equalities, $D_m$ the gap samples, and $B_m\ge\mathcal E/2$ in the independent local energy norm. For every winning field $V$ satisfying $\|\theta-CV\|\le h$,
$$
\boxed{B_m[\sqrt\tau Z-V]\le\tau(T-1+h^2),\quad
\mathcal E[\sqrt\tau Z-V]\le2\tau(T-1+h^2).} \tag{103.1}
$$
Indeed $bV\ge\sqrt\tau\,\theta^TCV$ and
$$
B_m[V]\le A[V]-\tau R[V]=\lambda+(\lambda-\tau)R[V]\le\tau .
$$
Expand the square and use the unit-vector identity. The upper stress is essential to this simple sign. A negative right side excludes the whole direction cap. For any observation $l$ defined on the independent strains the sharper simultaneous pointwise estimate is
$$
|lV-\sqrt\tau\,lZ|\le
\sqrt{\tau(T-1+h^2)\,l B_m^{-1}l^*}. \tag{103.2}
$$
All Gram entries use the same Stage 63 finite rank updates. In particular use the Stage 31 displacement kernels for either plate or their difference. $Z$ itself need not be compatible. Formula (103.2) applies directly to observations and does not treat $Z$ as a feasible plate. For finite springs the force observations are $n g(s)$ and $k_{sX}S_X$, with the free relative translation giving zero transverse force. The normalization can be converted by dividing the true field by $\sqrt{G[V]}$, which is at least one.

## 2. Simultaneous recovery with no supplied mode

Use a finite unit-sphere net of radius $h_j\to0$, for instance the normalized nonzero grid points of the cube with mesh $2^{-j}$ and radius bound $2\sqrt{\dim C}\,2^{-j}$ once this is less than one. At each direction minimize $T$ over the Stage 63 finite list at level $j$ and retain a minimizing vector $Z$. Discard directions with $T<1-h_j^2$. Use (103.1) on every remaining direction with $h=h_j$. For any finite level these balls cover every normalized winner.

The union converges in Hausdorff distance in the independent energy norm to the whole normalized winning set. To prove this take any subsequence of retained directions converging to $\theta$. Since $u_j\to\lambda$, every fixed finite witness eventually present gives an upper limit on the selected $T$ equal at most to that witness evaluated at $(\lambda,\theta)$. Taking their infimum gives $\limsup T\le F(\lambda,\theta)\le1$ by Stage 63. Retention gives $T\to1$ and the limiting direction is active. Take its actual normalized winner $V$. Apply (103.1) with $h=\|\theta_j-\theta\|$ instead of the net radius, proving convergence of the centers to $V$. The retained radii tend to zero uniformly by compactness of the sphere. The other Hausdorff inclusion is the finite-level coverage. This argument tolerates exact ties in witness scores and in critical stresses.

This is a finite algebraic enclosure at each refinement level, with comparisons allowed. It gives an exact limiting set and compatible limiting fields for arbitrary geometries. It is not a finite expression for the limiting deformation. A cap containing no actual mode can survive at a finite level, so a statement intended for all modes must hold on every retained cap. The boundary of a union of contact sets need not equal a union of individual free boundaries.
