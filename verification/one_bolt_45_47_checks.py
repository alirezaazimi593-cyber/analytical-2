"""Synthetic exact arithmetic checks; not continuum plate computations."""
from fractions import Fraction as Q
from itertools import product


def intervals_distance(x, intervals):
    return min(max(a-x, Q(0), x-b) for a,b in intervals)


def checks():
    counts=[0,0,0]
    # A continuous profile with an isolated and an interval maximum.
    C=[(Q(1),Q(1)),(Q(3),Q(4))]
    for i in range(41):
        x=Q(i,8); d=intervals_distance(x,C)
        for r in [Q(1,8),Q(1,2),Q(1),Q(2)]:
            lo,hi=max(Q(0),x-r),min(Q(5),x+r)
            # Exact minimum distance on the closed local interval.
            deficit=min(max(a-hi,Q(0),lo-b) for a,b in C)
            assert deficit==max(Q(0),d-r)
            counts[0]+=1
    # Linear probe of projection onto the nonnegative ray.
    for c,a in product([Q(-2),Q(-1,2),Q(0),Q(1,2),Q(2)],repeat=2):
        p=max(c,Q(0)); F=lambda t:max(c+t,Q(0))**2
        if a<=p:
            assert all(F(t)>=F(0)+2*t*a for t in [Q(1,100),Q(1,10),Q(1)])
        else:
            t=min(Q(1,10),(a-p)/2,(-c)/2 if c<0 else Q(1))
            assert t>0 and F(t)<F(0)+2*t*a
        counts[0]+=1
    # One-dimensional reduced pencil, with membrane compliance and shear.
    for r,M,kap,C,sigma,beta in product([Q(100),Q(1000),Q(10000)],[Q(1,2),Q(2)],[Q(0),Q(1,4),Q(1,2)],[Q(1,3),Q(2)], [Q(1),Q(3)],[Q(1,2),Q(1)]):
        if kap*M>1: continue
        K=Q(2); U=Q(3); lam0=Q(1); c=C; z=K*c
        c0=1+2*U/lam0+4*z; c1=1+U/lam0+z
        if r<2*c0: continue
        k=kap/(1+kap*M/r); kh=kap/(1+kap*(M+C)/r)
        E=1+1/r**3-sigma*(1+r)*beta/r**3+k*(1+r)**2*C/r**3
        b=(1-sigma*beta)+k*(1+r)*C
        reduced=1-sigma*beta+k*C-b*b/(r**3*E)
        scalar=1-sigma*beta+kh*C
        c2=2*c1*(2*z+c1)+2*c0*z*z
        eps=(z+z*(1+z)**2+c2)/r**2
        assert E>=Q(1,2) and abs(reduced-scalar)<=eps
        if kap==0:
            assert abs(reduced-scalar)<=2*(1+U/lam0)**2/r**3
        counts[1]+=1
    # Two-mode mixed certificate for the exact physical budget split.
    f1=lambda x:3-x
    f2=lambda x:4*x/(1+x)
    for i in range(121):
        x=Q(i,40)
        assert min(f1(x),f2(x))<=2
        assert (f1(x)+f2(x))/2<=2
        counts[2]+=1
    assert f1(Q(1))==f2(Q(1))==2
    assert -1+Q(4,4)==0
    return counts


if __name__=='__main__':
    print(checks(), 'exact rational checks by stage')
