"""Exact checks for Stages 144-146. Requires SymPy."""
import sympy as s

checks = []


def verify(name, expr):
    residual = s.simplify(s.trigsimp(s.expand_trig(expr)))
    if residual != 0:
        raise AssertionError((name, residual))
    checks.append(name)


x, y, X, Y = s.symbols("x y X Y", real=True)
r2, t2, d2 = x*x+y*y, X*X+Y*Y, (x-X)**2+(y-Y)**2
kernel = (d2*s.log(d2)-r2*s.log(r2)-t2*s.log(t2)
          + 2*(x*X+y*Y)*(1+s.log(t2)))/(16*s.pi)
px = s.diff(kernel, x)
verify("strip kernel", 8*s.pi*px-(x-X)*(s.log(d2)-s.log(r2))
       - X*(s.log(t2)-s.log(r2)))
verify("odd gradient", px+px.xreplace({x:X, y:Y, X:x, Y:y}))
verify("line reflection", kernel.subs(X, 0)-kernel.subs({X:0, x:-x}))

h, D, P, k = s.symbols("h D P k", real=True)
cylinder = ((D+h-1)**2+P)*((D+h+1)**2+P)
expanded = (D**4+4*h*D**3+(6*h*h+2*(P-1))*D**2
            +4*h*(h*h+P-1)*D+P**2+2*(h*h+1)*P+(h*h-1)**2)
verify("cylinder operator", cylinder-expanded)
t = s.symbols("t", real=True)
U = s.Function("U")(t)
u1, u2, u3 = [s.diff(U, t, j) for j in (1, 2, 3)]
op = sum(v*s.diff(U, t, j) for (j,), v in s.Poly(cylinder, D).terms())
energy = (u3*u1-u2**2/2+4*h*u2*u1+(3*h*h-1+P)*u1**2
          +expanded.subs(D, 0)*U**2/2)
verify("dissipation per angular mode", s.diff(energy, t)-op*u1
       -4*h*(u2**2+(1-h*h-P)*u1**2))

one = s.Matrix([[s.cos(k*s.pi), s.cos(k*s.pi)], [k, k-2]])
verify("one-ray determinant", one.det()+2*s.cos(k*s.pi))
basis = [s.cos(k*t), s.cos((k-2)*t), s.sin(k*t), s.sin((k-2)*t)]
rows = [[s.diff(f, t, j).subs(t, a) for f in basis]
        for a in (0, s.pi) for j in (0, 1)]
verify("two-ray determinant", s.Matrix(rows).det()-4*s.sin(k*s.pi)**2)
f = s.sin(t/2)**3
lap = s.diff(f, t, 2)+s.Rational(9, 4)*f
dx = s.Rational(3, 2)*s.cos(t)*f-s.sin(t)*s.diff(f, t)
verify("slit Laplacian", lap-s.Rational(3, 2)*s.sin(t/2))
verify("slit derivative", dx+s.Rational(3, 2)*f)
verify("third derivative jump", s.diff(f, t, 3).subs(t, 0)
       -s.diff(f, t, 3).subs(t, 2*s.pi)-s.Rational(3, 2))
integrand = (s.Rational(3, 2)*s.sin(t/2))**2*s.cos(t)+s.Rational(9, 2)*s.sin(t/2)**4
verify("translation flux", s.integrate(integrand, (t, 0, 2*s.pi))-9*s.pi/4)
R, q, A, L, n, Dr, N, M, c, ell, m, l = s.symbols(
    "R q A L n Dr N M c ell m l", positive=True)
density = 3*A/(2*t**s.Rational(3, 2))
verify("annular pressure", s.integrate(density, (t, R, q*R))
       -3*A*(1-1/s.sqrt(q))/s.sqrt(R))
verify("amplitude", 9*s.pi/4*(2*s.sqrt(L/(9*s.pi)))**2-L)
verify("tail coefficient", 3*2*s.sqrt(L/(9*s.pi))-2*s.sqrt(L/s.pi))
verify("normal slope", s.sqrt(Dr*n)/N**2*2*N*x
       -2*s.sqrt(Dr/n)*x/(N/n))
force = ell/(M+c)
verify("shear slope", s.diff((ell+t*l)**2/(M+t*m+c), t).subs(t, 0)
       -2*force*l+force**2*m)
# Independent normalization from the Stage 11 trace and Stage 136 tail.
tip = 4**s.Rational(2, 3)
F0 = 3*s.pi/(2*s.sqrt(tip))
first = (tip/4-5*t/8)*s.sqrt(tip-t)
slope = s.diff(first, t).subs(t, 0)/s.sqrt(F0)
length = tip*s.sqrt(F0)
verify("slit opening", first.subs(t, 0)-1)
verify("slit tip", length-s.sqrt(6*s.pi))
verify("slit tail from slope", -8*slope/s.pi-4*length/s.pi**2)
verify("slit amplitude from flux", -8*slope/(9*s.pi)-F0**(-s.Rational(3, 2)))
print(f"{len(checks)} exact checks passed")
