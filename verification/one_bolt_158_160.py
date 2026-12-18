"""Exact algebra and finite observation-set checks. No geometry sampling."""
from fractions import Fraction as Q
from itertools import product
from sympy import symbols, simplify, diff

r, h, p, A, F, v, z, f, L, n, b, t, u = symbols(
    'r h p A F v z f L n b t u', positive=True)
checks = 0


def identity(expr):
    global checks
    assert simplify(expr) == 0, expr
    checks += 1


identity(r**2*h**2/(4*p) - (r*h-p) - (r*h-2*p)**2/(4*p))
identity(((r*h-p)/h**2).subs(h, 2*p/r) - r**2/(4*p))
identity(f**2+A*v**2/f-z*v+f*z**2/(4*A)-f**2-A/f*(v-f*z/(2*A))**2)
identity(diff(f**2+A*v**2/f, f).subs(v**2, 2*f**3/A))
identity((z**2/(8*A)).subs(z, 2*A*v/f).subs(v**2, 2*f**3/A)-f)
inner = F*z**2/(4*A)-F**2
outer = z**4/(64*A**2)
identity((inner-outer).subs(z**2, 8*A*F))
identity((diff(inner-outer,z)/z).subs(z**2, 8*A*F))
identity(L*z**2-outer-16*A**2*L**2+(z**2-32*A**2*L)**2/(64*A**2))
identity((16*A**2*L**2).subs(L,F/(4*A))-F**2)
identity((2*b*u**Q(1,2)-n*u).subs(u,b**2/n**2)-b**2/n)
identity(2*u/(2*b*u**Q(1,2))**2 - 1/(2*b**2))
identity((b**2-b**2/t)/(t-1)-b**2/t)

# Each tuple consists of opening, signed slope, and raw bending deficit.
# This tests the selection algebra on synthetic sets, including exact ties.
def intervals(rows):
    for a, x, q in rows:
        u = a*a
        if any(c*c == u and d > q for c, _, d in rows):
            continue
        low = max([Q(0)] + [(d-q)/(c*c-u) for c, _, d in rows if c*c > u])
        high = min(((q-d)/(u-c*c) for c, _, d in rows if c*c < u), default=None)
        if high is None or low <= high:
            yield a, x, q, low, high


def direct(rows, n):
    best = max(q-n*a*a for a, _, q in rows)
    return best, {(n*a, k*x, n*best) for a, x, q in rows if q-n*a*a == best}


identity(n*(b-n*u) - b**2/(4*u) + (b-2*n*u)**2/(4*u))

# An infinite concave polygon sampled on successive exact segments.
# The peak heights are 1 and the trough heights are 4*r/(1+r)^2.
segments = 0
for ratio in [Q(1,2), Q(1,3), Q(3,4), Q(1,10)]:
    for i in range(1, 26):
        a = ratio**i
        c = a*ratio
        n = 2/(a+c)
        d = 2*a - n*a*a
        assert d == 2*c - n*c*c
        assert n*d == 4*ratio/(1+ratio)**2
        assert (d+n*a*c)**2/(4*a*c) == n*d
        assert n*c < 1 < n*a
        assert (2*a - (1/a)*a*a)/a == 1
        segments += 1
print(segments, "exact supporting segments passed")
cases = ties = 0
for k, m in product(map(Q, [0, Q(1,3), 1, 3]), range(1, 12)):
    rows = [(Q(0), Q(0), Q(0))]
    for i, j in product(range(1, 8), range(-3, 4)):
        rows.append((Q(i, m), Q(j, 3), Q((i*m+j*j) % 13, 5)-k*Q(j*j,9)))
    faces = list(intervals(rows))
    probes = {Q(i, 7) for i in range(1, 20)}
    probes.update(w for row in faces for w in row[3:] if w is not None and w > 0)
    for n in probes:
        d, expected = direct(rows, n)
        got = {(n*a, k*x, n*(q-n*a*a)) for a, x, q, lo, hi in faces
               if n >= lo and (hi is None or n <= hi)}
        assert got == expected
        t = Q(7, 5)
        e, later = direct(rows, t*n)
        secant = n*(d-e)/(t-1)
        assert max(y*y/t**2 for y, _, _ in later) <= secant <= min(y*y for y, _, _ in got)
        cases += 1
        ties += len(got) > 1
assert ties > 0
print(checks, "identities,", cases, "joint cases including", ties, "ties passed")
