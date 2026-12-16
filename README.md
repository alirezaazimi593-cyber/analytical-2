# Analytical-2 — Buckling of fully overlapping plates

A new research track for two coincident rectangular plates of equal plan dimensions and potentially unequal thickness, under longitudinal compression, simply supported transverse ends (hinge/roller in plane) and free longitudinal edges.

The work retains the full plate fields, frictionless unilateral contact and strictly interior discrete connectors. It uses classical linear Kirchhoff–Love buckling with prescribed common axial stress, not a postbuckling or ultimate-strength model.

## Research stages

- [Stage 1 — Zero connectors](docs/01_ZERO_CONNECTORS.md): exact Lévy solution, first-mode proof, contact theorem and reference calculation.
- [Stage 2 — One connector](docs/02_ONE_CONNECTOR.md): exact Green representation, scalar secular equation, weak-stiffness optimal placement, hard ceiling, full contact reduction and simple shear extension.
- [Verification and scope](verification/README.md): reference numerical checks and limitations.
- [Reproduction script](verification/reference.py): independent floating-point calculation (NumPy/SciPy).

These are research notes reconstructed from the two preceding chat stages, not verbatim UI transcripts or independently peer-reviewed theorems. Equations and numerical tables are retained; interactive figures are represented by their underlying formulas. The open problems are listed at the end of stage 2.

Related earlier project: [analytical-1](https://github.com/alirezaazimi593-cyber/analytical-1). The partially overlapping periodic model in that repository is distinct from this finite, fully overlapping model.
