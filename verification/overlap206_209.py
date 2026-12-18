"""Exact algebra and rational margins, not a full continuum solver."""
from fractions import Fraction as F
import sympy as s

x, z, r = s.symbols('x z r', positive=True)
f = s.sqrt(r)*s.coth(z*s.sqrt(r))
rhs = z*(s.sinh(x)*s.cosh(x)-x)/(2*x*s.sinh(x)**2)
assert s.simplify((f.diff(r)-rhs.subs(x,z*s.sqrt(r))).rewrite(s.exp)) == 0
assert s.simplify((s.tanh(z)**2-s.tanh(z/2)**2
                   -s.sinh(3*z/2)*s.sinh(z/2)/(s.cosh(z)**2*s.cosh(z/2)**2)
                   ).rewrite(s.exp)) == 0
B = s.symbols('B', positive=True)
psi = 6*x*(B-x)/B**3
assert s.integrate(psi**2,(x,0,B)) == 6/(5*B)
assert s.integrate(psi.diff(x)**2,(x,0,B)) == 12/B**3
B, nu, r, c, P = F(1,10), F(1,3), F(1,3), F(95,100), F(1,10)
K2 = 324*(1/(48*B*(1-nu**2))+B/(24*(1-nu)))
assert K2 < 81
assert 40/(r*9*B*c**2) < 300
assert F(300,10**10)/F(23,32) < F(1,4000)**2
assert F(99,100)*2*c/5-F(9,4000) > F(37,100)
assert F(99,100)**2*F(9,10)*c-F(1,4000)/(2*F(14,1000)) > F(8,10)
assert F(14,1000)**2 < F(8,40000)
assert (P-F(1,300))/(2*F(1,50)) == F(29,12) < F(81,10)
assert F(22,7)*P**2 < F(4,100)
assert F(90,36)*F(9,10) > 2
n, k = s.symbols('n k', positive=True)
assert s.cancel((n-1)/n-(k-1)/k-(n-k)/(n*k)) == 0
print("Stages 206-209: five symbolic identities and nine rational bounds passed")
