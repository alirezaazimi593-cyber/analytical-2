"""Exact verification of identities and screens, without plate discretization."""
from itertools import product
from fractions import Fraction as Q
import sympy as sp

checks = 0


def zero(x):
    global checks
    assert sp.simplify(x) == 0, x
    checks += 1


# Full block condensation versus the unreduced stationarity equations.
arrays = 0
for N in range(1, 6):
    m = 2*N
    d = sp.Matrix([0]*N+[1]*N)
    Z = sp.eye(m)[:, :m-1]
    for j in range(N, m-1):
        Z[m-1, j] = -1
    for seed in range(1, 6):
        R = sp.Matrix(m, m, lambda i,j: ((3*i+7*j+seed*i*j)%11-5))
        C = R*R.T+sp.eye(m)
        ell = sp.Matrix([seed*i-i*i+1 for i in range(m)])
        for hard in [False, True]:
            compliance = sp.diag(*[0 if hard else sp.Rational(1,i+1)
                                   for i in range(m)])
            H = C+compliance
            F = Z*(Z.T*H*Z).inv()*Z.T*ell
            saddle = H.row_join(-d).col_join(d.T.row_join(sp.zeros(1,1)))
            direct = saddle.inv()*ell.col_join(sp.zeros(1,1))
            assert F == direct[:m,:]
            assert (F.T*d)[0] == 0 and (F.T*H*F)[0] == (F.T*ell)[0]
            if N == 1:
                assert F[1] == 0
            if N == 2:
                reduced = Z.T*H*Z
                A, c = reduced[:2,:2], reduced[:2,2:]
                Fy = (ell[2]-ell[3]-(c.T*A.inv()*ell[:2,:])[0])/(
                    reduced[2,2]-(c.T*A.inv()*c)[0])
                assert F[2] == Fy == -F[3]
            arrays += 1

# Transverse reconstruction with a nonconstant axial displacement.
X,Y,b = sp.symbols("X Y b", positive=True)
u = X**2*(Y**2+3*Y)
v = 2+X**3*Y+Y**3-X
psi = 6*Y*(b-Y)/b**3
zero(sp.integrate(psi,(Y,0,b))-1)
r = sp.diff(u,Y)+sp.diff(v,X)
jm = v-v.subs(Y,0)
mean = lambda f: sp.integrate(f,(Y,0,b))
vtilde = jm-mean(psi*jm)+sp.integrate(
    mean(psi*r+sp.diff(psi,Y)*u),(X,0,X))
zero(vtilde-v+mean(psi*v.subs(X,0)))

# Bonded lift, normal/shear allocation, tent constants and chord pairing.
t1,t2,a,c,D1,D2,tau,q,A,B = sp.symbols(
    "t1 t2 a c D1 D2 tau q A B", positive=True)
T = t1+t2
zero(t1**3+t2**3+3*t1*t2*T-T**3)
w1,w2 = a+t2*c/T,a-t1*c/T
zero(t1*w1+t2*w2-T*a)
zero(w1-w2-c)
zero(t1*w1**2+t2*w2**2-T*a**2-t1*t2/T*c**2)
zero(D1*w1**2+D2*w2**2-(D1+D2)*a**2
     -2*a*c*(D1*t2-D2*t1)/T-c**2*(D1*t2**2+D2*t1**2)/T**2)
int_tent = 2*sp.integrate(X,(X,0,sp.Rational(1,2)))
sq_tent = 2*sp.integrate(X**2,(X,0,sp.Rational(1,2)))
zero(int_tent**2-sp.Rational(1,16))
zero(2*sq_tent-sp.Rational(1,6))
zero(6*int_tent**4-sp.Rational(3,128))
zero(3*(int_tent**2/8)**2/2-sp.Rational(3,32768))
zero(sp.trigsimp(sp.cos(X)**2+sp.cos(X+Y)**2
                 -1-sp.cos(Y)*sp.cos(2*X+Y),method="fu"))
# Affine rigid field on a centered rectangle.
W,H,w,px,py = sp.symbols("W H w px py", positive=True)
R2 = (px-w*Y)**2+(py+w*X)**2
zero(sp.integrate(R2,(X,-W/2,W/2),(Y,-H/2,H/2))/(W*H)
     -px**2-py**2-w**2*(W**2+H**2)/12)
zero(R2.subs({X:q/2,Y:0})+R2.subs({X:-q/2,Y:0})
     -2*(px**2+py**2)-w**2*q**2/2)
# Chord expansion for a nonlinear field after removal of translation and spin.
x,y = sp.symbols("x y")
V = sp.Matrix([X**2-sp.Rational(1,3)+3*Y,X+X*Y])
def avg(z):
    return sp.integrate(z,(X,-1,1),(Y,-1,1))/4
P = sp.Matrix([X,Y])
J = sp.Matrix([-Y,X])
V -= J*avg(V.dot(J))/avg(J.dot(J))
M = (V*P.T).applyfunc(avg)
assert M == M.T
other = {X:x,Y:y}
chord = ((V-V.subs(other)).dot(P-P.subs(other)))**2
zero(sp.integrate(avg(chord),(x,-1,1),(y,-1,1))/4
     -2*avg(V.dot(P)**2)-2*sp.trace(M)**2
     -2*avg(V.dot(V))/3-2*sp.trace(M*M))

# Compare the hyperbola minimum with direct determinant maximization.
screens = 0
for a0,b0,d in product(range(-4,5),range(-4,5),range(6)):
    u0,v0 = max(0,-a0),max(0,-b0)
    if u0*v0 >= d*d:
        u,v = u0,v0
    else:
        u = max(d,u0)
        if v0:
            u = min(u,Q(d*d,v0))
        v = Q(d*d)/u
    bound = a0+b0+u+v
    for N in range(20):
        lo,hi = max(0,a0),min(N,N-b0)
        best = min(hi,max(lo,Q(N+a0-b0,2)))
        passed = lo<=hi and (best-a0)*(N-best-b0)>=d*d
        assert passed == (N>=bound)
        screens += 1

# The count threshold j solves a/j+c/j^2 <= target.
counts = 0
for a,c,target in product(range(1,6),repeat=3):
    j = sp.ceiling((a+sp.sqrt(a*a+4*c*target))/(2*target))
    assert target*j*j >= a*j+c
    assert target*(j-1)**2 < a*(j-1)+c
    counts += 1
print(checks, "identities,", arrays, "arrays,", screens,
      "coupled tests and", counts, "count thresholds passed")
