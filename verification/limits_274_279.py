# Exact coefficient checks for 274–279. No discretized plate solve.
import sympy as sp

x, y, D, H, tau, k = sp.symbols("x y D H tau k", positive=True)
def zero(expr):
    assert sp.simplify(expr) == 0, expr

def lap(f):
    return sp.diff(f, x, 2) + sp.diff(f, y, 2)

poly = x**2 + y**2*(1-y) + H*tau*(y**2-y**4)/(24*D)
zero(D*lap(lap(poly)) + H*tau*sp.diff(poly, x, 2)/2)
zero(poly.subs(y, 1)-x**2)
rate2 = k**2+sp.sqrt(H*tau/(2*D))*k
zero(D*(rate2-k**2)**2-H*tau*k**2/2)
r2 = x*x+y*y
zero(lap(x*sp.log(r2)/2)-2*x/r2)
C, F, P, w, B, J, G, u = sp.symbols("C F P w B J G u", positive=True)
root = sp.sqrt(2*F*P/C)
gain = 2*F*P-P**2+k*w**2-C*(w-root)**2
opt = C*root/(C-k)
zero(sp.diff(gain,w).subs(w,opt))
peak = F*C/(C-k)
zero(gain.subs(w,opt) - peak**2 + (P-peak)**2)
zero(C*((C-k)/C)**2*opt**2/(2*F)-P)
zero(B*u**2+2*J*G*u-B*(u+J*G/B)**2+(J*G)**2/B)
print("274-279 exact identities passed")
