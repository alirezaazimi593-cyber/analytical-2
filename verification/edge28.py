"""Independent quadrature of the Stage 28 edge matrix and trial bounds.
Run next to projection27.py with NumPy, SciPy and assertions enabled.
"""
from math import exp, sqrt, sinh, pi, sin, cos
from scipy.integrate import quad
from projection27 import root

def run():
    pairs=cases=0
    worst=0.
    for nu in (.15,.25,.35,.45):
        h=1-nu
        t=root(nu)
        a,c=sqrt(1-t),sqrt(1+t)
        r=(t-h)/(t+h)
        assert abs(c*r*r-a)<2e-12
        for B in (.6,2.,5.,12.,30.,70.):
            X,Z=exp(-a*B),exp(-c*B)
            def w(x,j=0):
                return (-a)**j*exp(-a*x)+r*(-c)**j*exp(-c*x)
            def cross(x,mirror):
                y=B-x if mirror else x
                d=-1 if mirror else 1
                return (w(x,2)*w(y,2)+(1-t*t)*w(x)*w(y)
                        -nu*(w(x,2)*w(y)+w(y,2)*w(x))
                        +2*h*d*w(x,1)*w(y,1))
            diag=-2*a*h*(X-Z)**2
            off=-4*a*t*(X-Z)
            for mirror,expected in [(False,diag),(True,off)]:
                got=quad(cross,0,B,args=(mirror,),epsabs=1e-13,epsrel=1e-12)[0]
                worst=max(worst,abs(got-expected))
                assert abs(got-expected)<1e-10
                pairs+=1
            H=.12
            K=.13
            def avg(x):
                return quad(lambda v:w(v),x-H,x+H)[0]/(2*H)
            C=sinh(a*H)/(a*H)+r*sinh(c*H)/(c*H)
            # Work scaled by D L q^3/2. Strictly positive stiffnesses.
            n=.45*a*t/(1+r)**2
            k=.75*a*t/C**2
            J=max(n*(1+r)**2,k*C**2)
            for u in (.15,.28,.5,.75,.85):
                x=u*pi
                for v in (.23,.4,.5,.69,.77):
                    y=v*B
                    l=exp(-a*(B-y))
                    m=exp(-a*y)
                    normal=sin(x)*(l*w(y)+m*w(B-y))
                    shear=cos(x)*sin(K)/K*(l*avg(y)+m*avg(B-y))
                    full=diag*(l*l+m*m)+2*off*l*m+n*normal**2+k*shear**2
                    cap=4*X*X*(J-2*a*t*(1-Z/X))
                    assert full<=cap+2e-12
                    if cap<0: assert full<0
                    cases+=1
    print('Quadratures:',pairs,'max absolute discrepancy:',worst)
    print('Two-spring bounds:',cases)

def strip():
    # Evaluate U-t^2 as changed energy only, to avoid cancellation.
    nu=.3
    h=1-nu
    t=root(nu)
    a,c=sqrt(1-t),sqrt(1+t)
    R=(t-h)/(t+h)
    rho=2
    B=90/a
    d=B/2-.2
    def w(x,j=0):
        return (-a)**j*exp(-a*x)+R*(-c)**j*exp(-c*x)
    def energy(x,cut):
        p,q,r=w(x),w(x,1),w(x,2)
        if cut:
            v=x-d+1
            g,j,k=1-3*v*v+2*v**3,-6*v+6*v*v,-6+12*v
            p,q,r=g*p,g*q+j*p,g*r+2*j*q+k*p
        return r*r-2*nu*p*r+2*h*q*q+(1-t*t)*p*p
    delta=lambda x:exp(-a*x)-exp(-c*x)
    diff=-2*a*h*delta(d)**2+quad(lambda x:energy(x,True)-energy(x,False),d-1,d)[0]
    den=quad(lambda x:w(x)**2,0,d-1)[0]+quad(
        lambda v:(w(v+d-1)*(1-3*v*v+2*v**3))**2,0,1)[0]
    err=abs(diff/den)
    M=2*sqrt((t*t+err)/(pi*h))/(1+R-w(B))
    gamma=min(1-t*t,1-t*t/(rho*rho*(1-nu*nu)))
    C0=pi/2*M*M*(4*a*h*delta(B)**2+8*a*t*delta(B))
    C1=4*pi*M*(t-h)*delta(B)/sqrt(pi*h)
    C2=2*sqrt(3/h)*(1+rho**(-1.5))
    Z=(C1+sqrt(C1**2+4*gamma*(err+C0)))/(2*gamma)
    m=(1-Z)*sqrt(2*a)/(2*sqrt(pi/2)*(1+R))
    assert gamma>0 and m>0 and (1+R)*m>M*w(B)+C2*Z
    left=sin(pi/6)*m*exp(-a*B/4)
    right=M*(1+R)*exp(-a*3*B/4)+C2*Z
    assert left>right
    print('V8 strip test, left and right:',left,right)

if __name__=='__main__':
    strip()
    run()
