"""Stage 6 checks; bilateral diagnostics and algebra, not interval or active-contact validation."""
import numpy as np
from scipy.optimize import brentq
from advanced import H, hard, cap, s0, tail_bound

def bilateral_checks():
    for N in [1000,4000]:
        for s in [(500,0),(500,70),(250,70)]:
            hb=hard(s,N)
            step=1e-6
            der=(H(hb+step,s,s,N)-H(hb-step,s,s,N))/(2*step)
            k=1000.
            root=brentq(lambda z:1+k*H(z,s,s,N),s0+1e-7,hb,xtol=1e-13)
            print(N,s,hb,1/der,k*(hb-root))
            assert abs(k*(hb-root)-1/der)<3e-6
        s=(500,70);t=(500,75)
        z=brentq(lambda z:H(z,s,t,N),.45,.48,xtol=1e-13)
        print('one observation zero',N,z,-1/H(z,s,s,N))
    N=4000;s=(500,70);t=(500,75);k=35.82
    T=tail_bound(N)
    root=brentq(lambda z:1+k*H(z,s,s,N),s0+1e-7,hard(s,N),xtol=1e-13)
    lo,hi=root-1e-8,root+1e-8
    f0,f1=1+k*H(lo,s,s,N),1+k*H(hi,s,s,N)
    d1=H(hi,s,s,N)-H(lo,s,s,N)
    d2=H(hi,t,t,N)-H(lo,t,t,N)
    margin=H(lo,s,t,N)-T-np.sqrt((d1+2*T)*(d2+2*T))
    assert f0<-k*T and f1>k*T and margin>0
    print('nonadmissibility witness',k,root,f0,f1,k*T,margin)

def algebra_checks():
    rng=np.random.default_rng(20261216)
    for _ in range(200):
        n=6;A=rng.normal(size=(n,n));A=A.T@A+np.eye(n)
        u=rng.normal(size=n);v=rng.normal(size=n);g=rng.normal(size=n)
        k=10**rng.uniform(-2,2)
        z=-k*np.linalg.solve(A,u)*(v@g)/(1+k*u@np.linalg.solve(A,u))
        val=z@A@z+k*(u@z+v@g)**2
        expected=k*(v@g)**2/(1+k*u@np.linalg.solve(A,u))
        assert np.isclose(val,expected,rtol=1e-11,atol=1e-11)
        C=10**rng.uniform(-2,2);B=10**rng.uniform(-2,2)
        P=10**rng.uniform(-2,2);M=10**rng.uniform(-2,2)
        denom=2*B*B-C*(P+M)
        if denom>0:
            ks=C/denom
            assert np.isclose(C-2*ks*B*B/(1+ks*(P+M)),0,atol=1e-10)
    for p in [.25,.5,.75,1.]:
        for k in [1.,10.,1e4]:
            a=(p/(2*k))**(1/(2-p));psi=(1-p/2)*a**p
            assert np.isclose(a**p-k*a*a,psi)
            grid=a*np.geomspace(.01,100,10001)
            assert psi>=np.max(grid**p-k*grid**2)-1e-12
    print('200 condensation/curvature and 12 power-law checks passed')

if __name__=='__main__':
    bilateral_checks()
    algebra_checks()
