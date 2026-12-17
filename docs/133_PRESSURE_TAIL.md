# Stage 133 — A universal power tail for balanced cell pressure and its far-field curvature

[Balanced cell](132_BALANCED_SPRING_CELL.md) · [Kernel inequalities](72_PRESSURE_TIGHTNESS.md) · [Nearest contact](78_EXCESS_LENGTH_CURVATURE.md)

## 1. Power tail in the entire limiting cell

Let (u,nu) satisfy (132.5)–(132.6). Use the scalar K(t,x) and D=t K_t of Stage 60, and b_0=2-e/2-2/e²>0 from Stage 72, so D(t,x)+D(1/t,x)>=b_0. D is bounded and nonnegative for t>=1. For t<1 the explicit expression
$$D(t,x)=(t^2-tx)\log[(1+t^2-2tx)/t^2]+2tx$$
gives
$$[-D(t,x)]_+\le B t^\beta,\qquad B=8,\quad\beta=1/2.$$
Indeed for t<=1/2 the absolute value is at most 5t+3t|log t|<= (5+6/e)sqrt(t)<8 sqrt(t), using 1/4<=1+t²-2tx<=9/4. For 1/2<=t<1 use the Stage 72 bound D>=-2/e². The diagonal coincidence has a continuous extension.

On any ray e of unit length write 8 pi u(re)=A+B_e r+r² C_e(r), A=8 pi. The balanced representation (132.6), including its possibly anisotropic quadratic, gives
$$r C_e'(r)=-\int D(|\eta|/r,e\cdot\hat\eta)d\nu(\eta),\qquad
|C_e(\theta r)-C_e(r)|\le C_0\log(1/\theta).$$
To verify this without assuming a finite log moment yet, use the integrable expression C_e(r)=e^T C e+int [K(|eta|/r,e dot hat eta)-log^+|eta|] dnu; differentiation under the integral is justified by bounded D. The log r terms have canceled because the mass equals one.

At every contact re, u and grad u vanish, hence C_e(r)+r C_e'(r)=A/r². Nonnegativity at theta r for 0<theta<1 gives
$$C_e(r)\le A/(\theta r^2)+C_0\theta(1-\theta)^{-1}\log(1/\theta).$$
Indeed substitute the contact value into u(theta r) and divide by theta(1-theta)r². Choose theta=1/r for r>=2. Thus at every contact of radius r>=R>=2,
$$\int D(|\eta|/r,e\cdot\hat\eta)d\nu(\eta)\le C_1\log(2R)/R,$$
with a harmless enlargement of C_1 for R near 2.

Write T(R)=nu{|z|>=R}. Integrate this inequality over |z|>=R against nu. The self-interaction is bounded below by b_0 T(R)^2/2 by the reciprocal kernel inequality. For sources |eta|<R use the small-ratio negative bound. When T(R)>0 divide by T(R); when it vanishes the following inequality is immediate:
$$\frac{b_0}{2}T(R)\le C_1\log(2R)/R+B R^{-\beta}\int_{|\eta|<R}|\eta|^\beta d\nu(\eta).$$
The exact layer-cake identity, valid also for mass on circles, is
$$\int_{|\eta|<R}|\eta|^\beta d\nu
=\beta\int_0^R t^{\beta-1}T(t)dt-R^\beta T(R).$$
With q=B/(B+b_0/2)<1 and U(R)=int_0^R t^{beta-1}T(t)dt, we obtain
$$T(R)\le C_2 R^{-\beta}+q\beta R^{-\beta}U(R).$$
Here log(2R)/R<=C R^-beta for beta=1/2. Therefore U'(R)<=C_2/R+q beta U(R)/R for almost every R>=2. Integrate the derivative of R^{-q beta}U(R) from 2 to R; the inhomogeneous integral is bounded since q beta>0. Substitution yields the explicit uniform tail exponent
$$\boxed{T(R)\le C R^{-\alpha},\qquad
\alpha=\beta(1-q)=\frac{b_0}{2(16+b_0)}=0.01130678852\ldots.}\tag{133.1}$$
The constant depends only on the kernel estimates and unit normalization, not on b,C, contact topology or the hard spectral index. This small exponent is a proved lower bound on decay, not claimed sharp. It implies all logarithmic moments and every moment of order strictly below alpha are finite.

## 2. Uniform tail bound for actual unbounded-force sequences

Now use the physical sequence of Stage 132 with N_i->infinity, chi fixed and m_i=int chi dmu_i. With the physical radial coefficient C_i(r,e) of Stage 60, the derivative identity improves by (132.2) to
$$r \partial_r C_i=m_i-N_i-\int D(|\xi|/r,e\cdot\hat\xi)\chi d\mu_i+O(r^\gamma),$$
for any fixed 0<gamma<1 on a smaller disk. The remainder is uniform in i. Dividing by N_i gives the same contact inequality as in Section 1 with additional O(1/N_i), for R=r/rho_i>=2, r<=r_0 fixed small. Indeed |r C_i'|/N_i is bounded by (132.1), bounded D, and (132.2); the contact-value argument has A_i/(N_i r²)=8 pi/(r/rho_i)². Set theta=rho_i/r.

Integrate over the portion of the pressure with R rho_i<=|z|<=r_0, normalize by N_i, and drop exterior sources |xi|>r_0, since D>=0 for their ratios. The same layer-cake argument for the measure restricted to |xi|<=r_0 gives the following estimate: writing T_i(R)=nu_i{|eta|>=R} for the full cutoff measure, the inner tail obeys the preceding differential inequality with an additional C/N_i. Integration of R^{-q beta}U_i(R) now has additional term (C/N_i)R^{beta(1-q)-1}; it yields a tail floor C/N_i. The discarded exterior mass is itself O(1/N_i) by cutoff tests away from the pin, where the residual has uniformly bounded H^-2 norm and the negative point source is absent. Thus
$$\boxed{T_i(R)\le C R^{-\alpha}+C/N_i,\qquad R\ge2.}\tag{133.2}$$
The bound is valid for R up to r_0/rho_i by the differential inequality, and beyond it by the exterior mass bound. All scaled support lies inside a fixed cutoff radius divided by rho_i. Constants may depend on that cutoff and the physical sequence's uniform bounds.

If F>0, choose the fixed cutoff entirely in the isolated hard-gap neighborhood (Stage 49 or 122). All local zeros there converge uniformly to the pin. Therefore all cutoff pressure eventually lies within r_0, and m_i-N_i->-F. By shrinking r_0 after fixing the cutoff, the uniform O(r^gamma) error can be made below F/4. The sum m_i-N_i+O(r^gamma) is nonpositive. Drop it in the upper contact inequality instead of bounding it in absolute value. No tail floor is then needed:
$$\boxed{F>0,\ N_i\to\infty:\qquad T_i(R)\le C R^{-\alpha}\quad(R\ge2).}\tag{133.3}$$
This tail estimate does not need the contact diameter exponent of Stage 122 at bounded loads. It uses positive limiting hard force only to isolate the entire local pressure and secure the sign of the fixed-cutoff mass imbalance.

## 3. Entire-cell quadratic behavior at infinity

By (133.1) the log moment J=int log^+|eta| dnu is finite. Uniformly for unit e, K(|eta|/r,e dot hat eta)->0 as r->infinity for each fixed eta, and its magnitude is bounded for r>=1 by C+log^+|eta|. Dominated convergence in (132.6) therefore gives
$$\boxed{r^{-2}u(rz)\to z^T A_\infty z\quad\text{locally uniformly},\qquad
A_\infty=(C-J I)/(8\pi)\succeq0.}\tag{133.4}$$
Uniformity first holds on the unit circle, and then on compact sets by the boundedness of u on fixed balls. The matrix is nonnegative because u>=0. If A_infty is positive definite then u is positive outside a sufficiently large ball, so nu has compact support. This need not hold for a singular matrix.

For unbounded forces C=cI as in Stage 132. If F>0, (133.3) gives uniform integrability of the log moment of the scaled cutoff measures, hence int log^+|eta| dnu_i->J. The bounded c_i in (132.3) and m_i-N_i->-F now imply log n_i/N_i=O(1). Extract any further subsequence with log n_i/N_i->tau>=0. In fixed units log rho_i=-(log n_i)/2+O(1), so
$$\boxed{A_\infty=\kappa I,\qquad \kappa=\frac{F\tau}{16\pi}.}\tag{133.5}$$
In particular comparable-scale unbounded forces with positive limiting hard force must be at least of logarithmic order in n. If tau>0 the balanced cell has compact pressure support and strictly positive isotropic far curvature. If tau=0 its quadratic far field vanishes.

For F=0 and N_i/log n_i->infinity, (133.2) also gives uniform log integrability in the limit: integrating the tail above R up to the fixed cutoff radius divided by rho_i costs at most C R^-alpha+C log n_i/N_i, and the endpoint layer-cake term is bounded similarly (or use log^+ evaluated as an integral). Since m_i-N_i is bounded, c_i-J->0, hence A_infty=0. No claim is made for all sequences with F=0 and N_i=O(log n_i), where the floor need not disappear after logarithmic integration.

These are uniform tail and curvature laws for the balanced cells, not a proof of absence of comparable-scale sequences. In particular vanishing quadratic far field does not imply the field is affine: the slit-scale cell of Stage 11 illustrates subquadratic growth with nontrivial contact. Stage 134 gives a separate pressure moment obstruction and a conditional exact reconstruction in the compact-pressure case.
