"""Scalar and rational checks for Stages 90-92, not a continuum plate solve."""
import sympy as s
from fractions import Fraction as Q
import mpmath as mp
M,r,l,n,a,t,F=s.symbols('M r l n a t F', positive=True)
assert s.simplify(l*l/M-l*l/(M+r)-r*(l/M)**2/(1+r/M))==0
assert s.expand(n*a*a-2*t*F*a-(n*(a-t*F/n)**2-t*t*F*F/n))==0
x,y,p,q=s.symbols('x y p q', real=True)
assert s.expand((x+y)**2+(x-y)**2-2*(x*x+y*y))==0
assert s.expand((p+q)**2+(p-q)**2-2*(p*p+q*q))==0
count=4
for e in [Q(1),Q(2),Q(5)]:
    for o in [Q(1),Q(3),Q(7)]:
        for v in [Q(0),Q(1,4),Q(1,2),Q(1)]:
            assert min(e,o)<=v*e+(1-v)*o<=max(e,o)
            count+=1
# Two hypothetical hard critical branches: separate maxima overestimate joint loss.
for A,B in [(Q(4),Q(9)),(Q(2),Q(3)),(Q(1),Q(1))]:
    for eta,rho in [(Q(1),Q(1)),(Q(2),Q(1,3)),(Q(1,7),Q(5))]:
        assert max(eta*A,rho*B)<eta*A+rho*B
        count+=1
nu=Q(3,10); L=1000; b=150; contrast=2; hx=2
C=1-contrast+contrast**2
assert C<4*(1-nu**2)
assert C<(1-nu**2)+2*(1-nu)*Q(L,b)**2
count+=2
mp.mp.dps=35
z=mp.findroot(lambda x:mp.tan(x)-x,(4.4,4.5))
lim=mp.sqrt(2*(1-mp.mpf('.3'))*mp.pi**2/(4*z*z/(1-mp.mpf('.004'))**2-(1-mp.mpf('.3')**2)*mp.pi**2))
print(count,'symbolic/rational cases passed; uniform centerline b/L threshold:',lim)
