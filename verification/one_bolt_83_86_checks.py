"""Exact identities for Stages 83-86; not a continuum eigenvalue solver."""
import sympy as s
from fractions import Fraction as F

# Equal-thickness relative carrier comparison, including the neutral complement.
n,a,t,f=s.symbols('n a t f', positive=True)
assert s.expand(n*a*a-2*t*f*a-(n*(a-t*f/n)**2-t*t*f*f/n))==0
# Rank-one secular kernel equation, checked at a simple active root.
D=s.diag(-2,3,5); ell=s.Matrix([2,1,1]); R=D.inv(); m=(ell.T*R*ell)[0]
k=-1/m
assert k>0 and (D+k*ell*ell.T)*R*ell==s.zeros(3,1)
# Dark null at a free pole with nonzero observable.
D=s.diag(-2,0,0,3); ell=s.Matrix([1,1,2,1]); k=s.Rational(1,2)
Z=s.Matrix([0,2,-1,0]); assert (D+k*ell*ell.T)*Z==s.zeros(4,1)
# Perspective examples: exact soft trial root and limiting constants.
u=s.symbols('u',positive=True)
y2=(s.sqrt(1+16*u)-1)/4
assert s.simplify(y2/2+y2**2-u)==0
assert s.limit(y2/u,u,0,dir='+')==2
beta=s.Rational(4,5); p=beta/(2-beta)
assert p==s.Rational(2,3)
assert s.simplify(2*beta**p-beta**(2/(2-beta))-(2-beta)*beta**p)==0
for f0 in map(F,(0,1,3,7)):
    for N in map(F,(1,2,7,30)):
        x=(f0+1)/N
        assert 2*(f0+1)*x-N*x*x==(f0+1)**2/N
# Disk trace cross work and optimized explicit variation.
r=s.symbols('r',positive=True)
f0=4/(3*s.pi); f2=8/(35*s.pi)
w0=-f0*(r**s.Rational(3,2)-r*r+r*r*s.log(r)/2)
w2=-f2*(r**s.Rational(3,2)-s.Rational(5,4)*r**2+s.Rational(1,4)*r**4)
L=lambda w,m:s.diff(w,r,2)+s.diff(w,r)/r-m*m*w/r**2
cross=s.simplify((2*s.pi*L(w0,0)-s.pi*L(w2,2)).subs(r,1))
assert cross==-s.Rational(8,21)
k0=1+s.sqrt(33)/3; k1=1-s.sqrt(33)/3
pi=(r**k0-r**2)/(k0-2); po=(r**k1-1)/k1
for p0 in (pi,po):
    assert s.simplify(p0.subs(r,1))==0
    assert s.simplify(s.diff(p0,r).subs(r,1))==1
# Integrate each pair of radial powers exactly, with no numerical quadrature.
def energy(terms,sign):
    return s.simplify(sum(c*d*(2*i*i*j*j+(i*i-4)*(j*j-4))*sign/(i+j-2) for i,c in terms for j,d in terms))
E1=energy([(k0,1/(k0-2)),(s.Integer(2),-1/(k0-2))],1)
E2=energy([(s.Integer(0),-1/k1),(k1,1/k1)],-1)
assert s.simplify(E1+E2-6-2*s.sqrt(33))==0
imp=s.simplify(cross**2/(s.pi*(E1+E2)))
assert s.simplify(imp-32/(441*s.pi*(3+s.sqrt(33))))==0
C=9*s.pi/16-34/(9*s.pi)+imp
print('All scalar identities passed; 16 exact rational penalty cases passed.')
print('Improvement:',s.N(imp,18))
print('New disk lower bound:',s.N(C,18))
