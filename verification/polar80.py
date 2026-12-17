"""Exact rational checks for Stage 80. The toy cone is not a plate."""
from fractions import Fraction as F
from itertools import product

p = b = F(1, 2)
threshold = b*b/(1-p*p)
assert threshold == F(1, 3)
assert p*p+b*b/threshold == 1
assert F(1, 2)**2-1+threshold*F(3, 2)**2 == 0
count = 0
for x, y, a in product(range(-9, 10), range(-9, 10), range(19)):
    r = abs(x)
    if y < 2*r-a:
        continue
    count += 1
    assert r <= p*y+b*a
    assert y*y-x*x+threshold*a*a >= 0
    if y*y < x*x:
        for n in (F(1, 7), threshold, 5):
            N = n*a
            deficit = x*x-y*y-n*a*a
            assert n*deficit+(N-b*r)**2 <= b*b*r*r
print(count, "cone tests, equality at 1/3 and square inequalities passed")
