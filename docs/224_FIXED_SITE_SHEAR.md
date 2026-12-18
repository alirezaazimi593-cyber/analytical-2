# 224 — A fixed-center inverse theorem using physical shear sensitivity

[Slow hard growth](118_LOG_REPAIR.md) · [Hard critical set](119_HARD_ENVELOPE.md) · [Displaced-pin alternative](222_SHARP_TRANSPORT.md)

## 1. No displacement of the footprint or pin

Consider the same original rectangular single-bolt model on the zero maximal flux branch, with no restrictions on aspect ratio, thickness ratio, spectral multiplicity or hard reaction. This test varies only the effective axial shear coefficient k in the hard normal problem. Write
$$
 H(k)=\min_{W\in K_0,\ G[W]=1}\{A_b[W]+k\ell(W)^2\},\qquad
 Q=A_b+k\ell^2-H(k)G .
$$
Use $k=k_{sX}/(1+M_X k_{sX})$, including its two endpoints. The transverse reading is released by the free relative translation. For the sensitivity test only one may continue k slightly beyond the physical endpoints while retaining coercivity. This is possible by boundedness of the averaged slope. At a physical endpoint such a continuation is an auxiliary quadratic form. The inverse conclusions concern the original k.

Suppose for some b the following lower tangent bound holds with a nonnegative error:
$$
 H(k+t)\ge H(k)+bt-\omega(|t|),\qquad
 \omega(h)=o(h^2\log(1/h)). \tag{224.1}
$$
Use both signs of t. Every hard winner U then has $\ell(U)^2=b$ by testing it at the neighboring coefficients.

For each hard winner use this fixed-center observability test on the **signed** pinned space:
$$
 \boxed{
 g_Z(s)=0,\quad G(U,Z)=Q(U,Z)=0,\quad
 \ell(U)\ell(Z)=0,\quad Q[Z]\le0
 \quad\Longrightarrow\quad Z=0.} \tag{224.2}
$$
Only linear equalities and one quadratic inequality occur. For a unique oriented hard mode one performs this test once. A sufficient stronger test when $b>0$ is positivity of $A_b-HG$ on the pinned kernel of $\ell$. Retaining both orthogonality conditions can be substantially sharper. The exact test is positivity of the first restricted bilateral stress minus H, with empty positive-G set interpreted as infinity. The restricted minimum is attained when finite by coercivity and compact slopes, and may be evaluated by projecting a dense signed family onto the finite list of linear kernels in bending norm, dropping dependent rows.

Under (224.1) and (224.2), for every normalized soft winner
$$
 \boxed{\lim n(H(k)-\lambda_n)=F_*^2,\qquad
 \lim n g_{W_n}(s)=F_*.} \tag{224.3}
$$
This test allows isolated stationary pins, simultaneous positive and zero reactions, and singular gap curvature. It does not require a measurement of a displaced hard stress. It need not succeed in a high-index problem.

## 2. Proof by contradiction through a tangent field

If the growth condition (118.2) fails, there exist normalized hard competitors $W_j$ at distances $d_j\downarrow0$ from the compact winner set such that
$$
 0\le Q[W_j]\le C d_j^2/\log(1/d_j).
$$
Choose nearest winners $U_j$, write $Z_j=(W_j-U_j)/d_j$ and use the bending norm. Extract $U_j\to U$ strongly, $Z_j\rightharpoonup Z$. Pinning and normalization give $g_Z(s)=0$ and $G(U,Z)=0$. The cone contains $U_j+t W_j$ for $t\ge0$, whence $Q(U_j,W_j)\ge0$. Expansion gives $Q[Z_j]\le C/\log(1/d_j)$ and $0\le Q(U_j,Z_j)=O(d_j)$. Weak lower semicontinuity gives $Q[Z]\le0$, $Q(U,Z)=0$. Also Z is nonzero: otherwise compact geometric work would make $Q[Z_j]$ bounded away from zero by the unit bending norm.

For any fixed $L>0$ choose $|t|=L d_j/\log(1/d_j)$ with sign opposite $\ell(W_j)^2-b$. Apply (224.1) and test by $W_j$. This yields
$$
 |t|\,|\ell(W_j)^2-b|\le Q[W_j]+\omega(|t|).
$$
Dividing by $d_j |t|$ gives upper limit at most $C/L$. Now let L grow. The limit of $(\ell(W_j)^2-b)/d_j$ is $2\ell(U)\ell(Z)$ by expansion and weak continuity. It must vanish. This contradicts (224.2). Thus (118.2) holds, and [Stage 118](118_LOG_REPAIR.md) proves (224.3).

If the orthogonality and pinning tests already imply positivity without the shear product, the same compactness proof gives quadratic growth at that k without (224.1). For $b=0$ the product condition gives no extra information.

## 3. Exceptional shear values have a quantitative size bound

On any compact k interval inside a coercive interval, H is concave and locally Lipschitz by the bounded energy of hard minimizers. Write $\nu=-H''$ for its nonnegative distributional curvature measure. At a point where
$$
 \nu([k-h,k+h])=o(h\log(1/h)),
$$
there is no atom, and integration of the monotone slopes gives (224.1) with $b=H'(k)$ and error at most $h\nu([k-h,k+h])$. Thus, **among values passing (224.2)**, a failure of the predicted law is confined to a set of zero Hausdorff measure for every gauge
$$
 g_\beta(h)=h(\log(1/h))^\beta,\qquad 0\le\beta<1.
$$
Indeed split the exceptional points into countably many sets with arbitrarily small centered intervals of radius h having mass at least $h\log(1/h)/j$ for fixed positive integer j. For radii below $\delta$ select disjoint intervals whose fivefold enlargements cover (choose maximal disjoint intervals by successive dyadic size classes). The sum of the enlarged gauge costs is at most $C_\beta j(\log(1/\delta))^{\beta-1}$ times the curvature mass on a slightly larger compact interval. Let $\delta$ tend to zero. This argument does not exclude atoms individually. On finite physical stiffness intervals the map to k has derivative bounded above and below by positive constants, so the same null-set bound transfers to the actual axial spring. No almost-everywhere conclusion about k is asserted where the observability test fails.

## 4. Finite differences that use only supports

For the right and left slopes use hard stress comparisons at $k\pm h$. An equivalent test for (224.1) is
$$
 0\le 2H(k)-H(k+h)-H(k-h)=o(h^2\log(1/h)).
$$
Indeed subtract any supporting line. The two nonnegative errors sum to the displayed difference and conversely (224.1) controls their sum. Checking dyadic h suffices by monotonicity of the centered difference and comparability of the gauge on consecutive dyadic scales. A positive second difference at a single scale cannot establish failure of the limiting little-oh condition.
