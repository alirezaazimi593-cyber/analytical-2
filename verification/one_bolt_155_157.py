"""Exact scalar identities for Stages 155-157. Run with Python and SymPy."""
import sympy as sp

s, D, r, p, k, n, M, a, f, L, A, b, N, v = sp.symbols(
    "s D r p k n M a f L A b N v", positive=True)
count = 0


def check(expr):
    global count
    assert sp.simplify(expr) == 0, expr
    count += 1


rho = sp.sqrt(D*a/N)
flux = 2*N*a*b/rho
check(flux/rho - 2*N**2*b/D)
check(D*flux**2/(4*N**3*b**2) - a)
theta = D*k/(L+D*k)
e = r**2/(L*(L+D*k))
check(theta/((1-theta)*s) - D*k/(L*s))
check(L*D*r**2/(4*(L*s)**3*v*e) - D/(4*(1-theta)*s**3*v))
check((e-L**2/n).subs(r**2, L**3*(L+D*k)/n))
check(n*a**2-M*a**2-2*f*a+f**2/(n-M) - ((n-M)*a-f)**2/(n-M))
check(s**2/(1-A/s**2)-4*A-(s**2-2*A)**2/(s**2-A))
check(s**2/(1-A/s)-27*A**2/4-(2*s-3*A)**2*(s+3*A)/(4*(s-A)))
check(4*sp.pi*D/6*r**2/p**2 - 2*sp.pi*D*r**2/(3*p**2))
check(27*(D/8)**2/4*(r**2/(D*k*p))**2/p - 27*r**4/(256*k**2*p**3))
for B, W, root, multiplier in [
        (sp.pi*D/(6*s**2), sp.pi*D/(6*s**3), (sp.pi*D/6)**sp.Rational(1,4), 2),
        (D/(8*s), D/(16*s**2), (D/16)**sp.Rational(1,3), 3)]:
    check(sp.diff(B,s)+2*W)
    check((s-W).subs(s,root))
    check((s**2+B-multiplier*s**2).subs(s,root))
    check(sp.diff(s**2+B,s)-2*(s-W))
check(4*N**4*(3/(2*sp.pi))/D - 6*N**4/(sp.pi*D))
check(4*N**4*(4*D*k/N)/D - 16*N**3*k)
print(count, "exact identities passed")
