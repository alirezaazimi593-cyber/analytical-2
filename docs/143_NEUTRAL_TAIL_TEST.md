# Stage 143 — A pressure-tail test for an anomalous neutral peak

[Physical matching](139_ZERO_FORCE_CURVATURE.md) · [Neutral pressure work](140_NEUTRAL_CURVATURE_ANOMALY.md) · [Localized virial](141_LOCAL_VIRIAL.md) · [Rank one](142_RANK_ONE_CLASSIFICATION.md)

## Physical variables and scope

Retain both fully overlapping rectangular plates with arbitrary positive dimensions and thicknesses, common prescribed axial stress, the original simply supported ends and free sides, unilateral frictionless contact and fixed interior bolt with a positive-area shear footprint. In the normalized quotient the elastic numerator is

$$
A_b[W]+k\ell_s(W)^2+n\,g_W(s)^2,\qquad
k=(M_x+1/k_{sX})^{-1},\quad G[W]=1.
$$

Here $k=0$ at zero axial shear stiffness and $k=1/M_x$ at its hard limit. The relative transverse translation cancels the transverse shear mismatch under these supports, so that shear reaction is zero. The axial reaction in the condensed sign convention is $k\ell_s(W)$ and the normal force is $N=n g_W(s)$. At hard normal impose $g_W(s)=0$ and recover the reaction by the hard limit analysis. See [Stage 26](26_GENERAL_ONE_BOLT.md) for the original shear variables. All limits below hold at fixed physical shear, including the two axial endpoints. No arbitrary planform or change in support is assumed.

## A stronger alternative at the upper endpoint

Take the zero maximal flux regime and assume a finite peak $C_+=\limsup n(H-\lambda_n)>F_*^2$ realized along a sequence with a bilateral-null hard limit $U$, as in Stage 140. Assume the nearest contact distance is comparable with $\rho=\sqrt{D_r/n}$. Then $N\to f=\sqrt{C_+}>0$. For each extracted unit-opening cell put $B=(D_r/f)A_H$. Stages 139–140 give

$$
A=B+\gamma I,\qquad B\succeq0,\qquad \int z^TBz\,d\nu\le1.
$$

Exactly one of the following necessary alternatives applies.

* $\gamma>0$. The matrix is positive definite, the pressure is compact and $\gamma M_2\ge |d|^2/(8\pi)>0$.
* $\gamma=0$ and $A$ has rank one. Then $\limsup_{R\to\infty}R T(R)/\sqrt{\log R}=\infty$ and the cell breaks reflection symmetry in the flat coordinate. In particular the absolute first moment diverges. If the slope has a nonzero component parallel to the kernel, the stronger half-order lower bound of Stage 141 applies.
* $\gamma=0$ and $A=0$. Then $\limsup\sqrt R\,T(R)$ has a universal positive lower bound.

Indeed if $\gamma<0$, then $B\ge|\gamma|I$ forces finite second moment. The compact-cell inequality of Stage 140 contradicts that sign. Positive $\gamma$ implies compactness by Stage 133. For zero $\gamma$ positive definiteness is excluded by the same compact-cell inequality. In rank one, $T=O(\sqrt{\log R}/R)$ or reflection symmetry in the flat coordinate would imply finite first moment by Stage 142. The Stage 141 identities and nonzero slope would give

$$
1\ge \int z^TBz\,d\nu=\int z^TAz\,d\nu
=1+|d|^2/(8\pi)>1.
$$

This contradiction excludes the entire rank-one family classified in Stage 142 even though its second moments are infinite. The zero-matrix conclusion follows directly from Stage 141.

## A sufficient test in the physical sequence

For a neutral limit use the cutoff masses $m_i$ and rescaled measures $\nu_i$ of Stage 139. If along the sequence

$$
(m_i-N_i)\log\rho_i\to0,\qquad
\sup_i\sup_{R\ge1}R\,\nu_i\{|z|>R\}<\infty,
$$

the anomalous peak above is impossible. Indeed the tail estimate passes to the limiting measure by testing bounded open annuli then exhausting the exterior. It also bounds the log integral beyond $R$ by $C(1+\log R)/R$ by layer cake, so (139.6) gives $\gamma=0$ since the neutral hard pressure vanishes locally. Neither remaining tail alternative is possible. This test needs no uniform second or first moment. It is sufficient, with no assertion that it holds for all winners.

## What remains

The analysis classifies a local family and restricts exceptional physical sequences. In particular the slit and the rank-one additions of Stage 141 are local solutions only. The general equality of inverse endpoints at zero flux, automatic control of the mass imbalance, exclusion or realization of heavier tails and of unbounded-force or sub-spring sequences, and nonneutral hard limits are still unresolved. For stress, modes, pressure and placement at specified data see [Stages 115–117](117_EVALUATION.md). These conclusions rely on the earlier plate compactness and matching results. No novelty priority or independent validation of all those results is claimed.
