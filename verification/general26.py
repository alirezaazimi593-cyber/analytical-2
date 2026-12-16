"""Exact arithmetic checks for the all-aspect-ratio common-field reduction.

Synthetic modal data test identities only. No discretized plate is substituted
for the continuum obstacle problem. Run without -O.
"""
from fractions import Fraction as F
from itertools import product

def solve(A, rhs):
    a = [row[:] + [b] for row,b in zip(A,rhs)]
    for j in range(len(a)):
        v = a[j][j]
        assert v > 0
        a[j] = [t/v for t in a[j]]
        for k in range(len(a)):
            if k != j:
                a[k] = [x-a[k][j]*y for x,y in zip(a[k],a[j])]
    return [row[-1] for row in a]

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def check():
    counts = [0,0,0]
    multi = 0
    failed_gate = 0
    for ratio, offset, l, R, n, z in product(
            (F(3,2),F(2),F(4)), (F(-1,4),F(0),F(1,8)),
            (F(0),F(1),F(-2)), (F(1,5),F(1),F(10)),
            (F(0),F(3)), (F(0),F(2,7))):
        # t1=1, t2=ratio^2 so sqrt(t1*t2) is rational.
        t=ratio**2
        C=(1+t**3)/(1+t)
        P=(t+t**2)/(1+t)
        beta=ratio*(t**2-1)/(1+t)
        assert P*C-beta**2==t**2
        modes=[F(1),F(7,6),F(2),F(5)]
        sig=C+offset
        c=[C*m-sig for m in modes]
        assert min(c[1:])>0
        ell=[l,F(-1,3),F(2,5),F(1,3)]
        u=[F(1),F(-2,3),F(3,5),F(1,7)]
        b=[beta*m*x for m,x in zip(modes,u)]
        base=sum((P*m-sig)*x*x for m,x in zip(modes,u))+n*z*z
        D=R+sum(a*a/d for a,d in zip(ell[1:],c[1:]))
        h=sum(a*v/d for a,v,d in zip(ell[1:],b[1:],c[1:]))
        U=base-sum(v*v/d for v,d in zip(b[1:],c[1:]))
        gate=l*l+c[0]*D
        if gate<=0:
            failed_gate+=1
            continue
        H=[[ci*(i==j)+ei*ej/R for j,ej in enumerate(ell)]
           for i,(ci,ei) in enumerate(zip(c,ell))]
        v=solve(H,b)
        direct=base-dot(b,v)
        reduced=U+(c[0]*h*h+2*l*b[0]*h-D*b[0]**2)/gate
        assert direct==reduced
        assert v[0]==(D*b[0]-l*h)/gate
        force=dot(ell,v)/R
        assert force==(l*b[0]+c[0]*h)/gate
        for j in range(1,len(c)):
            assert v[j]==(b[j]-ell[j]*force)/c[j]
        slope=c[0]*U-b[0]**2
        intercept=l*l*U+c[0]*h*h+2*l*b[0]*h
        assert direct*gate==intercept+slope*D
        assert slope*l*l-c[0]*intercept==-(l*b[0]+c[0]*h)**2
        if slope<0:
            assert (direct>=0)==(D<=intercept/(-slope))
        elif c[0]>0:
            assert direct>=0
        else:
            assert direct<0
        counts[0 if offset<0 else 1 if offset==0 else 2]+=1
        multi+=sum(m<sig for m in modes)>1
    assert min(counts)>0 and failed_gate>0 and multi>0
    print('Below, at, above:',counts,'multiple thin modes:',multi,
          'outside strict common gate:',failed_gate)

if __name__=='__main__':
    check()
