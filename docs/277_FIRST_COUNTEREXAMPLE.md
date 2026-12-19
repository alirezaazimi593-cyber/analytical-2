# 277 — A finite pin force with no unique inverse-stiffness coefficient

[Plate space](274_TRACE_PLATES.md) · [Correction cost](276_PIN_REPAIR.md) · [Second limit](278_SECOND_COUNTEREXAMPLE.md)

Use $M(l)=1+d(l)/l$, $d(l)=d_0+d_1\sin(\log l)$ with $0<d_-=d_0-d_1<d_+=d_0+d_1<C/b$. Choose the parameters in [275](275_GAP_CONSTRUCTION.md) with this profile. In particular $a d_+<C$. Define $L_n^*=(\log n)/2$. Then

$$
\boxed{n(H-\lambda_n)=\frac{F^2}{G_0}
\left(\frac{C}{C-a d(L_n^*)}\right)^2+o(1).} \tag{277.1}
$$

The complete cluster interval has endpoints obtained by substituting $d_-,d_+$. Even constant positive d in the same range gives a coefficient strictly above the squared least normalized force.

## Rigid problem and least force

The top midpoint forces $z\ge0$. If $\alpha\le0$, evaluating at $\pm r_0$ gives $z\ge|\alpha|\phi(r_0)+r_0|t|$. Thus for $q=0$ a sufficiently large K in (274.1) ensures strict positivity except for the zero field. For $\alpha>0$ scale to one. For each fixed small $t_0>0$, $|t|\ge t_0$ implies $z\ge c|t|$ by testing at a fixed small opposing x where $\phi(x)\le t_0|x|/2$. Again large K suffices. For small nonzero t, [275](275_GAP_CONSTRUCTION.md) and (276.1) with $q=0$ give

$$
Q\ge (C-a d_+-o(1))m .
$$

This small-t estimate holds independently of $K\ge0$, so choose $t_0$ first. At zero tilt (274.1) gives equality only on U after scaling. Thus H is exactly the rigid minimum, with unique positive ray.

Polarization gives $Q(U,Y)+F g_Y(0)=2a z_Y\ge0$ on the cone. A positive clamped gap bump at the pin forces any supporting force to be at least F in this scaling. Hence the least force for the unit-work winner is $F/\sqrt{G_0}$. The residual is a positive evaluation at the top midpoint, with no residual pressure near the pin. The explicit local gap has no singular term of degree $3/2$.

Unit-work soft winners exist by coercivity and compactness. Their bounded energies imply $q\to0$, so every weak cluster point is the unique normalized rigid minimum by compactness of G. Convergence of A then gives strong convergence. Rescaling to $\alpha=1$ gives $G\to G_0$.

## Matching both sides

In that scaling $Q+nq^2\le0$. Write $X_n=nm$, $P_n=nq$ with $m=0$ at zero tilt. Then

$$
P_n^2\le 2FP_n+O(X_n).
$$

If $X_n\to\infty$ on a subsequence then $q/m\to0$. Dividing the energy by m and applying (276.1) contradicts $C>a d_+$. Both variables are bounded.

Take subsequential limits $X_n\to X$, $P_n\to P$, $a d(L_n^*)\to k$. For $X>0$ taking logarithms gives $L_t/L_n^*\to1$ and hence $a d(L_t)\to k$. Equation (276.1) bounds the scaled gain $-n(Q+nq^2)$ above in the limit by

$$
2FP-P^2+kX-C\left(\sqrt X-\sqrt{2FP/C}\right)_+^2 .
$$

For $X=0$ the same bound follows by dropping nonnegative terms. Maximizing first over $\sqrt X$ and then P gives

$$
P_*=\frac{FC}{C-k},\qquad
\sqrt{X_*}=\frac{C}{C-k}\sqrt{2FP_*/C},\qquad
\max=P_*^2 .
$$

For recovery choose the small positive solution of $nt^2/L_t=X_*$, set $z=W_*(t)$, $R=0$ and use [276](276_PIN_REPAIR.md) with $s=(C-k)/C$. Then $nq=P_*$, $nKz^2\to0$ and the upper bound is attained asymptotically. Both comparison denominators tend to $G_0$. This proves (277.1) on every phase subsequence. Uniqueness of the scalar maximizer gives the corresponding normalized soft force $n g(0)=P_*/\sqrt{G_0}+o(1)$ on that subsequence. All phases occur even for integer stiffness indices by rounding the inverse phase sequence.
