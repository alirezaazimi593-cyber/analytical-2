"""Algebraic checks for the balanced cell, not a continuum solve."""
import sympy as s
from fractions import Fraction as R
from itertools import product
r,L,F,d,k,c=s.symbols('r L F d k c', positive=True)
G=r**2*s.log(r)/(8*s.pi)
assert s.simplify(L**2*G.subs(r,r/L)-G+r**2*s.log(L)/(8*s.pi))==0
assert s.simplify(r*s.diff(G,r)-2*G-r**2/(8*s.pi))==0
# unit-load scaling of Stage 11; squared nearest radius is 6*pi
D=4**s.Rational(2,3); F0=3*s.pi/(2*s.sqrt(D))
assert s.simplify(D**2*F0-6*s.pi)==0
# first and second moment identities in the dilation of a balanced cell
u,M2,dp=s.symbols('u M2 dp', real=True)
assert s.expand(L**2*(k*M2-dp/(8*s.pi)-u)-(k*L**2*M2-L**2*dp/(8*s.pi)-L**2*u))==0
# exact contact derivative after eliminating the radial quadratic coefficient
A,B,C,Cp=s.symbols('A B C Cp')
assert s.expand((B*r+2*r*r*C+r**3*Cp)-2*(A+B*r+r*r*C)-(-2*A-B*r+r**3*Cp))==0
# normalized physical material flux scale
n,Dr,N=s.symbols('n Dr N', positive=True)
rho=s.sqrt(Dr/n); a=N/n
assert s.simplify(N*a/rho-N**2/s.sqrt(Dr*n))==0
count=6
for x,y in product([R(-2,3), R(0), R(3,4)], repeat=2):
 for h in [R(1),R(3,2),R(5)]:
  # Bilinear mass transfer within a cell preserves both coordinates.
  a0=(x+1)/2; b0=(y+1)/2
  weights=[(1-a0)*(1-b0),a0*(1-b0),(1-a0)*b0,a0*b0]
  nodes=[(-h,-h),(h,-h),(-h,h),(h,h)]
  assert all(w>=0 for w in weights) and sum(weights)==1
  assert sum(w*z[0] for w,z in zip(weights,nodes))==h*x
  assert sum(w*z[1] for w,z in zip(weights,nodes))==h*y
  count+=3
print(count,'symbolic/rational checks passed')
