"""Symbolic and floating-point checks of Stage 10 cell constants only."""
import sympy as s
from scipy.integrate import quad
import math

u=s.symbols('u', positive=True)
w=1+15*u**2-6*u**2*s.log(u)-16*u**s.Rational(3,2)
lap=s.diff(w,u,2)+s.diff(w,u)/u
assert all(s.simplify(s.diff(w,u,i).subs(u,1))==0 for i in range(3))
assert s.diff(w,u,3).subs(u,1)==-6
I=s.integrate((1-w)*u**(-s.Rational(3,2)),(u,0,1))+2
E=2*s.pi*s.integrate(lap**2*u,(u,0,1))
assert I==s.Rational(16,3) and E==48*s.pi
R=(12*s.pi)**s.Rational(2,3)
rad=s.simplify(3*I/s.sqrt(R)-E/R**2)
assert s.simplify(rad-2*(18/s.pi)**s.Rational(1,3))==0
# Fourier norm: split the real-line double integral into the interior square
# and the two exterior half-lines. The factor 144 comes from K=12(sqrt(u)-u).
I1=2*s.Rational(2,3)*s.integrate(1/(1+s.sqrt(u)),(u,0,1))
I2=2*s.integrate(1/(1+s.sqrt(u))**2,(u,0,1))
O1=s.integrate((1-s.sqrt(u))**2,(u,0,1))
O2=s.integrate(2*u**3*(1-u)/(1+u),(u,0,1))
N=s.simplify(144*(I2-2*I1+1+2*(O1+O2))/(8*s.pi))
assert s.simplify(N-6*(4*s.log(2)-1)/s.pi)==0
Rstar=(24/N)**s.Rational(2,3)
upper=s.simplify(12/s.sqrt(Rstar)+N*Rstar/4)
assert s.simplify(upper-9*((8*s.log(2)-2)/s.pi)**s.Rational(1,3))==0
# Numerical check of split interior and exterior integrals (not certification).
integrand=lambda t: 2*(1/(1+math.sqrt(t))**2-4/3/(1+math.sqrt(t))+1/2)
inside=quad(integrand,0,1)[0]
outside=2*quad(lambda x:(1-math.sqrt(x))**2+x*(1-math.sqrt(x))/(1+math.sqrt(x)),0,1)[0]
assert abs(144*(inside+outside)/(8*math.pi)-float(N))<1e-9
print('radial radius, radial constant',float(R),float(rad))
print('dual norm squared, optimal dual radius, upper constant',float(N),float(Rstar),float(upper))
print('gradient coefficient multipliers',*[8*float(c)**1.5/(27*math.pi*math.sqrt(3)) for c in (rad,upper)])
print('symbolic identities and numerical split integral passed')
