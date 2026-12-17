"""Symbolic identities in Stage 118. No continuum convergence test."""
import sympy as s

t, T, j, r = s.symbols("t T j r", positive=True)
u = s.Function("u")(t)
m = s.Function("m")(t)
p = s.diff(u, t)
q = s.diff(p, t)
b = 1 - j**2
L = q - 2*p + b*u
boundary = -2*p**2 + 2*b*p*u - 2*b*u**2
assert s.expand(L**2 - q**2 - (2+2*j**2)*p**2
                - b**2*u**2 - s.diff(boundary, t)) == 0
assert s.expand(p**2 - s.diff(m*u, t)**2 - (1-m**2)*p**2
                - m*s.diff(m, t, 2)*u**2 + s.diff(m*s.diff(m,t)*u**2,t)) == 0
w = (1-t/T)**3
assert s.expand(3*w*s.diff(w,t,2)-2*s.diff(w,t)**2) == 0
v = r*u.subs(t, s.log(1/r))
assert s.simplify(r*s.diff(v,r,2)+s.diff(v,r)-j**2*v/r
                  - L.subs(t,s.log(1/r))) == 0
print("Stage 118: four symbolic identities passed")
