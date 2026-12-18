# Stage 150 — Removing the nearest-contact hypothesis at and above logarithmic force

[Pressure tail](133_PRESSURE_TAIL.md) · [Sub-spring comparison](131_UNBOUNDED_FORCE.md) · [Positive logarithmic case](137_PHYSICAL_CELL_MATCH.md) · [Classification](148_ALL_BALANCED_CELLS.md) · [Repair](149_PIN_REPAIR.md)

Use the same whole-plate model and fixed site and shear as in Stage 149. Let $W_i$ be actual normalized winners converging strongly to a hard mode of finite force $F\ge0$ at zero maximal flux. Suppose $N_i\to\infty$. No lower bound on the distance $l_i$ to the nearest zero is imposed. All logarithms use fixed reference units. Put $\rho_i=\sqrt{D_r/n_i}$, $L_i=\log(1/\rho_i)$ and $z_i=l_i/\rho_i$. Stage 78 gives $z_i=O(1)$.

## 1. Alternatives in physical variables

* If $L_i/N_i\to\tau<\infty$, then $z_i$ stays bounded away from zero and every extracted far matrix is $A=F\tau I/(8\pi)$. If $F\tau=0$, the whole sequence satisfies
$$
\boxed{ z_i\to\sqrt{6\pi},\quad
\frac{n_i(p_i+\delta_i)}{N_i^2}\to2,\quad
\frac{\sqrt{D_r n_i}}{N_i^2}|P(x_i)|\to\sqrt{6/\pi}.}
\tag{150.1}
$$
This includes $F=0$ with forces just of logarithmic order. If $F\tau>0$, Stage 135 gives one cell up to rotation and Stage 149 gives a unique scalar repair coefficient by rotation invariance.
* If $L_i/N_i\to\infty$ and $F>0$, then
$$
\boxed{z_i^2\sim \frac{8\pi N_i}{F L_i},\qquad
\frac{n_i(p_i+\delta_i)}{N_i^2}\to3.}
\tag{150.2}
$$
* If $F=0$ and $L_i/N_i\to\infty$, a sub-spring subsequence $z_i\to0$ must satisfy $z_i^2 L_i/N_i\to\infty$. The alternatives above do not decide its existence.

Here $p_i$ is the hard-source margin, not the physical normal force. These are conditional laws along unbounded-force sequences, not an assertion of their occurrence.

## 2. Scalar curvature before extraction

Use (132.3) on the spring scale with any fixed smooth nonnegative cutoff $\chi$ supported in the interior disk, one near the pin. Write
$$
c_i=(N_i-m_i)L_i/N_i+J_i,\qquad
m_i=\int\chi\,d\mu_i,\qquad
J_i=\int\log^+|\eta|\,d\nu_i,\quad
\nu_i=N_i^{-1}(\xi\mapsto(\xi-s)/\rho_i)_\#(\chi\mu_i).
$$
The bounds (132.1)–(132.3) preceding the compactness step require no comparable-scale assumption. In particular (132.3) has the form $8\pi u_i(Z)=8\pi+8\pi b_i\cdot Z+c_i|Z|^2+E_i(Z)$ with the errors uniformly precompact in local $C^1$ and $E_i(0)=0$. At a nearest zero $Z_i$ use the value minus the radial Euler derivative to obtain
$$
c_i z_i^2=8\pi+E_i(Z_i)-Z_i\cdot\nabla E_i(Z_i).
\tag{150.3}
$$
Thus bounded $c_i$ prevents $z_i\to0$, while $c_i\to+\infty$ forces $z_i\to0$ and $c_i z_i^2\to8\pi$.

The mass difference satisfies $m_i-N_i\to m_H-F$ where $m_H=\int\chi\,d\mu_H$ and $\mu_H$ is the punctured hard pressure extended without atom at the pin. This follows by testing the physical equation with the fixed cutoff and passing by strong convergence. For $F>0$ take the cutoff inside the isolated positive-gap neighborhood. Then $m_H=0$ and the floor-free tail bound (133.3) yields $J_i=O(1)$ and uniform log integrability. Its proof uses only the differentiated physical coefficient, $a_i/N_i=1/n_i$, bounded normalized mass, the contact inequalities at radii at least $2\rho_i$, and the sign of the mass difference. In particular it does not require a positive lower bound on $z_i$. This gives (150.2) by (150.3) and (131.3). For bounded $L_i/N_i$ it gives comparability, and $c_i-J_i\to F\tau$ gives the claimed matrix by Stages 132–133.

## 3. Removing the fixed floor when the hard force vanishes

For $F=0$ let $\varepsilon>0$. Choose a fixed cutoff with $m_H<\varepsilon$ and then a smaller fixed radius $r_0$ in its plateau so that the regular error in the differentiated coefficient of Stage 133 is at most $\varepsilon$ inside $r_0$. This choice is possible by (132.2) for this cutoff. Eventually $|m_i-N_i|\le2\varepsilon$. For the restricted tail $T_i^0(R)=\nu_i\{R\le|\eta|\le r_0/\rho_i\}$ the argument of Stage 133 now gives
$$
T_i^0(R)\le C R^{-\alpha}+ C\varepsilon/N_i,\qquad R\ge2 ,
\tag{150.4}
$$
with $C,\alpha>0$ independent of $\varepsilon$ after taking $i$ sufficiently large depending on it. Indeed the normalized radial derivative is bounded by an absolute constant since $m_i/N_i\le2$ and the kernel derivative is bounded. At contacts the resulting upper bound on the integral of the derivative kernel is $C\log(2R)/R+3\varepsilon/N_i$. Exterior sources have nonnegative kernel there. Integrating on the restricted measure and using the reciprocal lower bound gives the same layer-cake inequality as (133.2) with additive term $3\varepsilon/N_i$. The differential inequality is linear and the initial mass is at most two, giving (150.4). Outside the smaller disk the cutoff mass converges to at most $\varepsilon$ in upper limit by weak convergence away from the pin, using a radius with null boundary mass. Thus the full tail obeys the same estimate with a larger absolute constant.

If $L_i/N_i\to\infty$, integrating the tail to the support bound $C_\chi/\rho_i$ gives $0\le J_i\le C+C\varepsilon(L_i+O_\chi(1))/N_i$. Hence $\limsup |c_i|N_i/L_i\le C'\varepsilon$. Changing between two fixed admissible cutoffs changes $c_i$ by $O_{\chi,\chi'}(1/N_i)$ since the difference integrates only the physical log radius away from the pin. Therefore $c_i=o(L_i/N_i)$ for any fixed cutoff. Equation (150.3) gives the claimed necessary sub-spring condition.

If $L_i/N_i$ is bounded, (150.4) first gives bounded $c_i$ at a fixed cutoff, hence comparability. For any extracted cell the regular quadratic remainder vanishes after division by $N_i$ and the scaled probabilities are tight. Thus $8\pi A=(\lim c_i-J)I$ with $J$ the limiting cell log moment. For the small cutoff, truncate the log at $\log R$ and pass to the limit. The excess over the truncation is at most $C R^{-\alpha}+ C\varepsilon (L_i+O_\chi(1))/N_i$ by (150.4). The limiting cell is unchanged by the cutoff. Letting $R\to\infty$ gives $\limsup |J_i-J|\le C\varepsilon\sup_i(L_i/N_i)$ after discarding any finite initial segment. The mass term has the same type of bound. Cutoff independence of $\lim c_i$ and then $\varepsilon\downarrow0$ prove $A=0$. The exact normalized slit and (149.2)–(149.3) now prove (150.1).

## 4. Remaining global issue

The calculation determines the regime and scalar data above without guessing the distance scale. It does not control $p_i$ as a function of proximity to all hard maximizing sources. It therefore does not prove uniform force boundedness or equality of the inverse endpoints in the general zero-flux geometry. For the finite-stiffness and hard-limit forward fields and the full optimal site set see [Stage 116](116_FIELD_AND_CONTACT.md).
