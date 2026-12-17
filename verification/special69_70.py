"""Regression checks for Stages 69 and 70, not proofs of continuum regularity."""
from math import hypot, sqrt, tanh
from scipy.integrate import solve_ivp


def width(z, h):
    y = .99
    a, b = sqrt(1-y), sqrt(1+y)
    A, B = tanh(z*a), tanh(z*b)
    R = sqrt(a*A/(b*B))
    h0 = y*(1-R)/(1+R)
    assert .5 < h0 < 1

    def rhs(_, state):
        y, a, b, A, B, R = state
        P = -.25*(1/a**2+1/b**2+z*(1-A*A)/(a*A)+z*(1-B*B)/(b*B))
        dy = 1/((1-R)/(1+R)-2*y*R*P/(1+R)**2)
        da, db = -dy/(2*a), dy/(2*b)
        return dy, da, db, z*(1-A*A)*da, z*(1-B*B)*db, R*P*dy

    sol = solve_ivp(rhs, (h0, h), (y,a,b,A,B,R), method="DOP853",
                    rtol=2e-13, atol=1e-15, max_step=.002)
    assert sol.success
    y, a, b, A, B, R = sol.y[:, -1]
    assert max(abs(a*a+y-1), abs(b*b-y-1), abs(A-tanh(z*a)),
               abs(B-tanh(z*b)), abs(R*R*b*B-a*A)) < 2e-11
    # Independent bisection of the original cleared dispersion equation.
    lo, hi = h, 1.
    for _ in range(60):
        x = (lo+hi)/2
        u, v = sqrt(1-x), sqrt(1+x)
        if v*tanh(z*v)*(x-h)**2 > u*tanh(z*u)*(x+h)**2:
            hi = x
        else:
            lo = x
    return abs(y-(lo+hi)/2)


def scales():
    for j in range(1, 80):
        r = 2.**(-j)
        for L in (1, 3, 10):
            a = (r/L)**2
            assert sum(sqrt(a)*2**k for k in range(j)) <= 1/L+1e-14
            assert sum(a*4**k for k in range(j)) <= 1/(3*L*L)+1e-14
        assert abs(sqrt(r*r/(1+j)**2)/r-1/(1+j)) < 1e-15


def repeated():
    # A degenerate algebraic pencil on (x,y,a), all nonnegative.
    # G=I, Q=-2a(3x+4y)+2a^2. The pinned nullspace is two-dimensional.
    # Compare exact finite eigenpair with the projected reaction and square law.
    for n in (1, 100, 10000, 10**8):
        d = 50/(hypot(n+2,10)+n+2)
        a = d/hypot(5,d)
        x, y = 3*a/d, 4*a/d
        q = -2*a*(3*x+4*y)+2*a*a
        b = -q/(2*a)
        assert abs(n*d-(b*b-(n*a-b)**2)) < 1e-12
        assert abs(x*x+y*y+a*a-1) < 1e-14
    assert abs(n*d-25) < 1e-6 and abs(n*a-5) < 2e-7


if __name__ == "__main__":
    err = max(width(z, 1-nu) for z in (.1,.5,2.,6.) for nu in (.1,.3,.47))
    print("Maximum width root discrepancy over 12 cases:", err)
    assert err < 2e-11
    scales()
    repeated()
    print("Dyadic bounds and repeated pinned eigenvalue checks passed")
