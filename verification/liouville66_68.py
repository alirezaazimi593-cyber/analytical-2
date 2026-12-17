"""Checks for Stages 66–68. SymPy and mpmath. These test identities, not nonexistence."""
from itertools import product
import sympy as sp
import mpmath as mp


def algebra():
    y,h = sp.symbols("y h", positive=True)
    M = sp.sqrt((1-y)/(1+y))*((y+h)/(y-h))**2
    assert sp.simplify(sp.diff(M,y)/M + 1/(1-y**2)+4*h/(y**2-h**2)) == 0
    m, dm, du, dv, A = sp.symbols("m dm du dv A")
    derivative = dm*A+m*du*(1-A**2)-dv*(1-(m*A)**2)
    assert sp.expand(derivative-((m**2*dv-m*du)*A**2+dm*A+m*du-dv)) == 0
    c,d,b,e = sp.symbols("c d b e")
    # Gram identity: isotropic c orthogonal to b implies collinearity.
    assert sp.expand((c**2+d**2)*(b**2+e**2)-(c*b+d*e)**2-(c*e-d*b)**2)==0
    t, a2, a4 = sp.symbols("t a2 a4")
    J = lambda x: 1+a2*x**2/6+a4*x**4/120
    assert sp.expand(10*(J(2*t)-4*J(t)+3)-a4*t**4)==0
    assert sp.limit(6*(J(t)-1)/t**2,t,0)==a2
    p,D = sp.symbols("p D",positive=True)
    q = 2*p/(p+1)
    # Cap optimum at r=(pD)^1/2 for n=1.
    assert sp.simplify(q*(p+1)*D-2*p*D)==0
    assert sp.simplify((p+1)*D-p*D-D)==0
    print("Dispersion, isotropic-vector, patch and cap identities passed")


def physical_width():
    mp.mp.dps = 85
    count = 0
    # q=1; z=half width. Use an interior transverse center in each case.
    for nu0,z0 in product(('0.08','0.30','0.47'),('0.22','1.1','3.5','8')):
        h,z = 1-mp.mpf(nu0),mp.mpf(z0)
        def M(y):
            return mp.sqrt((1-y)/(1+y))*((y+h)/(y-h))**2
        def eq(y,z):
            return M(y)*mp.tanh(z*mp.sqrt(1-y))-mp.tanh(z*mp.sqrt(1+y))
        lo,hi = h+(1-h)*mp.mpf('1e-20'), 1-mp.mpf('1e-65')
        assert eq(lo,z)>0 and eq(hi,z)<0
        for _ in range(260):
            mid = (lo+hi)/2
            if eq(mid,z)>0:
                lo=mid
            else:
                hi=mid
        y = (lo+hi)/2
        a,b = mp.sqrt(1-y),mp.sqrt(1+y)
        u,v = z*a,z*b
        A = mp.tanh(u)
        dy = -mp.diff(lambda zz:eq(y,zz),z)/mp.diff(lambda yy:eq(yy,z),y)
        du,dv = a-z*dy/(2*a), b+z*dy/(2*b)
        m,dm = M(y),mp.diff(M,y)*dy
        assert abs((m*m*dv-m*du)*A**2+dm*A+m*du-dv) < mp.mpf('1e-57')
        assert abs((1+A)/(1-A)*mp.exp(-2*u)-1)<mp.mpf('1e-65')
        assert abs((1+m*A)/(1-m*A)*mp.exp(-2*v)-1)<mp.mpf('1e-53')
        beta=(y-h)/(y+h)*mp.cosh(u)/mp.cosh(v)
        x=z/3
        U,V=mp.cosh(a*x),beta*mp.cosh(b*x)
        def avg(w):
            return (U*mp.sinh(a*w)/(a*w)+V*mp.sinh(b*w)/(b*w))/(U+V)
        w=mp.mpf('1e-10')
        # Set the prefactor to one in the limiting optimizer formula.
        def recover(r):
            theta=mp.atan(avg(r))
            frac=mp.sin(theta)**2
            return mp.sqrt(frac/(1-frac))
        j1,j2=recover(w),recover(2*w)
        # Weak fixed-contrast limit with both physical force rows nonzero.
        # Evaluate the patch mean by the difference of primitives rather
        # than the sinhc expression used in avg().
        sx, hx, n0, s0, t1 = mp.mpf('0.7'), mp.mpf('0.2'), 3, 5, 2
        primitive = lambda yy: mp.sinh(a*yy)/a + beta*mp.sinh(b*yy)/b
        for radius in (w,2*w):
            phi = U+V
            mean = (primitive(x+radius)-primitive(x-radius))/(2*radius)
            ns = n0*mp.sin(sx)*phi
            xs = s0*t1*(mp.sin(sx+hx)-mp.sin(sx-hx))*mean/(4*hx)
            pref = 2*n0*mp.tan(sx)/(s0*t1*mp.sinc(hx))
            assert ns>0 and xs>0
            assert abs(pref*xs/ns-recover(radius))<mp.mpf('1e-60')
        a2=6*(j1-1)/w**2
        a4=10*(j2-4*j1+3)/w**4
        assert abs(1-2*a2+a4-y*y)<mp.mpf('1e-18')
        count+=1
    print(count,"free-width roots and two-footprint recoveries passed")


def degenerate():
    # Abstract G=|x|^2+a^2 with a>=0. Every unit x is hard critical.
    # Work correction Q=-2 a f.x + b a^2; use exact scalar roots.
    mp.mp.dps=55
    count=0
    for d,b in product((2,3,7),(-1,0,4)):
        norm=mp.sqrt(sum(i*i for i in range(1,d+1)))
        for n in (10,100,10**5,10**12):
            delta=2*norm**2/(mp.sqrt((n+b)**2+4*norm**2)+n+b)
            assert abs(delta*(n+b+delta)-norm**2)<mp.mpf('1e-48')
            assert abs(n*delta-norm**2)<=norm**2*(abs(b)+delta)/(n+b+delta)+mp.mpf('1e-46')
            r=mp.mpf(1)/n
            gain=2*norm*r*mp.sqrt(1-r*r)-b*r*r
            # At such r the unconstrained radial gain is increasing up to r.
            assert norm*(1-2*r*r)/mp.sqrt(1-r*r)>b*r
            assert abs(gain/(2*r)-norm)<=norm*r*r+abs(b)*r/2
            count+=1
    print(count,"synthetic degenerate cap/penalty checks passed")


if __name__=="__main__":
    algebra()
    physical_width()
    degenerate()
