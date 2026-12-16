"""Stage 29 dimensionless certificates, using floating arithmetic.
Full widths and transverse distances are scaled by pi/L.
Stiffness inputs kappa=n/(D1*q^2), shear=k_sX*t1^2/(4*D1).
Use infinity for hard. Run with assertions enabled.
"""
from math import exp, expm1, sqrt, pi, sin, sinh, log, inf
from projection27 import root

def bound(nu,rho,B,H,K,axial_clearance,edge_clearance,kappa,shear,site_radius=None):
    assert 0<nu<.5 and rho>1 and B>=1
    assert 0<K<axial_clearance<pi/2 and 0<H<edge_clearance<B/2
    assert kappa>0 and shear>=0
    h=1-nu
    t=root(nu)
    a,c=sqrt(1-t),sqrt(1+t)
    R=(t-h)/(t+h)
    X=exp(-a*B)
    gamma=min(1-t*t,1-t*t/(rho*max(sqrt(1-nu*nu),t-4*X))**2)
    if gamma<=0: raise ValueError('inconclusive spectral bound')
    C2=2*sqrt(3/h)*(1+rho**(-1.5))
    D=sqrt(pi/2)*(1+R)/sqrt(2*a)
    wB=X+R*exp(-c*B)
    def constants(d,s,upper):
        M=2*sqrt(upper/(pi*h))/(1+R-wB)
        L=exp(a*d)/s*sqrt(1/kappa+C2*C2/gamma)
        A=M*(1+R)*exp(2*a*d)
        C=2*pi*a*h*M*M+4*pi*a*t*M*A
        T=4*pi*a*t*M*L+4*pi*M*(t-h)/sqrt(pi*h*gamma)
        return M,L,A,C,T
    # Fixed midpoint, near-edge witness
    _,_,_,C,T=constants(edge_clearance,1,t*t)
    loss=C+T*T/4
    N=2*kappa*(1+R)**2/pi
    S=2*shear/pi*(sin(K)/K)**2*(sinh(a*H)/(a*H)+R*sinh(c*H)/(c*H))**2
    slack=2*a*t*(-expm1(-(c-a)*B))-max(N,S)
    extra=0.
    if site_radius is not None:
        radius=site_radius
        assert edge_clearance<=radius<=B/2 and B-radius-H>2
        gain=None
        j=c*c+3*c+6
        extra=((1+R)*exp(a*(radius+H+1)))**2/(-expm1(-2*a)/(2*a))
        extra*=j*j+2*nu*j+2*h*(c+1.5)**2+1
    else:
        if slack<=0:
            return {'witness_loss':loss,'location':None}
        gain=pi*slack/(2*D*D)
        radius=log(loss/gain)/(2*a)
    M,L,A,C,T=constants(radius,sin(axial_clearance),t*t+extra*X*X)
    W=(T+sqrt(T*T+4*(C+extra)))/2
    Z=W/sqrt(gamma)
    near=A+L*W
    small=pi*a*h*(X*L)**2+2*pi*(t-h)*X*L/sqrt(pi*h*gamma)
    small+=extra*(X*(D*L+1/sqrt(gamma)))**2
    far=(1-Z*X)/D-near*X
    unique=small<1 and far>0 and (1+R)*far>(1+R)*near*X*X+C2*Z*X
    strip=None
    if unique:
        strip=max(0,log(((1+R)*near+C2*Z)/(sin(pi/6)*far))/a)
    return dict(witness_loss=loss,location=radius if site_radius is None else None,gain=gain,
                unique=unique,strip_at_pi_over_6=strip,
                two_sides=site_radius is None and radius<B/2)

def test():
    # Dimensionless widths are chosen to exercise the asymptotic tests.
    count=0
    for nu in (.15,.30,.45):
        t=root(nu)
        a=sqrt(1-t)
        for rho in (1.1,2.,4.):
            for scaled in (80,120,160):
                B=scaled/a
                args=(nu,rho,B,.12,.08,.2,.3)
                for n,k in [(a/8,a/3),(a/4,a/10),(a/10,a/10)]:
                    result=bound(*args,n,k)
                    assert .3<=result['location']<B/2
                    assert result['unique'] and result['two_sides']
                    assert result['strip_at_pi_over_6']<B
                    count+=1
                assert bound(*args,inf,inf)['location'] is None
                fixed=bound(*args,inf,inf,site_radius=.6)
                assert fixed['location'] is None and fixed['unique']
                assert fixed['strip_at_pi_over_6']<B
    print('Sufficient tests passed:',count)
    print('Fixed hard strip and mode checks, no global location claimed:',27)

if __name__=='__main__':
    test()
