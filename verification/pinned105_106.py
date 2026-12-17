"""Algebra and exact sample reconstruction checks for Stages 105 and 106."""
import sympy as s
import mpmath as mp

n, q, a, t, F, cross, rem = s.symbols("n q a t F cross rem")
N = n*a
delta_bound = 2*t*F*a-rem-2*a*cross-a*a*q-n*a*a
assert s.expand(n*delta_bound+N*N+n*rem-2*N*(t*F-cross-a*q/2)) == 0
assert s.Matrix([[0,1],[1,q+n]]).det() == -1
for d in (-2,0,2):
    Q = s.diag(-1,1,d) if d else s.Matrix([[-1,0,0],[0,0,1],[0,1,1]])
    assert Q[:2,:2].det() <= 0
    assert (Q.inv()[2,2] <= 0) == (d <= 0)


def recover(z, y, h, amplitude):
    a, b = z*mp.sqrt(1-y), z*mp.sqrt(1+y)
    beta = (y-h)/(y+h)*mp.cosh(a)/mp.cosh(b)
    data = [amplitude*(mp.cosh(a*(2*j-7)/8)+beta*mp.cosh(b*(2*j-7)/8))
            for j in range(8)]
    M = mp.matrix([[data[i+j] for j in range(4)] for i in range(4)])
    d = mp.lu_solve(M, -mp.matrix(data[4:]))
    T = (-d[3]+mp.sqrt(d[3]**2-4*(d[2]-2)))/2
    B = (T+mp.sqrt(T*T-4))/2
    return abs(16*(mp.log(B)/z)**2-1-y)


mp.mp.dps = 90
errors = []
for z in map(mp.mpf, ("0.1","0.5","2","6")):
    for h in map(mp.mpf, ("0.55","0.7","0.9")):
        lo, hi = h, mp.mpf(1)
        for _ in range(300):
            y = (lo+hi)/2
            a, b = z*mp.sqrt(1-y), z*mp.sqrt(1+y)
            if b*mp.tanh(b)*(y-h)**2 > a*mp.tanh(a)*(y+h)**2:
                hi = y
            else:
                lo = y
        for amplitude in (-3, 2):
            errors.append(recover(z,y,h,amplitude))
print("Pinned comparison identities passed. Sample tests:", len(errors),
      "maximum root error:", mp.nstr(max(errors), 6))
assert max(errors) < mp.mpf("1e-60")
