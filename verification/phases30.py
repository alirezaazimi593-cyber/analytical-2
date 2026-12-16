"""Stage 30. Algebra checks, not a discretized solution of the plate.
Python standard library only. Run with assertions enabled.
"""
from math import sqrt, hypot, asin, sin, cos, pi, isclose
from itertools import product
from fractions import Fraction as F

def phases():
    counts = dict(mid=0, edge=0, interior=0, critical_mid=0, critical_edge=0)
    # Choose a,b as exact squares so critical cases are exact rational.
    for j,k,d,m in product(range(1,6), range(1,6), (F(1,4),F(1),F(2),F(3),F(16,3),F(8),F(20)), (F(1,5),F(1,2),F(4,5))):
        a,b = j*j,k*k
        u0=(b-(b-a)*d/(2*j*k))/(a+b)
        key=('mid' if u0>1 else 'critical_mid' if u0==1 else
             'edge' if u0<m else 'critical_edge' if u0==m else 'interior')
        counts[key]+=1
        u=float(max(m,min(1,u0)))
        D=float(d)
        def value(v):
            # Lower eigenvalue in the plate-carrier basis.
            t=a*v+b*(1-v)
            z=b*(1-v)-a*v
            det=t*(2*D+t)-z*z
            return det/(D+t+hypot(D,z))
        assert all(value(u)+1e-11>=value(float(m)+(1-float(m))*i/250)
                   for i in range(251))
        z=b-(a+b)*u
        derivative=a-b+(a+b)*z/hypot(D,z)
        if key in ('critical_mid','critical_edge','interior'):
            assert abs(derivative)<1e-10
        elif key=='mid':
            assert derivative>0
        else:
            assert derivative<0
        # The lower eigenvector in the gap/common basis has positive gap.
        r=D/(hypot(D,z)-z)  # gap/common = (D+2b(1-u)-lambda)/D
        assert r>0 and isclose((D+2*a*u-value(u))*r,D,abs_tol=1e-10)
    assert min(counts.values())>0
    print(counts)

def meromorphic_test():
    # Periodic pullback of the affine transition law, q=1.
    a,b=4,1
    for d in (.5,1,1.5,2):
        u=(b-(b-a)*d/(2*sqrt(a*b)))/(a+b)
        for j in range(-5,6):
            for sign in (-1,1):
                x=j*pi+sign*asin(sqrt(u))
                recovered=2*sqrt(a*b)*(b-(a+b)*sin(x)**2)/(b-a)
                assert abs(d-recovered)<1e-12
    print('88 periodic substitution checks')

def critical_midpoint():
    # H(z)=h0+z^2*c/2+z^3*b/3-z^4/4; Hprime/z=c+b*z-z^2.
    # Includes asymmetric, symmetric, tangential and tied patterns.
    for b,c in [(0,1),(0,-1),(0,0),(1,-.25),(1,-2/9),(-1,.5),(.5,0)]:
        def score(z):
            return .5*c*z*z+b*z**3/3-z**4/4
        disc=b*b+4*c
        cand=[0.]
        if disc>=0:
            cand.extend([(b-sqrt(disc))/2,(b+sqrt(disc))/2])
        peak=max(map(score,cand))
        assert all(score(i/1000)<=peak+1e-12 for i in range(-2000,2001))
    print('7 midpoint candidate checks')

if __name__=='__main__':
    phases()
    meromorphic_test()
    critical_midpoint()
