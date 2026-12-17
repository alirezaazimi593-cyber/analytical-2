"""Algebraic checks for the robust-shift, quadratic-tie and disk results.
No physical continuum eigenproblem is solved by these tests.
"""
from fractions import Fraction as Q
from itertools import product
import sympy as sp


def main():
    count = 0
    m = sp.symbols('m', integer=True, positive=True)
    den = (sp.Rational(9,4)-m*m)*(sp.Rational(1,4)-m*m)
    A = -(m+sp.Rational(1,2))/2
    B = (m-sp.Rational(3,2))/2
    assert sp.simplify(1+A+B) == 0
    assert sp.simplify(sp.Rational(3,2)+m*A+(m+2)*B) == 0
    I = 1+A/(m-sp.Rational(1,2))+B/(m+sp.Rational(3,2))
    f = 16/((2*m-1)**2*(2*m+3)**2)
    assert sp.simplify(I/den-f) == 0
    assert sp.simplify(f-(1/(2*(2*m+3))+1/(2*m+3)**2-1/(2*(2*m-1))+1/(2*m-1)**2)) == 0
    assert sp.simplify(sp.summation(f,(m,1,sp.oo))-(sp.pi**2/4-sp.Rational(16,9))) == 0
    r=sp.symbols('r',positive=True)
    primitive=r-sp.Rational(8,9)*r**sp.Rational(3,2)+r**sp.Rational(3,2)*sp.log(r)/3
    assert sp.simplify(sp.diff(primitive,r)-(1-r**sp.Rational(1,2)+r**sp.Rational(1,2)*sp.log(r)/2)) == 0
    assert sp.simplify(primitive.subs(r,1)-sp.limit(primitive,r,0,dir="+")) == sp.Rational(1,9)
    C = 2/(9*sp.pi) + 9/(4*sp.pi)*(sp.pi**2/4-sp.Rational(16,9))
    assert sp.simplify(C-(9*sp.pi/16-34/(9*sp.pi))) == 0
    count += 8
    for a in (1,3):
        for j in range(1,21):
            c=Q(1,2*a)*(Q(1,2*j-a)-Q(1,2*j+a))
            assert c==Q(1,4*j*j-a*a)
            count+=1
    for x,y,R in product((0,3,-3),(0,4,-4),(1,2,5)):
        norm=sp.sqrt(x*x+y*y)
        if norm:
            h=sp.Matrix([-R*x/norm,-R*y/norm])
            assert sp.simplify(h.dot(h)-R*R)==0
            assert sp.simplify(sp.Matrix([x,y]).dot(h)+R*norm)==0
        count+=1
    for eps in map(Q,(1,2,5,10)):
        s=eps/2
        assert min(Q(1),1+s-eps)==1-eps/2
        assert min(Q(1),1+s)==1
        count+=1
    for a,b in product(map(Q,(1,2,3)),map(Q,(1,2,4))):
        t=a/(b+1)
        assert max(a-b*t,t)==t
        for q in (Q(0),t/2,t,2*t,3*t):
            assert max(a-b*q,q)>=t
        count+=1
    n,F,N=sp.symbols('n F N',positive=True)
    assert sp.expand(2*F*N-N*N+(N-F)**2-F*F)==0
    count+=1
    print(count,'exact algebraic checks passed')
    print('clamped disk coefficient:',sp.N(C,16))
    print('previous lower and upper:',sp.N(2/(9*sp.pi),16),sp.N(3*(4*sp.log(2)-1)/(2*sp.pi),16))


if __name__=='__main__':
    main()
