import sympy as s
from fractions import Fraction as F
D,P,f,a,n,M,c,y,d=s.symbols('D P f a n M c y d', positive=True)
r=s.sqrt(6*s.pi*D/n)
B=s.sqrt(2*s.pi*D/3)*P
assert s.simplify(P*r/(B/s.sqrt(n)))==3
assert s.simplify((2*f*a-(n-M)*a*a)*(n-M)-(f*f-((n-M)*a-f)**2))==0
assert s.simplify(n*d-n*n*y*y-(d*d/(4*y*y)-(n*y-d/(2*y))**2))==0
ell,F0,T=s.symbols('ell F0 T', positive=True)
A=F0*ell**2*T/(8*s.pi*D)
assert s.simplify(ell*(-F0*ell*T/(4*s.pi*D))/A)==-2
x1,x2,e1,e2=s.symbols('x1 x2 e1 e2', real=True)
assert s.expand(1-2*(x1*e1+x2*e2)+x1*x1+x2*x2-((x1-e1)**2+(x2-e2)**2))==1-e1**2-e2**2
count=5
for f0 in map(F,[1,2,3]):
 for M0 in map(F,[0,1,3]):
  for n0 in map(F,[5,10,20]):
   for a0 in [F(1,100),F(1,10),f0/(n0-M0)]:
    assert (2*f0*a0-(n0-M0)*a0*a0)*(n0-M0)==f0*f0-((n0-M0)*a0-f0)**2
    count+=1
print(count,'symbolic/rational checks passed')
