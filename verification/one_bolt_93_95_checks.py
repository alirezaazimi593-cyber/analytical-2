"""Exact scalar and finite-matrix checks for Stages 93-95, not a continuum solve."""
import sympy as s
from fractions import Fraction as F
from math import isqrt
# Augmented secular reconstruction and observation completion.
A=s.diag(-2,3,5,7); O=s.Matrix([[1,2,0,1],[0,1,1,2]])
C=s.diag(s.Rational(1,3),s.Rational(1,5)); R=O*A.inv()*O.T
assert s.simplify((A+O.T*C.inv()*O).det()-A.det()*(s.eye(2)+C.inv()*R).det())==0
# Exact minimum of a positive complement subject to observations.
P=s.diag(2,3,5); L=s.Matrix([[1,0,1],[0,1,1]])
R=L*P.inv()*L.T; b=s.Matrix([2,-1]); y=P.inv()*L.T*R.inv()*b
assert L*y==b and (y.T*P*y)[0]==(b.T*R.inv()*b)[0]
# Schur elimination with a neutral unrestricted coordinate.
p,q,b1,b2=s.symbols('p q b1 b2',real=True)
M=s.Matrix([[2,0,1,-1],[0,0,0,0],[1,0,1,2],[-1,0,2,1]])
X=s.Matrix([p,q,b1,b2]); S=M[2:,2:]-M[2:,:2]*M[:2,:2].pinv()*M[:2,2:]
assert s.expand((X.T*M*X)[0]-2*(p+(b1-b2)/2)**2-(s.Matrix([b1,b2]).T*S*s.Matrix([b1,b2]))[0])==0
assert S==s.Matrix([[s.Rational(1,2),s.Rational(5,2)],[s.Rational(5,2),s.Rational(1,2)]])
for m in range(2,9):
    B=s.ones(m)-s.eye(m)
    assert B.eigenvals()=={-1:m-1,m-1:1}
    for i in range(m):
        assert B[i,i]==0
# Clamped disk boundary data and Mellin Euler roots.
r=s.symbols('r',positive=True)
w0=-4/(3*s.pi)*(r**s.Rational(3,2)-r*r+r*r*s.log(r)/2)
w1=8/(5*s.pi)*(r**s.Rational(3,2)-3*r/4-r**3/4)
Lapl=lambda w,m:s.diff(w,r,2)+s.diff(w,r)/r-m*m*w/r**2
assert s.simplify(Lapl(w0,0).subs(r,1))==-1/(3*s.pi)
assert s.simplify(s.diff(Lapl(w0,0),r).subs(r,1))==-7/(6*s.pi)
assert s.simplify(Lapl(w1,1).subs(r,1))==-6/(5*s.pi)
assert s.simplify(s.diff(Lapl(w1,1),r).subs(r,1))==-21/(5*s.pi)
u=s.sqrt((4-s.sqrt(10))/3); v=s.sqrt((4+s.sqrt(10))/3)
for z in [u,v]: assert s.simplify(3*z**4-8*z**2+2)==0
assert s.simplify(u*u+v*v)==s.Rational(8,3)
assert s.simplify(u*u*v*v)==s.Rational(2,3)
# Rigorous rational interval arithmetic for the finite radical expression.
class I:
    def __init__(self,a,b=None):
        if isinstance(a,I): self.a,self.b=a.a,a.b
        else: self.a,self.b=F(a),F(a if b is None else b)
    def __add__(self,o):
        o=I(o); return I(self.a+o.a,self.b+o.b)
    __radd__=__add__
    def __neg__(self): return I(-self.b,-self.a)
    def __sub__(self,o): return self+-I(o)
    def __rsub__(self,o): return I(o)+-self
    def __mul__(self,o):
        o=I(o); z=[a*b for a in (self.a,self.b) for b in (o.a,o.b)];return I(min(z),max(z))
    __rmul__=__mul__
    def __truediv__(self,o):
        o=I(o);assert not o.a<=0<=o.b;return self*I(1/o.b,1/o.a)
    def __rtruediv__(self,o): return I(o)/self
    def sqrt(self):
        assert self.a>=0; N=10**30
        lo=isqrt(self.a.numerator*N*N//self.a.denominator)
        hi=isqrt(self.b.numerator*N*N//self.b.denominator)+1
        return I(F(lo,N),F(hi,N))
    def bounds(self):return float(self.a),float(self.b)
def ataninv(n,k=40):
    a=sum((-1)**j*F(1,(2*j+1)*n**(2*j+1)) for j in range(k))
    b=a+(-1)**k*F(1,(2*k+1)*n**(2*k+1))
    return I(min(a,b),max(a,b))
pi=16*ataninv(5)-4*ataninv(239)
u=((4-I(10).sqrt())/3).sqrt();v=((4+I(10).sqrt())/3).sqrt()
K=6*pi*(u+v); a=F(4,3)/(K*u*v); d=-F(8,15)/K; b=a+d
assert a.a>0 and b.a>0 and (b-(1-v)*a).a>0
J1=(F(16,9)/(u*v)+F(64,225))/K
Ccl=9*pi/16-34/(9*pi)
assert (Ccl+J1).a>F(6276256,10**7) and (Ccl+J1).b<F(6276258,10**7)
def powers(ks,a,b):
    i,j=ks; return [(i,(j*a-b)/(j-i)),(j,(b-i*a)/(j-i))]
P=[powers([1+u,1+v],a,b),powers([1-u,1-v],a,b)]
kplus=1+I(33).sqrt()/3;kminus=1-I(33).sqrt()/3
Q=[[(kplus,1/(kplus-2)),(I(2),-1/(kplus-2))],[(kminus,1/kminus),(I(0),-1/kminus)]]
X=2*pi*sum(sign*c*e*i*i*j*j/(i+j-2) for pp,qq,sign in zip(P,Q,[1,-1]) for i,c in pp for j,e in qq)
J2=pi*(6+2*I(33).sqrt()); f=F(8,21); det=J1*J2-X*X
assert X.b<0 and det.a>0
z1=(J2*J1-X*f)/det;z2=(J1*f-X*J1)/det
assert z1.a>0 and z2.a>0
val=Ccl+J1*z1+f*z2
assert val.a>F(6374755,10**7) and val.b<F(6374756,10**7)
print('All symbolic identities, 7 index examples and rational interval certificates passed.')
print('One-angle lower bound:',(Ccl+J1).bounds())
print('Cross work:',X.bounds())
print('Combined lower bound:',val.bounds())
