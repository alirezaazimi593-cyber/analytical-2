"""Exact coefficient, duality and scale checks for Stages 151-154."""
from fractions import Fraction
from itertools import product
import sympy as s

count = 0


def check(expression):
    global count
    result = s.simplify(expression)
    if result != 0:
        raise AssertionError(result)
    count += 1


a, l, f, d, sig, k, b, n, m, t, y = s.symbols(
    "a l f Dr sigma k b n M t y", positive=True)
Q, penalty, zeta, c, j = s.symbols("Q penalty zeta c j", real=True)
# Contact scale much smaller than the opening length
curvature = a/l**2
r = 4*f*a/l
scale = r**2/curvature
check(a/scale - 1/(16*f**2))
check(2*f*a/scale - 1/(8*f))
check(s.diff(1/(8*f), f) + 2/(16*f**2))
# Comparable scales and the normalized slit
rho = s.sqrt(d*a/f)
r = 2*f*a*sig/rho
lam = 2*f**2*sig/d
check(r/rho-lam)
check(a/r**2 - d/(4*f**3*sig**2))
check(a*lam**2/r**2 - f/d)
check((f/d)**2*8*sig/(9*s.pi*lam) - 4/(9*s.pi*d))
w = (1+k)*d/(4*f**3*sig**2)
const = (1+k)*s.pi*d/6
check(w.subs(sig**2, 3/(2*s.pi))-const/f**3)
check(s.diff(const/f**2, f)+2*const/f**3)
check(f*(const/f**3)-const/f**2)
# Inverse scales for the two closed branches
for R, W, ystar, target in (
    (1/(8*f), 1/(16*f**2), 16*b**3, 2*b**2),
    (const/f**2, const/f**3, b**4/const, b**2),
):
    alpha = R.subs(f, b)
    score = f**2+ystar*(R-alpha)
    check(score.subs(f, b)-b**2)
    check(s.diff(score, f).subs(f, b))
    check(ystar*alpha-target)
    check(b/W.subs(f, b)-ystar)

# Exact finite comparisons
fixed = Q+penalty+m*a**2+2*f*a
check(Q+penalty+n*a**2-fixed+f**2/(n-m)-((n-m)*a-f)**2/(n-m))
check(b**2-(n*a-b)**2-n*fixed.subs(f, b)+n*penalty+n*m*a**2
      + n*(Q+n*a**2))
check(n/(n-m)-n/(y-m)-n*(y-n)/((n-m)*(y-m)))
check(f**2+(1+t)*y*j-((1+t)*(f**2+y*j)-t*f**2))
check((c+zeta)+(-c+zeta)-2*zeta)
print(f"{count} exact symbolic identities passed")

# Independent finite-dimensional test of the positive-ray minimization in (153.5).
# Compare projected cost with all nonnegative candidates around its minimizer.
cases = 0
for x1, x2, u1, u2 in product(range(-2, 3), repeat=4):
    norm = x1*x1+x2*x2
    if norm == 0:
        continue
    dot = x1*u1+x2*u2
    tau = Fraction(max(0, dot), norm)
    value = u1*u1+u2*u2-Fraction(max(0, dot)**2, norm)
    for step in (Fraction(0), Fraction(1, 7), Fraction(-1, 3), Fraction(5, 2)):
        trial = max(0, tau+step)
        cost = (u1-trial*x1)**2+(u2-trial*x2)**2
        assert cost >= value and (cost == value) == (trial == tau)
    cases += 1
print(f"{cases} rational ray cases passed")
