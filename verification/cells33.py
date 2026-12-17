"""Stage 33. Rational grid, gap and critical-field separation certificates.
Units must be consistent. Coordinates measured from lower left. None is hard.
No numerical eigenmodes or stiffness-dependent grid search are needed.
"""
from fractions import Fraction as F
from math import isqrt
from itertools import product

def ceilroot(q):
    i=isqrt(q.numerator//q.denominator)
    return i if i*i==q else i+1

def grid(L,b,E,nu,t1,t2):
    L,b,E,v,t1,t2=map(F,(L,b,E,nu,t1,t2))
    assert min(L,b,E,t1,t2)>0 and 0<v<F(1,2)
    D=[E*t**3/(12*(1-v*v)) for t in (t1,t2)]
    U=sum(D)/(t1+t2)*min(40/L**2,10/L**2+24*(1-v)/b**2)
    k=max(t1/D[0],t2/D[1])
    a=k*L**2/(9*(1-v*v))
    c=k*b**2/(18*(1-v))
    m=max(2,ceilroot(2*U*a))
    n=max(1,ceilroot(2*U*c))
    eps=max(a/m**2,c/n**2)
    assert U*eps<=F(1,2)
    return m,n,U,eps

def trace2(L,b,E,nu,t1,t2,x,y):
    L,b,E,v,t1,t2,x,y=map(F,(L,b,E,nu,t1,t2,x,y))
    assert 0<=x<=L and 0<=y<=b and min(L,b,E,t1,t2)>0 and 0<v<F(1,2)
    inv=sum(12*(1-v*v)/(E*t**3) for t in (t1,t2))
    return inv*(x*x*(L-x)**2/(3*L*b*(1-v*v))+
                x*(L-x)*(y**3+(b-y)**3)/(6*L*b*b*(1-v)))

def radius2(trace_sq,U,eps,distance_sq,defect_upper=0):
    """distance_sq bounds squared distance of weighted cell vectors.
    defect_upper bounds A[Y]-lambda*G[Y] for a feasible trial.
    Result bounds squared gap error at the query point.
    """
    t,u,e,d,r=map(F,(trace_sq,U,eps,distance_sq,defect_upper))
    assert min(t,u,e,d,r)>=0 and e*u<1
    return t*(u*d+2*r)/(1-e*u)

def tests():
    count=0
    for b,t2,v in product((7,13,70),(1,2,4),(F(1,5),F(3,10))):
        args=(30,b,200000,v,1,t2)
        m,n,U,eps=grid(*args)
        for x,y in product((0,3,15,28,30),(0,F(b,2),b)):
            r=trace2(*args,x,y)
            assert r==trace2(*args,30-x,b-y)
            assert (r==0)==(x==0 or x==30)
            # Direct integral of squared piecewise linear kernels.
            X=F(x)
            h2=((30-X)**2*X**3+X**2*(30-X)**3)/(3*30**2)
            k2=X*(1-X/30)**2+(30-X)*(X/30)**2
            j2=F(y**3+(b-y)**3,3*b*b)
            assert r==sum((h2/(b*(1-v*v))+k2*j2/(2*(1-v)))*
                          12*(1-v*v)/(200000*t**3) for t in (1,t2))
            assert radius2(r,U,eps,0,0)==0
            count+=1
    print(count,'grid/point tests passed')
    # Synthetic cone x,y>=0, h unrestricted. A=2x^2+2y^2+h^2,
    # G=x^2+y^2+h^2/4, C=(x,y); lambda=2. All quadrant rays tie.
    count=0
    for x,y,p,q,h in product(range(3),range(3),range(3),range(3),range(-2,3)):
        if x+y==0: continue
        d=(x-p)**2+(y-q)**2
        defect=F(h*h,2)
        # Evaluation functional x+y+h has squared dual norm 2.
        assert (x+y-p-q-h)**2<=radius2(2,2,F(1,4),d,defect)
        count+=1
    print(count,'tied-ray checks passed')

if __name__=='__main__':
    tests()
