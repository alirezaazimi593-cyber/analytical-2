"""Stage 5 checks of explicit leading laws and two-carrier upper bound.
No continuum contact solve or interval-rounding certification is performed.
"""
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad

L,b,t,E,nu=1000.,150.,1.,200000.,.3
q=np.pi/L; a=b/2; h=1-nu
eta=brentq(lambda e:(e-h)**2*np.sqrt(1+e)*np.tanh(q*a*np.sqrt(1+e))-(e+h)**2*np.sqrt(1-e)*np.tanh(q*a*np.sqrt(1-e)),np.sqrt(1-nu**2),1,xtol=1e-15)
rm=q*np.sqrt(1-eta); rp=q*np.sqrt(1+eta)
beta=(eta-h)/(eta+h)*np.cosh(rm*a)/np.cosh(rp*a)
def phi(y):
    return (np.cosh(rm*y)+beta*np.cosh(rp*y))/(np.cosh(rm*a)+beta*np.cosh(rp*a))
J=t*q*q*L/2*quad(lambda y:phi(y)**2,-a,a)[0]
sig0=E*t*t*q*q*eta**2/(12*(1-nu**2))
bar=quad(phi,68,72)[0]/4
A=phi(70)**2/J
B0=(t*q/2*np.sinc(q*2/np.pi)*bar)**2/J
umin=np.sin(q*5)**2

def opt_u(a,b,d,umin):
    # d is half the leading free-stress splitting; a,b are single-plate work coefficients.
    return np.clip((b-(b-a)*d/(2*np.sqrt(a*b)))/(a+b),umin,1.)

def gain(u,a,b,d):
    return d+a*u+b*(1-u)-np.hypot(d,b*(1-u)-a*u)

def bound_u(A,B,P,Q,c,umin):
    return np.clip((B+Q-P+(A-B)*abs(c)/np.sqrt(A*B))/(A+B),umin,1.)

def bound(u,A,B,P,Q,c):
    aa=P+A*u; bb=Q+B*(1-u)
    return (aa+bb)/2-np.hypot((aa-bb)/2,c)

def main():
    print('eta, sigma0, J, Phi, avgPhi, A, B0, Rtr',eta,sig0,J,phi(70),bar,A,B0,A/B0)
    print('b/a, d/a, x*/L, gain/a')
    for ratio in [.01,.1,1.,10.,100.]:
        for d in [0.,1.,5.]:
            u=opt_u(1.,ratio,d,umin)
            print(ratio,d,np.arcsin(np.sqrt(u))/np.pi,gain(u,1.,ratio,d))
    rng=np.random.default_rng(20261216)
    grid=np.linspace(umin,1.,10001)
    for _ in range(300):
        aa,bb=10**rng.uniform(-3,3,2); d=10**rng.uniform(-3,3)
        u=opt_u(aa,bb,d,umin)
        assert gain(u,aa,bb,d)>=np.max(gain(grid,aa,bb,d))-1e-10*max(aa,bb,d,1)
        mat=np.array([[aa*u+bb*(1-u),bb*(1-u)-aa*u],[bb*(1-u)-aa*u,2*d+aa*u+bb*(1-u)]])
        assert np.isclose(np.linalg.eigvalsh(mat)[0],gain(u,aa,bb,d),atol=1e-10)
        # A finite two-carrier trial: normalized normal and shear directions are orthogonal.
        rho=1+10**rng.uniform(-3,1); s1=sig0; s2=s1*rho*rho
        P=(rho*s1+s2)/(1+rho); Q=(s1+rho*s2)/(1+rho); c=np.sqrt(rho)*(s1-s2)/(1+rho)
        u=bound_u(aa,bb,P,Q,c,umin)
        assert bound(u,aa,bb,P,Q,c)>=np.max(bound(grid,aa,bb,P,Q,c))-1e-10*max(aa,bb,Q,1)
    print('300 randomized matrix identities and dense-grid maximization comparisons passed.')
    print('Physical ratio 1: equal-thickness leading x/L',np.arcsin(np.sqrt(opt_u(A,B0,0,umin)))/np.pi)

if __name__=='__main__':main()
