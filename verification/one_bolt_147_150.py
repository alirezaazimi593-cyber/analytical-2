"""Exact identities in Stages 147-150. Run with SymPy."""
import sympy as sp

results = []


def check(label, expr):
    value = sp.simplify(sp.trigsimp(sp.expand_trig(expr)))
    if value != 0:
        raise AssertionError((label, value))
    results.append(label)


k, t = sp.symbols("k t", real=True)
f = sp.cos(k*t)-sp.cos((k-2)*t)
g = (k-2)*sp.sin(k*t)-k*sp.sin((k-2)*t)
for name, v in (("cos pair", f), ("sin pair", g)):
    check(name+" value", v.subs(t, 0))
    check(name+" derivative", sp.diff(v, t).subs(t, 0))
    w = sp.diff(v, t, 2)+k**2*v
    check(name+" angular equation", sp.diff(w, t, 2)+(k-2)**2*w)

end = sp.Matrix([[f, g], [sp.diff(f, t), sp.diff(g, t)]]).subs(t, 2*sp.pi)
for i in range(2):
    for j in range(2):
        expected = -2*sp.sin(2*sp.pi*k) if i != j else 0
        check(f"end row {i},{j}", end[i, j]-expected)

K = sp.Rational(3, 2)
slit = sp.sin(t/2)**3
check("amplitude mode", g.subs(k, K)-2*slit)
check("rotation mode", f.subs(k, K)+sp.Rational(8, 3)*sp.diff(slit, t))
A, eps = sp.symbols("A eps", positive=True)
flux = -9*sp.pi*A**2/4*sp.Matrix([sp.cos(t), sp.sin(t)])
check("flux Jacobian", flux.jacobian([A, t]).det()-81*sp.pi**2*A**3/8)
step = eps**sp.Rational(3, 4)
for j, error in enumerate([eps/step, sp.sqrt(step), step**2/eps]):
    check(f"trace error {j}", sp.limit(error, eps, 0, dir="+"))

a, b, n, N, Dr, M, F, L, rho = sp.symbols(
    "a b n N Dr M F L rho", positive=True)
d = sp.Integer(4)**sp.Rational(2, 3)
F0 = 3*sp.pi/(2*sp.sqrt(d))
tip = sp.sqrt(6*sp.pi)
check("normalized slit slope", 3*sp.sqrt(d)/(4*sp.sqrt(F0))-tip/(2*sp.pi))
check("normalized slit energy", (-F0+3*sp.pi*d/4)/F0-1)
check("flux magnitude", tip/sp.pi-sp.sqrt(6/sp.pi))
check("dilation", (L*a)**2/(L**2*b)-a**2/b)
check("work scale", (Dr*a**2/rho**2).subs(rho, sp.sqrt(Dr/n))-n*a**2)
check("flux scale", (sp.sqrt(Dr*n)/N**2*2*N*b
                     -2*sp.sqrt(Dr/n)*b/(N/n)))
Qh, Bh, Gw, delta, residual = sp.symbols("Qh Bh Gw delta residual")
cross = residual-delta*Gw+n*a**2
check("repair expansion", 2*cross+Qh+Bh**2-(2*n-M)*a**2
      -(Qh+Bh**2+M*a**2+2*residual-2*delta*Gw))
check("normalized baseline", ((n-M)*a**2)/(n*a**2)-(1-M/n))
check("Euler elimination", (8*sp.pi+b*t+A*t**2)
      -t*sp.diff(8*sp.pi+b*t+A*t**2, t)-(8*sp.pi-A*t**2))
check("sub-spring radius", (F*L/N)*(8*sp.pi*N/(F*L))-8*sp.pi)
check("log curvature", (F*L/N)/(8*sp.pi)-F*(2*L/N)/(16*sp.pi))
print(f"{len(results)} exact checks passed")
