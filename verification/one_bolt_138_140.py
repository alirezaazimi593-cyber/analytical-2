"""Checks for singular-curvature and matching identities; not a PDE solve."""
from fractions import Fraction as R
from itertools import product
import sympy as s
k,d,t,x,rho,N,n,Dr,f,c,m,J,L=s.symbols('k d t x rho N n Dr f c m J L', positive=True)
# Rank-one negative logarithmic-square term, minimized in x.
expr=k*x*x-d*x*t/(4*s.pi)
assert s.simplify(expr.subs(x,d*t/(8*s.pi*k))+d*d*t*t/(64*s.pi**2*k))==0
assert s.simplify(s.diff(expr,x).subs(x,d*t/(8*s.pi*k)))==0
# Hessian of |z|^2 log|z| on the horizontal axis.
y=s.symbols('y', real=True)
Phi=(x*x+y*y)*s.log(x*x+y*y)/2
assert s.simplify(s.diff(Phi,x,2).subs(y,0)-(2*s.log(x)+3))==0
assert s.simplify(s.diff(Phi,y,2).subs(y,0)-(2*s.log(x)+1))==0
assert s.simplify(s.diff(Phi,x,y).subs(y,0))==0
# Scale and renormalized logarithmic coefficient.
assert s.simplify((N*rho**2).subs(rho,s.sqrt(Dr/n))-Dr*N/n)==0
assert s.expand((m-N)*L+m*(t-L)-(m*t-N*L))==0
# Neutral comparison + virial at an inverse peak.
M2,kap,A,D=s.symbols('M2 kap A D', real=True)
assert s.expand((A+kap*M2-1-D**2/(8*s.pi))-(A-1)-(kap*M2-D**2/(8*s.pi)))==0
count=8
for a,b,z in product([R(-3),R(0),R(5,2)],repeat=3):
    for shift in [R(-1),R(0),R(3)]:
        M=s.Matrix([[a,b],[b,z]])
        S=M+shift*s.eye(2)
        assert S-s.trace(S)*s.eye(2)/2==M-s.trace(M)*s.eye(2)/2
        count+=1
print(count,'symbolic/rational checks passed')
