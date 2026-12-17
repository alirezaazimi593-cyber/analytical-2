"""Exact local-law and finite-trial identities; not a continuum plate solve."""
import sympy as s
from fractions import Fraction as F
import mpmath as mp
x,z=s.symbols('x z', real=True)
c=s.symbols('c', real=True)
assert s.trigsimp(s.sin(x)*(s.cos(x)-c)**2-((c*c+s.Rational(1,4))*s.sin(x)-c*s.sin(2*x)+s.sin(3*x)/4),method='fu')==0
w=x-s.sin(z*x)/s.sin(z)
assert s.simplify(s.diff(w,x,4)+z*z*s.diff(w,x,2))==0
assert w.subs(x,0)==0 and s.simplify(w.subs(x,1))==0
assert s.diff(w,x,2).subs(x,0)==0
assert s.simplify(s.diff(w,x).subs(x,1)-(1-z/s.tan(z)))==0
R=s.symbols('R',positive=True)
r=s.symbols('r',positive=True)
assert s.integrate(2*s.pi*r**-3,(r,R,s.oo))/(2*s.pi)**2 ==1/(4*s.pi*R**2)
assert s.integrate(2*r**-4,(r,R,s.oo))==2/(3*R**3)
D1,D2,N=s.symbols('D1 D2 N', positive=True)
Dr=D1*D2/(D1+D2)
assert s.simplify(N*N/D1+N*N/D2-N*N/Dr)==0
for t1,t2 in [(1,1),(1,2),(2,5),(3,7)]:
    T=t1+t2; D1=t1**3; D2=t2**3
    for w1,w2 in [(1,2),(-2,3),(4,-1)]:
        g=w1-w2; v=F(t1*w1+t2*w2,T)
        assert t1*w1*w1+t2*w2*w2==T*v*v+F(t1*t2,T)*g*g
        assert D1*w1*w1+D2*w2*w2==(D1+D2)*v*v+2*F(D1*t2-D2*t1,T)*g*v+F(D1*t2*t2+D2*t1*t1,T*T)*g*g
print('8 symbolic assertions/groups and 12 exact rational transformation cases passed.')
mp.mp.dps=35
z0=mp.findroot(lambda x:mp.tan(x)-x,(4.4,4.5))
print('root:',z0,'ceiling ratio:',z0*z0/(4*mp.pi**2))
