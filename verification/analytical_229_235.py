"""Exact local identities only. No discretized plate or force simulation."""
import sympy as sp

P, Pr, Ps, chi, cr, cs, hs, k, y, ks = sp.symbols("P Pr Ps chi cr cs hs k y ks")
yr = 1 + cr*P + chi*Pr
ys = cs*P + chi*Ps
hr = P + cr*P**2/2
gr = k*y*yr + hr + cr*P**2/2 + chi*P*Pr
gs = ks*y**2/2 + k*y*ys + hs + cs*P**2/2 + chi*P*Ps
assert sp.expand(gr-(k*y+P)*yr) == 0
assert sp.expand(gs-(k*y+P)*ys-ks*y**2/2-hs+cs*P**2/2) == 0
assert sp.expand((k*y+P).subs(y, y-P/k)-k*y) == 0
rho, Dr, z = sp.symbols("rho Dr z", positive=True)
jump = -rho/(Dr*k)
assert sp.simplify(Dr*(-z*jump)-rho*z/k) == 0

a,b,c,d = coeff = sp.symbols("a b c d")
plus,minus = (a+b*y)*sp.exp(-k*y),(c+d*y)*sp.exp(k*y)
tr = [sp.diff(plus-minus,y,j).subs(y,0) for j in range(4)]
gap = sp.Matrix([a,c,tr[1],tr[2]]).jacobian(coeff)
common = sp.Matrix(tr).jacobian(coeff)
assert sp.factor(gap.det()**2) == 16*k**2
assert sp.factor(common.det()**2) == 256*k**8

D1,D2,G,V = sp.symbols("D1 D2 G V", positive=True)
bending = D1*(V+D2*G/(D1+D2))**2+D2*(V-D1*G/(D1+D2))**2
assert sp.simplify(bending-(D1+D2)*V**2-D1*D2*G**2/(D1+D2)) == 0
r,C,L,l = sp.symbols("r C L l", positive=True)
assert sp.simplify(2*r**2*L/(8*sp.pi*Dr)-r**2*L/(4*sp.pi*Dr)) == 0
theta = sp.symbols("theta", real=True)
eta = sp.Function("eta")
s = sp.symbols("s")
h = r*sp.cos(theta)*eta(sp.log(r))
lap = sp.diff(h,r,2)+sp.diff(h,r)/r+sp.diff(h,theta,2)/r**2
assert sp.simplify((r*lap).subs(sp.log(r),s)-sp.cos(theta)*(eta(s).diff(s,2)+2*eta(s).diff(s))) == 0
assert sp.integrate(4*Dr*sp.cos(theta)**2,(theta,0,2*sp.pi)) == 4*sp.pi*Dr
eps,sigma,beta = sp.symbols("eps sigma beta")
price = (1-sigma)/(1-a*eps)+sigma/(1+(beta-a)*eps)
assert sp.expand(price.diff(eps).subs(eps,0)-a+sigma*beta) == 0
N,F,H,A,q = sp.symbols("N F H A q", positive=True)
assert sp.simplify((H-2*d*(d-A+q)/N+d**2/N)+2*(F-d/N)*A
                   -(H+2*F*A-d**2/N-2*d*q/N)) == 0
assert sp.expand(((y-z)**2+(-y-z)**2)/2-y**2-z**2) == 0
print("229-235: chart, jump, transmission, bending, log cost and two measurements passed")
