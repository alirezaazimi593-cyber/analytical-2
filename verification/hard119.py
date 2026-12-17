"""Exact algebra checks for Stage 119, independent of continuum regularity."""
import sympy as s

n, M, N, f, delta, x, y, b, q, cross = s.symbols(
    "n M N f delta x y b q cross", real=True, nonzero=True)
# q=Q[V], cross=Q(V,W), b=BV. Complementarity gives q+b*b=y*b.
qw = -delta - N**2/n
p = q + (b-y)**2
distance = qw + q - 2*cross + (x-b)**2 + M*(N/n)**2
support = cross + (b-y)*x + f*N/n
slack = f**2 + n*(x-y)**2 + M*N**2/n - (
    n*delta + (N-f)**2 + n*p + n*distance)
assert s.expand((slack-2*n*support).subs(q, y*b-b**2)) == 0
# Hard projection error identity when x=BZ and Z is pinned.
assert s.expand((qw-p-distance-2*(cross+(b-y)*x)).subs(
    {y:x, N:0}).subs(q,x*b-b**2)) == 0
print("Stage 119: both expansion identities passed")
