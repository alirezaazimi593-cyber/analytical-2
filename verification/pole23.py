"""Exact regression for the common pole, shear path and contact switches."""
from fractions import Fraction as F
from itertools import product

def pole():
    # r coefficient 1, common z, corrections x,y with x>=-1, y>=0.
    # Work = -1-2Bz+2x^2+3y^2+n(1+x)^2+(l*z+x-2y)^2/R.
    count = 0
    for B,l,n,R in product((1,3),(-2,-1,1,2),(0,1,7,None),(F(1,8),F(2),F(7))):
        f = F(B,l)
        x = max(F(-1),-(f+n)/(2+n)) if n is not None else F(-1)
        y = max(F(0),2*f/3)
        normal=(n or 0)*(1+x)**2
        C=-1+2*x*x+3*y*y+normal+2*f*(x-2*y)
        z=(f*R-x+2*y)/l
        force=(l*z+x-2*y)/R
        assert force*l==B
        gx=2*x+(n or 0)*(1+x)+force
        gy=3*y-2*force
        if n is not None:
            assert gx>=0 and gx*(x+1)==0
        assert gy>=0 and gy*y==0
        work=-1-2*B*z+2*x*x+3*y*y+normal+force**2*R
        assert work==C-f*f*R
        assert (work>=0)==(R<=C/(f*f))
        count+=1
    return count

def faces():
    # Work = base + a*(x-x0)^2 + k*(b+x)^2 on x>=0.
    # Compare free and binding faces with the directly clipped minimizer.
    count=0
    for a,x0,b,base in product((1,3),(-2,0,1,3),(-3,-1,0,1,2),(-2,0,1)):
        knots={F(0),F(4)}
        for p,q in [(a*x0,-b),(base*a,base+a*(b+x0)**2),
                    (base+a*x0*x0,b*b)]:
            if q and 0<=F(-p,q)<=4:
                knots.add(F(-p,q))
        t=sorted(knots)
        for k in t+[(u+v)/2 for u,v in zip(t,t[1:])]:
            x=max(F(0),(a*x0-k*b)/(a+k))
            work=base+a*(x-x0)**2+k*(x+b)**2
            free=base+k*(x0+b)**2/(1+k/a)
            fixed=base+a*x0*x0+k*b*b
            if a*x0>=k*b:
                assert work==free
            if a*x0<=k*b:
                assert work==fixed
            count+=1
    return count
if __name__=='__main__':
    print('pole',pole(),'face path',faces())
