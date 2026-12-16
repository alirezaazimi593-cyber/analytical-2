"""Stage 8 algebra and reference bounds; not directed-rounding certificates."""
import math
import numpy as np
from numpy.polynomial import Polynomial as Poly
from scipy.integrate import quad
from scipy.optimize import brentq
from advanced import L,b,t1,t2,q,a,D1,nu,s0,cap,phi

rho=t2/t1
I0=quad(lambda y:phi(y)**2,-a,a)[0]
I1=quad(lambda y:phi(y,1)**2,-a,a)[0]
I2=quad(lambda y:phi(y,2)**2,-a,a)[0]
I02=quad(lambda y:phi(y)*phi(y,2),-a,a)[0]

def tau(m):
    return D1/t1*((m*q)**4*I0+I2+2*(m*q)**2*((1-nu)*I1-nu*I02))/((m*q)**2*I0)

def S(m,sig):
    A=tau(m)-sig
    B=rho*(rho*rho*tau(m)-sig)
    return m*m*A*B/(A+B)

def coeff(c):
    z=c*c
    return np.array([7/32+5*z/8-z*z/4,c*(-3/4+z/2),13/64-3*z/8,c/8,-1/64])

def quartic(sig):
    z=Poly([0,1])
    return (S(1,sig)*(7/32+5*z/8-z*z/4)**2
            +S(2,sig)*z*(-3/4+z/2)**2
            +S(3,sig)*(13/64-3*z/8)**2+S(4,sig)*z/64+S(5,sig)/4096)

def bernstein(p):
    n=p.degree()
    return np.array([sum(p.coef[j]*math.comb(i,j)/math.comb(n,j)
                         for j in range(i+1)) for i in range(n+1)])

def main():
    assert abs(tau(1)-s0)<1e-12
    for T in [.5,2,5,20]:
        for n in [1,2,3,4,5]:
            numeric=quad(lambda u:u*np.exp(-2*u)*(T+u)**n,0,np.inf,epsabs=1e-9)[0]
            exact=sum(math.comb(n,j)*T**(n-j)*math.factorial(j+1)/2**(j+2)
                      for j in range(n+1))
            assert np.isclose(numeric,exact,rtol=1e-10)
    rng=np.random.default_rng(20261216)
    for _ in range(100):
        c=rng.uniform(-1,1);x=rng.uniform(0,np.pi);aa=coeff(c)
        exact=np.sin(x)*(np.cos(x)-c)**2*(1-(np.cos(x)-c)**2/4)
        assert exact>=-1e-15 and abs(aa@np.sin(np.arange(1,6)*x)-exact)<1e-13
        sig=rng.uniform(.2,.49)
        assert np.isclose(quartic(sig)(c*c),sum(S(m,sig)*aa[m-1]**2 for m in range(1,6)),atol=1e-11)
    print('20 radial integral and 100 expansion/quartic identities passed')
    p=quartic(.489740)
    roots=p.roots()
    zz=[r.real for r in roots if abs(r.imag)<1e-10 and 0<r.real<1]
    assert len(zz)==1
    x=L*np.arccos(np.sqrt(zz[0]))/np.pi
    print('quartic',p.coef,'roots',roots,'candidate x interval',x,L-x)
    b1=bernstein(p(Poly([.0176,1-.0176])))
    b2=bernstein(quartic(.490285))
    assert np.max(b1)<0 and np.max(b2)<0
    print('Bernstein exclusion and global upper coefficients',b1,b2)
    for x in [5,250,400,450,455,458,460,500]:
        z=np.cos(q*x)**2
        U=brentq(lambda sig:quartic(sig)(z),s0+1e-8,cap-1e-8)
        print('site/upper trial',x,U)
    print('relative bracket width percent',(.490285-.489740)/.489740*100)

if __name__=='__main__':
    main()
