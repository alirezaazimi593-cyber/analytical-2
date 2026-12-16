# Stage 25 — Force signs, contact at the shear patch and finite normal saturation

[Stage 23 reference and notation](23_ONE_BOLT_COMMON_POLE.md) · [Stage 7 local analysis](07_LOCAL_CONTACT_AND_HARD_SITE.md) · [Stage 24 field series](24_ONE_BOLT_SERIES.md)

## 1. Hypotheses

Use the full two-field model of Stage 23. Let $\phi=\sin(qX)\Phi(Y)>0$ in the interior with $\int\phi_X^2=1$. The unequal plates have $t_1<t_2$, $D_i\propto t_i^3$ and free first stresses $\lambda_1<\lambda_2$. Put $T=t_1+t_2$ and $C=(t_1\lambda_1+t_2\lambda_2)/T$. At a fixed site $s=(x,y)$ assume

$$C<\sigma=\lambda(s)<\sigma_{\rm next}.$$

This includes every global optimum in the strong Stage 23 range. The statements below apply to each critical ray separately. Orient by the physical gap $g=w_1-w_2\ge0$ and use $G[W]=1$. Define

$$p_i=\int w_{i,X}\phi_X,\quad d=\sigma-\lambda_1,\quad e=\lambda_2-\sigma,\quad A=t_1d,\quad B=t_2 e.$$

Then $A>B>0$, $p_2\le p_1$ by integration by parts and $Bp_2^2\le Ap_1^2$ by positivity of all higher modes and connector work. The first coefficient $p_1$ cannot vanish. A positive or negative ray refers to its sign, not an arbitrary reversal of a unilateral solution.

Use the point normal spring $n=k_n$, and the averaged interface shear $\ell(W)=\overline{t_1 w_{1,X}+t_2 w_{2,X}}/2$ on the interior rectangle $A_s$. With axial restraint at the hinge and free relative transverse translation, both physical shear components are included and the transverse force vanishes. The axial force in the positive slip convention is $F=\ell(W)/(M_x+1/k_{sx})$. Take $1/k_{sx}=0$ at hard shear. Zero shear cannot reach this stress range. Put $L=T\overline{\phi_X}/2$.

## 2. Two force identities and branch separation

The common variation $(\phi,\phi)$ is reversible even at a hard pin. Its first variation gives

$$\boxed{FL=Ap_1-Bp_2.}\tag{S25.1}$$

For $p_1>0$ the right side is at least $(A-B)p_1$. For $p_1<0$ it is at most $-(A-\sqrt{AB})|p_1|$. Hence the two possible rays have **opposite axial force signs**. In the hinge half $L>0$, so the force has the sign of $p_1$; in the roller half the signs reverse. No midpoint can satisfy the hypothesis.

Let $\mathcal T(v)$ be the half first variation of free target work plus condensed shear, omitting the normal term, for a displacement increment with gap $v$. It is independent of the lift since common increments are reversible. The shear-free lift $(\phi,-t_1\phi/t_2)$ gives

$$\boxed{\mathcal T((T/t_2)\phi)=-t_1(dp_1+ep_2).}\tag{S25.2}$$

For the positive ray $dp_1+ep_2\ge(d-\sqrt{d e\,t_1/t_2})p_1>0$, using $A>B$ and $t_1<t_2$. For the negative ray both coefficients are negative. Consequently any finite nonnegative normal reaction $N$ satisfying $\mathcal T+N\delta_s\ge0$ on nonnegative gaps must obey, on a positive ray,

$$\boxed{N\ge \frac{t_1t_2}{T\phi(s)}
(d-\sqrt{de\,t_1/t_2})p_1>0.}\tag{S25.3}$$

For a finite spring $N=ng(s)$. In particular the bolt point is strictly open on every finite-normal positive ray in this regime. At a hard pin the bound applies when a finite supporting force exists. On a negative ray S25.2 is strictly positive even before adding any normal reaction. No positive lower bound for $N$ on that ray follows from this test.

## 3. Local equation valid across the shear footprint

Use the alternative lift $(D_2v,-D_1v)/(D_1+D_2)$. Put $D_r=D_1D_2/(D_1+D_2)$ and $\gamma=(t_1D_2-t_2D_1)/(2(D_1+D_2))>0$. On compact interior tests the exact distribution is

$$
\mathcal T=D_r\Delta^2 g+
\frac{\sigma}{D_1+D_2}(t_1D_2 w_{1,XX}-t_2D_1 w_{2,XX})
+\frac{\gamma F}{|A_s|}(\delta_{\rm right}-\delta_{\rm left}).
\tag{S25.4}
$$

The deltas here are length measures on the two vertical patch segments. Indeed integration of $v_X$ yields right trace minus left trace. The isotropic bending terms combine by two integrations by parts. The prestress density is locally square integrable. This derivation never inverts the common block, so the equation itself applies on both sides of $C$ and at $C$.

At finite normal stiffness $\mu=\mathcal T+ng(s)\delta_s$ is nonnegative by one-sided gap variations. At hard normal the same argument gives $\mu=\mathcal T$ away from the pin. In either case it is a locally finite positive measure there, supported on $g=0$ by reversible variations in the open set.

**Exclusion of a full-contact neighborhood.** For $F>0$ no point of the left vertical side, including either endpoint, has a full open neighborhood with $g=0$. For $F<0$ the same conclusion holds on the right. Otherwise the biharmonic term would vanish there, leaving a strictly negative line measure plus an absolutely continuous density, contradicting positivity. Any disk at an endpoint contains a positive length of the side. Thus the designated side is contained in the closure of the open-gap set. This does not assert pointwise positive gap all along the side. In particular at the strong reference optimum the positive ray selects the left side and the negative ray selects the right.

**No pressure atoms even on the patch perimeter.** At an ordinary interior contact point $z_0$ away from a hard pin, the line terms have no atoms, even at their endpoints. At a finite spring with $g(s)=0$ its force vanishes. Localize S25.4 and convolve with $\Gamma_R(z)=|z|^2\log(|z|/R)/(8\pi)$. A pressure atom $m>0$ contributes $-m r^2\log(R/r)/(8\pi D_r)$ at distance $r$. After subtracting the affine part, every remaining finite signed measure with no atom there contributes $o(r^2\log(R/r))$: apply the Stage 7 inner/outer split to its total variation, bounding the inner mass on radius $2r$ and using dominated convergence outside. The regular remainder is locally $C^{2,\alpha}$ for $0<\alpha<1$. The total affine part vanishes by nonnegativity and contact. A positive atom would force a negative gap. This extends the interior non-atomicity result to the footprint edges and corners. It says nothing about atoms on the plate boundary.

## 4. Hard normal pin and exact saturation test

Fix the site and shear. Let $H=\lambda(s;\infty)$ satisfy $C<H<\sigma_{\rm next}$. All statements in this section concern this fixed site. A finite supporting force means a number $N\ge0$ with $\mathcal T+N\delta_s$ nonnegative on the whole nonnegative gap cone at the hard critical field.

On either ray finite punctured pressure mass in some pin neighborhood is equivalent to existence of a finite supporting force. In fact extend the finite measure with zero mass at the pin. The difference is supported at the point and belongs locally to $H^{-2}$; in two dimensions only a multiple of the delta is possible, since a first derivative already has logarithmically divergent squared Fourier norm with weight $(1+|\xi|^2)^{-2}$. Its coefficient cannot be positive by the same local nonnegativity argument as in Section 3. Write it as $-N_*$. A cutoff equal to one near the pin gives global positivity after adding $N_*\delta_s$, by splitting each nonnegative test into local and exterior parts. Any smaller reaction leaves a negative atom. Conversely a finite supporting force immediately bounds punctured mass.

For $N_*>0$ the same expansion gives, uniformly in angle,

$$g(s+z)=\frac{N_*}{8\pi D_r}|z|^2\log(R/|z|)+o(|z|^2\log(R/|z|)).\tag{S25.5}$$

The pin is then an isolated contact point. Isolation conversely implies finite punctured mass. On the **positive** ray S25.3 excludes $N_*=0$, so isolation, finite punctured mass and a finite supporting reaction are equivalent even above the common stress. On a negative ray the zero-reaction case must be retained.

**Finite saturation theorem.** A finite $n_0$ exists with $\lambda(s;n_0)=H$ if and only if the hard critical set consists solely of the negative ray and that ray satisfies $\mathcal T\ge0$ on the entire nonnegative cone (equivalently $N_*=0$).

Proof. If a finite spring attains $H$, every hard critical field remains critical for it because its gap at the pin is zero. Its finite normal force vanishes. S25.3 eliminates the positive ray and first variation yields the stated inequality. Conversely, fix the signed thin-carrier amplitude at $-1$ by positive scaling. At target $H$ the complement is coercive. The derivative inequality gives global minimality of the negative field on this convex section even at $n=0$, since the work difference is the derivative plus nonnegative complementary work. On the positive section the hard minimum is strictly positive by attainment and absence of a positive null ray. Its finite-penalty minima increase to that value: compare with a hard feasible common field, use boundedness in the complement, $g(s)\to0$, weak compactness and lower semicontinuity. Some finite penalty therefore makes the positive section stable. Zero carrier is strictly stable. This proves sufficiency. Stage 23 gives at most one ray per sign.

Moreover $\lambda(s;n)$ is nondecreasing and concave for finite $n$ as an infimum of affine functions, with limit $H$ by penalty compactness. Equality at two distinct finite stiffnesses forces a constant tail. Thus outside the stated exceptional case it is strictly increasing all the way to the hard limit. The theorem is a criterion on the hard field, not evidence that the exceptional case occurs at the reference optimizer.

## 5. Quantitative consequences for the reference

Use the Stage 23 bounds $.523<\sigma<.583$ MPa at a strong optimum, $\lambda_1\in(.164,.166)$, $\lambda_2=4\lambda_1$, $\sigma_{\rm next}>.65$, $t_1=1,t_2=2$. With $G[W]=1$, spectral comparison yields

$$|p_1|^2\ge\frac{.65-\sigma}{.65-\lambda_1}>.36^2.$$

Also $d>.357$, $e<.141$, $\|\phi\|_\infty<1.2$ by the Stage 22 normalization and $q<.00315$. The functions $d-\sqrt{2de}$ and $d-\sqrt{de/2}$ increase in $d$ and decrease in $e$ here. Equations S25.1–3 give

$$\boxed{|F|>2.4\ \text{on either ray},\qquad N>.039\ \text{on a positive ray with finite reaction}.}\tag{S25.6}$$

These are modal quantities in the repository's mm–N normalization, not physical bolt loads at a prescribed deflection. In particular for finite $n$ the positive-ray opening exceeds $.039/n$ in that normalization.

A global consequence uses $a=1/k_{sx}$, $0\le a\le 1/500000$, fixed $n\ge100000$ including hard normal, and optimum stress $\Lambda(a)$. For $a_1<a_2$, take an optimal site at $a_2$. At that fixed site the stress throughout $[a_1,a_2]$ stays above .523 by monotonicity and below .583 by the global bound. It is Lipschitz there since $M_x>0$ and normalized minimizing fields have bounded bending energy. At a differentiability point, comparison with a fixed normalized minimizing field on both sides gives derivative $-F^2$. Integrating and optimizing at $a_1$ gives

$$\boxed{\Lambda(a_1)-\Lambda(a_2)\ge 5.76(a_2-a_1).}\tag{S25.7}$$

This bound survives site changes and sign ties. For example changing physical shear from 500000 N/mm to hard shear improves the optimal stress by at least 0.00001152 MPa. This lower bound is not an estimate of the actual gain.

## 6. Verification and limits

Run **python verification/signs25.py** with assertions enabled. It verifies the interval constants using the existing Stage 22 implementation and checks 13,969 positive and 2,169 negative admissible coefficient samples at a representative free level. The samples test signs only; the symbolic inequalities supply the proof. Earlier global stress bounds are reused. The side exclusion localizes opening without evaluating the entire free boundary. The saturation criterion still requires the hard field. No finite closed maximizing coordinate, universal uniqueness proof or numerical contact map follows from this stage.
