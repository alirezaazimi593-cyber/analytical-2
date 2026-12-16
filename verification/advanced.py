"""Stage 3 floating-point checks. These are not interval certificates."""
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad
from scipy.special import zeta
from scipy.linalg import eigh
from reference import L,b,E,nu,t1,t2,q,h,a,e,rm,rp,beta,J,s0
c=1-nu**2
D1=E*t1**3/(12*c)
D2=E*t2**3/(12*c)
s2=D2/t2*q*q*e**2
cap=(D1+D2)/(t1+t2)*q*q*e**2
den=np.cosh(rm*a)+beta*np.cosh(rp*a)
def phi(y,j=0):
    f=np.cosh if j%2==0 else np.sinh
    return (rm**j*f(rm*y)+beta*rp**j*f(rp*y))/den
def kernel(sigma,x,y,t,N):
    D=E*t**3/(12*c)
    Q=np.arange(1,N+1)*np.pi/L
    eta=np.sqrt(sigma*t/D)/Q
    u=np.sqrt(1-eta+0j); w=np.sqrt(1+eta+0j)
    B=Q*b; z=Q*(y+a)
    r=np.stack([u,w,u,w],axis=1)
    sign=np.array([-1,-1,1,1])
    l=np.exp(-r*np.stack([0*B,0*B,B,B],axis=1))
    rr=np.exp(-r*np.stack([B,B,0*B,0*B],axis=1))
    mom=r*r-nu; shear=sign*r*(r*r-(2-nu))
    AA=np.stack([mom*l,shear*l,mom*rr,shear*rr],axis=1)
    def p(d,j,sg):
        return ((sg*u)**j*np.exp(-u*d)/(2*u)
                -(sg*w)**j*np.exp(-w*d)/(2*w))/(2*eta)
    rhs=-np.stack([p(z,2,1)-nu*p(z,0,1),
                   p(z,3,1)-(2-nu)*p(z,1,1),
                   p(B-z,2,-1)-nu*p(B-z,0,-1),
                   p(B-z,3,-1)-(2-nu)*p(B-z,1,-1)],axis=1)
    co=np.linalg.solve(AA,rhs[...,None])[...,0]
    def values(ynew):
        zz=Q*(ynew+a)
        at=np.exp(-r*np.stack([zz,zz,B-zz,B-zz],axis=1))
        val=p(abs(zz-z),0,1)+np.sum(co*at,axis=1)
        return val.real/(D*Q**3)
    return Q,values
def H(sig,s,t,N):
    Q,f=kernel(sig,*s,t1,N)
    _,g=kernel(sig,*s,t2,N)
    return np.sum(2/L*np.sin(Q*s[0])*np.sin(Q*t[0])*(f(t[1])+g(t[1])))
def hard(s,N):
    return brentq(lambda sig:H(sig,s,s,N),s0+1e-7,cap,xtol=1e-13)
def upper(x0,y0,axis):
    def X(x,j):
        return [np.sin(q*x),q*np.cos(q*x),-q*q*np.sin(q*x)][j]
    def Xh(x,j):
        if axis=='y':return X(x,j)
        f=(x-x0)**2/L**2; f1=2*(x-x0)/L**2; f2=2/L**2
        return [X(x,0)*f,X(x,1)*f+X(x,0)*f1,
                X(x,2)*f+2*X(x,1)*f1+X(x,0)*f2][j]
    def Yh(y,j):
        if axis=='x':return phi(y,j)
        f=(y-y0)**2/b**2; f1=2*(y-y0)/b**2; f2=2/b**2
        return [phi(y,0)*f,phi(y,1)*f+phi(y,0)*f1,
                phi(y,2)*f+2*phi(y,1)*f1+phi(y,0)*f2][j]
    def ix(i,j):return quad(lambda x:Xh(x,i)*Xh(x,j),0,L,epsabs=1e-13)[0]
    def iy(i,j):return quad(lambda y:Yh(y,i)*Yh(y,j),-a,a,epsabs=1e-13)[0]
    Gh=ix(1,1)*iy(0,0)
    Bh=ix(2,2)*iy(0,0)+ix(0,0)*iy(2,2)+2*nu*ix(2,0)*iy(0,2)+2*(1-nu)*ix(1,1)*iy(1,1)
    Gcross=q*q*quad(lambda x:X(x,0)*Xh(x,0),0,L)[0]*quad(lambda y:phi(y)*Yh(y,0),-a,a)[0]
    M11=(t1+t2)*J/t1
    K=np.array([[cap*M11,s0*t1*Gcross],[s0*t1*Gcross,D1*Bh]])
    M=np.array([[M11,t1*Gcross],[t1*Gcross,t1*Gh]])
    ev,vec=eigh(K,M)
    assert vec[0,0]*vec[1,0]>0
    return ev[0]
norm=np.sqrt(J/(t1*q*q))
def e0(s):return np.sin(q*s[0])*phi(s[1])/norm
def S0(sig):
    mu=e**2*q**4
    A1=D1*mu-sig*t1*q*q; A2=D2*mu-sig*t2*q*q
    return A1*A2/(A1+A2)
def hard_test(sig,s,t,N):
    S=S0(sig); ss,tt=e0(s),e0(t)
    r=H(sig,s,s,N)-ss*ss/S
    u=H(sig,s,t,N)-ss*tt/S
    v=H(sig,t,t,N)-tt*tt/S
    gap=tt-ss*u/r; P=v-u*u/r
    assert P>0
    return S+ss*ss/r+min(gap,0)**2/P
def main():
    A=phi(70)**2/J
    ell1=min(D1/t1*4*c*q*q,D1/t1*(c*q*q+2*(1-nu)*(np.pi/b)**2))
    bar=(s0+min(ell1,s2))/2
    M=4/(L*c)*(1/(D1*(1-bar/ell1))+1/(D2*(1-bar/s2)))*((L/np.pi)**2*zeta(2)+(L/np.pi)**3*zeta(3)/b)
    print('safe bound terms',(bar-s0)/A,2*phi(0)/(L*M*phi(70)))
    assert 2*phi(0)/(L*M*phi(70))>.00648
    for s in [(500,0),(500,70),(250,70)]:
        r1=hard(s,1000); r4=hard(s,4000)
        ux=upper(*s,'x'); uy=upper(*s,'y')
        assert s0<r4<min(ux,uy)<cap
        assert abs(r1-r4)<1.1e-8
        print('site, hard bilateral 1000/4000, upper x/y',s,r1,r4,ux,uy)
        Q,f=kernel(r4,*s,t1,4000); _,g=kernel(r4,*s,t2,4000)
        x,y=s
        dx=-np.sum(2/L*Q*np.cos(Q*x)*np.sin(Q*x)*(f(y)+g(y)))
        dy=-np.sum(2/L*np.sin(Q*x)**2*(f(y+.001)+g(y+.001)-f(y-.001)-g(y-.001)))/.002
        print('hard gradient per force',dx,dy)
    for s,t in [((500,70),(500,75)),((250,70),(200,75)),((250,70),(200,70)),((500,0),(500,75))]:
        lo=hard(s,1000)
        val=brentq(lambda sig:hard_test(sig,s,t,1000),lo-1e-7,cap-1e-6,xtol=1e-12)
        assert val>=lo-1e-9
        print('one-node relaxed hard',s,t,val)
    s=(500,70);t=(500,75)
    for k in [.01,.1,1,10,100]:
        sig=brentq(lambda sig:1+k*H(sig,s,s,4000),s0+1e-10,hard(s,4000),xtol=1e-13)
        print('finite k, bilateral stress, gap per force at edge',k,sig,-H(sig,s,t,4000))
        if k==100:assert -H(sig,s,t,4000)<0

def tail_bound(N):
    total=0.
    for D,t in [(D1,t1),(D2,t2)]:
        lam=D/t*c*((N+1)*q)**2
        assert lam>cap
        total+=1/(D*(1-cap/lam))
    return 4/(L*c)*(L/np.pi)**3*(1/(2*N**2)+L/(b*np.pi)/(3*N**3))*total

def truncation_checks():
    N=4000
    T=tail_bound(N)
    print('analytical Green tail bound',T)
    for s in [(500,0),(500,70),(250,70)]:
        sig=hard(s,N)
        lo,hi=sig-1e-6,sig+1e-6
        f0,f1=H(lo,s,s,N),H(hi,s,s,N)
        assert f0<-T and f1>T
        print('hard residual bracket',s,lo,hi,f0,f1)
    s,t=(500,70),(500,75)
    k=36.
    sig=brentq(lambda sig:1+k*H(sig,s,s,N),s0+1e-10,hard(s,N),xtol=1e-13)
    lo,hi=sig-1e-6,sig+1e-6
    f0,f1=1+k*H(lo,s,s,N),1+k*H(hi,s,s,N)
    assert f0<-k*T and f1>k*T
    d1=H(hi,s,s,N)-H(lo,s,s,N)
    d2=H(hi,t,t,N)-H(lo,t,t,N)
    cross=H(lo,s,t,N)
    margin=cross-T-np.sqrt((d1+2*T)*(d2+2*T))
    assert margin>0
    print('k=36 root bracket, residuals, cross, variation inputs, margin',lo,hi,f0,f1,cross,d1,d2,margin)
    # Assertions compare floating-point finite sums with the analytic truncation
    # allowance. They are not directed-rounding verification of those sums.

if __name__=='__main__':
    main()
    truncation_checks()
