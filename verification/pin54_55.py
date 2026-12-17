"""Algebra and synthetic checks for Stages 54–56. No plate eigenvalue solve."""
from itertools import product
from math import log, sqrt
import sympy as s

# Taylor-subtracted plate kernel including cancellation of the log radius.
t, r, L, A, D, n = s.symbols("t r L A D n", positive=True)
x = (1 + t**2 - L)/(2*t)
raw = L*s.log(r*s.sqrt(L)) - s.log(r) - t**2*s.log(r*t) + (
    2*s.log(r*t)+1)*t*x
entropy = (L*s.log(L/t**2)-L+t**2)/2 + s.Rational(1,2)+s.log(t)
assert s.expand_log(raw-entropy).expand() == 0
u, eps = s.symbols("u eps", positive=True)
primitive = -s.exp((eps-s.Rational(1,2))*u)/(1-2*eps) + s.exp(-u/2)
assert s.simplify(s.diff(primitive,u)-s.exp(-u/2)*(s.exp(eps*u)-1)/2) == 0
assert s.simplify(-primitive.subs(u,0)-eps/(s.Rational(1,2)-eps)) == 0

def kernel(ratio, cosine):
    v = (1-ratio)**2 + 2*ratio*(1-cosine)
    return (v*log(v)/2 if v else 0) - ratio**2*log(ratio) + (
        2*log(ratio)+1)*ratio*cosine

pairs = 0
for j, k in product(range(-8,9),range(-100,101)):
    z = 2.0**j
    assert kernel(z,k/100)+kernel(1/z,k/100) >= 1-1e-9
    if z <= 1:
        assert abs(kernel(z,k/100)) <= 10*sqrt(z)
    pairs += 1

# Endpoint cylinder product rule after two integrations by parts.
y = s.symbols("y")
f, h = s.Function("f")(u,y), s.Function("h")(u)
energy = lambda a,b: (a.diff(u,2)*b.diff(u,2)+2*a.diff(u,y)*b.diff(u,y)
                       +2*a.diff(u)*b.diff(u)+(a+a.diff(y,2))*(b+b.diff(y,2)))
err = 2*h.diff(u)*(f.diff(u,2)*f.diff(u)+f.diff(u,y)*f.diff(y)
                    +f.diff(u)*f)+h.diff(u,2)*f.diff(u,2)*f
assert s.expand(energy(f,h*f)-h*energy(f,f)-err) == 0

# Moving hard comparison on independent bilinear entries.
av, ah, avh, gv, gh, gvh, H = s.symbols("av ah avh gv gh gvh H")
qw = av+2*avh+ah-H*(gv+2*gvh+gh)
residual = avh-H*(gvh+gh)
assert s.expand(qw-(av-H*gv+2*residual+ah+H*gh)) == 0

C = 9*s.pi/2**s.Rational(5,3)
z = s.symbols("z", positive=True)
objective = C*A**s.Rational(4,3)*z**s.Rational(2,3)-z**2
star = (C/3)**s.Rational(3,4)*A
assert s.simplify(objective.diff(z).subs(z,star)) == 0
assert s.simplify(objective.subs(z,star)-2*star**2) == 0
flux = 9*s.pi*D*A**2/4
B = s.sqrt(2*s.pi*D/3)*flux
assert s.simplify(2*star**2*D**s.Rational(3,2)-B) == 0
assert s.simplify(4**s.Rational(2,3)*s.sqrt(D*C/(3*n))-s.sqrt(6*s.pi*D/n)) == 0
m, c, ell = s.symbols("m c ell", positive=True)
assert s.diff(ell**2/(m+c),c) == -(ell/(m+c))**2

# Interior three-mode sharp tie. The optimized loss is below the fixed loss.
P = s.Matrix([[1,0],[0,1],[-1,-1]])
loss = s.Matrix([5,2,2])
d1,d2,value = s.symbols("d1 d2 value")
sol = s.solve(P*s.Matrix([d1,d2])+s.ones(3,1)*value-loss,[d1,d2,value])
weights = s.ones(3,1)/3
assert P.T*weights == s.zeros(2,1)
assert sol[value] == weights.dot(loss) == 3 < max(loss)
assert (sol[d1],sol[d2]) == (2,-1)
print(f"{pairs} kernel pairs and all symbolic and synthetic checks passed")
