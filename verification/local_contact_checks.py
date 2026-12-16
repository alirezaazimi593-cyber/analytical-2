"""Stage 7 reference diagnostics; not directed-rounding certificates."""
import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh
from advanced import L,b,t1,t2,q,a,D1,nu,s0,cap,phi,H,tail_bound

def trial_checks():
    I0=quad(lambda y:phi(y)**2,-a,a)[0]
    I1=quad(lambda y:phi(y,1)**2,-a,a)[0]
    I2=quad(lambda y:phi(y,2)**2,-a,a)[0]
    I02=quad(lambda y:phi(y)*phi(y,2),-a,a)[0]
    sig=np.array([D1*((m*q)**4*I0+I2+2*(m*q)**2*((1-nu)*I1-nu*I02))/(t1*(m*q)**2*I0) for m in [1,2,3]])
    assert abs(sig[0]-s0)<1e-12
    target=.489740
    A=(target-s0)+(target-s0)**2*t1/((cap-target)*(t1+t2))
    B=4*(sig[1]-target);C=9*(sig[2]-target)/16
    roots=np.roots([A,A/2-B,A/16-C])
    z=max(roots);x=L*np.arccos(np.sqrt(z))/np.pi
    print('trial stresses',sig,'target',target,'A B C',A,B,C,'roots',roots,'left/right',x,L-x)
    for xx in [5,250,400,425,428,429,500]:
        z=np.cos(q*xx)**2
        v=np.array([z+.25,-np.cos(q*xx),.25]);m=np.arange(1,4)
        M11=(t1+t2)/t1
        M=np.array([[M11,v[0]],[v[0],np.sum(m*m*v*v)]])
        K=np.array([[cap*M11,s0*v[0]],[s0*v[0],np.sum(sig*m*m*v*v)]])
        U=eigh(K,M,eigvals_only=True)[0]
        val=-A*(z+.25)**2+B*z+C
        assert (U<target)==(val<0)
        print(xx,U,val)
    N=4000;R=H(target,(500,0),(500,0),N);T=tail_bound(N)
    print('target central H',R,'tail',T,'margin',-R-T)
    assert R < -T

def circular_checks():
    for rr in [.001,.02,.25,1.,2.]:
        for tt in [.003,.15,.7,1.3,3.]:
            def fun(th):
                d=np.hypot(rr*np.cos(th)-tt,rr*np.sin(th))
                return d*d*np.log(d) if d else 0.
            avg=quad(fun,0,2*np.pi,epsabs=1e-11)[0]/(2*np.pi)
            exact=(rr*rr+tt*tt)*np.log(max(rr,tt))+min(rr,tt)**2
            assert np.isclose(avg,exact,rtol=1e-8,atol=1e-10),(rr,tt,avg,exact)
    print('25 circular-mean identities and seven trial checks passed')

if __name__=='__main__':
    trial_checks()
    circular_checks()
