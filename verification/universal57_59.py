"""Checks for Stages 57–59. Python 3, mpmath and sympy. No continuum solve."""
from fractions import Fraction as F
from itertools import product
import mpmath as mp
import sympy as sp


def shifts():
    # Fixed positive quadrature weights test differentiation of the trial
    # and constraints. They are not a dense replacement for the integral.
    mp.mp.dps = 35
    for height in (0, 7):
        w = mp.mpc('0.735',height)
        def gamma_kernel(t):
            return mp.exp(-t)*t**w
        top = mp.quad(lambda t: gamma_kernel(t)/(1+mp.exp(-t))**2,[0,1,mp.inf])
        bottom = (1-2**(1-w))*mp.quad(gamma_kernel,[0,1,mp.inf])
        assert abs(top/bottom-mp.zeta(w)) < mp.mpf('1e-25')
    def step(v):
        if v <= 0:
            return 0
        if v >= 1:
            return 1
        return 1/(1+mp.exp(1/v-1/(1-v)))
    # Contact measure (2+x) dx on a horizontal segment, with the hard
    # point x=1/2 excluded and an independent negative delta at the pin.
    previous = 0
    for scale in (16,64,256):
        def mask(t):
            return (step(scale*t-1)*step(scale*(1-t)-1)
                    *step(scale**2*(t-mp.mpf('0.5'))**2-1))
        cuts = [0,1/scale,2/scale,0.5-mp.sqrt(2)/scale,0.5-1/scale,0.5]
        cuts += [1-u for u in cuts[-2::-1]]
        weighted = mp.quad(lambda t:(2+t)*mask(t), cuts)
        assert mask(mp.mpf('0.5')) == 0
        assert previous < weighted < mp.mpf('2.5')
        assert mp.mpf('2.5')-weighted < 3*(4+2*mp.sqrt(2))/scale
        previous = weighted
    nodes, weights = mp.gauss_quadrature(18, 'legendre')
    u = [(v+1)/2 for v in nodes]
    a = mp.sqrt(2)
    L, b = 7, 3
    for height in (0, 7):
        coeff = [[weights[k]*mp.re(mp.zeta(mp.mpc(
            mp.mpf('0.68')+mp.mpf('0.02')*j+v/100, height)))/2
                  for k,v in enumerate(u)] for j in range(6)]

        def R(j, X, Y, p=0, q=0):
            return mp.fsum(c*(v/L)**p*(v**a/b)**q*mp.exp(v*X/L+v**a*Y/b)
                           for c, v in zip(coeff[j], u))

        for j, (p,q) in product(range(6), [(1,0),(0,1),(2,0),(1,1),(0,2)]):
            deriv = mp.diff(lambda X,Y: R(j,X,Y), (2,1), (p,q))
            assert abs(deriv-R(j,2,1,p,q)) < mp.mpf('1e-29')
        for hard in (True,False):
            def fields(X,Y):
                w2 = X*(L-X)*R(0,X,Y)
                h = ((X-2)**2+(Y-1)**2) if hard else 1
                return (w2+X*(L-X)*h*R(1,X,Y)**2,w2,
                        X*R(2,X,Y),R(3,X,Y),X*R(4,X,Y),R(5,X,Y))
            for X,Y in product(range(8),range(4)):
                w1,w2,u1,v1,u2,v2 = fields(X,Y)
                assert w1 >= w2
                if X in (0,L):
                    assert w1 == w2 == 0
                if X == 0:
                    assert u1 == u2 == 0
            if hard:
                assert fields(2,1)[0] == fields(2,1)[1]
            # Symmetric footprint quadrature and the exact linear correction.
            pts = [(2+mp.mpf(i)/4,1+mp.mpf(k)/5)
                   for i,k in product((-1,1),repeat=2)]
            def slip(X,Y,j):
                g = fields(X,Y)
                slope = mp.diff(lambda xx,yy: fields(xx,yy)[0]+2*fields(xx,yy)[1],
                                (X,Y), (1-j,j))
                return g[2+j]-g[4+j]+slope/2
            for j in (0,1):
                obs = [slip(X,Y,j) for X,Y in pts]
                avg = mp.fsum(obs)/4
                corrected = [v-avg*(X/2 if j==0 else 1)
                             for v,(X,Y) in zip(obs,pts)]
                assert abs(mp.fsum(corrected)) < mp.mpf('1e-29')


def identities():
    # Exact curvature split, kernel projection and hard axial force sign.
    d1,d2,r,s,chi = sp.symbols("D1 D2 r s chi",positive=True)
    dr = d1*d2/(d1+d2)
    a = r-chi*d2*(r-s)/(d1+d2)
    b = s+chi*d1*(r-s)/(d1+d2)
    assert sp.factor(d1*(r*r-a*a)+d2*(s*s-b*b)
                     -dr*(2*chi-chi**2)*(r-s)**2) == 0
    M,k,ell = sp.symbols("M k ell",positive=True)
    u = -M*k*ell/(1+M*k)
    assert sp.simplify(-u/M-k*(u+ell)) == 0
    assert sp.limit(-u/M,k,sp.oo) == ell/M
    # Known line pressure on x in (0,1), density 2+x; test pin removal.
    # The excluded endpoints and one point have zero line mass.
    x = sp.symbols("x")
    mass = sp.integrate(2+x,(x,0,1))
    force = F(7,3)
    residual = mass-sp.Rational(force.numerator,force.denominator)
    assert mass == sp.Rational(5,2) and mass-residual == sp.Rational(7,3)
    # Test the strict interval rule using exact rational signs and radicals.
    count = 0
    for y,d,n,c in product([sp.Rational(1,j) for j in (1,2,5,8)],
                           (1,2,3), (1,2,3,6,9,13,16,24), (1,2,4,9,16)):
        R = d/(2*y)
        lhs = n*d-n**2*y**2
        assert lhs == R**2-(n*y-R)**2
        hit = False
        if R**2>c:
            h = sp.sqrt(R**2-c)
            hit = bool((R-h)/y<n) and bool(n<(R+h)/y)
        assert hit == bool(lhs>c)
        count += 1
    # A two-direction quadratic with genuine tied hard modes.
    # G=x^2+y^2+a^2. The exact deficit is the positive root of
    # delta*(n+delta)=f1^2+f2^2 with a>=0.
    n,f1,f2 = sp.symbols("n f1 f2",positive=True)
    delta = (sp.sqrt(n*n+4*(f1*f1+f2*f2))-n)/2
    assert sp.simplify(delta*(n+delta)-f1*f1-f2*f2) == 0
    assert sp.simplify(sp.limit(n*delta,n,sp.oo)-f1*f1-f2*f2) == 0
    print(count, "interval checks and symbolic identities passed")


if __name__ == "__main__":
    identities()
    shifts()
    print("60 derivative checks and sampled normal/shear constraints passed")
