"""Rational check of O3-O6 on a two-coordinate contact cone."""
from fractions import Fraction as F
# P=diag(2+kn,3), gap tests h1,h2 >=0, shear 2*h1-h2.
# An infinite normal spring removes the first coordinate.
count=0
for kn in (0,1,10,None):
    a=2+kn if kn is not None else None
    for t in (-2,1):
        eta=-1 if t>0 else 1
        p=(F(2,a) if eta==1 and a else F(0), F(1,3) if eta==-1 else F(0))
        H=eta*(2*p[0]-p[1])
        free=(F(4,a) if a else 0)+F(1,3)
        lost=F(1,3) if eta==1 else (F(4,a) if a else 0)
        assert H==free-lost
        M=F(1,7)
        b=F(3,2)
        d=F(2)
        D=b*b/d-M-H
        for inv in (0,F(1,4),2,max(0,D)):
            k=1/(M+inv)
            x,y=[abs(t*b)*u/(M+inv+H) for u in p]
            force=k*(t*b+2*x-y)
            # Direct stationarity and complementarity in the original coordinates.
            if a:
                gx=a*x+2*force
                assert gx>=0 and x*gx==0
            else:
                assert x==0
            gy=3*y-force
            assert gy>=0 and y*gy==0
            work=(a or 0)*x*x+3*y*y+force**2/k-d*t*t
            assert work==t*t*(b*b/(M+inv+H)-d)
            assert (work>=0)==(D>=inv)
            count+=1
print(count,'exact cone checks passed')
