"""Symbolic boundary kernel identities and illustrative disk upper evaluation."""
import sympy as s
import mpmath as mp
from fractions import Fraction as F

nu,k,y=s.symbols('nu k y', positive=True)
A=s.symbols('A')
u0=A*(1+(1-nu)*k*y/2)*s.exp(-k*y)
assert s.simplify(s.diff(u0,y,4)-2*k*k*s.diff(u0,y,2)+k**4*u0)==0
assert s.simplify((s.diff(u0,y,2)-nu*k*k*u0).subs(y,0))==0
assert s.simplify((s.diff(u0,y,3)-(2-nu)*k*k*s.diff(u0,y)).subs(y,0)-A*(1-nu)*(3+nu)*k**3/2)==0
# Exact atom coefficient from the quadratic term of 2 cos(r k)-2.
r=s.symbols('r',real=True)
assert s.diff(2*s.cos(r)-2,r,2).subs(r,0)/2==-1
# Weighted end trace for d(X)=X(L-X).
X,L=s.symbols('X L',positive=True)
assert s.limit(X/(X*(L-X)),X,0,dir='+')==1/L
assert s.limit((L-X)/(X*(L-X)),X,L,dir='-')==1/L
# Finite positive pressure: Hausdorff moments on unit square.
u,v=s.symbols('u v',real=True)
for i in range(1,6):
    assert s.expand(sum(s.binomial(i,j)*u**j*(1-u)**(i-j) for j in range(i+1)))==1
    assert s.expand(sum(s.binomial(i,j)*F(j,i)*v**j*(1-v)**(i-j) for j in range(i+1)))==v
print('16 symbolic identities passed (boundary ODE, moment, shear, trace and Bernstein sums).')
# Disk upper witness: fixed rational heights and amplitudes, exact formulas
# evaluated at high precision, not an outward-rounded interval certificate.
mp.mp.dps=65
root=mp.findroot(lambda t:3*(1-t*t)**2*mp.log((1+t)/(1-t))**2+4*t*(1+t*t)*mp.log((1+t)/(1-t))-20*t*t,(mp.mpf('.743'),mp.mpf('.744')))
d=1/(1-root*root); ell=mp.log((1+root)/(1-root))
B=-4*root/(3*(1-root*root)*(2*root+(1-root*root)*ell)); A=1-B
m=-3*mp.pi*B/(2*mp.sqrt(d-1)); C=3*mp.pi/4*(d+2*B)
def U(d,x,y):
    z=x+1j*y; v=mp.sqrt(d-z)
    Q=3/(8*mp.sqrt(d))*mp.log((mp.sqrt(d)+v)/(mp.sqrt(d)-v))
    Fd=(d/4-5*z/8)*v+z*z*Q/2
    return mp.re(Fd-1j*y*(z*Q-3*v/4))
def row(h):
    x=mp.sqrt(1-h*h)
    return x,[(x,h,1),(x,-h,1),(mp.mpf(1),0,-2*x),(mp.mpf(0),0,-2*(1-x))]
def gram(r,s):
    return sum(a*b*(z*mp.log(z)/(16*mp.pi) if z else 0) for x,y,a in r for X,Y,b in s for z in [(x-X)**2+(y-Y)**2])
h=[mp.mpf(7)/50,mp.mpf(1)/4]; data=[row(y) for y in h]; x=[a[0] for a in data]; rows=[a[1] for a in data]
for row0 in rows:
    assert abs(sum(c for X,Y,c in row0))<mp.mpf('1e-60')
    assert abs(sum(X*c for X,Y,c in row0))<mp.mpf('1e-60')
    assert abs(sum(Y*c for X,Y,c in row0))<mp.mpf('1e-60')
q=[-(A*U(d,X,Y)+B*U(d-1,X-1,Y)) for X,Y in zip(x,h)]
t=[mp.mpf(73)/100,mp.mpf(98)/100]; Z=mp.matrix([[gram(r,s) for s in rows] for r in rows])
assert 2*sum(a*b for a,b in zip(x,t))<m
assert min(q)>0
val=C-4*sum(a*b for a,b in zip(q,t))+(mp.matrix(t).T*Z*mp.matrix(t))[0]
assert mp.mpf('.7888')<val<mp.mpf('.7890')
print('Disk bound evaluated:',mp.nstr(val,35))
print('Budget slack:',mp.nstr(m-2*sum(a*b for a,b in zip(x,t)),25))
