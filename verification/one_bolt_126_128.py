"""Algebraic checks of transport, logarithmic capacity and load laws."""
import sympy as s
from fractions import Fraction as R
D,F,N,a,l,T,n,M,delta,p,K,f=s.symbols('D F N a l T n M delta p K f', positive=True)
x,y=s.symbols('x y',real=True)
u=s.Function('u')(x)
r=s.symbols('r',positive=True)
v=s.Function('v')(r)
# For gap r*v(r)*cos(theta), the first angular Laplacian coefficient.
assert s.expand(s.diff(r*v,r,2)+s.diff(r*v,r)/r-(r*v)/r**2)==r*s.diff(v,r,2)+3*s.diff(v,r)
# Logarithmic coordinates: r*v''+3v'=(u''+2u')/r.
assert s.simplify((s.diff(u,x,2)-s.diff(u,x)+3*s.diff(u,x))-(s.diff(u,x,2)+2*s.diff(u,x)))==0
assert s.expand((s.diff(u,x,2)+2*s.diff(u,x))**2-s.diff(u,x,2)**2-4*s.diff(u,x)**2-s.diff(2*s.diff(u,x)**2,x))==0
# Exact leading capacity coefficient when a=F*l^2*T/(8*pi*D).
assert s.simplify((4*s.pi*D*(2*a/l)**2/T/a).subs(a,F*l*l*T/(8*s.pi*D)))==2*F
# Fixed-load energy and actual-winner energy transfer.
assert s.expand((-delta-n*a*a+M*a*a+2*(n-M)*a*a)-(-delta+(n-M)*a*a))==0
assert s.expand((-delta+(n-M)*a*a+2*N*a).subs(N,n*a)-(3*n*a*a-delta-M*a*a))==0
assert s.simplify(-s.diff(K/f,f)-2*(K/(2*f*f)))==0
assert s.simplify((p-K/f).subs(K,p*f))==0
# Outer paraboloid from the double zero at a unit vector.
e1,e2=s.symbols('e1 e2',real=True)
assert s.expand(1-2*(e1*x+e2*y)+x*x+y*y-((x-e1)**2+(y-e2)**2))==1-e1**2-e2**2
count=9
for f0 in map(R,[1,2,4]):
 for f1 in map(R,[2,3,7]):
  for K0 in [R(1,7),R(2),R(5,3)]:
   R0,R1=K0/f0,K0/f1
   a0,a1=K0/(2*f0*f0),K0/(2*f1*f1)
   assert R1/R0==f0/f1 and a1/a0==(f0/f1)**2
   count+=2
print(count,'symbolic/rational identities passed')
