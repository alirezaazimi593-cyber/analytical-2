"""Algebraic checks for the balanced spring-scale cell (not a PDE solve)."""
import sympy as s
from fractions import Fraction as R
from itertools import product
t,x=s.symbols('t x', positive=True)
L=1+t*t-2*t*x
K=L*s.log(L)/2-t*t*s.log(t)+(2*s.log(t)+1)*t*x
D=(t*t-t*x)*s.log(L/t**2)+2*t*x
assert s.simplify(s.expand_log(t*s.diff(K,t)-D,force=True))==0
r=s.symbols('r',positive=True)
Gamma=r*r*s.log(r)/(8*s.pi)
assert s.simplify(r*s.diff(Gamma,r)-2*Gamma-r*r/(8*s.pi))==0
k=s.symbols('k', real=True)
u=1+k*r*r-Gamma
assert s.simplify(r*s.diff(u,r)-2*u+2+r*r/(8*s.pi))==0
beta,q=s.symbols('beta q',positive=True)
a=beta*(1-q)
assert s.simplify(-a+beta-q*beta)==0
# Exact unit spring scaling, including the L2 forcing factor.
Dr,n,N=s.symbols('Dr n N',positive=True)
rho=s.sqrt(Dr/n); opening=N/n
assert s.simplify(rho**2/(Dr*opening)-1/N)==0
assert s.simplify(rho**3/(Dr*opening)-s.sqrt(Dr)/(N*s.sqrt(n)))==0
# Moment identity for every finitely supported probability (not a cell solution).
count=6
for coords in product([-2,0,3], repeat=3):
 for weights in [(R(1,3),)*3,(R(1,2),R(1,3),R(1,6)),(R(1,4),R(1,4),R(1,2))]:
  mean=sum(w*z for w,z in zip(weights,coords))
  m2=sum(w*z*z for w,z in zip(weights,coords))
  pair=sum(w*v*(z-y)**2 for w,z in zip(weights,coords) for v,y in zip(weights,coords))
  assert pair/2==m2-mean**2
  count+=1
b=2-s.E/2-2/s.E**2
print(count,'symbolic/rational checks passed')
print('Explicit tail exponent (illustrative):',s.N(b/(2*(16+b)),16))
