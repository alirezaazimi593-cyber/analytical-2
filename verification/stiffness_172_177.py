"""Symbolic field equations, threshold identities, exact two-row checks."""
import sympy as sp
from fractions import Fraction as Q
from itertools import product

checks = 0


def zero(expr):
    global checks
    assert sp.simplify(expr) == 0, expr
    checks += 1


k, d, K, x, a, b, c, P, r, s, D, L, lam, mu, R = sp.symbols(
    "k d K x a b c P r s D L lam mu R", positive=True)
energy = K*x**2+k*(d-x)**2
opt = d*k/(k+K)
zero(sp.diff(energy,x).subs(x,opt))
zero(energy.subs(x,opt)-d**2*k*K/(k+K))
zero(k*sp.diff(sp.log(k*K/(k+K)),k)-K/(k+K))
zero((k*K/(k+K)).subs(k,K*r/(1-r))-r*K)
zero(a*x**2+b*(d-c*x)**2 - (
    (a+b*c**2)*(x-b*c*d/(a+b*c**2))**2+a*b*d**2/(a+b*c**2)))
ray = a*x**2+k*(1+x**2-2*c*x)
zero(ray.subs(x,k*c/(a+k))-k+k**2*c**2/(a+k))
threshold = (1-c**2)*k**2+(a-P)*k-P*a
zero((k-k**2*c**2/(a+k)-P)*(a+k)-threshold)
zero(threshold.subs(c,1).subs(k,P*a/(a-P)))
zero(threshold.subs(k,(P-a+sp.sqrt((a-P)**2+4*(1-c**2)*P*a))/(2*(1-c**2))))

# Annular normal problem, lengths scaled by the outer radius.
B = 2*D*s**2*L/(1-s**2)
C = -(B+D)/2
h = -C+B*sp.log(r)+C*r**2+D*r**2*sp.log(r)
lap = lambda u: sp.diff(u,r,2)+sp.diff(u,r)/r
at_inner = lambda u: u.subs(r,s).subs(sp.log(s),-L)
zero(lap(lap(h)))
zero(h.subs(r,1))
zero(sp.diff(h,r).subs(r,1))
zero(at_inner(sp.diff(h,r)))
zero(at_inner(h)-D*((1-s**2)/2-2*s**2*L**2/(1-s**2)))
zero(2*sp.pi*r*sp.diff(lap(h),r)-8*sp.pi*D)
# Independent radial energy integral and clamped-boundary flux.
primitive = sp.integrate(sp.expand(r*sp.expand(lap(h))**2),r)
zero(primitive.subs(r,1)-at_inner(primitive)-4*D*at_inner(h))
normal_ratio = (1-s**2)/((1-s**2)**2-4*s**2*L**2)
zero(sp.limit(L**3*normal_ratio.subs(s,sp.exp(-L)),L,0)-sp.Rational(3,2))

# Annular plane-stress equations, harmonic basis and resultant.
beta = (lam+mu)/(lam+3*mu)
c0 = (4*mu+2*(lam+mu))/(2*mu+3*(lam+mu))
zero(1/c0-sp.Rational(1,2)-beta)
for f,g,force in [(1+0*r,0*r,0), (sp.log(r),-beta,2*(1+beta)*mu),
                  (1/r**2,-2/r**2,0), (r**2,-c0*r**2,0)]:
    H = sp.diff(f+g,r)+g/r
    zero(mu*(lap(f)+2*g/r**2)+(lam+mu)*H/r)
    zero(mu*(lap(g)-4*g/r**2)+(lam+mu)*(sp.diff(H,r)-H/r))
    zero(r*(mu*(3*sp.diff(f,r)+2*sp.diff(g,r)+g/r)+lam*H)-force)

B = sp.symbols('B', real=True)
D = -beta*B/(c0*(1+s**2))
C = c0*s**2*D/2
f = -C-D+B*sp.log(r)+C/r**2+D*r**2
g = -beta*B-2*C/r**2-c0*D*r**2
zero(f.subs(r,1))
zero(g.subs(r,1))
zero(at_inner(g))
zero(at_inner(f)-B*(-L+beta**2*(1-s**2)/(1+s**2)))

# Harmonic shear and budget allocation.
k1,k2,s1,s2,z,c1,c2 = sp.symbols("k1 k2 s1 s2 z c1 c2",positive=True)
work = k1*(s1+z)**2+k2*(s2+z)**2
zero(work.subs(z,-(k1*s1+k2*s2)/(k1+k2))-(s1-s2)**2/(1/k1+1/k2))
k1opt = (sp.sqrt(c1)+sp.sqrt(c2))/(sp.sqrt(c1)*d)
k2opt = (sp.sqrt(c1)+sp.sqrt(c2))/(sp.sqrt(c2)*d)
zero(1/k1opt+1/k2opt-d)
zero(c1*k1opt+c2*k2opt-(sp.sqrt(c1)+sp.sqrt(c2))**2/d)
zero(sp.expand_trig(sp.sin(x+d)+sp.sin(x-d))-2*sp.sin(x)*sp.cos(d))
zero((1/(1+2/k)).subs(k,38)-sp.Rational(95,100))

# Static-vs-buckling tolerance conversion and coupled weak-pair difference.
H, deficit, stiffness, short = sp.symbols("H deficit stiffness short", positive=True)
zero((stiffness/(K*(1-short)/short)).subs(short,deficit/H)
     -stiffness*deficit/(H*K*(1-deficit/H)))
zero(K/(K+K*(1-short)/short)-short)
zero(sp.limit((a/(H*sp.sqrt(stiffness)))/
              sp.sqrt(K/(K+stiffness)),stiffness,sp.oo)-a/(H*sp.sqrt(K)))
zero(sp.limit((a/(H*short))**2/(K*(1-short)/short)*short,short,0)
     -a**2/(H**2*K))
zero(sp.limit((a/(H*short))/(K*(1-short)/short),short,0)-a/(H*K))
zero((k1+k2)*((k1*s1**2+k2*s2**2)-(k1*s1+k2*s2)**2/(k1+k2))
     -k1*k2*(s1-s2)**2)

# Algebraic thresholds compared against exact ray minimization.
rays = 0
for A,P,k,c in product(range(1,8),range(1,8),range(1,10),
                        [Q(0),Q(1,4),Q(3,5),Q(4,5),Q(1)]):
    ray_min = k-k*k*c*c/(A+k)
    assert (ray_min >= P) == ((1-c*c)*k*k+(A-P)*k-P*A >= 0)
    rays += 1

# Finite groups of active modes including zero readings and ties.
cases = 0
for base,price,offset in product(range(1,10),range(1,10),range(1,9)):
    fields = [(Q(base),Q(price)),(Q(base+1),Q(1,price)),(Q(base+offset),Q(0))]
    hard = min(A for A,b in fields if not b)
    for target in (Q(base),Q(base)+Q(offset,2),hard):
        req = max(max(0,target-A)/b for A,b in fields if b)
        assert min(A+req*b for A,b in fields) >= target
        if req:
            assert min(A+Q(999,1000)*req*b for A,b in fields) < target
        cases += 1
print(checks,"symbolic checks,",rays,"mixed ray tests,",cases,"target tests passed")
