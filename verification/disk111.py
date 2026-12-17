"""Outward integer intervals for the ten-pair disk dual. No float dependencies."""
from math import isqrt

S = 10**40


def box(x):
    return x if isinstance(x, I) else I(x*S, x*S)


class I:
    def __init__(self, lo, hi):
        assert isinstance(lo, int) and isinstance(hi, int) and lo <= hi
        self.l, self.h = lo, hi

    def __add__(self, x):
        x = box(x)
        return I(self.l+x.l, self.h+x.h)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.h, -self.l)

    def __sub__(self, x):
        return self + (-x)

    def __rsub__(self, x):
        return (-self) + x

    def __mul__(self, x):
        x = box(x)
        a = [i*j for i in (self.l,self.h) for j in (x.l,x.h)]
        return I(min(a)//S, -(-max(a)//S))

    __rmul__ = __mul__

    def __truediv__(self, x):
        x = box(x)
        assert x.l > 0
        return self * I(S*S//x.h, -(-S*S//x.l))

    def __rtruediv__(self, x):
        return box(x)/self


def sqrt(x):
    assert x.l >= 0
    return I(isqrt(x.l*S), isqrt(x.h*S)+1)


def small_log(x):
    u = (x-1)/(x+1)
    assert 0 <= u.l and 3*u.h <= S+10
    q = u*u
    v = box(0)
    for k in reversed(range(48)):
        v = q*v + box(2)/(2*k+1)
    # 2 u^97 / (97 (1-u^2)) < 10^-40 for exact u <= 1/3
    return u*v + I(0,1)


L2 = small_log(box(2))


def log_endpoint(t):
    assert t > 0
    x, j = I(t,t), 0
    while x.h < S:
        x = 2*x
        j -= 1
    while x.l > 2*S:
        x = x/2
        j += 1
    return small_log(x)+j*L2


def log(x):
    return I(log_endpoint(x.l).l,log_endpoint(x.h).h)


def atan_inv(n):
    v = sum(box((-1)**i)/((2*i+1)*n**(2*i+1)) for i in range(32))
    return v+I(0,1)


pi = 16*atan_inv(5)-4*atan_inv(239)


def equation(t):
    L = log((1+t)/(1-t))
    return 3*(1-t*t)*(1-t*t)*L*L+4*t*(1+t*t)*L-20*t*t


lo, hi = 743*S//1000,744*S//1000
assert equation(I(lo,lo)).h < 0 < equation(I(hi,hi)).l
for _ in range(78):
    mid = (lo+hi)//2
    v = equation(I(mid,mid))
    if v.l > 0:
        hi = mid
    else:
        assert v.h < 0
        lo = mid
r = I(lo,hi)
d = 1/(1-r*r)
B = -4*r/(3*(1-r*r)*(2*r+(1-r*r)*log((1+r)/(1-r))))
m = -3*pi*B/(2*sqrt(d-1))
C = 3*pi/4*(d+2*B)


def U(D,x,y):
    # v = a-i b, b positive. The logarithm has a real multiplier.
    a = sqrt((sqrt((D-x)*(D-x)+y*y)+D-x)/2)
    b = y/(2*a)
    p = sqrt(D)
    L = log(((p+a)*(p+a)+b*b)/((p-a)*(p-a)+b*b))/2
    return (D/4-5*x/8)*a+y*b/8+(x*x+y*y)*3/(16*p)*L


amps = [124,126,131,138,147,162,187,213,408,344]
loads = {}
value = C
budget = m
for j, amp in enumerate(amps,1):
    y = box(2*j)/75
    x = sqrt(1-y*y)
    t = box(amp)/1000
    value += 4*t*((1-B)*U(d,x,y)+B*U(d-1,x-1,y))
    budget -= 2*x*t
    for key, w in [((j,1),t), ((j,-1),t), ((0,1),-2*x*t), ((0,0),-2*(1-x)*t)]:
        loads[key] = loads.get(key,box(0))+w
assert budget.l > 124*S//1000


def coords(key):
    j, sign = key
    y = box(2*j)/75
    return (sqrt(1-y*y),sign*y) if j else (box(sign),box(0))


for i, a in loads.items():
    x,y = coords(i)
    for j,b in loads.items():
        if i == j:
            continue
        X,Y = coords(j)
        z = (x-X)*(x-X)+(y-Y)*(y-Y)
        value += a*b*z*log(z)/(16*pi)
print("Dual bracket in units 10^-12:",value.l//(S//10**12),-(-value.h//(S//10**12)))
assert 788735528674*S//10**12 < value.l <= value.h < 788735528675*S//10**12
