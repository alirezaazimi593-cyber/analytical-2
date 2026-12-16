# Stage 30 — Exact opening, finite placement branches and a coordinate obstruction

[Two-carrier limit](05_ONE_CONNECTOR_PLACEMENT.md) · [End estimates and equal plates](12_DIRECT_ONE_CONNECTOR_OPTIMUM.md) · [Interior analytic transport](20_STATIONARY_AND_HARD_PLACEMENT.md) · [Stress obstruction](27_GENERAL_PROJECTION_AND_WIDTH.md)

## 1. What is general and what is local in parameter space

Fix **any** $L,b,E,t_1>0$, $0<\nu<1/2$, and a symmetric admissible rectangle $[x_e,L-x_e]\times[-y_b,y_b]$ with $0<x_e<L/2$ and $0<y_b<b/2$. The positive-area rectangular footprint is strictly inside the plate at every site. Use the same fully overlapping Kirchhoff–Love plates, simply supported ends, free longitudinal edges, common axial stress, unilateral frictionless contact and Stage 4 in-plane restraints. There is no large-width or small-width assumption.

Let $\sigma_0$ be the first free stress of plate 1. Consider

$$
t_2=t_1(1+\tau d/\sigma_0),\qquad k_n=\tau n,\qquad k_{sX}=\tau s,
\qquad n,s,d>0. \tag{X1}
$$

Here $\tau$ is dimensionless. The following finite-branch results hold for all sufficiently small **positive** $\tau$ with the other data fixed. The size of that neighborhood can depend on the data. The nonexistence result in Section 6 concerns any proposed universal formula, since such a formula must also cover X1.

* At every permitted site the critical ray is unique with the opening orientation. The gap is strictly positive in the interior, and also on the free edges away from the supported ends.
* All maximizing sites have $y=\pm y_b$ exactly. There are either two or four of them, including the two transition cases in Section 4.
* The longitudinal candidates have a finite local characterization. In the strict midpoint and strict clearance phases the possible coordinates are explicit. In the interior phase they are analytic implicit functions; a limiting formula alone does not give their finite-$\tau$ values.
* No universal selection of even **one** maximizing longitudinal coordinate can be a finite piecewise algebraic expression in the physical data. Section 6 excludes a larger specified class as well. This statement concerns the actual coordinates and is independent of the earlier stress obstruction.

## 2. Exact two-carrier equations for the finite branch

Use the positive first scalar mode $\phi=\sin(qX)\Phi(Y)$, $q=\pi/L$, $J=t_1\int\phi_X^2$. The two carriers are supported on separate plates and normalized in geometric work, with denominators $\sqrt{J}$ and $\sqrt{Jt_2/t_1}$. Write $p$ for their coefficient vector. The point normal observation is the gap $g=w_1-w_2$ at the site; the two shear observations before membrane elimination are

$$\overline{u_{1j}-u_{2j}}+\tfrac12\overline{t_1 w_{1,j}+t_2 w_{2,j}},\quad j=X,Y.$$

Free relative transverse translation cancels the sole transverse average. Write $C$ for the rows giving the normal observation and the axial bending observation, $B$ for these rows evaluated on the two carriers, and $M_x$ for the axial membrane compliance. Thus $B$ has rows proportional to $(1,-\sqrt{t_1/t_2})$ and $(1,\sqrt{t_2/t_1})$, respectively. The factors are $\phi(x,y)/\sqrt J$ and $t_1\overline{\phi_X}/(2\sqrt J)$.

At $\sigma$ near $\sigma_0$ let $R$ be the inverse of free target work on the complement of **both** carriers, extended by zero on their span. Its gap to zero is uniform as $\tau\to0$ for the fixed rectangle, even if the scalar second mode happens to be close to the first. Let

$$
Z=\left[\operatorname{diag}(1/(\tau n),1/(\tau s))
+CRC^*+\operatorname{diag}(0,M_x)\right]^{-1}.
$$

By completing the square on the complement, the bilateral target matrix, normal/axial forces in the positive observation convention and complementary field are

$$
D=\operatorname{diag}(\sigma_0-\sigma,\sigma_0(1+\tau d/\sigma_0)^2-\sigma)
+B^TZB,\qquad f=ZBp,\qquad W_\perp=-RC^*f.\tag{X2}
$$

Use the first zero of the lower eigenvalue with the other positive. The normal force is $\tau n g(x,y)$ and the physical axial slip is $f_2/(\tau s)$. The transverse force is zero. These equations retain membrane compliance and the actual footprint.

Set $u=\sin^2(qx)$, $a_y=n\Phi(y)^2/J$, $b_y=s(t_1 q/2)^2\operatorname{sinc}^2(qh_x)\overline\Phi(y)^2/J$, with $\overline\Phi$ the transverse patch average and $h_x$ its longitudinal half-length. In relative/common carrier coordinates $(p_1-p_2,p_1+p_2)/\sqrt2$ and at $\sigma=\sigma_0+\tau z$, the continuous extension of $D/\tau$ at zero is

$$
\begin{pmatrix}d+2a_yu&-d\\-d&d+2b_y(1-u)\end{pmatrix}-zI.
$$

Its eigenvalue separation is at least $2d$. Writing the first root as $\sigma=\sigma_0+\tau H_\tau(x,y)$ gives

$$
H_0=d+a_yu+b_y(1-u)-\sqrt{d^2+[b_y-(a_y+b_y)u]^2}.\tag{X3}
$$

**Regularity used below.** Factor $\tau$ out of $Z$ before extending to zero. The translated-patch argument of Stage 20 fixes the observation rows by an interior change of variables equal to translation around the whole patch. The pulled-back forms and the two free carrier projections vary analytically: the spatial carrier shape is fixed and its thickness normalization is analytic. Lift both low modes by positive finite-rank terms, invert the coercive operator, and remove their contributions. This gives analytic complement matrix entries without differentiating a moving indicator in the energy dual. The same transport works on the membrane quotient. The simple root of $\det(D/\tau)=0$ therefore gives analytic $H_\tau$ near every site at $\tau=0$. Compactness and the simple separation give uniform convergence in every fixed finite spatial derivative order. The first root is indeed the lowest by positivity of the complement and separation of the two branches.

## 3. Complete contact set in X1

Choose the unit lower eigenvector of the limiting matrix with positive first relative component. Both components are strictly positive in the relative/common basis because the off-diagonal entry is $-d<0$. Compactness gives a strictly positive uniform lower bound for its relative component. For all sufficiently small positive $\tau$, the normalized finite eigenvector therefore satisfies $p_1-\sqrt{t_1/t_2}\,p_2\ge c_*>0$ uniformly. Its carrier gap is at least

$$
\frac{2 c_*\min\Phi}{L\sqrt J}\min(X,L-X).
$$

The correction forces in X2 are uniformly $O(\tau)$. For clarity, on either plate the regular inverse at longitudinal harmonic $m$ has point-to-point transverse kernel bounded by a constant times $\max(1,1/(mq b))/(mq)^3$ by the trace estimate of Stage 12. For harmonic one remove that plate's first transverse carrier. The coercivity fraction on the remaining modes is uniformly positive because **both** carrier poles were removed. One longitudinal field derivative costs at most $mq$, leaving a summable series. The averaged slope load is a difference of two transverse averages of point loads divided by the fixed patch length. The resulting complementary gap has absolute value at most $C_*\tau\min(X,L-X)$ by the end trace. Choosing $\tau$ sufficiently small proves strict opening everywhere except the two supported ends.

The bilateral field is thus feasible, and its simple first eigenvalue equals the unilateral first stress. Only the opening orientation is feasible. The entire zero-gap set is the prescribed end traces. No interior pressure acts. This result is uniform over locations at the fixed data of X1. It is not uniform as $d$ approaches zero.

## 4. Exact finite candidate classification, including the clipping thresholds

The positive first profile and its transverse average increase strictly for $y>0$. The derivative of the lower simple eigenvalue in X3 in the outward transverse direction is the sum of the two positive component squares times the corresponding diagonal derivatives. At least one derivative is strictly positive for $y>0$. Hence the leading maxima all lie at $|y|=y_b$. A compactness argument excludes $|y|\le y_b/2$ at small $\tau$, and uniform first-derivative convergence on the remaining band gives the exact transverse coordinates. Reflection in $Y$ preserves the complete model.

Set $a=a_{y_b}, b_0=b_{y_b}$ (the subscript here distinguishes the coefficient from the plate width), $u_e=\sin^2(qx_e)$,

$$
U=\frac{b_0-(b_0-a)d/(2\sqrt{a b_0})}{a+b_0},\qquad
u_*=\min(1,\max(u_e,U)).
$$

At the outer transverse edge the leading second derivative with respect to $u$ equals

$$
-\frac{(a+b_0)^2d^2}{(d^2+[b_0-(a+b_0)u]^2)^{3/2}}<0.
$$

The unique unrestricted critical $u$ is $U$. These statements determine the limiting sites. The following rules concern the exact $H_\tau$ of X2, with $y=y_b$. In each case compactness excludes the complement of sufficiently small neighborhoods of the leading maxima. Compare the actual values at all surviving candidates, retaining every tie.

| Condition | Exact longitudinal candidates at sufficiently small positive scale |
|---|---|
| $U>1$ | Only $L/2$. |
| $U< u_e$ | Only the two clearance ends $x_e,L-x_e$ need comparison. |
| $u_e<U<1$ | One stationary maximum near each reflected leading point $x_0=q^{-1}\arcsin\sqrt U$ and $L-x_0$. |
| $U=u_e$ | In each inward end coordinate use the endpoint if its inward derivative is nonpositive, otherwise the single nearby stationary maximum. |
| $U=1$ | Use the midpoint test below. |

The noncentral stationary points have strictly negative spatial second derivative at scale zero because $u'(x)\ne0$ there. Thus strict local concavity persists, including at the threshold $U=u_e$ after extending slightly past the permitted ends. The interior candidates depend analytically on $\tau$. The strict clearance regime follows from the one-sided derivative signs.

**Exact midpoint stationarity.** At $x_m=L/2$ the axial bending observation annihilates even fields. The normal spring is even under longitudinal reflection. The lowest branch here is even, since odd modes have a fixed free gap at zero scale. At the midpoint the first derivative of the stress with respect to effective shear stiffness vanishes by the zero observation. Alternatively freeze the effective shear coefficient at its midpoint value: the frozen problem is reflection symmetric in $x-x_m$, and the derivative due to unfreezing is zero. Thus $H_\tau'(x_m)=0$ even though membrane restraint distinguishes the ends. For $U>1$ the leading spatial curvature is strictly negative, proving the first row.

**Quartic midpoint transition $U=1$.** Write $z=x-x_m$ and $P_\tau(z)=H_\tau'(x_m+z)/z$, with the removable value at zero. Since $u=1-q^2z^2+O(z^4)$, the leading expansion is

$$H_0(x_m+z)=H_0(x_m)+\tfrac12 H_{0,uu}(1)q^4z^4+O(z^6).$$

Hence $P_0''(0)=4H_{0,uu}(1)q^4<0$. Analytic convergence gives a fixed neighborhood on which $P_\tau$ is strictly concave and negative at both endpoints. If its maximum is nonpositive, the midpoint alone maximizes. Otherwise let $(l,r)$ be the open interval where $P_\tau>0$. The only possible maxima are the midpoint, $l$ if $l<0$, and $r$ if $r>0$, using offsets from the midpoint. When $l<0<r$ the midpoint is a strict minimum and must be discarded. This follows directly from the sign of $zP_\tau(z)$, including a zero coinciding with the midpoint. There are at most two maximizing longitudinal positions.

**Conclusion.** In every row there are one or two maximizing longitudinal positions. Multiplying by the exact transverse pair gives two or four sites. It is generally incorrect to impose a reflected longitudinal tie: $M_x$ need not be reflection invariant. The table gives a finite candidate count, not a closed evaluation of each stationary root.

## 5. Why a contact boundary must specify the critical field

At exactly equal thickness the common and relative sectors decouple (Stage 5, P7). Take a weak pair with the strict interior leading balance of Stage 12 §6. The two sectors have equal exact stress at each winning intersection. A pure common critical field has zero gap everywhere; the oriented pure relative critical field has positive gap everywhere inside by the end-weighted estimate. All their admissible combinations with positive relative coefficient are open inside. Hence even with both physical stiffnesses positive the same geometry, site and critical stress can have different zero-gap sets. Coincidence alone does not imply positive contact pressure. At these ties the common and open modes both have zero interior contact pressure. The general recovery question must keep the critical ray or return the family of contact sets.

## 6. Obstruction for the actual optimizing coordinate

Fix the rectangle and choose $n,s$ so $a>b_0>0$. Then $U(d)$ is an affine function with nonzero slope. There exists an open interval of positive $d$ with $u_e<U(d)<1$ since $U$ eventually crosses 1. For every fixed $d$ in this interval, **any** maximizing coordinate selection $x(\tau,d)$ satisfies

$$\sin^2(qx(\tau,d))\longrightarrow U(d).$$

This does not require the selection itself to converge. It follows already from uniform leading convergence and compactness.

Suppose a universal selection obeyed a nonzero polynomial relation in the coordinate with coefficients rational in $\tau,d$. Clearing denominators and removing the common maximal power of $\tau$ gives a nonzero limiting polynomial $P(d,x)$ at $\tau=0$. For fixed $d$, take a cluster point of the selected coordinates. One of $x_0(d)$ or $L-x_0(d)$ must be a root. Thus the nonzero polynomial

$$Q(d,x)=P(d,x)P(d,L-x)$$

vanishes at $x=x_0(d)$ throughout the interval. Write $U(d)=A+Bd$ with $B\ne0$. Then

$$Q\left((\sin^2(qx)-A)/B,x\right)=0$$

on a real interval and hence identically by analytic continuation. For any regular $d$ there are infinitely many distinct $x$ with this same value of $\sin^2(qx)$, by the period $L$. A nonzero polynomial in $x$ cannot have all those roots. Varying $d$ forces every coefficient to vanish, a contradiction.

The same proof excludes a polynomial relation whose coefficients have a finite-order Laurent leading term in $\tau$ at zero with single-valued meromorphic functions of $d$ on the whole complex plane as leading coefficients. More precisely, require one common power rescaling giving finite limiting coefficients locally uniformly away from isolated poles, at least one not identically zero. The composed identity is then meromorphic and one avoids poles when choosing $d$. Finite case splits are handled by multiplying the branch relations, after discarding identically degenerate descriptions on this family. Algebraic formulas can equivalently be restricted to X1 before forming the relations. This shows more than the earlier non-algebraicity of stress: even allowing arbitrary fixed geometry-dependent constants does not produce a universal algebraic longitudinal selector.

This obstruction does **not** exclude inverse trigonometric functions, logarithms with branching, singular dependence on the small parameter outside the stated class, or arbitrary special functions. It does not show that no broader closed form exists. The reflected limiting choices were handled explicitly; nonuniqueness alone would not prove the obstruction.

## 7. Verification and open scope

Run **python verification/phases30.py** with assertions enabled. It checks 525 leading carrier cases (18 midpoint, 241 clearance, 220 interior, 3 critical midpoint and 43 critical clearance), 88 periodic substitutions, and seven polynomial examples of the midpoint sign rule. These are algebra and numerical sanity checks. They do not sample the continuum contact pressure or supply a certified scale cutoff. The existence of the small-scale interval follows from the uniform estimates and analytic perturbation. Outside that interval the general field and site series of Stages 24 and 27 remain available. No complete finite evaluation for arbitrary input parameters is claimed.
