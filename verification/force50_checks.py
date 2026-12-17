"""Synthetic two-sign cone and scale-coefficient checks; no continuum plate solve."""
from fractions import Fraction as Q
from itertools import product
import sympy as sp


def main():
    n, b, d, h = sp.symbols('n b d h', positive=True)
    x = h*b/(n+d+b*b)
    assert sp.simplify((h-b*x)**2-1+(n+d)*x*x-(h*h-1-h*h*b*b/(n+d+b*b)))==0
    count=1
    for n0, bp, bm, d0 in product([1, 10, 100, 1000], [0,1,3], [0,2,4], [1,2]):
        n0, bp, bm, d0 = map(Q,(n0,bp,bm,d0))
        vals=[]
        for b0 in (bp,bm):
            a=b0/(n0+d0+b0*b0); z=1-b0*a
            psi=b0*b0/(n0+d0+b0*b0)
            assert a>=0 and z>=0
            assert -1+z*z+(n0+d0)*a*a==-psi
            assert n0*psi<=b0*b0
            vals.append(psi)
        assert max(vals)==max(bp,bm)**2/(n0+d0+max(bp,bm)**2)
        count+=1
    A,Dr=sp.symbols('A Dr',positive=True)
    C=9*sp.pi/2**sp.Rational(5,3)
    force=9*sp.pi*Dr*A*A/4
    assert sp.simplify(2*(Dr*A**sp.Rational(4,3)*C)**sp.Rational(3,2)/(3*sp.sqrt(3))-sp.sqrt(2*sp.pi/3)*sp.sqrt(Dr)*force)==0
    count+=1
    r,R=sp.symbols('r R',positive=True)
    assert sp.integrate(sp.Rational(1,2)*r**sp.Rational(-3,2),(r,1,R))==1-1/sp.sqrt(R)
    count+=1
    print(count,'exact synthetic and symbolic checks passed')


if __name__=='__main__':
    main()
