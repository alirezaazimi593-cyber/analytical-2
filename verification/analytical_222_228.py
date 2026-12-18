"""Exact algebra and rational regression cases, without approximating a plate."""
from fractions import Fraction as F
from itertools import product
import sympy as s

count = 0
def check(expr):
    global count
    assert s.simplify(expr) == 0, expr
    count += 1

p,r,t,a,b,z,g,h,q,k,c,d=s.symbols("p r t a b z g h q k c d",positive=True)
check(r**2/(4*p)-(r*h-p)/h**2-(r*h-2*p)**2/(4*p*h**2))
check(((r*h-p)/h**2).subs(h,2*p/r)-r**2/(4*p))
check((t**2+a*z/t**2).subs(t,(a*z)**s.Rational(1,4))-2*s.sqrt(a*z))
check(t*r*2*s.sqrt(a/t)-2*s.sqrt(a*t*r**2))
check((c+k)**2-(c-k)**2-4*c*k)
check((a+b)*(r+p)-a*r-b*p-(a*p+b*r))
check(1-t/(t+r)-r/(t+r))
check((t*a-g*t*t*b)-(a*a/(4*g*b))*(1-(2*b*g*t/a-1)**2))
for sign in [-1,1]:
    x=a/(2*g*b)*(1+sign*s.sqrt(1-4*g*b*z/a**2))
    check(x*a-g*x*x*b-z)
# Off-diagonal compliance with a free common shift and coupled shear weights.
C=s.Matrix([[1,-1],[-1,1]])*c
D=s.Matrix([[2,1],[1,3]])
f=s.Matrix([a,-a])
M=C+t*D
u=M.inv()*f
for e in M*u-f:
    check(e)
check((u.T*M*u-2*f.T*u+f.T*M.inv()*f)[0])
check(s.limit((t*f.T*M.inv()*f)[0],t,s.oo)-(f.T*D.inv()*f)[0])
# Exact allocation lower bound and equality cases.
for i,j,m,n in product(range(1,5),repeat=4):
    # cost i^2,j^2 and reactions m,n.
    S=i*m+j*n
    x=F(m,i*S)
    y=F(n,j*S)
    assert i*i*x+j*j*y==1 and m*m/x+n*n/y==S*S
    count+=1
# Adaptive versus fixed composition: two affine modal costs and the full simplex.
for A,B,C0,D0,T in product(range(1,5),repeat=5):
    # trial costs A + T*C0*x and B + T*D0*(1-x)
    x=max(0,min(1,F(B+T*D0-A,T*(C0+D0))))
    v=min(A+T*C0*x,B+T*D0*(1-x))
    mix=F(D0,C0+D0)
    dual=min(w*A+(1-w)*B+T*max(w*C0,(1-w)*D0) for w in (0,mix,1))
    assert v==dual
    count+=1
print(count,"symbolic and rational checks passed for Stages 222-228")
