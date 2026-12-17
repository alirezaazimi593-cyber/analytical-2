# Stage 95 — A two-angle elementary lower certificate for the full exterior disk cell

[Disk law](71_DISK_LAW.md) · [Clamped exact field](75_CLAMPED_DISK_CONSTANT.md) · [Ray upper certificate](77_RAY_RELAXATION.md) · [Uniqueness and second-angle witness](86_DISK_UNIQUENESS.md)

## 1. Scope

Use the original unrestricted exterior disk release problem (not the ray relaxation):
$$S=r^{3/2}|\sin(\theta/2)|^3,\quad
J(w)=-3\int_0^\infty w(t,0)t^{-3/2}\,dt-\|\Delta w\|_2^2,$$
with w(0)=0, locally H², global Hessian square integrable, S+w>=0 for r>=1. Let w_cl be the Stage 75 exact clamped solution extended by zero, J(w_cl)=C_cl=9pi/16-34/(9pi). We construct explicit feasible two-dimensional fields that improve the lower bound substantially. This calculation does not assume the actual contact shape or replace the exterior obstacle by a ray.

## 2. Exact optimal energy in a first-angle trace family

Consider v_1=p(r)(1-cos theta), with p(0)=0, matching p,p' at r=1, and finite Hessian energy. Put x=log r, p=r f(x), a=f(0)=p(1), d=f'(0)=p'(1)-a. For smooth matched fields with suitable decay, angular orthogonality and integration by parts give
$$\|\Delta v_1\|_2^2=\pi\int_{\mathbb R}
[3(f'')^2+8(f')^2+2f^2]\,dx.$$
Indeed the radial Laplacians of modes 0 and 1 give respectively r^-1(f''+2f'+f) and r^-1(f''+2f'); expanding their squared weights 2 and 1, the odd-derivative cross terms integrate to zero, and 4 f''f integrates to -4(f')². The same identity extends in the corresponding energy norm. The unique minimizing f at fixed a,d solves 3 f''''-8 f''+2 f=0 on the two half-lines with decaying ends. Define
$$u=\sqrt{(4-\sqrt{10})/3},\quad v=\sqrt{(4+\sqrt{10})/3},\quad K=6\pi(u+v).$$
Here 0<u<1<v. Thus p is a combination of powers 1+u,1+v on r<=1 and 1-u,1-v on r>=1. For either pair of powers i,j write explicitly
$$\boxed{p(r)=\frac{j a-b}{j-i}r^i+\frac{b-i a}{j-i}r^j,\quad b=a+d.}\tag{95.1}$$
These fields have the required H² behavior because interior exponents exceed 1 and exterior exponents are below 1. The energy of the minimizer is
$$\boxed{\|\Delta v_1\|^2=K(uv a^2+d^2).}\tag{95.2}$$
Proof: the integrand is positive definite in f,f',f'', so the solution of its Euler equation with the given traces is the unique minimizer. Integration on each half-line leaves boundary work 3 f'' f'-3 f''' f+8 f'f. On the left f''=(u+v)f'-uv f, on the right f''=-(u+v)f'-uv f. At zero the jump (left minus right) of f'' is 2(u+v)d and of f''' is -2(u+v)uv a. Substitution proves (95.2).

## 3. Exact clamped cross work and optimization

The radial m=0 and cosine m=1 coefficients of w_cl inside the disk are
$$w_0=-\frac4{3\pi}(r^{3/2}-r^2+r^2\log r/2),\quad
w_1=\frac8{5\pi}(r^{3/2}-3r/4-r^3/4).$$
Writing L_m p=p''+p'/r-m²p/r², their Laplacian boundary values and radial derivatives are, respectively,
$$L_0w_0=-1/(3\pi),\quad (L_0w_0)'=-7/(6\pi),\quad
L_1w_1=-6/(5\pi),\quad (L_1w_1)'=-21/(5\pi).$$
As in Stage 86, the interior source does zero work on v_1 because its ray trace and center value vanish. The two boundary terms give
$$\langle\Delta w_{\rm cl},\Delta v_1\rangle
=-28a/15+8b/15=-4a/3+8d/15.$$
The inner boundary work at zero vanishes: p=O(r^(1+u)) with u>0, and the clamped field consists of the slit and regular terms; direct integration of these two modes also verifies the formula. Thus the gain over C_cl is 8a/3-16d/15-K(uv a²+d²). Its unconstrained quadratic maximum occurs at
$$a_*=\frac{4}{3Kuv},\qquad d_*=-\frac8{15K},\qquad b_*=a_*+d_*.$$
It is fully feasible: a_*>0, b_*/a_*=1-(2/5)uv>0. The coefficient of the larger exterior exponent 1-u in (95.1) is (b_*-(1-v)a_*)/(v-u)>0. If the other coefficient is negative, factor r^(1-v); the remaining factor is increasing and is a_*>0 at one. Thus p>=0 outside the disk. Its zero ray trace makes the pressure work exactly unchanged. Therefore
$$\boxed{J_1=\frac{16/(9uv)+64/225}{K},\qquad C_{\rm disk}\ge C_{\rm cl}+J_1.}\tag{95.3}$$
The evaluated lower bound is 0.627625683257513231..., already stronger than Stage 86.

## 4. Two-angle joint optimization in closed form

Now denote this optimizing first-angle perturbation by V_1. Let V_2 be the Stage 86 unscaled perturbation p_2(r)(1-cos 2theta), with
$$p_2(r)=\begin{cases}(r^{k_+}-r^2)/(k_+-2),&r<=1,\\(r^{k_-}-1)/k_-,&r>=1,\end{cases}
\qquad k_\pm=1\pm\sqrt{33}/3.$$
It is exterior nonnegative and has zero ray trace. Its energy J_2=pi(6+2sqrt(33)) and clamped cross work -f_2=-8/21 were proved in Stage 86. For V_1 the energy equals J_1 and clamped cross work equals -J_1 by the optimizing equations of Section 3.

Only the radial terms of V_1,V_2 have a nonzero energy cross work. Write their two-piece radial powers as p_1=sum c_i r^i, p_2=sum e_j r^j on each interval, with the explicit coefficients in (95.1) and the displayed p_2. Then the exact cross work is the finite radical expression
$$\boxed{X=2\pi\left[
\sum_{\rm inside}\frac{c_i e_j i^2 j^2}{i+j-2}
-\sum_{\rm outside}\frac{c_i e_j i^2 j^2}{i+j-2}\right].}\tag{95.4}$$
All denominators are nonzero: interior exponents exceed 1, exterior exponents below 1. By independence of the nonzero distinct angular components the energy matrix T=[[J_1,X],[X,J_2]] is positive definite. The sign X<0 is certified by rational intervals in the verification script (enclosing sqrt by integer square roots and pi by Machin's alternating arctan series), and its approximate value is -0.34215049919269269.

For w=w_cl+c_1 V_1+c_2 V_2 with c_i>=0, full exterior feasibility is exact. The gain is 2(J_1 c_1+f_2 c_2)-(c_1,c_2)T(c_1,c_2)^T. The unrestricted maximizing amplitudes T^-1(J_1,f_2)^T are both strictly positive since X<0, the determinant is positive and J_1,J_2,f_2>0. They evaluate to 1.07399735199583 and 0.0136215982611982. Hence the exact improved lower certificate is
$$\boxed{C_{\rm disk}\ge C_{\rm cl}+
\frac{J_2J_1^2-2XJ_1 f_2+J_1 f_2^2}{J_1J_2-X^2}.}\tag{95.5}$$
The rational interval check gives a strict enclosure of the right-hand expression between 0.6374755 and 0.6374756; its approximate evaluation is 0.6374755001923647509. The lower certificate itself is strictly smaller than the full optimum by Stage 86: its total gap is positive at every exterior off-ray point (S>0 there and the perturbations are nonnegative), whereas the actual optimizer has pressure off the ray. The Stage 77 upper certificate (approximate 0.800153942870465) still holds.

The new field is completely explicit, and the two-angle finite optimization has been solved exactly. It does not evaluate the true exterior free boundary or C_disk itself. The physical transfer to arbitrary original rectangular dimensions, normal and shear stiffness uses Stage 71; no change to the local singularity law is made. The remaining zero-flux rate outside proved regimes is not resolved by these bounds.
