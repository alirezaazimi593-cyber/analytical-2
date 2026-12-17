"""Algebraic checks for Stages 42-43 (not continuum eigenvalue simulations)."""
from fractions import Fraction as Q
from itertools import product
import math


def qform(a, nu):
    xx, yy, xy = a
    return xx*xx + yy*yy + 2*nu*xx*yy + 2*(1-nu)*xy*xy


def psd(a):
    x,y,z = a
    return x >= 0 and z >= 0 and x*z >= y*y


def inv(a):
    x,y,z = a
    d=x*z-y*y
    assert d>0
    return z/d,-y/d,x/d


def verify():
    count=0
    for nu,c in product([Q(1,10), Q(3,10), Q(49,100)], [Q(0), Q(1,4), Q(3,4), Q(99,100)]):
        for H,E in product([(Q(2),Q(-1),Q(3)),(Q(-5),Q(2),Q(0))], [(Q(1),Q(3),Q(-1)),(Q(0),Q(2),Q(1))]):
            v=tuple(c*h+e for h,e in zip(H,E))
            d=tuple((1-c*c)*h-c*e for h,e in zip(H,E))
            assert qform(H,nu)+qform(E,nu)/(1-c*c)-qform(v,nu)==qform(d,nu)/(1-c*c)
            count+=1
    for j in range(1001):
        t=Q(j,1001); chi=1-(1-t*t)**4
        d1=8*t*(1-t*t)**3; d2=(1-t*t)**2*(8-56*t*t)
        assert 0<=chi<1 and d1*d1<=64*(1-chi*chi) and d2*d2<=2304*(1-chi*chi)
        assert 1-chi<=8*(1-t)
        count+=1
    for a,b,c in [(Q(3),Q(1),Q(2)),(Q(5),Q(-2),Q(4))]:
        m=Q(1); assert psd((a-m,b,c-m)); hard=inv((a,b,c))
        for ex,ey in product([Q(0),Q(1,10),Q(2)], repeat=2):
            soft=inv((a+ex,b,c+ey)); fac=1/(1+max(ex,ey)/m)
            assert psd(tuple(s-fac*h for s,h in zip(soft,hard)))
            count+=1
    for l,U,eta,err in product([Q(1),Q(2)], [Q(2),Q(4)], [Q(0),Q(1,10),Q(1,2)], [Q(0),Q(1,5)]):
        assert (l+err)/(1-eta)**2-l <= (err+U*(2*eta-eta*eta))/(1-eta)**2
        count+=1
    # Stage 43: exact projection onto a quadrant and its half-space relaxation.
    for i,j in product(range(-8,9),repeat=2):
        x,y=Q(i,8),Q(j,8)
        p=(max(x,0),max(y,0)); z=(max(x,0),y)
        F=sum(v*v for v in p); U=sum(v*v for v in z)
        assert U-F==min(y,0)**2==sum((a-b)**2 for a,b in zip(p,z))
        count+=1
    # Cone example B=[[2,1],[1,2]], J=I, R=I/2, sigma=1.
    # h_Z=1 (unrestricted); h=1/2 (quadrant); actual stress 5/3.
    sig,hz,h,lam=Q(1),Q(1),Q(1,2),Q(5,3)
    assert sig/max(1,hz)<=lam<=sig/min(1,h)
    for j in range(1,1000):
        r=j/1000; u=r/2
        assert 2*(1-math.sqrt(1-u*u))<=r*r
    assert 16*108+60*612<38500
    assert 288*4+1632*2+36<4500
    print(count, 'exact rational checks; 999 cap geometry checks; constants passed')


if __name__=='__main__':
    verify()
