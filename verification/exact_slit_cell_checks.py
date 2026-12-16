"""Stage 11 exact unrestricted slit-cell identities (not a global blow-up test)."""
import math
import sympy as sp
from scipy.integrate import quad

x,a=sp.symbols('x a', positive=True)
v=sp.sqrt(a-x)
# Formula on the positive free segment 0<x<a.
q=3/(8*sp.sqrt(a))*sp.log((sp.sqrt(a)+v)/(sp.sqrt(a)-v))
p=x*q-sp.Rational(3,4)*v
u=(a/4-5*x/8)*v+x*x*q/2
for expr in [sp.diff(u,x)-p,sp.diff(p,x)-q,sp.diff(q,x)+3/(8*x*v)]:
    assert sp.simplify(expr)==0
assert sp.limit(u,x,0,dir='+')==a**sp.Rational(3,2)/4
assert sp.limit(u,x,a,dir='-')==0
assert sp.limit(p,x,a,dir='-')==0
assert sp.limit(q,x,a,dir='-')==0
# Beta integrals, using their exact values.
assert sp.simplify(sp.beta(sp.Rational(3,2),sp.Rational(1,2)).rewrite(sp.gamma)-sp.pi/2)==0
A=4**sp.Rational(2,3)
F=3*sp.pi/(2*sp.sqrt(A))
I=sp.pi*A/2
C=3*F
assert sp.simplify(3*I-4*F)==0
assert sp.simplify(8*C**sp.Rational(3,2)/(27*sp.pi*sp.sqrt(3))-sp.sqrt(2*sp.pi/3))==0
assert sp.simplify(C-9*sp.pi/2**sp.Rational(5,3))==0
# Independent quadrature of the line integral and total contact mass.
AA=float(A)
def trace(x):
    if x>=AA: return 0.
    if x==0: return 1.
    v=math.sqrt(AA-x); q=3/(8*math.sqrt(AA))*math.log((math.sqrt(AA)+v)**2/abs(x))
    return (AA/4-5*x/8)*v+x*x*q/2
I_num=quad(lambda x:(1-trace(x))*x**(-1.5),0,AA,epsabs=1e-10)[0]+2/math.sqrt(AA)
F_num=quad(lambda t:3/(AA+t*t),0,math.inf,epsabs=1e-10)[0]
assert math.isclose(I_num,float(I),rel_tol=1e-9)
assert math.isclose(F_num,float(F),rel_tol=1e-10)
# Check the positive Poisson-biharmonic extension of the original slit trace.
for X,Y in [(0.,1.),(1.,.7),(-2.,.3),(.5,2.)]:
    exact=math.hypot(X,Y)**1.5*math.sin(math.atan2(Y,X)/2)**3
    integral=quad(lambda t:2*Y**3/math.pi*t**1.5/((X+t)**2+Y*Y)**2,0,math.inf,epsabs=1e-10)[0]
    assert math.isclose(exact,integral,rel_tol=1e-8,abs_tol=1e-9)
print('a, F, C, Lambda:',float(A),float(F),float(C),float(sp.sqrt(2*sp.pi/3)))
print('line integral, mass:',I_num,F_num)
print('all symbolic and quadrature checks passed')
