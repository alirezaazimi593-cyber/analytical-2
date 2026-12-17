"""Check algebra of Stages 81 and 82, not continuum regularity."""
import sympy as s

d1,d2,t1,t2,x,y = s.symbols("D1 D2 t1 t2 x y", positive=True)
v = (d1*x+d2*y)/(d1+d2)
assert s.simplify((t1+t2)*v+(t1*d2-t2*d1)*(x-y)/(d1+d2)-t1*x-t2*y)==0
tau,c,h,k,j = s.symbols("tau c h k j", positive=True)
norm2 = (h+2*tau*k+tau**2*j)/(1-c*tau)**2
assert s.diff(norm2,tau).subs(tau,0).expand() == 2*(k+c*h)
# Two-coordinate pencil Q=-2Fxa, G=x^2+a^2. The pinned target is zero.
F,eps,n = s.symbols("F eps n", positive=True)
T = F**2/eps-eps
assert s.expand(eps*(eps+T)-F**2)==0
assert s.limit(eps*T,eps,0)==F**2
delta = 2*F**2/(s.sqrt(n**2+4*F**2)+n)
assert s.limit(n*delta,n,s.oo)==F**2
# Scalar opening gain A*r^(2/3). Optimize gain-n*r^2, then invert.
A,r = s.symbols("A r", positive=True)
gain = A*r**s.Rational(2,3)-n*r**2
star = (A/(3*n))**s.Rational(3,4)
assert s.simplify(gain.diff(r).subs(r,star))==0
assert s.simplify(n*gain.subs(r,star)**2-4*A**3/27)==0
print("Shear, signed-section derivative and both budget powers passed")
