"""Algebraic checks for the flux, force-envelope and subscale comparisons."""
import sympy as s
from fractions import Fraction as R
D,F,f,l,T,a,N,n,p,d,t,C,u=s.symbols('D F f l T a N n p d t C u',positive=True)
P=4*f*a/l
K=2*f*f*a
assert s.simplify((P**2/T-K*F/(s.pi*D)).subs(a,F*l*l*T/(8*s.pi*D)))==0
assert s.simplify((2*s.pi*D*P/(f*F*T)-l).subs(a,F*l*l*T/(8*s.pi*D)))==0
assert s.simplify((s.pi*D*P**2/(2*F*f*f*T)-a).subs(a,F*l*l*T/(8*s.pi*D)))==0
assert s.expand(t*(d+(1-t)*N*N)-((d+N*N)**2/(4*N*N)-N*N*(t-(d+N*N)/(2*N*N))**2))==0
assert s.expand((d+N*N)-2*u*N-((N-u)**2+d-u*u))==0
assert s.expand((-d+(n-s.Symbol('M'))*a*a+2*N*a).subs(N,n*a)-(3*n*a*a-d-s.Symbol('M')*a*a))==0
assert s.simplify((P**2/T).subs(a,F*l*l*T/(8*s.pi*D))-(F*f/(2*s.pi*D))**2*l*l*T)==0
count=7
for n0 in map(R,[1,5,20]):
 for a0 in map(R,[1,2,3]):
  for d0 in map(R,[0,1,7]):
   N0=n0*a0
   c0=n0*d0
   for t0 in [R(1,2),R(1),R(2)]:
    assert t0*(c0+(1-t0)*N0*N0)==(c0+N0*N0)**2/(4*N0*N0)-N0*N0*(t0-(c0+N0*N0)/(2*N0*N0))**2
    count+=1
print(count,'symbolic/rational checks passed')
