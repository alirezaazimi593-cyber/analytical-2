# Stage 156 — Eliminate the extra cone cutoff in the lower endpoint

[Moving loads](155_MOVING_LOAD.md) · [Upper endpoint](152_FORCE_BOUND.md) · [Admissibility](153_INVERSE_SCALES.md)

Use Stage 155 notation. Write $p_i=p(x_i)>0$, $t_i=r_i^2/(1+k_i)$ and $\alpha_i=p_i/t_i$. We need only the singular sequences approaching the hard image for which $\alpha_i\to0$. Define
$$
h_i(h_i+Dk_i)=r_i^2/p_i,\quad h_i>0,\qquad
\theta_i=\frac{Dk_i}{h_i+Dk_i}.
$$
Then $h_i\to\infty$ because $h_i(h_i+Dk_i)/(1+k_i)=1/\alpha_i$. For $s>0$ define
$$
W_\theta(s)=\frac{D}{4(1-\theta)s^3\sigma(\theta/[(1-\theta)s])^2}
\quad(0\le\theta<1),\qquad W_1(s)=\frac{D}{16s^2},
\quad B_\theta(s)=2\int_s^\infty W_\theta(v)\,dv .
$$
Use the unique root $B_\theta(\beta_\theta)=1$ and put
$$
m_\theta=\min_{s>\beta_\theta}\frac{s^2}{1-B_\theta(s)} .
$$
Then the Stage 120 threshold and Stage 153 cutoff obey
$$
\boxed{b(x_i)\sim h_i\beta_{\theta_i},\qquad
n_0(x_i)\sim h_i^2 m_{\theta_i}/p_i.}
\tag{156.1}
$$

## 1. Integral convergence

Stage 155 implies joint continuity of $W$ and two-sided comparison with $1/[s^2((1-\theta)s+\theta)]$. Thus $B$ is jointly continuous, strictly decreasing from infinity to zero with uniform endpoint bounds. Roots are continuous and bounded away from zero and infinity. The minimum exists and varies continuously since the ratio diverges at either end, uniformly near the moving lower boundary by continuity on compact sets.

More generally for **any** $l_i\to\infty$ put $e_i=r_i^2/[l_i(l_i+Dk_i)]$ and $\xi_i=Dk_i/(l_i+Dk_i)\to\xi$ after extraction. Then
$$
\frac{l_i a_i(l_i s)}{e_i}\to W_\xi(s),\qquad
\frac{p_i-j_{l_i s}(x_i)}{e_i}\to B_\xi(s).
\tag{156.2}
$$
The first follows by substitution in (155.1), uniformly on compact positive intervals by allowing $s_i\to s>0$. Its relative error against $W_{\xi_i}$ tends uniformly to zero even on each half-line $s\ge s_0>0$, since a violating sequence would still have $l_i s_i\to\infty$. The exact touching derivative $j'_f=2a_i(f)$ and pinned limit give the second by integration with an integrable bound $C/s^2$ above 1. This avoids differentiating a limiting equivalent.

## 2. Cutoff

Use $l_i=h_i$, $e_i=p_i$. On any extraction with $\theta_i\to\theta$, the strictly increasing normalized value $j_{h_i s}/p_i$ tends locally uniformly to $1-B_\theta(s)$. Bracketing proves the threshold equivalent. By (153.3) the sign change of $d_n$ occurs at
$$
n_0(x_i)=M+\inf_{j_f(x_i)>0}f^2/j_f(x_i)
$$
for large $i$. Indeed the dual minimum is attained, loads with nonpositive value give strictly positive objective since $j_0<0$, and above the displayed number some trial makes it negative. Compare with (153.5). The normalized infimum, multiplied by $p_i/h_i^2$, stays bounded by any fixed test above the crossing. Since $j_f\le p_i$ its near minimizers have bounded $s=f/h_i$. Bracketing excludes zero and convergence at the root excludes approach to the crossing. Local uniform convergence and comparison at a limiting minimizer prove (156.1), since $M p_i/h_i^2\to0$. This is a one-dimensional application of epi-convergence with compact minimizing sequences. For background see [Royset, dual functions and convergence](https://arxiv.org/abs/2404.18097). The estimates above supply the convergence directly.

## 3. Endpoint constants and exact substitution

| Limit | $B_\theta(s)$ | $b(x_i)$ equivalent | $n_0(x_i)$ equivalent |
|---|---|---|---|
| $\theta_i\to0$ | $\pi D/(6s^2)$ | $\sqrt{\pi D r_i^2/(6p_i)}$ | $2\pi D r_i^2/(3p_i^2)$ |
| $\theta_i\to1$ | $D/(8s)$ | $r_i^2/(8k_i p_i)$ | $27r_i^4/(256 k_i^2 p_i^3)$ |

For $B=A/s^2$ the minimizing $s$ is $\sqrt{2A}$, and for $B=A/s$ it is $3A/2$. In the two cases use respectively $h_i^2\sim r_i^2/p_i$ and $h_i\sim r_i^2/(Dk_i p_i)$.

In (153.6) keep $\mathcal M$ unchanged. For every subsequence paired with singular sources approaching $S$ with $n_i t_i\to\infty$ and $\alpha_i\to0$, require
$$
\limsup_i\frac{h_i^2 m_{\theta_i}}{n_i p_i}\le1.
$$
This is exactly the same admissibility condition by (156.1), including equality and infinite limsup. Compactness of $E$ allows extraction at a single $U$. Hence both extended endpoints use pinned projections and universal cells only. The substitution is for a limiting test. It does not decide the sign at each finite label when the ratio approaches one.
