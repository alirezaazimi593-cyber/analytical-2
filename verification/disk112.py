"""Exact secondary consequences of the primal-dual gap; run next to disk110.py."""
from fractions import Fraction as F
from math import comb
from disk110 import rows, scale, transform, halves

delta = F(788735528675-782994211125,10**12)
assert delta < F(76,1000)**2
assert delta/(2*F(124,1000)) < F(24,1000)
a = F(sum(rows[0]),scale)
b = sum((1-F(j,2))*c for j,c in enumerate(rows[0],1))/scale
assert (a,b)==(F(5309328,10**8),F(6751452,10**8))
assert sum(map(sum,rows)) == 61316
assert F(16,3)-8*F(314159,100000)*(b-2*a)>F(63052,10000)
assert F(16,3)-8*F(314160,100000)*(b-2*a)<F(63054,10000)
assert 16*F(22,7)*delta < F(538,1000)**2
p = [0]*17
p[3] = scale
prev, cur = [0],[1]
for row in rows:
    for i,c in enumerate(cur):
        p[i] += sum(row)*c
    nxt = [0]*(len(cur)+2)
    for i,c in enumerate(cur):
        nxt[i] += 2*c
        nxt[i+2] -= 4*c
    for i,c in enumerate(prev):
        nxt[i] -= c
    prev,cur = cur,([1,0,-2] if len(cur)==1 else nxt)


def check(l, y):
    # Power coefficients at s = l + (1-l)t.
    v = [sum(p[j]*comb(j,i)*l**(j-i)*(1-l)**i for j in range(i,17))
         for i in range(17)]
    v[0] -= scale*y
    def certify(row, k):
        if min(row)>0:
            return
        assert k>0
        for child in halves([row]):
            certify([a[0] for a in child], k-1)
    factor = l.denominator**16*y.denominator
    assert all((c*factor).denominator == 1 for c in v)
    certify(transform([int(c*factor) for c in v]), 10)


check(F(28,100), F(13,1000))
check(F(32,100), F(22,1000))
check(F(7,10), F(3,10))
# Bounds using pi > 3.14, e > 2.7, log 2 < 0.7 and log 1.28 < 0.25.
pi, e = F(314,100), F(27,10)
assert F(128,100)**2*F(1,4)/(16*pi)+2/(16*pi*e)<F(155,1000)**2
assert 4*F(7,10)/(16*pi)+2/(16*pi*e)<F(27,100)**2
assert 10*F(7,10)/(8*pi)<F(54,100)**2
for norm,lower in [(155,13),(270,22)]:
    assert F(76,1000)*norm/1000+F(61316,10**8)<F(lower,1000)
assert F(76,1000)*F(54,100)+F(24,1000)<F(3,10)
# Square the stress-matching factor, using the pi enclosure from disk110.
pi_lo = F(314159265358979323846,10**20)
pi_hi = pi_lo+F(1,10**20)
def match2(pi,C):
    return F(27,8)*pi**3/C**2

low, high = F(129697,10000), F(130649,10000)
assert low**2 < match2(pi_lo,F(788735528675,10**12))
assert match2(pi_hi,F(782994211125,10**12)) < high**2
assert max(abs(1-13/low),abs(1-13/high)) < F(1,200)
assert 1-2*F(7,25)**2 == F(527,625)
print("Certified force enclosure, circle sector and stress-matching radius passed")
