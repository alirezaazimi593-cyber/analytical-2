"""Stage 35. Algebraic and floating checks for the patch-edge obstruction."""
from math import sin, pi
from cmath import exp
from fractions import Fraction as F
from itertools import combinations, permutations, product

def det(M):
    n=len(M)
    total=0j
    for p in permutations(range(n)):
        v=1
        for i,j in enumerate(p):
            v*=M[i][j]*(-1)**sum(k>j for k in p[:i])
        total+=v
    return total

def blocks():
    count=0
    for x,h in product((.15,.25,.333333333333,.5,.75,.9),(.02,.05,.1,.125)):
        if h>=min(x,1-x)-1e-12: continue
        a,b=pi*(x-h),pi*(x+h)
        nodes=[exp(1j*s) for s in (b,-b,a,-a)]
        V=[[v**m for v in nodes] for m in range(4)]
        diff=1
        for u,v in combinations(nodes,2):diff*=v-u
        assert abs(diff-det(V))<1e-12
        lower=abs(diff)**2/4**6
        assert lower>0
        for start in range(1,151):
            coeff=[s*v**start/(2j) for s,v in zip((1,-1,-1,1),nodes)]
            d=[sin(m*b)-sin(m*a) for m in range(start,start+4)]
            for row,t in zip(V,d):
                assert abs(sum(w*c for w,c in zip(row,coeff))-t)<5e-12
            assert sum(t*t for t in d)>=lower
            count+=1
    print(count,'four-harmonic blocks passed')

def polynomial():
    # For p=X(L-X) sum a_i X^i the leading coefficient in the
    # compressed-beam operator is -sigma*t*(i+2)*(i+1)*a_i.
    count=0
    for i,L,D,sigma,t in product(range(20),(1,5,11),(F(2,3),F(4)),(F(1,5),F(2)),(1,3)):
        p=[F(0)]*(i+3)
        p[i+1]=F(L)
        p[i+2]=F(-1)
        def derivative(c):
            return [j*v for j,v in enumerate(c)][1:]
        p2=derivative(derivative(p))
        p4=derivative(derivative(p2))
        out=[sigma*t*v for v in p2]
        for j,v in enumerate(p4):out[j]+=D*v
        assert out[-1]==-sigma*t*(i+2)*(i+1)<0
        count+=1
    print(count,'rational leading coefficients passed')

if __name__=='__main__':
    blocks()
    polynomial()
