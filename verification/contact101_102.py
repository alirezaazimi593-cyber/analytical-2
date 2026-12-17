"""Symbolic checks for the line kernel, relative equation and local iteration."""
import sympy as s
x, t, a, b, d, e, v, g = s.symbols("x t a b d e v g", positive=True)
gamma = (x*x+t*t)*s.log(x*x+t*t)/(16*s.pi)
third = x*(x*x+3*t*t)/(4*s.pi*(x*x+t*t)**2)
assert s.simplify(s.diff(gamma,x,3)-third)==0
assert s.integrate(third,(t,-s.oo,s.oo)) == s.Rational(1,2)
weights = [1,-4,6,-4,1]
def stencil(f):
    return sum(w*f(j) for j,w in zip(range(-2,3),weights))
for p in range(4):
    assert stencil(lambda j:j**p)==0
assert stencil(lambda j:s.Rational(abs(j)**3,12))==s.Rational(2,3)
assert stencil(lambda j:(a if j>0 else b)*s.Rational(j**3,6))==s.Rational(2,3)*(a-b)
w1, w2 = v+e*g/(d+e), v-d*g/(d+e)
assert s.simplify((a*e*w1-b*d*w2)/(d+e)-(a*e-b*d)*v/(d+e)
                  -(a*e**2+b*d**2)*g/(d+e)**2)==0
K = s.symbols("K", positive=True)
for j in range(40):
    bound = K**(-2)*s.Integer(16)**(-4-2*j)
    assert s.simplify(K*16**j*bound**s.Rational(3,2)-bound/256)==0
print("Line integral, cubic jump, relative work and 40 extinction steps passed")
