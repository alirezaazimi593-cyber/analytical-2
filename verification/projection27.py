"""Stage 27: rational projection identities and independent width diagnostics."""
from fractions import Fraction as F
from itertools import product
from math import sqrt, tanh, exp

def projection():
    # Coordinates are two gap tests and an unrestricted common coordinate.
    # A includes both a normal term and a non-diagonal shear term.
    dot=lambda x,y:sum(a*b for a,b in zip(x,y))
    def solve(A,b):
        m=[list(r)+[v] for r,v in zip(A,b)]
        for i in range(len(m)):
            assert m[i][i]>0
            m[i]=[x/m[i][i] for x in m[i]]
            for j in range(len(m)):
                if i!=j:
                    m[j]=[x-m[j][i]*y for x,y in zip(m[j],m[i])]
        return [r[-1] for r in m]
    count=0
    for normal,k in product([0,2,None],[F(0),F(1,3),F(2)]):
        idx=[1,2] if normal is None else [0,1,2]
        ell=[1,-2,3]
        A=[[F((i==j)*(i+1+(normal if i==0 else 0)))+k*ell[i]*ell[j]
            for j in idx] for i in idx]
        for direction in product([-2,0,1],repeat=3):
            f=[F(direction[i]) for i in idx]
            r=solve(A,f)
            valid=[]
            for mask in range(2**(len(idx)-1)):
                free=[i for i in range(len(idx)) if not (mask>>i)&1]
                x=solve([[A[i][j] for j in free] for i in free],[f[i] for i in free])
                p=[F(0)]*len(idx)
                for i,t in zip(free,x): p[i]=t
                q=[dot(row,p)-v for row,v in zip(A,f)]
                if min(p[:-1])<0 or min(q)<0: continue
                assert dot(q,p)==0 and q[-1]==0
                assert dot(f,p)==sum(t*dot(row,p) for t,row in zip(p,A))
                assert dot(f,p)<=dot(f,r)
                # Feasible trial y and relaxed upper score from removing both contacts.
                y=[F(1)]*len(idx)
                norm=lambda v:sum(a*dot(row,v) for a,row in zip(v,A))
                assert norm([a-b for a,b in zip(p,y)])<=dot(f,r)-2*dot(f,y)+norm(y)
                valid.append(p)
            assert valid and all(v==valid[0] for v in valid)
            count+=1
    print('Exact projection checks:',count)

def root(nu,z=None):
    h=1-nu
    def fun(t):
        a,b=sqrt(1-t),sqrt(1+t)
        ratio=1 if z is None else tanh(z*a)/tanh(z*b)
        return ((t-h)/(t+h))**2-a/b*ratio
    lo,hi=sqrt(1-nu*nu),1.
    assert fun(lo)<0<fun(hi)
    for _ in range(64):
        mid=(lo+hi)/2
        if fun(mid)<0:lo=mid
        else:hi=mid
    return (lo+hi)/2

def width():
    for nu in (.15,.30,.45):
        t=root(nu)
        h=1-nu
        a,b=sqrt(1-t),sqrt(1+t)
        deriv=4*h*(t-h)/(t+h)**3+(a/b)/(1-t*t)
        coef=2*(a/b)/deriv
        ratios=[]
        for w in (5,8,11):
            z=w/(2*a)
            ratios.append((t-root(nu,z))/(coef*exp(-w)))
        print('nu',nu,'scaled gaps',ratios)
        assert abs(ratios[-1]-1)<.002
    # A multiple optimizing-ray example: Euclidean norm and first quadrant.
    for i in range(11):
        u=F(i,10)
        v=((1-u*u)/(1+u*u),2*u/(1+u*u))
        assert min(v)>=0 and sum(x*x for x in v)==1

if __name__=='__main__':
    projection()
    width()
