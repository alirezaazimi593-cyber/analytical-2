# Stage 74 — Nonsharp quadratic placement ties with different compliance losses

[Uniform robust comparison](73_ROBUST_PIN_EQUIVALENCE.md) · [Sharp ties](56_JOINT_SITE_LIMIT.md)

## 1. A conditional finite algebraic selection rule

Stage 56 handled sharp maxima and equal losses. Here is a different regime, with quadratic (not sharp) maxima and unequal losses. Retain the arbitrary rectangular model and the complete condensed normal/physical shear energy. Let c=1/k_sX be the axial physical compliance with hard shear c=0. Fixed zero shear can be treated separately with no c variation. Put epsilon=n^-1/2 and gamma=sqrt(2pi D_r/3). Allow c_epsilon=c+epsilon b+o(epsilon) in the feasible compliance range. Let H_* be the largest coincident hard value at base c, and assume its maximizing sites s_j are finite. These are hypotheses on the hard response, not a claim that every rectangular plate satisfies them.

At each s_j assume that the independent hard stress H(p;s,c') has a finite local lower-envelope representation
$$H(p;s,c')=\min_{1\le i\le m_j} h_{ji}(p,s,c')$$
by C² functions of p,s (C¹ jointly in compliance suffices with the second-order spatial expansion uniform), at the base parameters. Keep only the branches attaining H_* there; other branches are separated locally. Assume each retained branch has zero total first spatial derivative on the diagonal, and define
$$B_{ji}=D^2_{s}\big[h_{ji}(s,s,c)\big]_{s=s_j},
\quad P_{ji}=\partial_p h_{ji}(s_j,s_j,c),
\quad a_{ji}=\gamma|P_{ji}|-b\,\partial_c h_{ji}(s_j,s_j,c).$$
For actual differentiable critical-mode branches the first term uses the separate normal flux and -partial_c h is the squared axial force in G-unit normalization (Stage 42). No such identification is necessary if h_i are simply a representation of the value. At fixed shear b=0. Suppose also, with T_j the feasible tangent cone of the site rectangle, that
$$\min_i \tfrac12 u^T B_{ji}u\le-\kappa|u|^2\quad(u\in T_j),\qquad \kappa>0. \tag{74.1}$$
This is a quadratic sharpness condition, compatible with some branches having positive curvature.

Then
$$\boxed{H_*-\max_{s\in S}\lambda_{n,c_\epsilon}(s)
=\epsilon\min_j L_j+o(\epsilon),\quad
L_j=\min_{z\in T_j}\max_i\{a_{ji}-\tfrac12 z^T B_{ji}z\}.} \tag{74.2}$$
Every cluster of n^1/4(s_n-s_j) for actual optimal sites belongs to the minimizer set of the local problem at a site attaining the smallest L_j. Conversely any such minimizing z produces an o(epsilon)-optimal site s_j+sqrt(epsilon) z. This last assertion is about leading stress optimality, not exact equality of site sets at finite n.

## 2. Proof

The uniform robust formula (73.1) is valid with the actual changing shear. The condensed shear energy difference from base c is O(epsilon) on bounded fields (uniform positive M_x); the hard independent point perturbation is also O(epsilon) by transport. Hence the finite optimum approaches the hard maximizing sites, by compactness, and its value is at least H_*-O(epsilon) by a trial site. Condition (74.1) and the branch Taylor expansions give H(s;s,c)<=H_*-(kappa/2)|s-s_j|² locally in the rectangle. As lambda_n<=H(s;s,c)+O(epsilon), actual optimum sites have displacement O(sqrt(epsilon)) from some s_j.

For bounded z and |v|<=gamma put s=s_j+sqrt(epsilon)z, p=s+epsilon v. The first diagonal derivative vanishes on each retained branch, so
$$h_{ji}(p,s,c_\epsilon)
=H_*+\epsilon\{\tfrac12 z^TB_{ji}z+P_{ji}\cdot v+b\,\partial_c h_{ji}\}+o(\epsilon)$$
uniformly on the bounded direction sets. The mixed second-order spatial terms containing the independent epsilon v are o(epsilon). The two minima (over v and i) commute. Thus the robust value is H_* minus epsilon times max_i(a_ji-.5 z^T B_ji z), plus o(epsilon). By (73.1) the same expansion holds for the actual finite spring. The envelope is coercive by (74.1): at least one branch yields a_i+kappa |z|²>=a_min+kappa |z|². Its minimum is attained. Passing to subsequences of the bounded scaled optimum displacements gives one inequality in (74.2), and evaluating any fixed feasible tangent displacement gives the other. The rectangle realizes all fixed tangent directions at small scales. This proves both the value and the stated cluster selection.

## 3. Finite root calculation in two spatial dimensions

The local minimization in (74.2) needs no continuous optimization oracle when its branch data are supplied. At fixed j write a_i,B_i, and for each feasible unit vector u put b_i(u)=u^TB_i u/2. With t=|z|²>=0 the local objective is max_i(a_i-t b_i(u)). By coercivity its minimum for fixed u occurs at t=0 or at an intersection
$$t=(a_i-a_l)/(b_i(u)-b_l(u))\ge0$$
with nonzero denominator. A flat interval of minima has endpoints among the same candidates. Identical lines can be combined. Globally it suffices to keep t<=(a_max-a_min)/kappa, because the objective at zero is a_max.

Parametrize the circle except (-1,0) by u=((1-v²)/(1+v²),2v/(1+v²)) and check the omitted point separately. The feasible tangent directions are given by linear sign restrictions in u. Each b_i is rational in v and so are every candidate t and all associated branch scores. Partition the real parameter line at the roots of denominator, feasibility, cap and branch-order polynomials, including limits at infinity. On each interval the candidate is either infeasible or the maximum is one fixed rational function. Minimize it by checking its derivative numerator roots and interval endpoints (one-sided limits included). A constant rational branch needs just one sample. Degenerate identically zero polynomials are omitted after the associated equality is retained; exceptional directions are also evaluated directly by the original finite line-intersection rule. This is a finite algebraic root selection on the supplied data; it returns all minimizing directions/intervals and the value. The cases of a lower-dimensional feasible direction set are covered by directly evaluating its directions. There is no claim of an elementary expression for arbitrary algebraic roots or of a finite branch representation for the entire obstacle response.

For example, in one coordinate with h_1=H_*+z_phys² near the site and h_2=H_*-z_phys², losses a_1=2,a_2=0 in consistent units, the local envelope is max(2-z²,z²). Its minimum is 1 at z=+/-1, whereas evaluating the fixed hard maximum alone gives loss 2. This shows why nonsharp unequal-loss ties can require a displacement of order n^-1/4, rather than n^-1/2. It is an abstract two-branch example, not a claimed realized plate.

The additional differentiability and finite-envelope hypotheses remain to be verified for specific active-contact degeneracies. The unconditional robust formula in Stage 73 applies without them.
