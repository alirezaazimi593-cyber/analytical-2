"""Exact rational tests of the cell-envelope series in Stage 24.

Input polynomials use (x power, y power): coefficient. A quotient is (N,D).
The helper also accepts a point box or a line box.
"""
from fractions import Fraction as F
from itertools import product
from math import comb

def net(poly,box):
    x,X,y,Y=map(F,box)
    n=max(i for i,j in poly)
    m=max(j for i,j in poly)
    out={}
    for (i,j),w in poly.items():
        for k,l in product(range(i+1),range(j+1)):
            a=F(w)*comb(i,k)*x**(i-k)*(X-x)**k
            a*=comb(j,l)*y**(j-l)*(Y-y)**l
            out[k,l]=out.get((k,l),0)+a
    return [sum(a*F(comb(i,k),comb(n,k))*F(comb(j,l),comb(m,l))
                for (k,l),a in out.items() if k<=i and l<=j)
            for i,j in product(range(n+1),range(m+1))]

def split(box):
    a,b,c,d=map(F,box)
    x,y=(a+b)/2,(c+d)/2
    for u,v in set([(a,x),(x,b)]):
        for r,s in set([(c,y),(y,d)]):
            yield u,v,r,s

def envelope(trials,box,depth):
    cells=[box]
    for j in range(depth+1):
        estimates=[]
        for cell in cells:
            bounds=[]
            for num,den in trials[:j+1]:
                low=min(net(den,cell))
                if low>0:
                    bounds.append(max(net(num,cell))/low)
            estimates.append(min(bounds))
        yield max(estimates)
        cells=[child for cell in cells for child in split(cell)]

def check():
    one={(0,0):1}
    cap={(0,0):5}
    # min(2+x,3-2x) has a unique optimal x=1/3 and every y.
    a={(0,0):2,(1,0):1}
    b={(0,0):3,(1,0):-2}
    # Same envelope with an additional positive quotient >= 3.
    d={(0,0):F(5,16),(1,0):-1,(2,0):1}
    extra={k:3*v for k,v in d.items()}
    assert min(net(d,(0,1,0,1)))<0
    tests=[((0,1,0,1),F(7,3)),((0,F(1,4),0,1),F(9,4)),
           ((F(1,3),F(1,3),0,1),F(7,3)),((1,1,1,1),F(1))]
    for box,exact in tests:
        seq=list(envelope([(cap,one),(a,one),(b,one),(extra,d)],box,4))
        assert all(u>=v>=exact for u,v in zip(seq,seq[1:]))
        assert seq[-1]-exact<=F(1,16)
        assert seq[0]-sum(u-v for u,v in zip(seq,seq[1:]))==seq[-1]
    # Two distinct optimal x coordinates. No averaging of the positions.
    # 3-((x-1/4)(x-3/4))^2
    poly={(0,0):3-F(9,256),(1,0):F(3,8),(2,0):-F(11,8),(3,0):2,(4,0):-1}
    for lo,hi in [(0,F(1,2)),(F(1,2),1)]:
        vals=list(envelope([(cap,one),(poly,one)],(lo,hi,0,0),4))
        assert vals[-1]==3
    assert list(envelope([(cap,one),(poly,one)],(F(1,2),F(1,2),0,0),1))[-1]<3
    # R2 for lambda(x)=3-(x-1/3)^2, rho<=1/2.
    # The tilted optimum is 1/3-rho/2 and b(rho)=1/3-rho/4.
    slopes=[]
    for j in range(1,9):
        rho=F(1,2**j)
        pos=F(1,3)-rho/2
        tilted=3-(pos-F(1,3))**2+rho*(1-pos)
        slopes.append(1-(tilted-3)/rho)
    assert all(x<y<F(1,3) for x,y in zip(slopes,slopes[1:]))
    assert F(1,3)-slopes[-1]==F(1,1024)
    print('Four box tests, two tied branches and eight slopes passed')
if __name__=='__main__':
    check()
