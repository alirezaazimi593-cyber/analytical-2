"""Exact coefficient checks. No spectral or contact discretization."""
import sympy as sp

def zero(expr):
    assert sp.simplify(expr) == 0, expr

h, a, b, d, g, F, u, v, r, j, m, c = sp.symbols(
    "h a b d g F u v r j m c", positive=True)
C = sp.Matrix([[a, c], [c, b]])
D = sp.diag(d, g)
f = sp.Matrix([u, v])
R = (D+h*C).inv()
for entry in R.subs(h, 0) - D.inv():
    zero(entry)
for entry in R.diff(h).subs(h, 0) + D.inv()*C*D.inv():
    zero(entry)
z = h*R*f
zero((z.T*(C+D/h)*z - 2*f.T*z + h*f.T*R*f)[0])
zero((r-h*F)**2/h - (r**2/h - 2*F*r + h*F**2))
p = j*g-c
zero(b*u**2+2*p*u-b*(u+p/b)**2+p**2/b)
# Off-cluster Schur correction for a simple common branch
M = sp.Matrix([[a-h*b+h**2*d, -h*c], [-h*c, a+g]])
w = a-h*b+h**2*(d-c**2/g)
assert sp.expand((M-w*sp.eye(2)).det()).as_poly(h).nth(2) == 0
# Second-order threshold inversion and the finite increment
x = sp.symbols("x", positive=True)
n = j/x + m/j + u
zero(sp.limit((j/n+m/n**2-x)/x**2,x,0)+u/j)
zero(sp.Rational(4,3)*(x**2*(j/x+m/x**2-j/(2*x)-m/(4*x**2))-j*x/2)-m)
for q in range(1,9):
    for k in range(1,10):
        ratio = sp.Rational(1,2)**q
        zero(sum(ratio**i for i in range(k))*(1-ratio)+ratio**k-1)
print("280-285 exact matrix, quotient, threshold and increment checks passed")
