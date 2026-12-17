"""Checks of balances and transport signs, not a computed disk optimizer."""
import sympy as s
x, y, R, D, P, C = s.symbols("x y R D P C", positive=True)
A2 = 4*P/(9*s.pi*D)
assert s.simplify(2*D*A2*(C/2)-4*C*P/(9*s.pi)) == 0
assert s.integrate(3*x**(-s.Rational(3,2))/2,(x,R,s.oo)) == 3/s.sqrt(R)
assert s.simplify((R**s.Rational(3,2)/R**2)**2*R**2-R)==0
assert s.simplify(R**s.Rational(3,2)*R**(-s.Rational(3,2))*R-R)==0
assert s.simplify((R**4/R**s.Rational(3,2))/R-R**s.Rational(3,2))==0

def lap(u):
    return u.diff(x,2)+u.diff(y,2)

def integrate_square(expr):
    terms = s.Poly(s.expand(expr),x,y).terms()
    return sum(4*c/((i+1)*(j+1)) for (i,j),c in terms if i%2==0 and j%2==0)

u = x**5+x**2*y**2+y**4+2*x*y
mask = (1-x*x)**2*(1-y*y)**2
for X,Y in [(mask,0*mask),(x*mask,y*mask),(y*mask,x*mask)]:
    du = X*u.diff(x)+Y*u.diff(y)
    hess = sum(v.diff(i)*u.diff(i,j) for i in (x,y) for j,v in [(x,X),(y,Y)])
    div = X.diff(x)+Y.diff(y)
    material = 4*lap(u)*hess+2*lap(u)*(u.diff(x)*lap(X)+u.diff(y)*lap(Y))-div*lap(u)**2
    assert integrate_square(material-2*du*lap(lap(u)))==0
    geometric = div*u.diff(x)**2-2*u.diff(x)*(X.diff(x)*u.diff(x)+Y.diff(x)*u.diff(y))
    assert integrate_square(geometric-2*du*u.diff(x,2))==0
print("Tail, scaling, pressure normalization and six integrated transport identities passed")
