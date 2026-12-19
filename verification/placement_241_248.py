"""Exact supporting identities for 241-248, without discretizing a plate."""
from fractions import Fraction as F
from itertools import combinations, product
import sympy as sp


def zero(expr):
    assert sp.cancel(expr) == 0, expr


# 241. A triangular observation transport. Row maps differ at the two sites.
l0, l1, a0, a1, w, u, z, k = sp.symbols("l0 l1 a0 a1 w u z k")
new_u = u+(l0*w+a0*u-l1*w-a1*u)/a1
zero(l1*w+a1*new_u-l0*w-a0*u)
zero(k*(l1*w+a1*new_u)**2-k*(l0*w+a0*u)**2)
# 242. The closest point query and lexicographic recursion on disconnected ties.
points = [(4,0,9), (4,3,2), (4,0,7), (3,0,0)]
def choose(query, penalty):
    return min(penalty*(4-r)+sum((a-b)**2 for a,b in zip((x,y),query))
               for r,x,y in points)
assert choose((0,0),100) == 13
first = min(100*(4-r)+x for r,x,y in points)
second = min(100*((4-r)+(x-first)**2)+y for r,x,y in points)
assert (first,second)==(0,7)
# 243. Fixed-normal strip covering. Compare greedy against every set of cuts.
def greedy(xs, width):
    used = 0
    while xs:
        used += 1
        xs = tuple(x for x in xs if x > xs[0]+width)
    return used


def exhaustive(xs, width):
    for j in range(len(xs)):
        for cuts in combinations(range(1,len(xs)),j):
            ends = (0,)+cuts+(len(xs),)
            if all(xs[b-1]-xs[a] <= width for a,b in zip(ends,ends[1:])):
                return j+1
    raise AssertionError


count = 0
for n in range(1,8):
    for xs in combinations(range(9),n):
        for width in range(6):
            assert greedy(xs,width)==exhaustive(xs,width)
            count += 1
# 244. Cancellation of the first-order field variation in the material formula.
b, t, delta, g, db, c = sp.symbols("b t delta g db c")
zero(2*(delta*g-t*b)-2*delta*g+t*(db+2*b)-t*db)
# 245. The exact variance of two transverse readings and the row exclusion.
zero(u**2+z**2-(u+z)**2/2-(u-z)**2/2)
for i,j,h in combinations(range(1,22),3):
    s0,s1,s2 = F(i,21),F(j,21),F(h,21)
    for lower in (s0,s1,s2):
        assert s2**2+lower**2-2*s0**2 >= (1+s0)/(1-s0)*(s2-lower)**2
        count += 1
# 246. Verify the pitch shortfall and the two-train difference identity.
for p in range(1,21):
    for dy in range(p):
        assert (p-F(dy**2,p))**2 <= p*p-dy*dy
        count += 1
for n in range(4,22,2):
    vals = [F(1,i+1) for i in range(n)]
    scores = [sum(vals[:j])+sum(vals[:n-j]) for j in range(n+1)]
    assert scores.index(max(scores)) == n//2 and scores.count(max(scores))==1
    for j in range(n):
        assert scores[j+1]-scores[j] == vals[j]-vals[n-j-1]
        count += 1
# 247. Tied affine costs and the balancing probability.
p,q,J1,J2 = sp.symbols("p q J1 J2", positive=True)
v = (J1-J2)/(p+q)
zero(J1-p*v-J2-q*v)
zero(J1-p*v-(p*J2+q*J1)/(p+q))
zero(q/(p+q)*p-p/(p+q)*q)
# 248. Two-row square-root purchase and exact regret away from its optimum.
x = sp.symbols("x")
zero(p**2/x+q**2/(1-x)-(p+q)**2-(p*(1-x)-q*x)**2/(x*(1-x)))
for i,j in product(range(1,12),repeat=2):
    best = F(i,i+j)
    assert i*i/best+j*j/(1-best)==(i+j)**2
    count += 1
print(f"241-248: symbolic identities, tied coordinate queries and {count} rational cases passed")
