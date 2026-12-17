from fractions import Fraction as F
from itertools import product
import sympy as s

# One-dimensional cone support: F(f)=(max(c-f,0))^2/b.
count=0
for c,b,n in product(map(F,[0,1,2,3]),map(F,[1,2,4]),map(F,[1,2,5,20])):
    force=n*c/(b+n)
    primal=c*c/(b+n)
    dual=max(c-force,F(0))**2/b+force**2/n
    assert primal==dual
    assert n*primal<=c*c
    assert (primal<=1)==(n>=c*c-b)
    count+=1
# Curved cone counterexample: exact normalized lower/upper deficit.
for n in map(F,[1,2,4,10,100,1000]):
    y2=1/(2*n); z=y2; a2=y2/n**2
    G=1+y2+z*z+a2
    q=z*z-2*y2/n+n*a2
    assert q==-1/(4*n*n)
    assert 0 < -q/G <= 1/(4*n*n)
    for y2 in map(F,[0,1,2,4]):
        assert y2*y2-y2/n>=-1/(4*n*n)
        count+=1
    count+=1
# Cell and shear-force coefficient, release distance.
D,A,n=s.symbols('D A n',positive=True)
C=9*s.pi/2**s.Rational(5,3)
c=D*A**s.Rational(4,3)*C
opening=(c/(3*n))**s.Rational(3,4)
assert s.simplify(c*opening**s.Rational(2,3)-n*opening**2-2*c**s.Rational(3,2)/(3*s.sqrt(3*n)))==0
assert s.simplify(2*c**s.Rational(3,2)/(3*s.sqrt(3))-s.sqrt(2*s.pi*D/3)*9*s.pi*D*A*A/4)==0
assert s.simplify(4**s.Rational(2,3)*(opening/A)**s.Rational(2,3)-s.sqrt(6*s.pi*D/n))==0
count+=3
print(count,'exact rational and symbolic checks passed')
