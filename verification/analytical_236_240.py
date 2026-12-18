"""Exact checks for Stages 236-240. No shell mesh or stiffness sweep."""
import sympy as sp
from fractions import Fraction as R
from itertools import product

C, h, d, y, f, q, a, t = sp.symbols("C h d y f q a t", positive=True)
def zero(expr):
    assert sp.cancel(expr) == 0, expr

zero(-2*d*f**2 + d**2*f**2/d + d*f**2)
zero(2*d*f*y - (d-C*d**2)*y**2 - d*f**2/(1-C*d)
     + d*(1-C*d)*(y-f/(1-C*d))**2)
zero(2*a*f*y - (1/d-C)*y**2 - d*a**2*f**2/(1-C*d)
     + (1/d-C)*(y-d*a*f/(1-C*d))**2)
zero(-1-a/(a+2) - (-2+2/(a+2)))
zero(2*y*f+(y-d*f)**2/d - (y**2/d+d*f**2))
zero(y**2/(y/f)+(y/f)*f**2-2*y*f)
zero((y/(1+y)-f/(1+f))*(1+y)*(1+f)-(y-f))
zero(sp.diff(-(t**2)*(h+a*t),t,2).subs(t,0)/2+h)

count = 0
for z, b, delta in product(range(8),range(8),range(1,7)):
    z, b, delta = map(R,(z,b,delta))
    optimum = 2*z*b+max(z-delta*b,0)**2/delta
    if z:
        x = min(delta,z/b) if b else delta
        assert z*z/x+x*b*b == optimum
    else:
        assert optimum == 0
    for j in range(1,10):
        x = delta*j/9
        assert optimum <= z*z/x+x*b*b
        count += 1

# Exact minimax for the two pure squared reaction vectors.
# For a common cap and S(d)=max(d1,d2), equalizing d at its
# larger component never increases the trial cost.
for i,j,k in product(range(1,6),range(1,6),range(1,5)):
    z1,z2 = R(2*i*j), R(abs(i*i-j*j))
    norm = R(i*i+j*j)
    cap = R(k)
    x = min(norm,cap)
    value = (z1*z1+z2*z2)/x+x
    vec = [z1/norm,z2/norm]
    assert sum(u*u for u in vec)==1
    assert sum(2*z*b+max(z-cap*b,0)**2/cap for z,b in zip([z1,z2],vec))==value
    count += 1
print(f"236-240: 8 symbolic identities and {count} exact rational cases passed")
