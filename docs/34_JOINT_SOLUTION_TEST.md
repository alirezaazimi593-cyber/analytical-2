# Stage 34 — One scalar test for the optimal stress, sites and ray-specific gap

[Trial density and box construction](24_ONE_BOLT_SERIES.md) · [Cell coordinates](33_CRITICAL_FIELD_COORDINATES.md) · [Rational trial code](../verification/probes34.py)

## 1. Scope

For the fully overlapping rectangular family of Stage 33 this note gives one scalar zero test for the entire graph of optimal sites, their critical rays and the gap at any query point. It also recovers the gap itself from a scalar series without taking a numerical derivative. The coefficients require only finite polynomial integration, arithmetic, order comparisons and the prescribed geometry. No free spectral root, inverse plate operator, contact mesh multiplier, or maximizing site is required as an input to a coefficient.

The exact test uses an infinite series. The zero set of that series is not a finite closed evaluation of its coordinates. In particular, this construction does not circumvent the class exclusions of Stage 32.

Keep arbitrary positive $L,b,E,t_1,t_2$, $0<\nu<1/2$, the simply supported transverse ends and free longitudinal edges, common axial stress, gap $g=w_1-w_2\ge0$, and the Stage 4 in-plane convention. Coordinates are physical and measured from the lower left. A compact site rectangle $S$ keeps the patch strictly interior. Total twice-stored work is
$$
\mathcal A_s=\mathcal E+n g(s)^2+k S_X^2,\qquad
S_j=\overline{u_{1j}-u_{2j}}+\tfrac12\overline{t_1 w_{1,j}+t_2 w_{2,j}}.
$$
Here $\mathcal E$ includes the full membrane and bending terms of Stage 31. Both physical shear components enter before a relative transverse translation cancels $S_Y$. The axial stiffness $k$ is physical. A hard row is constrained to zero and omitted from work. Let $G$ be geometric work. On the Stage 33 grid keep the actual cell averages $CW$ of each longitudinal slope and use the weighted Euclidean inner product with weights $t_i|B|$ on cells $B$. This is isometric to the square-root-scaled coordinates there.

Define $R[W]=G[W]-\|CW\|^2$. The explicit constants $U,e$ of Stage 33 satisfy

$$
0<l_0=\frac{9(1-\nu^2)}{L^2}\min_i\frac{D_i}{t_i}
\le\lambda(s)<U,\qquad
0\le R\le e\mathcal A_s,\qquad Ue\le\tfrac12 .
$$

The lower bound follows from completing the bending square and using the zero longitudinal mean of each slope. Use the same grid at every site and for every stiffness. Write $\lambda_*=\max_{s\in S}\lambda(s)$.

## 2. Finite coefficient list

Enumerate the Stage 24 trials $Y_i(s)$ including both signs of the common field, positive Bernstein gap factors, and all rational polynomial membrane degrees. At hard normal use the squared-distance factor at the moving site. For hard axial slip correct the axial displacement by $-XS_X/x$ on plate 1. The nonzero bending trials form a dense family for every feasible field with nonzero bending. In all maxima below also allow zero. A pure membrane field can be approximated by adding an arbitrarily small common bending field before applying any hard correction.

For each trial compute $A_i=\mathcal A_s[Y_i]$, $G_i=G[Y_i]$, $c_i=CY_i$, $r_i=G_i-\|c_i\|^2$, and $g_i=g_{Y_i}(z)$ at a query point $z$. All are explicit piecewise rational functions of data and coordinates (the grid counts are integers). For $l_0\le\tau\le U$, $\|\theta\|=1$, real query value $a$ and penalty $\alpha\ge0$, put

$$
P_{i,\alpha}(a)=
\frac{[\tau\langle\theta,c_i\rangle+\alpha a g_i]_+^2}
{A_i-\tau r_i+\alpha g_i^2}-\alpha a^2,\qquad
P^{(j)}_\alpha(a)=\max\{-\alpha a^2,P_{1,\alpha},\ldots,P_{j,\alpha}\}.
\tag{AB1}
$$

The denominator is at least $A_i/2$. Define $P_\alpha(a)$ by the initial value plus the series of consecutive increments of $P^{(j)}_\alpha$. The increments are nonnegative. Put $P_0=P_0(0)$. For clarity, $P_0$ is an unpenalized support value and does not denote a pressure.

To prove AB1, maximize along the feasible ray $rY_i$, $r\ge0$, the objective

$$
2\tau\langle\theta,CW\rangle-\mathcal A_s[W]+\tau R[W]
-\alpha(g_W(z)-a)^2 .
\tag{AB2}
$$

Its maximizing scale is the positive part in AB1 divided by the denominator. The penalty probes the solution mathematically; it is not an added physical fastener. Taking the dense list gives the exact maximum because the negative quadratic part is coercive. Strict concavity on the closed feasible cone gives a unique maximizer for each probe, with rigid translations fixed. In particular, even if the unperturbed buckling problem has ties, the unpenalized objective at a specified $\theta$ has one maximizer, denoted $p$.

For fixed finite $\alpha$, convergence is uniform on compact sets of $(s,\tau,\theta,z,a)$ with the indicated constraints. Indeed the continuous finite maxima increase to a continuous function. Lower semicontinuity of the limit follows from these maxima. For upper semicontinuity take maximizing fields along converging inputs. Uniform coercivity gives bounded bending and membrane fields modulo translation, by the end constraints and membrane Korn inequality. Weak subsequences yield strong convergence in bending $H^1$ and uniform convergence of the bending displacements. The membrane displacements converge in $L^2$ after gauge fixing. Moving averages and point observations therefore converge, all hard constraints persist, and upper semicontinuity follows from the sign of the elastic term. Compact monotone convergence now applies.

## 3. A single residual including the optimum

Let $q_j(s)=\min_{i\le j} A_i/G_i$, initialized with a nonzero common trial. Let $b_j$ be the descending global Bernstein upper bounds of R1 on the full site rectangle with zero tilt, using at most the first $j$ trials and $j$ subdivisions in depth. In particular
$$q_j(s)\downarrow\lambda(s),\qquad b_j\downarrow\lambda_*.$$
All site comparisons in $b_j$ are over finite lists of boxes and coefficients. No unknown lower bound on the optimum is used.

For any fixed $\alpha>0$ define
$$
D_j=|b_j-\tau|+|q_j(s)-\tau|+
|\tau-P^{(j)}_\alpha(a)|.
\qquad
\mathcal D=D_1+\sum_{j\ge1}(D_{j+1}-D_j).
\tag{AB3}
$$

Here $D_j$ denotes a residual, distinct from plate rigidity. This telescoping series converges absolutely with uniformly vanishing absolute tails on the compact input sets above. Indeed the sum of absolute changes from index $j$ is bounded by
$(b_j-\lambda_*)+(q_j-\lambda(s))+(P_\alpha-P^{(j)}_\alpha)$ by the reverse triangle inequality. These three quantities tend uniformly to zero. This argument proves convergence and does not make the last increment a certified error estimate.

The full solution graph has the exact characterization

$$
\boxed{\mathcal D=0
\quad\Longleftrightarrow\quad
\tau=\lambda_*=\lambda(s),\quad
\exists\, V\ {\rm critical\ at}\ s:\ CV=\theta,\quad g_V(z)=a.}\tag{AB4}
$$

**Proof.** The first two terms impose optimality and the correct stress. At that stress rewrite AB2 as
$$
\tau-\{\mathcal A_s[W]-\tau G[W]\}
-\tau\|CW-\theta\|^2-\alpha(g_W(z)-a)^2 .
$$
Each subtracted quantity is nonnegative on the physical cone. The attained maximum is $\tau$ precisely when all vanish. The unit direction excludes the zero field. Conversely every critical ray admits a unique scaling to $\|CV\|=1$ by AA2 and gives equality with its own gap value. The field with that cell vector is unique. This reasoning never presumes one free negative mode or a smooth contact front.

For ordinary fixed-site analysis drop the first term. For site and ray recovery without a specified gap take $\alpha=0$. Site coordinates can alternatively be selected by the tilted series R2–R4. If several gap values at different points are prescribed simultaneously, replace $\alpha g_i^2,\alpha a g_i,\alpha a^2$ in AB1 by the corresponding sums. The same proof holds. Keeping $\theta$ fixed ensures that every point refers to the same mode, even at exact ties.

## 4. Gap, contact and boundary with no directional differentiation

At a realized $(s,\tau,\theta)$, write $V$ for its unit-cell critical field. For any feasible $Y$, expansion around the maximizer of the unpenalized AB2 gives
$$
\tau-\mathrm{AB2}_0(Y)\ge(\mathcal A_s-\tau R)[V-Y].
$$
The linear term has the correct sign by feasible one-sided variation. Let $B_z$ be the explicit trace constant of AA4 and set $b_z=B_z/(1-\tau e)$. Then $|g_V(z)-g_Y(z)|^2\le b_z(\mathcal A_s-\tau R)[V-Y]$. Minimizing the sum of this quadratic lower cost and the scalar observation penalty, and separately testing $V$, gives

$$
\boxed{\frac{\alpha}{1+\alpha b_z}\,(g_V(z)-a)^2
\le \tau-P_\alpha(a)\le \alpha(g_V(z)-a)^2.}\tag{AB5}
$$

For $b_z=0$ the observation is identically zero and the formula holds by direct substitution. In particular the entire zero-gap set is $\{z:P_\alpha(0)=\tau\}$ for **any single positive** probe weight. Its relative boundary in the open plate is the spatial free boundary. At an interior contact point this means every neighborhood contains a point with $P_\alpha(0)<\tau$. A zero-gap region need not carry positive contact pressure.

To recover the gap itself put $E_\alpha=(\tau-P_\alpha(0))/\alpha$. The value is the infimum of $g_Y(z)^2+(\tau-\mathrm{AB2}_0(Y))/\alpha$, so increases as $\alpha$ decreases. For any positive $\alpha_0$ and $\alpha_j=2^{-j}\alpha_0$,

$$
g_V(z)=\sqrt{E_{\alpha_0}+\sum_{j=0}^\infty
(E_{\alpha_{j+1}}-E_{\alpha_j})},\qquad
\sqrt{E_\alpha}\le g_V(z)\le\sqrt{(1+\alpha b_z)E_\alpha}.
\tag{AB6}
$$

The bounds rely on the exact support value. In a finite calculation use an upper support bound in the lower gap bound and a lower support bound in the upper gap bound. One such upper calculation uses the Stage 33 relaxed form with the linear functional in AB2 and the added positive point penalty, including the point row in the finite span. A trial alone gives a lower support bound. These formulas do not decide zero by a floating-point equality test.

For any bounded signed linear observation $L$, replace $g$ by $L$ in the probe. With any fixed nonzero offset $a$, subtract the small-weight limits of $(\tau-P_\alpha(a))/\alpha$ and $(\tau-P_\alpha(-a))/\alpha$ in the order minus-offset minus plus-offset, and divide by $4a$. The result is $L(V)$. This recovers signed axial slip and hence finite axial force. At finite normal stiffness the restoring magnitude is $n g_V(s)$. A zero hard slip does not imply a zero reaction, and no finite hard normal reaction is assumed. The probe extension requires a bounded observation and the corresponding trial evaluation.

## 5. What is implemented

Run **python verification/probes34.py** alongside **cells33.py**, with assertions enabled. It assembles the actual polynomial plate, membrane, normal and shear work and evaluates AB1 on a supplied finite list using rational arithmetic. Use exact rational inputs. It assumes the caller supplies admissible polynomial fields, including nonnegative gap, end traces and axial hinge restraints; it verifies the hard normal value, corrects hard axial slip and checks the cell remainder bound. It uses unweighted slope coordinates with the weights stored separately. Unit norm of the requested direction is required for AB4–AB6, not for the ray maximization AB1.

The checks cover 36 physical trial dictionaries across equal and unequal thickness, zero/finite/hard stiffness and two longitudinal positions, plus 11 rational unit directions of an auxiliary tied problem. The physical checks test assembly and finite-list envelope identities, not solved plate eigenvalues. The full infinite trial enumeration and the entire global zero set are not computed by this file.

AB4 is a single convergent scalar criterion for all optima and mode-specific gaps, not a finite closed expression. The obstruction results of Stages 27, 30 and 32 apply to their stated classes. An unrestricted finite special-function evaluation remains open.
