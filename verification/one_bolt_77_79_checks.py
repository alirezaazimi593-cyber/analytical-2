"""Exact scalar identities and numerical illustration, not a continuum plate solve."""
from fractions import Fraction as Q
import sympy as sp
import mpmath as mp


def log_bounds(t, m=100):
    # log((1+t)/(1-t)) = 2 sum t^(2j+1)/(2j+1), 0<t<1
    lo = 2*sum((t**(2*j+1)/Q(2*j+1) for j in range(m)), Q(0))
    hi = lo + 2*t**(2*m+1)/((2*m+1)*(1-t*t))
    return lo, hi


def root_sign(t):
    lo, hi = log_bounds(t)
    def poly(L):
        return 3*(1-t*t)**2*L*L+4*t*(1+t*t)*L-20*t*t
    if poly(lo)>0:
        return 1
    if poly(hi)<0:
        return -1
    return 0


def main():
    t,L=sp.symbols('t L',positive=True)
    d=1/(1-t*t)
    a=sp.Rational(1,4)
    b=(2*d+3)/(8*d)+3*L/(16*t*d*d)
    c=(2*d-5)*t/(8*d)+3*L/(16*d*d)
    e=t**3/4
    p=3*(1-t*t)**2*L*L+4*t*(1+t*t)*L-20*t*t
    assert sp.factor(a*e-b*c+3*(1-t*t)**2*p/(256*t))==0
    assert sp.factor(-a/(b-a)+4*t/(3*(1-t*t)*(2*t+(1-t*t)*L)))==0
    count=2
    tl,th=Q(743,1000),Q(744,1000)
    assert root_sign(tl)==-1 and root_sign(th)==1
    assert log_bounds(tl)[0]>Q(19,10) and log_bounds(th)[1]<2
    Amax=1+4*th/(3*(1-th*th)*(2*tl+(1-th*th)*Q(19,10)))
    assert Amax < 2 < 1/(1-tl*tl)
    count+=3
    for _ in range(32):
        mid=(tl+th)/2
        s=root_sign(mid)
        assert s!=0
        if s<0: tl=mid
        else: th=mid
        count+=1
    # Energy identity for the two symmetric off-ray point probes.
    h=sp.symbols('h',positive=True)
    gamma=lambda x:x*x*sp.log(x)/(8*sp.pi)
    assert sp.simplify(2*gamma(2*h)-8*gamma(h)-h*h*sp.log(2)/sp.pi)==0
    q,m,N=sp.symbols('q m N',positive=True)
    x=q-m*N/4
    assert sp.expand(2*m*x+4*(q-x)**2/N-(2*m*q-m*m*N/4))==0
    count+=2
    # Square-completion in the one-negative-direction comparison.
    n,F,a0,c0=sp.symbols('n F a0 c0',positive=True)
    assert sp.expand(n*a0*a0-2*c0*F*a0-(n*(a0-c0*F/n)**2-c0*c0*F*F/n))==0
    count+=1
    # Exact upper kernel inequality at x=-1 follows by convexity;
    # check analytic expression for the maximizing a at fixed v>=1.
    u=sp.symbols('u',positive=True)
    v=u*u
    D=((1+v)*sp.log(v)/2+1-v)/(u-1)**2+1-sp.log(v)/2
    assert sp.simplify(D-2*(u*sp.log(u)-u+1)/(u-1)**2)==0
    count+=1
    print(count,'exact checks passed (including rational log brackets)')
    print('certified t bracket:',float(tl),float(th))
    mp.mp.dps=60
    tt=mp.findroot(lambda x:3*(1-x*x)**2*(2*mp.atanh(x))**2+4*x*(1+x*x)*2*mp.atanh(x)-20*x*x,(mp.mpf('.743'),mp.mpf('.744')))
    dd=1/(1-tt*tt); B=-4*tt/(3*(1-tt*tt)*(2*tt+(1-tt*tt)*2*mp.atanh(tt))); A=1-B
    Cr=3*mp.pi/4*(dd+2*B)
    mass=-B*3*mp.pi/(2*mp.sqrt(dd-1))
    def cell(d,z):
        v=mp.sqrt(d-z); Qz=3/(8*mp.sqrt(d))*mp.log((mp.sqrt(d)+v)/(mp.sqrt(d)-v))
        Fz=(d/4-5*z/8)*v+z*z*Qz/2
        Fp=z*Qz-3*v/4
        return mp.re(Fz-1j*mp.im(z)*Fp)
    hh=mp.mpf(3)/20
    value=A*cell(dd,1+1j*hh)+B*cell(dd-1,1j*hh)
    qq=max(-value,mp.mpf(0)); NN=hh*hh*mp.log(2)/mp.pi
    xx=max(0,qq-mass*NN/4)
    bound=Cr-2*mass*xx-4*(qq-xx)**2/NN
    theta=mp.mpf(1)/16; cstar=2-mp.e/2
    den=cstar*theta*(1-theta)-2*theta**2*mp.log(1/theta)
    K=8*mp.pi*(1-theta)**2/den
    assert den>0
    print('d, A, B:',*[mp.nstr(x,18) for x in (dd,A,B)])
    print('ray value, atom, gap at off-ray probe:',*[mp.nstr(x,18) for x in (Cr,mass,value)])
    print('full disk upper (approximate evaluation of exact formula):',mp.nstr(bound,18))
    print('universal nearest-contact factor:',mp.nstr(K,18))


if __name__=='__main__':
    main()
