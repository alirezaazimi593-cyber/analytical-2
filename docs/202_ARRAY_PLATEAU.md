# 202 — Normal-stiffness entry into the final optimal set for arrays

[Single pin](39_MODE_RESOLVED_CONTACT.md) · [Array shear](166_TWO_TO_MANY.md) · [Complement formula](195_DETERMINANT_SECTIONS.md)

The following reduction is exact for equal thicknesses, including continuum contact. It applies to every count and every aspect ratio, with zero, finite or hard shear. The final matrix section gives a finite algebraic calculation **given** linear response data in a specified range. It does not claim finite evaluation of the Green data.

## 1. Global ordering after the last increase

Use physical units, $t_1=t_2=t$, single-plate rigidity D and the bending form B of Stage 39. Let X be the nonempty compact feasible family at a fixed k or the finite union over all feasible counts through n. Apply the edge setbacks, interior patches and pairwise pitch of Stage 168. Use fixed shear data and normal stiffnesses $s a_j$ with $a_j>0$ and $0\le s\le\infty$. Put $v=(w_1+w_2)/2$, $g=w_1-w_2$. The bending and geometric forms split orthogonally, and every shear slope reading depends only on $t\nabla v$. Hence
$$
\lambda_P(s)=\min(c_P,r_P(s)),\qquad
r_P(s)=\min_{g\ge0,\ m[g]=1}
\{a[g]+s\sum_j a_j g(P_j)^2\},
$$
where $a[g]=DB[g]/2$, $m[g]=t\int g_X^2/2$. At infinity impose the pin equalities. The common quotient $c_P$ uses $2DB[v]$, all membrane terms and both shear components, with denominator $2t\int v_X^2$. The transverse translation is minimized only once for the whole array. The full quotient is bounded below by the lesser sector quotient by addition, and each pure sector is attainable separately.

For every P the function $r_P$ is **strictly increasing at every finite s** in the sense that $r_P(s')>r_P(s)$ whenever $s'>s$ and s is finite. Indeed $r_P(s)>\lambda_0$ for positive s by positivity of the sole free scalar first mode $\phi$. If a finite positive-s winner vanished at every pin, adding $\epsilon\phi$ is feasible. Its first variation requires $(\lambda_0-r_P(s))m(g,\phi)\ge0$, impossible since $m(g,\phi)=(t/2)(\pi/L)^2\int g\phi>0$. Thus every finite winner has a positive total spring reading. Testing the higher finite winner at the lower s gives strict increase. Insert an intermediate finite s for the hard endpoint. The argument does not require each individual pin to open.

Define
$$
H=\max_{P\in X}\min(c_P,r_P(\infty)),\qquad
A_H=\{P:c_P\ge H,\ r_P(\infty)\ge H\}.
$$
For $H>\lambda_0$ put $b_P=\infty$ when $r_P(\infty)=H$ on $A_H$. Otherwise $b_P$ is the unique positive solution of $r_P(b_P)=H$ there, by continuity and strict increase. When $H=\lambda_0$ put $b_P=0$ throughout $A_H$. Then the first attainment and all subsequent optimal layouts are
$$
\boxed{s_*=\min_{P\in A_H} b_P,\qquad
O(s)=\{P\in A_H:b_P\le s\}\quad(s\ge s_*).} \tag{202.1}
$$
Indeed $A_H$ is the hard optimum set. For finite s the sublevel condition on it is exactly $r_P(s)\ge H$, closed by Stage 168, so the extended minimum is attained. Monotonicity and the hard upper bound then prove the formula. At infinity all hard winners participate. Thus a finite final plateau exists exactly when $H=\lambda_0$ or at least one hard winner has $r_P(\infty)>H$. Once the final plateau starts, an optimal layout can never leave it when only s increases. No direct exchange of separated strict winners occurs within the plateau. Entry of additional ties and changes in active spacing labels can still occur. This conclusion does not require a unique limiting pressure or an inverse expansion.

## 2. A finite eigenvalue expression on the admissible branch

Let $\lambda_0<H<\lambda_2$, the second distinct free scalar stress. Normalize $m[\phi]=1$. Let $L_Pg=(\sqrt{a_j}g(P_j))_j$, $b=L_P\phi$ and let $R_H$ be the inverse of $a-Hm$ on the $m$-orthogonal complement of $\phi$. Form
$$
K=L_P R_H L_P^*,\qquad
d_P=\lambda_{\max}\left(\frac{bb^T}{H-\lambda_0}-K\right).
$$
If $d_P>0$ and the reconstructed field
$$
g_P=\phi-R_H L_P^*(d_P I+K)^{-1}b
$$
is nonnegative everywhere, then **$b_P=1/d_P$** for $P\in A_H$. To prove it, at $s>0$ complete the square on the complement with first coefficient one. The minimized bilateral target is
$$
-(H-\lambda_0)+b^T(s^{-1}I+K)^{-1}b .
$$
It is zero exactly when $s^{-1}I+K-bb^T/(H-\lambda_0)$ is positive semidefinite and singular, by the rank-one test with positive definite $s^{-1}I+K$. Its only positive candidate for $s^{-1}$ is $d_P$. Feasibility of the reconstructed field transfers equality to the cone, and strict increase proves uniqueness. If $d_P\le0$ or the field fails the sign test, do not infer a cone threshold from this matrix alone.

## 3. A nonempty regime of uniform validity

For fixed geometry and finitely many positive weight lists, as $H\downarrow\lambda_0$ the positive mode has a uniform positive minimum at admissible centers. Therefore $|b|^2$ is bounded below, K is bounded uniformly and $d_P\to+\infty$ uniformly. The columns of $R_H L_P^*$ have uniformly bounded first spatial derivatives by the longitudinal block estimate of Stage 194 Section 3 (only point readings are needed). The correction tends to zero in $C^1$, with zero end traces. Since $\phi\ge c\min(X,L-X)$, the sign test is automatic sufficiently close to $\lambda_0$.

For example scale a fixed finite shear pattern toward zero. Then $\max c_P$ tends to $\lambda_0$ by the common free trial, whereas $\min_P r_P(\infty)>\lambda_0$ by compactness, continuity and strict positivity at the pins. If $\max c_P>\lambda_0$ and the scale is small enough, $H=\max c_P$, $A_H=\arg\max c_P$ and
$$
s_*=\frac1{\max_{A_H} d_P},\qquad
O(s)=\{P\in A_H:d_P\ge 1/s\}\quad(s\ge s_*).
$$
This extends the one-bolt formula to interacting arrays with a single transverse balance. The matrix has dimension equal to the current bolt count. The common-sector maximization, response entries and the size of the small-shear interval are not supplied by bounded special-function calls. Outside the matrix regime (202.1) remains valid, without asserting a finite evaluation of its inputs.
