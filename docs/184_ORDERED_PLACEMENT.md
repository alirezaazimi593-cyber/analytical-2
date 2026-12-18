# 184 — Optimal coordinates for each count and for an installation order

[Model and forces](166_TWO_TO_MANY.md) · [Two-sided analytical hierarchy](168_MINIMUM_COUNT.md) · [Finite-stiffness comparison](185_PLACEMENT_CONFLICT.md)

## 1. Two design questions

Use the rectangular plate family of Stage 168. The objective is the first critical stress under prescribed common axial compression. Use identical hardware for comparison across counts, or a fixed installation list whose prefix is also used in the independent comparison. The design variables are centers $s_j=(X_j,Y_j)$. For every $1\le k\le n$ define
$$
R=[e_L,L-e_R]\times[e_B,b-e_T],\qquad
P_k=\{s\in R^k:\ (X_i-X_j)^2+(Y_i-Y_j)^2\ge p^2,\ i<j\}.
$$
Use positive center setbacks exceeding the respective shear patch half-widths, and pitch $p>0$. No numerical detailing rule is assumed. Add separate exclusions for footprint overlap if required. Use closed semialgebraic restrictions inherited by prefixes. An impossible final count is reported as infeasible. The independent answers for smaller feasible counts remain defined. Stage 168 supplies the finite packing cap and exact feasibility test. Merely forbidding the boundary by strict inequalities can lose attainment. For open center rules use the union of compact restrictions with additional clearance $1/j$ in fixed units, take the supremum of their optimum values and retain a maximizer only if some feasible point attains it.

Write $\lambda_k(s)$ for the stress at the first $k$ sites. With geometric work one, minimize plate bending and membrane work plus
$$
\sum_{j\le k} \left(n_jg(s_j)^2+k_{jX}\bar S_{jX}^2+k_{jY}\bar S_{jY}^2\right)
$$
where $g=w_1-w_2\ge0$ everywhere and $\bar S_j$ averages $\mathbf u_1-\mathbf u_2+(t_1\nabla w_1+t_2\nabla w_2)/2$ over the patch. Replace infinite rows by equalities. Use the supports of Stage 166. One free relative transverse translation gives $\sum F_{jY}=0$ at every prefix. Recompute equilibrium for each prefix. Eliminating each transverse row separately would discard shear interaction.

**Independent installation.** For each count use $\Lambda_k=\max_{P_k}\lambda_k$ and $O_k=P_k\cap\{\lambda_k=\Lambda_k\}$. These solve the original best-sites question even if there is no single optimal order. The following additional problem is useful when earlier bolts cannot move. It adapts the simultaneous cardinality objective of [Disser et al., Incremental Maximization via Continuization](https://arxiv.org/abs/2305.01310) to continuous constrained placement. No discrete competitive guarantee or historical priority is assumed.

**Installation without relocation.** On $P_n$ set
$$
\boxed{\rho_n=\max_{s\in P_n}\min_{1\le k\le n}
\frac{\lambda_k(s_{1:k})}{\Lambda_k}.} \tag{184.1}
$$
All denominators are positive. The largest relative shortfall at the best order is $1-\rho_n$. This choice uses stress, not the increment over the unbolted value. The same construction applies to prescribed positive targets instead of the $\Lambda_k$. If the preference is absolute shortfall, minimize $\max_k(\Lambda_k-\lambda_k)$ instead. The choice never changes the independent answers.

Compactness and continuity give attainment. Projection of any longer order onto its prefix proves $\rho_{n+1}\le\rho_n\le1$. Equality $\rho_n=1$ holds exactly when a chain of independent optimizers exists. For thresholds $t_k$ define
$$
D_n=P_n\cap\{\lambda_n\ge t_n\},\qquad
D_k=P_k\cap\{\lambda_k\ge t_k\}\cap\operatorname{pr}_{1:k}D_{k+1}.
$$
Backward induction proves that $D_k$ is precisely the set of acceptable prefixes extendible through the last threshold. At $t_k=\rho_n\Lambda_k$ this gives every permissible first site and every subsequent choice conditional on the installed sites. Retain the full ordered prefix in this recursion. Independent projections onto individual coordinates need not be mutually compatible.

## 2. Explicit analytical recovery and finite stress brackets

Use the finite polynomial upper functions $U_{kd}$ and strain lower functions $L_{kd}$ of Stage 168 on each prefix, starting after a common sufficient degree. Put $l_{kd}=\sup_{P_k}L_{kd}$ and $u_{kd}=\max_{P_k}U_{kd}$. Then
$$
\sup_{P_n}\min_k L_{kd}/u_{kd}\ \uparrow\ \rho_n,\qquad
\min\{1,\max_{P_n}\min_k U_{kd}/l_{kd}\}\ \downarrow\ \rho_n . \tag{184.2}
$$
For the lower bound evaluate at one true optimal order and pass to the limit in a finite minimum. For the upper use uniform upper convergence and positive lower denominators. No uniform lower convergence assumption is needed. All finite extrema admit real polynomial quantifiers with input data as parameters. This includes exact contact constraints in the limit and isolated packings. There is no mesh selection of bolt centers.

Let $r_d$ be the left side of (184.2). Define compact sets
$$
C_d=P_n\cap\bigcap_{k=1}^n\{U_{kd}(s_{1:k})\ge r_d l_{kd}\}.
$$
They decrease and their intersection is exactly the complete optimal-order set. For independent $O_k$ use $C_{kd}=P_k\cap\{U_{kd}\ge l_{kd}\}$. Each family converges in Hausdorff distance by compactness and nesting. For example a sequence of points staying a positive distance from the intersection would have a subsequential limit in every set, a contradiction. Thus for any requested coordinate box one can test exclusion by empty intersection with a finite outer set when the closed box misses all optimizers. For fixed thresholds in the recursion use $U_{kd}\ge t_k$ at each level. Projection commutes with these decreasing compact intersections by applying compactness to the fibers.

To specify one global coordinate vector without selecting arbitrary near-ties, set $C$ to the appropriate intersection. For $i=1,\ldots,2n$ in order $X_1,Y_1,\dots$ take
$$
q_i=\lim_{d\to\infty}\min\{s^{(i)}:s\in C_d,\ s^{(j)}=q_j\ (j<i)\}.
$$
Each fiber is nonempty by induction and its increasing minima converge to the exact fiber minimum by compactness. The independent formula uses $2k$ coordinates. These are ordered limits, not a promise of finite equality decisions. If identical bolts are interchangeable in the independent problem, permutations may be removed after recovery. Sorting a sequential solution can change its value.

## 3. Early geometric tests

For a fixed prefix, another center is possible exactly when the covering radius $\max_{z\in R}\min_{i\le k}|z-s_i|$ is at least $p$ under the basic spacing rules. Clip each nearest-site Voronoi cell to $R$. Its squared distance to its site is convex, so a maximum occurs at a vertex, including segment endpoints and singleton cells. Thus corners, boundary intersections and interior diagram vertices suffice. This is a one-step feasibility test only. It gives no mechanical optimality certificate. The exclusion geometry is related to [Benková, Harman and Müller, Privacy sets for constrained space-filling](https://arxiv.org/abs/1510.05284).

In particular if $k\pi p^2<|R|$, no $k$ open exclusion disks cover $R$. Every $k$-layout is extendible by one. Nonnegative added work on the common field space then gives $\Lambda_{k+1}\ge\Lambda_k$. Under the same inequality at $k=n-1$ every shorter prefix can reach count $n$. This does not prove that optimal prefixes remain optimal. Conversely, a drop $\Lambda_{k+1}<\Lambda_k$ forces every independent optimum at $k$ to be blocked. Stage 185 proves that a strict drop is physically possible in this model.

## 4. Separating geometric loss from incompatible objectives

Define $E_{k,n}=\max_{P_n}\lambda_k(s_{1:k})$. This is evaluated by (168.3) on the projected feasible set. It measures how good stage $k$ alone could be if future sites must fit. Then
$$
\rho_n\le\min_k E_{k,n}/\Lambda_k,\qquad
\Lambda_k-\lambda_k(s_{1:k})=(\Lambda_k-E_{k,n})+(E_{k,n}-\lambda_k(s_{1:k})).
$$
The first cost is forced by clearance and future capacity. The second accounts for the particular common order. Neither the two-sided placement formulas nor this decomposition requires the open one-bolt inverse coefficient.
