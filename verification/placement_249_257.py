"""Exact coefficient and comparison checks. No meshing or fitted constants."""
import sympy as sp
from fractions import Fraction as R
from itertools import product


def zero(expr):
    assert sp.cancel(expr) == 0, expr


h, k, rho, p, a, b, q, y, f = sp.symbols("h k rho p a b q y f")
zero(k*y*y/2+h*y*p+h*h*p*p/(2*k)-k*(y+h*p/k)**2/2)
zero(-rho*(2*(-p/k)*p+k*(-p/k)**2)-rho*p*p/k)

# Matrix inverse and Jacobian used for transporting Hessians.
for i, j, m, n in product(range(-2,3), repeat=4):
    T = sp.Matrix([[i,j],[m,n]])
    I = sp.eye(2)
    assert (I+h*T).det().expand()==1+h*(i+n)+h*h*(i*n-j*m)
    assert ((I+h*T)*(I-h*T+h*h*T**2)-I-h**3*T**3).expand()==sp.zeros(2)

# A genuinely nonlinear transport. Check the Hessian chain rule at a point.
x, y = sp.symbols("x y")
pos = sp.Matrix([x,y])
phi = sp.Matrix([x+h*x*y,y+h*x**2])
DT = phi.jacobian(pos)
w = x**2*y+2*y**2
wt = w.subs({x:phi[0],y:phi[1]},simultaneous=True)
grad = sp.Matrix([sp.diff(w,t) for t in pos]).subs({x:phi[0],y:phi[1]}, simultaneous=True)
lhs = sp.hessian(wt,pos)-sum((grad[i]*sp.hessian(phi[i],pos) for i in range(2)),sp.zeros(2))
rhs = DT.T*sp.hessian(w,pos).subs({x:phi[0],y:phi[1]},simultaneous=True)*DT
assert (lhs-rhs).expand()==sp.zeros(2)

# Normal and signed shear penalties. Quotient correction and affine relaxation.
zero(y*y/(h*b)-2*f*y+h*b*f*f-(y-h*b*f)**2/(h*b))
J, g, M, ell, v, B = sp.symbols("J g M ell v B")
zero(sp.series((h*(a-J)+h*h*b)/(1+g*h+p*h*h),h,0,3).removeO()
     - h*(a-J)-h*h*(b-g*(a-J)))
zero(a*y*y+2*b*y+b*b/a-a*(y+b/a)**2)
zero(B-M*v*v+ell*v-(B+ell**2/(4*M))+M*(v-ell/(2*M))**2)

# Coefficient extraction for a bilinear two-field quotient with a released row.
# min over r of -2 f r + a r^2 + r^2/(b h) + 2 q h v r
row = -(f-q*h*v)**2*b*h/(1+a*b*h)
zero(sp.series(row,h,0,3).removeO()+f*f*b*h-h*h*(a*b*b*f*f+2*f*q*b*v))
zero(sp.series(-J*h/(1-p*h),h,0,3).removeO()+J*h+J*p*h*h)

count = 0
for A, B, j1, j2 in product(range(1,8),range(1,8),range(7),range(7)):
    if j1 <= j2:
        continue
    displacement2 = R(j1-j2,A+B)
    score = R(B*j1+A*j2,A+B)
    assert j1-A*displacement2 == j2+B*displacement2 == score
    assert j2 < score < j1
    count += 1
# Exact interval membership, including roots and the degenerate d=0 case.
for u,d,t,alpha in product(range(1,9),range(6),range(1,10),range(1,6)):
    value = t**alpha*(u-t*d)
    if d:
        s = R(alpha*u,(1+alpha)*d)
        peak = s**alpha*R(u,1+alpha)
        ratio = t/s
        assert value == peak*ratio**alpha*(1+alpha-alpha*ratio)
        assert value <= peak
    else:
        assert value == t**alpha*u
    count += 1
# Three positive expense shares, exact square regret. No division at zero.
for a,b,c,i,j in product(range(1,5), repeat=5):
    den = a+b+c
    star = [R(num,den) for num in (a,b,c)]
    shares = [R(num,i+j+1) for num in (i,j,1)]
    excess = sum(z*z/x for z,x in zip(star,shares))-1
    assert excess == sum((x-z)**2/x for z,x in zip(star,shares)) >= 0
    count += 1
print(f"249-257: symbolic transport and release checks, 625 matrices, {count} rational cases passed")
