"""Exact coefficient, allocation and duality checks for notes 266-273."""
from fractions import Fraction as R
from itertools import product
import sympy as sp


def zero(expr):
    assert sp.simplify(expr) == 0, expr


D, D1, D2, x, P, A, k, t, p, a, b = sp.symbols("D D1 D2 x P A k t p a b", positive=True)
zero(D1*(D2/(D1+D2))**2+D2*(D1/(D1+D2))**2-D1*D2/(D1+D2))
num = sp.Rational
cell = 9*sp.pi/2**num(5,3)
profile = cell*A**num(4,3)*x**num(2,3)-x**2
star = (cell/3)**num(3,4)*A
zero(sp.diff(profile,x).subs(x,star))
zero(profile.subs(x,star)-2*star**2)
zero(2*D**num(3,2)*star**2-2*D**num(3,2)*(cell/3)**num(3,2)*A**2)
zero(2*D**num(3,2)*(cell/3)**num(3,2)*4*P/(9*sp.pi*D)-sp.sqrt(2*sp.pi*D/3)*P)
radius = sp.sqrt(D/k)
zero(k*(radius**num(3,2)*x)**2-D*radius*x**2)
zero(k**num(3,4)*radius**num(3,2)-D**num(3,4))
zero(sp.diff(-a/sp.sqrt(t),t)-a/(2*t**num(3,2)))
zero((t**num(3,4)*sp.sqrt(2*b/(p*a)))**2*p*a/(2*t**num(3,2))-b)
# A single signed shear row with a fixed lift.
z, f, C = sp.symbols("z f C", real=True)
zero(((C+k)*z**2-2*f*z).subs(z,f/(C+k))+f**2/(C+k))
# A pressure half-space with a free source. Substitute the stationary point.
g, h, M, th, L, u, ell, y = sp.symbols("g h M th L u ell y")
expr = M*y**2+2*u*y+(ell*y-z)**2/h-2*a*(y+g/h)+th*(y**2-L**2)
slope = u-ell*z/h-a
metric = M+ell**2/h+th
zero(expr.subs(y,-slope/metric)-(z**2/h-2*a*g/h-th*L**2-slope**2/metric))
# Exact cancellation of both added metrics (273).
zero(M*y**2+(b*y)**2+(ell*y)**2+(k-1)*(ell*y)**2-2*(b*y)*(b*y)+(b*y)**2
     -(M*y**2+k*(ell*y)**2))
zero(2*h*f*y+(y-h*z)**2/k-(2*h*f*y+y**2/k-2*y*h*z/k+h*h*z*z/k))

count=0
# Allocation with cube-valued moments admits an exact squared optimum.
for i,j,m in product(range(1,11),repeat=3):
    den=i*i+j*j+m*m
    shares=[R(q*q,den) for q in (i,j,m)]
    assert sum(shares)==1
    # square of (sum q^3/sqrt(share)) is den^3
    assert den*sum(R(q**3,q) for q in (i,j,m))**2==den**3
    assert all(R(q**6,1)/s**3==den**3 for q,s in zip((i,j,m),shares))
    count+=1
# Compare two affine modal losses with their balanced value.
for l,r,j1,j2 in product(range(1,7),repeat=4):
    v=R(j1-j2,l+r)
    assert j1-l*v==j2+r*v==R(r*j1+l*j2,l+r)
    count+=1
# Scalar pressure dual with inactive and binding ball and obstacle.
for q,lin,gap,cap in product(range(1,7),range(-8,9),range(5),range(1,5)):
    lo=max(-cap,-gap)
    y=min(max(-R(lin,q),lo),cap)
    mult=max(0,q*y+lin) if y==-gap else 0
    th=R(mult-lin,y)-q if y and abs(y)==cap else R(0)
    assert th>=0 and mult>=0 and (q+th)*y+lin-mult==0
    assert q*y*y+2*lin*y==-2*mult*gap-th*cap**2-R((lin-mult)**2,q+th)
    count+=1
print(f"266-273: exact local and source identities, {count} rational cases passed")
