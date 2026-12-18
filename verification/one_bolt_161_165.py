"""Exact local identities and reduced tests. No plate discretization."""
from fractions import Fraction as R
from itertools import product

import sympy as sp

D, F, f, m, s, y, B, g, z, h, L, k, v, r, q = sp.symbols(
    "D F f m s y B g z h L k v r q", positive=True)
C = 4*sp.pi*D
count = 0


def zero(expr):
    global count
    assert sp.simplify(expr) == 0, expr
    count += 1


# Logarithmic harmonic energy with a C1 piecewise quadratic cutoff.
# Window is x, 1, L-x on [0,1],[1,L-1],[L-1,L] divided by L-1.
window_sq = (2*sp.integrate(z**2, (z, 0, 1)) + L-2)/(L-1)**2
derivative_sq = 2/(L-1)**2
zero(sp.limit(L*sp.pi*D*(derivative_sq+4*window_sq), L, sp.oo) - C)
zero(sp.limit(L*derivative_sq, L, sp.oo))
radial = F*r**2/(8*sp.pi*D) - s*r
zero(radial.subs(r, C*s/F)+C*s**2/(2*F))
cost = (1-s)**2 + (f-F)*s**2/F
zero(cost - (1-F/f) - f/F*(s-F/f)**2)
zero(sp.diff(C*m*(1-F/f), f)/2-C*F*m/(2*f**2))
dual = f**2+y*F/f-y*(1-g)
free = (y*F/2)**sp.Rational(1, 3)
zero(dual.subs(f,F) - (F**2+y*g))
zero(dual.subs(f,free) - (3*free**2-y*(1-g)))
zero(sp.diff(dual,f).subs(f,free))
zero((3*free**2-y*(1-g)).subs(y,2*F**2) - F**2*(1+2*g))
peak = {y:2*B**3/F,g:1-F/B,f:B}
zero(dual.subs(peak)-B**2)
zero(sp.diff(dual,f).subs(peak))
zero(sp.diff(dual,y).subs(peak))
zero(sp.diff(dual,f,2) - 2-2*y*F/f**3)
zero(k*r**2/2+v*r+v**2/(2*k)-k*(r+v/k)**2/2)
zero(sp.diff(k*r**2/2+v*r,r).subs(r,-v/k))

# Round-trip exact tests across both sides of the load floor.
cases = 0
for F, B, f in product(range(1, 7), range(1, 10), range(1, 18)):
    if min(B, f) < F:
        continue
    gamma = 1-R(F,B)
    y = R(2*f**3,F)
    optimum = 3*f*f-y*(1-gamma)
    assert B**2-optimum == R((B-f)**2*(B+2*f),B)
    assert (optimum == B**2) == (B == f)
    for trial in range(F, 20):
        value = trial**2+y*F/trial-y*(1-gamma)
        assert value-optimum == R((trial-f)**2*(trial+2*f),trial)
    for y in [R(F**2,2), R(F**2), R(2*F**2)]:
        assert F**2+y*gamma <= B**2
        assert all(trial**2+y*F/trial-y*(1-gamma) >= F**2+y*gamma
                   for trial in range(F,20))
    cases += 1

# Non-axis-aligned rank-one pressure curvature and a transverse null direction.
rank = 0
for a, b, k, p in product(range(1,5), range(-3,4), range(1,5), range(-4,5)):
    n2 = a*a+b*b
    # K=k*n*n^T and p_vec=p*n with n=(a,b).
    def price(x, y):
        dot = a*x+b*y
        return -2*p*dot-k*dot**2
    x, y = R(-p*a,k*n2), R(-p*b,k*n2)
    assert price(x,y) == R(p*p,k)
    assert price(x-b,y+a) == price(x,y)
    assert price(a,b) <= price(x,y)
    # Adding (-b,a) to the trace makes the objective grow in the null direction.
    assert price(x+b,y-a)-2*(-b*(x+b)+a*(y-a)) == price(x,y)+2*n2
    rank += 1

# Strict exponent margins in the curve clipping and smoothing argument.
assert 4-2*R(3,4) == R(5,2) > 2
assert 1+R(3,2)*R(3,4) == R(17,8) > 2
assert 2-R(5,2)*R(1,4) == R(11,8) > 1
print(count, "symbolic identities,", cases, "load cases,", rank,
      "curvature cases and 3 exponent checks passed")
