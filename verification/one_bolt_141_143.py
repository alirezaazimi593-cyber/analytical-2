"""Algebra and scalar bounds for Stages 141-143. Run with Python and SymPy."""
from itertools import product
import sympy as sp

x, y, X, Y = sp.symbols("x y X Y", real=True)
a, c, q = x*x+y*y, X*X+Y*Y, x*X+y*Y
h = a+c-2*q
# Work in units of 16 pi.
P = h*sp.log(h)-a*sp.log(a)-c*sp.log(c)+2*q*(1+sp.log(c))
swap = {x:X, X:x, y:Y, Y:y}
checks = 0


def zero(expr):
    global checks
    assert sp.simplify(expr) == 0, expr
    checks += 1


grad = [sp.diff(P, j) for j in (x, y)]
for item in grad:
    zero(item + item.xreplace(swap))
H = x*grad[0]+y*grad[1]-P
zero(H + H.xreplace(swap) + 4*q)
# Gaussian finite-part integral and its affine correction.
def primitive(t):
    return t*sp.log(t)-t


zero(primitive(h)-primitive(a)-primitive(c)-P+2*q*sp.log(c))
t, v, m, n, rho, Dr, ks, M, ell = sp.symbols(
    "t v m n rho Dr ks M ell", positive=True)
zero(sp.diff(primitive(t), t)-sp.log(t))
zero(sp.diff(t*sp.log(t), t, 2)-1/t)
# Tangent at the sum of squared radii.
tangent = (m+n)*sp.log(m+n)-2*v*(1+sp.log(m+n))
bound = m*sp.log(1+n/m)+n*sp.log(1+m/n)-2*v*sp.log(1+m/n)
zero(sp.expand_log(tangent-m*sp.log(m)-n*sp.log(n)+2*v*(1+sp.log(n))-bound))
# Log cutoff cost and exterior logarithmic integrability.
zero(sp.diff(sp.log(t), t)-1/t)
zero(sp.diff((1+sp.log(t))/t, t)+sp.log(t)/t**2)
zero(sp.diff((1+sp.log(t))**2/t**2, t)+2*(1+sp.log(t))*sp.log(t)/t**3)
zero((n*m*rho**2-Dr*m).subs(rho, sp.sqrt(Dr/n)))
# Eliminate a membrane variable v from the axial work.
work = v*v/M+ks*(v+ell)**2
opt = -M*ks*ell/(1+M*ks)
zero(sp.diff(work, v).subs(v, opt))
zero(work.subs(v, opt)-ell**2/(M+1/ks))
# Independent exact grid for the scalar convex tangent inequality.
# a log(a/b)-a+b >= 0 follows from log(a/b) >= 1-b/a.
# Test equivalent exp-free inequality using rational ratios.
for i, j, p in product(range(1, 6), range(1, 6), range(11)):
    # collinear through opposite directions, including coincidence
    A, B = i*i+j*j-2*i*j*sp.Rational(p-5, 5), i*i+j*j
    if A == 0:
        assert B > 0
    else:
        # Stronger lower bound via trapezoid/midpoint for 1/x.
        # Positive orientation uses midpoint, negative uses trapezoid.
        low = (2*(A-B)/(A+B) if A >= B else
               (A-B)*(1/A+sp.Rational(1, B))/2)
        assert A*low-A+B >= 0
    checks += 1

print(f"{checks} checks passed")
