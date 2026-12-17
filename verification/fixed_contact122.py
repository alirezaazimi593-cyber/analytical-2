"""Algebra in Stage 122. The compactness and contact arguments are analytical."""
import sympy as s

r, x, y, d, f, F, a, D = s.symbols('r x y d f F a D', positive=True)
C = s.Function('C')(r)
B = s.symbols('B')
gap = 8*s.pi*D*a + B*r + r**2*C
assert s.expand(gap-r*s.diff(gap,r) -
                (8*s.pi*D*a-r**2*(C+r*s.diff(C,r)))) == 0
z = s.Matrix([x,y])
R = s.sqrt(x*x+y*y)
phi = R**2*s.log(R)
H = s.hessian(phi,(x,y))
target = (2*s.log(R)+1)*s.eye(2)+2*z*z.T/R**2
assert (H-target).applyfunc(s.simplify) == s.zeros(2)
assert s.simplify(s.trace(H)-4*(s.log(R)+1)) == 0
# Pressure separation exponent from the two-point balance.
p = f/(f-F)
assert s.simplify((f-F)*p-f) == 0
assert s.simplify(2*f*F/(8*s.pi*D)-f*F/(4*s.pi*D)) == 0
# Chord integral at its minimum, b=1/2.
assert s.simplify(2*s.integrate(s.log(r),(r,0,s.Rational(1,2)))+1+s.log(2)) == 0
print("Stage 122: six symbolic identities passed")
