"""Independent floating-point checks of the two chat stages; not an interval certificate."""
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad

L,b,E,nu,t1,t2=1000.,150.,200000.,.3,1.,2.
q=np.pi/L
h=1-nu
a=b/2
def secular(e):
    return ((e-h)**2*np.sqrt(1+e)*np.tanh(q*a*np.sqrt(1+e))
            -(e+h)**2*np.sqrt(1-e)*np.tanh(q*a*np.sqrt(1-e)))

e=brentq(secular,np.sqrt(1-nu**2),1,xtol=1e-15)
rm=q*np.sqrt(1-e)
rp=q*np.sqrt(1+e)
beta=(e-h)/(e+h)*np.cosh(rm*a)/np.cosh(rp*a)
def phi(y):
    return (np.cosh(rm*y)+beta*np.cosh(rp*y))/(np.cosh(rm*a)+beta*np.cosh(rp*a))
J=t1*np.pi**2/(2*L)*quad(lambda y:phi(y)**2,-a,a)[0]
s0=E*t1*t1*q*q*e*e/(12*(1-nu*nu))

def Gdiag(sigma,x,y,t,M):
    """Exact transverse kernel per sine mode; real distinct roots for this example only.

    Scaled coordinate z=q_m*(y+a), interval [0,B]. Particular solution
    is the difference of two decaying exponentials. Four homogeneous
    exponentials anchored at the edges enforce moment/shear conditions.
    The overall dimensional factor is 1/(D*q_m**3).
    """
    D=E*t**3/(12*(1-nu*nu))
    q=np.arange(1,M+1)*np.pi/L
    eta=np.sqrt(sigma*t/D)/q
    if np.any(eta>=1) or np.any(eta<=0):
        raise ValueError("This example implementation requires 0<eta<1.")
    u=np.sqrt(1-eta); v=np.sqrt(1+eta)
    B=q*b; z=q*(y+a)
    r=np.stack([u,v,u,v],axis=1)
    sign=np.array([-1,-1,1,1])
    l=np.exp(-r*np.stack([np.zeros_like(B),np.zeros_like(B),B,B],axis=1))
    rr=np.exp(-r*np.stack([B,B,np.zeros_like(B),np.zeros_like(B)],axis=1))
    mom=r*r-nu
    shear=sign*r*(r*r-(2-nu))
    A=np.stack([mom*l,shear*l,mom*rr,shear*rr],axis=1)
    def p(d,j,sg):
        return ((sg*u)**j*np.exp(-u*d)/(2*u)
                -(sg*v)**j*np.exp(-v*d)/(2*v))/(2*eta)
    rhs=-np.stack([p(z,2,1)-nu*p(z,0,1),
                   p(z,3,1)-(2-nu)*p(z,1,1),
                   p(B-z,2,-1)-nu*p(B-z,0,-1),
                   p(B-z,3,-1)-(2-nu)*p(B-z,1,-1)],axis=1)
    c=np.linalg.solve(A,rhs[...,None])[...,0]
    at=np.exp(-r*np.stack([z,z,B-z,B-z],axis=1))
    val=p(np.zeros_like(z),0,1)+np.sum(c*at,axis=1)
    return np.sum(2/L*np.sin(q*x)**2*val/(D*q**3))

def root(k,x,y,M):
    upper=s0+k*phi(y)**2/J*np.sin(np.pi*x/L)**2+1e-9
    return brentq(lambda s:1+k*(Gdiag(s,x,y,t1,M)+Gdiag(s,x,y,t2,M)),
                  s0+1e-10,upper,xtol=1e-14)

def main():
    print("eta rm rp beta J sig1 sig2 P",e,rm,rp,beta,J,s0,4*s0,450*s0)
    assert abs(e-.9551212297233042)<1e-12
    assert abs(s0-.16490130757743543)<1e-12
    for y in [0,37.5,70,75]:
        print("y, phi, sensitivity",y,phi(y),phi(y)**2/J)
    for k in [.0001,.001,.005,.01]:
        vals=[]
        for x,y in [(500,70),(500,0),(250,70)]:
            v1,v4=root(k,x,y,1000),root(k,x,y,4000)
            assert abs(v1-v4)<1e-9
            vals.append((v1,v4))
        print(k,vals)

if __name__=="__main__":
    main()
