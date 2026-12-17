"""Algebra, kernel samples, polynomial work and abstract cone checks (Stages 60–62)."""
from fractions import Fraction as F
from itertools import product
import math
import sympy as sp
from probes34 import X, Y, Poly, assemble, grid


def kernel():
    t = sp.symbols("t", positive=True)
    x = sp.symbols("x", real=True)
    L = 1+t*t-2*t*x
    K = L*sp.log(L)/2-t*t*sp.log(t)+(2*sp.log(t)+1)*t*x
    D = (t*t-t*x)*(sp.log(L)-2*sp.log(t))+2*t*x
    assert sp.simplify(t*K.diff(t)-D) == 0
    q = sp.symbols("q", positive=True)
    assert sp.simplify((1+q*q)*sp.log(q)+1-q*q+
                       (1-q)**2*(1-sp.log(q))-2*(q*sp.log(q)+1-q)) == 0
    # Elimination at the first positive-radius zero.
    A, B, l, C, Cp, th, Ct = sp.symbols("A B l C Cp th Ct", real=True)
    eqs = [A+B*l+l*l*C, B+2*l*C+l*l*Cp]
    sol = sp.solve(eqs,[B,C])
    assert sp.simplify(l*sol[B]+2*A-l**3*Cp) == 0
    g = A+B*th*l+(th*l)**2*Ct
    assert sp.simplify((g-A*(1-th**2)-(th-th**2)*B*l
                        -th**2*l*l*(Ct-C)).subs(sol)) == 0
    count = 0
    for j,k in product(range(81),range(-100,101)):
        a = 2.0**(-j/8)
        cosine = k/100
        v = (1-a)**2+2*a*(1-cosine)
        val = ((1-a*cosine)*math.log(v)+2*a*cosine)/a**2 if v else 2
        assert val >= 1-math.log(2)-1e-8
        residual = 0.5+((v*math.log(v) if v else 0)-v+1)/(2*a*a)
        assert 0.499999 <= residual <= 5.000001
        count += 1
    print(count, "kernel samples and contact identities passed")


def masks_and_orders():
    # A horizontal line through the pin in the unit square.
    z = sp.symbols("z")
    plain = 4*z*(1-z)
    unit = plain*(z-sp.Rational(1,2))**2/4
    old = 0
    for j in (1,2,4,8):
        mask = sp.Poly((1-(1-unit)**j)**3,z)
        for loc,order in [(0,3),(1,3),(sp.Rational(1,2),6)]:
            for d in range(order):
                assert mask.diff((z,d)).eval(loc) == 0
        # Apply the monomial rule, no quadrature.
        mass = sum(a*(sp.Rational(2,p+1)+sp.Rational(1,p+2))
                   for (p,),a in mask.terms())
        assert old < mass < sp.Rational(5,2)
        old = mass
    # Continuous absolute-value operations for extrema on finite prefixes.
    def high(a,b):
        return (a+b+abs(a-b))/2
    for vals in [[F(-2),F(1),F(1),F(0)],[F(-3),F(-2),F(-7)]]:
        m = vals[0]
        for v in vals[1:]:
            m = high(m,v)
        assert m == max(vals)
    # Exact plate assembly on finite trial lists. No continuum stress assertion.
    count = 0
    for t2,n,k,x in product((1,2),(0,7,None),(0,13,None),(3,5)):
        data=(10,6,300,F(1,4),1,t2)
        site=(x,3,1,1)
        U=grid(*data)[2]
        d=X*(10-X)
        factor=(X-x)*(X-x)+(Y-3)*(Y-3) if n is None else Poly(1)
        for common,positive in [(0,1),(1,0),(-1,1),(0,0)]:
            w=d*common
            fields=(w+d*factor*positive,w,Poly(),Poly(),Poly(),Poly())
            A,G,*_=assemble(data,site,(n,k),fields,(4,2))
            previous=F(0)
            for scale in [1,2,10,100]:
                score=high(F(0),scale**2*(U*G-A))/(1+scale**2*G)
                assert previous <= score <= U
                if G:
                    assert U-score >= min(U,A/G)
                previous=score
            count+=1
    print(count,"plate trials, monotone masks and order operations passed")


def obstruction():
    f=F(3,2)
    for i in range(1,9):
        r=F(1,2**(2**i))
        t=r*r/2-r**4
        a=r**4
        n=(f+1)/a
        G=1+r*r+t*t+a*a
        Q=2*t-r*r-2*f*a
        assert n*(-Q-n*a*a)==(f+1)**2
        assert abs(n*(-Q-n*a*a)/G-(f+1)**2) <= 2*r*r*(f+1)**2
        m=1/(r*r**2)**2
        assert 2*m*(r**2)**4 == 2*r*r
        assert m*(2*f*(f/m)-m*(f/m)**2)==f**2
    print("8 scales of the abstract obstruction passed")


if __name__ == "__main__":
    kernel()
    masks_and_orders()
    obstruction()
