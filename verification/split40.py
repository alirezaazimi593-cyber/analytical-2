"""Stage 40. Rational sufficient checks. No external dependencies."""
from fractions import Fraction as F
from itertools import product


def release(t, H, P, p, lam_lower, gamma_lower, zeta_lower, C_upper, n, K):
    """Supply positive certified bounds in consistent units. Use exact rationals."""
    t,H,P,p,l,g,z,C,n,K = map(F, (t,H,P,p,lam_lower,gamma_lower,zeta_lower,C_upper,n,K))
    if min(t,H,P,p,l,g,z,C) <= 0 or min(n,K) < 0:
        raise ValueError("invalid input")
    u = n*P**2/t + K*t*H**2*P**2/4
    a0 = K*t*H*P*(1+2*u/l)/2
    a1 = K*n*H*(2*P**2/l+C/(2*z))
    b0, b1 = C*H*a0/(2*z), 2*C*n/t+C*H*a1/(2*z)
    return (u < g and b1 < 1 and b0+P*b1 < p*(1-b1)), (u,b0,b1)


def reference():
    L,b,t,E,nu = map(F,(1000,150,1,200000,'0.3'))
    qlo, qhi = 3/L, F(22,7)/L
    c = 1-nu**2
    D = E*t**3/(12*c)
    lo, hi = D*c*qlo**2/t, D*qhi**2/t
    nxt = D/t*min(4*c*qlo**2, c*qlo**2+2*(1-nu)*(F(3)/b)**2)
    gamma = (nxt-hi)/4
    zeta = 3*(1-hi/nxt)/4
    C = 8*t*max(1,1/(qlo*b))/(L*D*c*zeta*qlo**3)
    # cosh(x) <= 1/(1-x^2/2) for x^2<2.
    assert (qhi*b/2)**2 < 1
    ratio = 1/(1-(qhi*b/2)**2)
    P,p = F(2), F(4,5)
    assert P**2 >= ratio**2*2/(L*b*qlo**2)
    assert p**2 <= 2/(ratio**2*L*b*qhi**2)
    ok, (u,b0,b1) = release(t,F(1,2),P,p,lo,gamma,zeta,C,F(1,1000),F(1,100))
    assert ok
    # (1+sqrt(1+2*gamma/lam))*u < gamma using monotonicity in gamma.
    assert gamma > u and (gamma-u)**2 > (1+2*gamma/lo)*u*u
    print("reference u, B0, B1, relative gap bound:",
          *(float(x) for x in (u,b0,b1,(b0+P*b1)/(1-b1))))


def checks():
    for r, mu, z in product(map(F, (1,'1.00001','1.5',3,10000)), (2,4,7), (0,F(1,2),1)):
        ratio = (r*r-1)*mu/(r*r*mu-z)
        assert 0 <= ratio <= (1-1/r**2)/(1-F(z,mu))
        assert (1+r)/r**2 <= 2
    for x,y in product(range(-10,11), repeat=2):
        m1,m2 = x+y,x*x+y*y
        assert 2*m2-m1*m1 == (x-y)**2
    for a,b,d in product((1,4,9), (1,4,9), (1,2,5)):
        from math import isqrt
        v = (b-F((b-a)*d,2*isqrt(a*b)))/(a+b)
        w = b-(a+b)*v
        assert (a+b)**2*w*w == (b-a)**2*(d*d+w*w)
        assert w*(b-a) >= 0
    print("45 resolvent, 441 two-root and 27 phase checks passed")


if __name__ == "__main__":
    checks()
    reference()
