"""Exact checks for the enclosure identities and disk iteration."""
import sympy as s
t, T, dot, cost = s.symbols("t T dot cost", positive=True)
h2 = 2-2*dot
assert s.expand(t*T-2*t*dot+t-t*(T-1+h2)) == 0
x = s.symbols("x", nonnegative=True)
cut = 1-3*x**2+2*x**3
assert cut.subs(x,0)==1 and cut.subs(x,1)==0
assert all(cut.diff(x).subs(x,i)==0 for i in [0,1])
assert 4*32+12*4**2 == 320
poly = (x-321)**2-32**2*(3*x+64)
assert poly.subs(x,5000)>0 and poly.diff(x).subs(x,5000)>0
assert 3*5000+64 < 123**2
assert 5000*(32*123+321)<25*10**6
assert 5000+32*123+320<10**4
assert 8*(25*10**6)**4*10**8 < (10**14)**3
K = s.symbols("K", positive=True)
for j in range(32):
    u = K**(-s.Rational(3,2))*s.Integer(256)**(-s.Rational(9,4)-s.Rational(3,2)*j)
    assert s.simplify(K*256**j*u**s.Rational(5,3)-u/4096)==0
weight = 2*x*(4-6*x**2)
assert s.integrate(weight,(x,0,1)) == 1
assert s.integrate(x**2*weight,(x,0,1)) == 0
for j in range(6):
    assert s.integrate(weight*x**(2*j),(x,0,1))==s.Rational(4,j+1)-s.Rational(6,j+2)
print("Dual expansion, cutoff constants, 32 disk steps and six radial moments passed")
