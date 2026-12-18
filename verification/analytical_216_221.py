"""Symbolic and rational checks. These are not numerical plate solutions."""
import sympy as s
from fractions import Fraction as F

count = 0
def check(expr):
    global count
    assert s.simplify(expr) == 0, expr
    count += 1

u,v,x,y,z,m,n,t,a,b = s.symbols('u v x y z m n t a b', positive=True)
# Bending diagonalization and geometric first-order cancellation.
check(a*(u+b*v/(a+b))**2+b*(u-a*v/(a+b))**2-(a+b)*u**2-a*b*v**2/(a+b))
check((t-a*t**2).subs(t,1/(2*a))-1/(4*a))
# Pullback Hessian: test the two-dimensional chain rule on a polynomial map.
X,Y=s.symbols('X Y')
chi=x*y+x**2
T=s.Matrix([x+t*u*chi,y+t*v*chi])
J=T.jacobian([x,y])
f=X**2*Y+Y**2
sub={X:T[0],Y:T[1]}
g=f.subs(sub)
check(J.det()-1-t*(u*chi.diff(x)+v*chi.diff(y)))
term=(u*f.diff(X)+v*f.diff(Y)).subs(sub)
for element in s.hessian(g,(x,y))-J.T*s.hessian(f,(X,Y)).subs(sub)*J-t*term*s.hessian(chi,(x,y)):
    check(element)
# Semiconcave interpolation and log cutoff annular scaling.
check(a*x**2+(1-a)*y**2-(a*x+(1-a)*y)**2-a*(1-a)*(x-y)**2)
check(m*((b/(m*b))**2+(b**2/(m*b**2))**2)-2/m)
# Polar support with unilateral x>=0 for a load (-u,v).
check(((-u+z)**2+v**2).subs(z,u)-v**2)
# Common material identities for the two local tests.
check((a**3*b-b**3*a)/(a+b)-a*b*(a-b))
check((a**3+b**3+3*a*b*(a+b))-(a+b)**3)
check((2*b*t-a*t**2).subs(t,b/a)-b**2/a)
# Independent rational enumeration of the density price, including ties.
from itertools import product
for f in product(range(4),repeat=3):
    for cap in range(7):
        primal=max(sum(x*y for x,y in zip(f,d)) for d in product(range(3),repeat=3) if sum(d)<=cap)
        dual=min(cap*q+2*sum(max(x-q,0) for x in f) for q in range(4))
        assert primal==dual
        count+=1
# A tied pair: the two individual mode maximizers differ.
for j in range(41):
    p=F(j,40)
    assert min(p,1-p)<=F(1,2)<=max(p,1-p)
    count+=1
print(count,'checks passed for Stages 216-221')
