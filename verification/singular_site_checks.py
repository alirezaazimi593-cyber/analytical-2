"""Stage 9 analytic identity and reference design diagnostics, not interval certification."""
import numpy as np
import sympy as sp
from math import comb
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

def local_checks():
    th=sp.symbols('th',real=True); beta=sp.Rational(3,2)
    f=sp.sin(th/2)**3
    ell=sp.simplify(beta**2*f+sp.diff(f,th,2))
    xx=sp.simplify(beta*f*sp.cos(th)-sp.diff(f,th)*sp.sin(th))
    assert sp.simplify(ell-3*sp.sin(th/2)/2)==0
    assert sp.simplify(xx+3*f/2)==0
    assert sp.integrate(sp.trigsimp(2*ell*xx-ell**2*sp.cos(th)),(th,0,2*sp.pi))==-9*sp.pi/4
    print('configurational angular integral = -9*pi/4')
    print('radial lower cell coefficient',48/7*(3/(28*np.pi))**(1/3))

def site_checks():
    c,u,X=sp.symbols('c u X')
    weights=[1000,336,1051,0,0,2850,0,0,654]
    B=sum(sp.Rational(w,1000)*comb(8,i)*u**i*(1-u)**(8-i) for i,w in enumerate(weights))
    f=sp.Poly(sp.expand(X**2*B.subs(u,X**2/4)),X)
    A=[0]*19
    for (j,),v in f.terms():
        for k in range(j+1):
            for l in range(k//2+1):
                m=k+1-2*l
                A[m-1]+=v*comb(j,k)*(-c)**(j-k)*sp.Rational(comb(k,l)-(comb(k,l-1) if l else 0),2**k)
    A=[sp.Poly(sp.expand(v),c) for v in A]
    squares=[]
    for v in A:
        d=v*v
        assert all(k[0]%2==0 for k,val in d.terms() if val)
        squares.append(Poly([float(d.nth(2*i)) for i in range(d.degree()//2+1)]))
    def p(sig):
        return sum((S(m,sig)*v for m,v in enumerate(squares,1)),Poly([0]))
    def bern(p,lo,hi):
        pp=p(Poly([lo,hi-lo]));n=pp.degree()
        return np.array([sum(pp.coef[j]*comb(i,j)/comb(n,j) for j in range(i+1)) for i in range(n+1)])
    root=brentq(lambda sig:p(sig)(0),.48974,.490285,xtol=1e-14)
    zz=brentq(p(.48974),0,.0176,xtol=1e-14)
    print('center trial root, z root, x root',root,zz,L*np.arccos(np.sqrt(zz))/np.pi)
    for sig,lo,hi in [(.48974,.012,.0176),(.490104,0,.0176)]:
        v=bern(p(sig),lo,hi)
        assert max(v)<0
        print('target, interval, Bernstein max/min',sig,lo,hi,max(v),min(v))
    print('conservative x interval',L*np.arccos(np.sqrt(.012))/np.pi,L-L*np.arccos(np.sqrt(.012))/np.pi)
    rng=np.random.default_rng(91)
    af=[sp.lambdify(c,v.as_expr(),'numpy') for v in A];bf=sp.lambdify(u,B,'numpy')
    for _ in range(100):
        cc=rng.uniform(-1,1);theta=rng.uniform(0,np.pi);d=np.cos(theta)-cc
        v=np.array([fun(cc) for fun in af])
        assert abs(v@np.sin(np.arange(1,20)*theta)-np.sin(theta)*d*d*bf(d*d/4))<1e-10
        assert abs(p(.48974)(cc*cc)-np.sum(S(np.arange(1,20),.48974)*v*v))<1e-8
    print('100 expansion and energy checks passed')

if __name__=='__main__':
    local_checks()
    site_checks()
