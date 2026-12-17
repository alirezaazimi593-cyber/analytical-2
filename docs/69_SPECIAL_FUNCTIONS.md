# Stage 69 — Which special functions can supply the width response?

[Dispersion](01_ZERO_CONNECTORS.md) · [Liouvillian case](66_LIOUVILLE_BARRIER.md) · [Specialization](67_TAME_SPECIALIZATION.md) · [Checks](../verification/special69_70.py)

## 1. A coupled differential representation with elementary initial data

The non-Liouvillian root of Stage 66 can be evaluated by a regular **coupled** initial-value problem without solving a secular equation at initialization. This supplies one missing scalar building block, not the plate's full contact response.

Use $z=\pi b/(2L)>0$, $h=1-\nu\in(1/2,1)$, $y=\eta_1$. Put
$$
a=\sqrt{1-y},\quad b_+=\sqrt{1+y},\quad A=\tanh(za),\quad B=\tanh(zb_+),\quad
R=\sqrt{aA/(b_+B)}.
$$
Here $b_+$ is dimensionless, whereas $b$ denotes physical width. The free dispersion relation is $h=y(1-R)/(1+R)$. Choose the universal seed $y_0=99/100$. Compute $a_0,b_{+,0},A_0,B_0,R_0$ by the formulas above and set $h_0=y_0(1-R_0)/(1+R_0)$. For every width, $R_0<199^{-1/4}$, hence $1/2<h_0<1$. Integrate in the material coordinate $h$ in either direction with fixed $z$:
$$
P=\tfrac12\left[-\frac1{2a^2}-\frac1{2b_+^2}
-\frac{z(1-A^2)}{2a A}-\frac{z(1-B^2)}{2b_+B}\right],
\quad T=\frac{1-R}{1+R}-\frac{2yRP}{(1+R)^2},
$$
$$
\boxed{\dot y=1/T,\quad
\dot a=-\dot y/(2a),\quad \dot b_+=\dot y/(2b_+),\quad
\dot A=z(1-A^2)\dot a,\quad \dot B=z(1-B^2)\dot b_+,\quad
\dot R=RP\dot y.} \tag{69.1}
$$
Dots denote $d/dh$. Indeed $P=d\log R/dy<0$, $T=dh/dy>0$. The algebraic and hyperbolic relations are invariant by differentiation. For $0<y<1$, $0<R<1$ and the map $y\mapsto h$ increases from zero to one. Thus the solution exists uniquely throughout the physical interval and has no real turning singularity there. The first free stress is $D_1(\pi/L)^2 y^2/t_1$. At equal thickness with a symmetric midlength patch and the common first mode it also gives the exact one-bolt stress for all normal and shear stiffnesses by Stage 66.

This is a Noetherian differential representation: adjoining inverses of nonzero denominators via $(1/f)^{\cdot}=-\dot f/f^2$ gives a finite polynomial system in the state. For related current work see [Binyamini, Log-Noetherian Functions](https://arxiv.org/abs/2405.16963). We use only regular ordinary differential equations on compact parameter intervals. This does not claim that a general obstacle solution belongs to any effectively o-minimal class. Nor is the flow of a newly specified differential equation counted as a conventional closed form.

## 2. Why even first-order nonlinear special functions do not suffice in width

The order of differentiation in the following exclusion is with respect to **width** $z$. Work locally with complex germs, $D=d/dz$, and take algebraic closures between steps, with no new differential constants. Start over $\mathbb C(z)$. Allow a step adjoining an arbitrary generator $t$ with $Dt$ algebraic over $K(t)$ where $K$ is the previous algebraically closed differential field. This covers all scalar first-order algebraic differential equations, including implicit branches, arbitrary compositions in an earlier argument by the chain rule, and many functions beyond quadratures. For example $W(x)$ on a regular Lambert branch has $W'=W/(x(1+W))$, and $\wp'(x)^2=4\wp(x)^3-g_2\wp(x)-g_3$ for fixed elliptic invariants. Algebraic singular points can be avoided by restricting to ordinary subintervals.

**Claim.** No finite tower of these steps contains $y(z)$. In fact it requires differential order exactly two in the sense that $y,Dy$ are algebraically independent over $\mathbb C(z)$ but $y,Dy,D^2y$ are dependent.

Recall from Stage 66 that any algebraically closed differential field containing $y$ also contains
$$
g_1=2z\sqrt{1-y},\quad g_2=2z\sqrt{1+y},\qquad
E_i=\exp(g_i),\quad DE_i/E_i=Dg_i,\quad g_1^2+g_2^2=8z^2.
$$
Suppose $K$ is the last field before $y$ enters, and $L=\overline{K(t)}$ the next one. On the one-dimensional space of relative differentials $\Omega_{L/K}$ use the connection
$$
\nabla(f\,du)=Df\,du+f\,d(Du).
$$
It is well defined by the product rule and $DK\subset K$. Both $\omega_i=dg_i-dE_i/E_i$ are horizontal, i.e. $\nabla\omega_i=0$. Hence they are linearly dependent **over the constants**: if both are nonzero write one as $f$ times the other and differentiate to get $Df=0$. This is a relative differential argument in the spirit of [differential Ax–Schanuel methods](https://annals.math.princeton.edu/articles/22836); no number-theoretic conjecture is used.

There are therefore complex constants $c_i$, not both zero, such that
$$
d(c_1g_1+c_2g_2)=c_1\,dE_1/E_1+c_2\,dE_2/E_2 .
$$
On the complete curve of a common finite extension of $K(t)$ containing these elements the right side has at most simple poles. The left side is exact, so its primitive has no poles and is in $K$. A line over $K$ intersects the nondegenerate conic $g_1^2+g_2^2=8z^2$ in a finite set even for isotropic line directions. Thus $g_1,g_2$ are algebraic over $K$ and $y\in K$, a contradiction. The initial algebraic case was excluded in Stage 66.

To verify the upper differential order, differentiate $B-M(y)A=0$ with respect to $z$ while allowing $y$ to vary. Its partial derivative with respect to $y$ is strictly positive because $B_y>0$, $M_y<0$, and $A_y<0$. Consequently $Dy$ lies in the algebraic closure of $\mathbb C(z,y,A)$ after substituting $B=MA$. That field is closed under $D$ since $DA=(1-A^2)D(z\sqrt{1-y})$. It has transcendence degree at most two over $\mathbb C(z)$. This proves dependence through the second derivative. A relation through order one would put the root in an allowed first-order step, already excluded.

## 3. Linear systems of arbitrary order, interleaved with nonlinear first-order steps

The same fixed-width-function obstruction survives adjoining complete fundamental matrices of arbitrary finite linear systems $DY=MY$ over the current field, $M$ with entries in $K$, followed by algebraic closure. This covers linear special functions such as Airy and Bessel branches at fixed parameters. Here is the additional argument.

Assume the last step introducing $y$ is such a Picard–Vessiot extension. Use the [Picard–Vessiot torsor theorem](https://www2.math.upenn.edu/~harbater/DiffEmb.pdf): over the algebraically closed ordinary field $K$ the torsor has a point, so its function field is $K(G)$ for the differential Galois group $G$ over $\mathbb C$. The group is connected since $K$ is algebraically closed and the torsor is integral. Write the fundamental matrix as $Y_0 X$ for a fixed trivializing matrix $Y_0$ over $K$ and the generic group matrix $X$. For each Lie algebra vector $B$ over the constants, the vertical derivation $\partial_B X=XB$ annihilates $K$ and commutes with $D$ since $\partial_B Y=YB$. These derivations span all relative tangent directions and extend uniquely over algebraic extensions.

Consequently $\omega_i(\partial_B)=\partial_B g_i-\partial_B E_i/E_i$ is a complex constant. Thus each $\omega_i$ is the pullback of a **left-invariant** form on $G$, since $XB$ is the left-invariant frame and the coefficients in its dual frame are constant. This conclusion holds even when $g_i,E_i$ are only algebraic over $K(G)$.

Take independent generic group points $X,T$ over $K$ and write $X'=TX$. Embed the algebraic function fields for $X$ and $X'$ in a common algebraic closure, using the same functions on both copies. Differentiate relative to $\overline{K(T)}$, so $T$ is fixed. Left invariance yields
$$
d(g_i(X')-g_i(X))=d\log(E_i(X')/E_i(X)).
$$
The primitive belongs to $\overline{K(T)}$. For justification in higher dimension, if the primitive were transcendental over the base, include it in a transcendence basis, freeze the other elements over their algebraic closure, and apply the one-variable pole argument. Thus $g(X')=g(X)+b$ with $b$ a vector algebraic over $K(T)$. The two conic identities give $2b\cdot g(X)+b\cdot b=0$. If $b\ne0$, intersecting with the conic forces $g(X)$ algebraic over $K(T)$, hence over $K$ by independence. If $b=0$, the same conclusion follows from independence of $X$ and $X'$ (the change $(X,T)\leftrightarrow(X,TX)$ is invertible). Hence $y\in K$, again impossible.

## 4. Transfer to active springs and the exact boundary of this argument

For **definable scalar first-order towers**, the active-spring exclusions of Stage 67 still hold. In that proof the only change occurs at a transcendental affine residue coordinate $w=at+b$. Now $Dw$ is algebraic over $K(w)$. Clear denominators in a nonzero polynomial relation for $w,Dw$ over $K$ and divide by a dominant coefficient. Both variables have finite residue by derivative compatibility. The reduced polynomial is nonzero and cannot become a relation on $\bar w$ alone, by its transcendence. Thus $D\bar w$ is algebraic over $\bar K(\bar w)$. The rest of the valuation proof is unchanged. For the final one-variable germ one may work directly in the differential field of definable germs, with constants $\mathbb C$. Hence even definable first-order nonlinear calls, including regular real Lambert W branches, do not provide a universal formula for the active-spring observables in Stage 67.

The higher-dimensional Picard–Vessiot step in Section 3 was proved for the width root itself, hence also for the symmetric one-bolt subfamily. We do not assume that arbitrary parameter-dependent linear systems specialize by the scalar argument. The mixed-tower obstruction suffices to rule out a universal formula using only those operations on **all** data. A genuinely coupled nonlinear differential system of order two or more, a parameter-dependent special function outside the tower, or an implicit root is outside this exclusion. The existence of (69.1) for the free root alone is not evidence that the full contact solution has such a finite differential representation.
