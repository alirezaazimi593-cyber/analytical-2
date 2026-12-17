"""Symbolic checks for the reflected kernel, mean increment and shell estimates."""
import sympy as sp

x, a, b, t, s, h = sp.symbols("x a b t s h", positive=True)
u, v, w = sp.symbols("u v w", real=True)
q = (u-a)**2+v**2+w**2
lap = sum(sp.diff(sp.log(q+b**2), z, 2) for z in (u,v,w))
assert sp.simplify(lap-(2*q+6*b**2)/(q+b**2)**2) == 0
assert sp.integrate(2*s/(15*x**2), (s,x/2,x)) == sp.Rational(1,20)
z = a*a+b*b+x*x+2*a*x*t
primitive = z*sp.log(z)/(4*a*x)
assert sp.simplify(primitive.diff(t)-(1+sp.log(z))/2) == 0
gamma = lambda r: r*sp.log(r)/(16*sp.pi)
pair = (gamma((x-a)**2+b*b)-gamma((x+a)**2+b*b))/(x*a)
assert sp.simplify(pair+(primitive.subs(t,1)-primitive.subs(t,-1))/(4*sp.pi)) == 0
assert sp.simplify(sp.limit(pair,a,0)+(1+sp.log(x*x+b*b))/(4*sp.pi)) == 0
assert (3*h/2)**2+h*h < 4*h*h
c = sp.symbols("c", positive=True)
assert sp.expand((u+sp.I*sp.sqrt(c)*v)*(u-sp.I*sp.sqrt(c)*v)) == u*u+c*v*v
print("Reflected kernel, 3D Laplacian, 1/20 increment, box and factor checks passed")
