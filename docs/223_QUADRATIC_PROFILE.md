# 223 — A matched-scale law at zero reaction, including oscillating coefficients

[Sharp transport](222_SHARP_TRANSPORT.md) · [Cell response](151_HARD_RESPONSE.md) · [Dual comparison](153_INVERSE_SCALES.md)

## 1. Hypotheses and output

Use Stage 222 and assume every hard winner has zero reaction. Let
$$
 \Delta(h)=\max_{|y|=h}[H-H_y]_+,\quad
 d(h)=\Delta(h)/h^2,\qquad \limsup_{h\downarrow0}d(h)<\infty .
$$
Use the hard source data of Stage 151. Write $r=|P(x)|>0$ and $k(x)$ for its circle mean (distinct from the physical axial coefficient). Impose the following profile condition only on sequences $x\to BU$ with $p(x)/r^2$ bounded above:

1. Their circle means remain bounded.
2. Every extracted Stage 151 far matrix D and flux direction q satisfy $Dq=0$.

This includes a zero far matrix or a flat direction of a rank-one matrix. The condition uses the measured D, not just the hard Hessian. No assertion is made that all physical records meet it. Put $a_0=\pi D_r/6$, $h_n=2\sqrt{a_0/n}$. Then
$$
 \boxed{n(H-\lambda_n)=n\Delta(h_n)+o(1)
        =4a_0 d(h_n)+o(1).} \tag{223.1}
$$
Consequently the inverse coefficient exists exactly when the directional maximum drop has a quadratic coefficient. Its two endpoints are $4a_0\liminf d$ and $4a_0\limsup d$. In particular if the displaced stress admits a second-order expansion with Hessian M at zero flux then the answer is $2a_0[-\lambda_{\min}(M)]_+$. This covers a nonflat negative curvature as well as a vanishing drop, subject to the profile hypotheses. It is distinct from the positive-reaction logarithmic scale.

## 2. Proof

Stage 222 and compactness imply $p\ge c r^2$ for all singular sources close to the compact hard source set S. Otherwise a contradicting sequence has a subsequence converging to some BU. In particular the force bound of Stage 152 holds. For a fixed small neighborhood of S set
$$
 J(h)=\sup_{\operatorname{dist}(x,S)\le\delta}
 [h|P(x)|-p(x)]_+ .
$$
For this auxiliary formula use a **normalized source slice**: restrict the supremum to $G[V_x]=1$. This removes radial multiples in $p^{-1}(0)$ outside S. Normalize by dividing x by $\sqrt{G[V_x]}$ when needed: $V_x$ is homogeneous of degree one, P and p of degree two. Positive terms with $h\to0$ localize to S by compactness, since the normalized zero set is S. They have $r=O(h)$ and $p=O(h^2)$.

We claim $\Delta(h)=J(h)+o(h^2)$. For the upper bound take a positive-drop displaced optimizer along any sequence with positive scaled limsup. After extraction it converges strongly to U by the moving-pin compactness of Stage 158. Use the upper comparison of Stage 222 with fixed tolerance, then normalize the resulting x as above. This multiplies the positive part by a factor tending to one. The error is bounded by a constant times the tolerance times $h^2$. For the lower bound transport a near maximizing normalized source in the direction opposite P by length h. The denominator tends to one and the lower comparison of Stage 222 gives the same error estimate, after extracting a limiting mode. Sending the tolerance to zero proves the claim including sequences with zero limiting scaled drop.

Set $h=h_n$. Along any sequence where $nJ(h_n)$ has a positive limiting value, maximizing sources satisfy, after extraction,
$$
 nr^2\to z\in(0,\infty),\qquad np\to u<\infty,\qquad
 nJ(h_n)\to 2\sqrt{a_0 z}-u .
$$
The first two facts follow from $p\ge cr^2$ and positivity bounded away from zero after scaling. For these sources the two profile conditions apply. In (153.1) the parameters are $y=z/(1+k_0)$ and $\alpha=u(1+k_0)/z$. By (151.4) one has $R(f)=(1+k_0)a_0/f^2$. The limiting dual value is
$$
 \inf_{f>0}(f^2+a_0z/f^2-u)=2\sqrt{a_0 z}-u.
$$
The corresponding auxiliary minimizer is an admissible soft trial with geometric work tending to one by Stage 153. This proves the required lower bound along each sequence.

Conversely take normalized soft winners along any subsequence with a positive limiting scaled deficit. The upper extraction of Stage 153 for $x=BW_n$ forces singular sources with a finite strictly positive limiting y and finite $\alpha$. We already have $p/r^2\ge c$, so $\alpha=(1+k)p/r^2$ bounds k and $p/r^2$ above. The profile condition yields the same dual expression, which now bounds the scaled deficit from above. It equals the limit of $n(h_n r-p)$, bounded above by $nJ(h_n)+o(1)$ after normalization. Both sequences are bounded and nonnegative. Subsequence comparison proves (223.1). Since real n runs through the full tail, $h_n$ covers all small radii. At an integer-only sampling the same inverse endpoints follow by monotonicity as in Stage 211.

## 3. What survives for arbitrary profiles

Even without the two profile conditions, when all reactions are zero and the quadratic drop is bounded, $p\ge cr^2$ still holds. Hence **only bounded circle means can contribute a positive inverse endpoint**. For an extracted bounded record set $s=p/r^2$ in the limit and use
$$
 B_{D,q}(f)=R(f)/(1+k_0),\qquad
 \mathcal V(z,s,D,q)=\inf_{f>0}\{f^2+z[B_{D,q}(f)-s]\}.
$$
Here $z=\lim nr^2$. Along any chosen stiffness sequence take the supremum of zero and these values over converging source subsequences with finite $s$ and finite positive z. This is exactly its scaled limsup by (153.2) and the previous localization argument. It uses the ordinary squared flux scale even when the flat-direction formula fails. The simpler $4a_0d(h_n)$ must not be used for a nonflat record without establishing its response law.
