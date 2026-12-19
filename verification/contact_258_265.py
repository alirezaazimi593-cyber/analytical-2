"""Exact supporting algebra for 258-265. These checks do not test regularity."""
from fractions import Fraction as R
import sympy as sp

def zero(value):
    assert sp.cancel(value)==0, value


# Relative rigidity and the radial biharmonic kernel away from its pole.
d1,d2,r = sp.symbols("d1 d2 r",positive=True)
zero(d1*(d2/(d1+d2))**2+d2*(d1/(d1+d2))**2-d1*d2/(d1+d2))
phi = r**2*sp.log(r)
lap = sp.diff(phi,r,2)+sp.diff(phi,r)/r
zero(lap-4*sp.log(r)-4)
zero(sp.diff(lap,r,2)+sp.diff(lap,r)/r)
zero(2*sp.pi*r*sp.diff(lap,r)-8*sp.pi)

# 259 and 261: pressure term and transport cancellation.
rho,k,w,p = sp.symbols("rho k w p")
zero(rho*(2*w*p-k*w**2)-rho*p**2/k+rho*k*(w-p/k)**2)
q,z,l,az = sp.symbols("q z l az")
zero(q+2*az+l-2*(az-rho*w*p)-(l+rho*k*w**2)
     -q-rho*(2*w*p-k*w**2))
# General quadratic comparison on a symmetric two-component system.
a,b,c,h = sp.symbols("a b c h")
Q = sp.Matrix([[a,b],[b,c]])
U = sp.Matrix([1,h])
W = sp.Matrix([h+1,2-h])
T = sp.Matrix([[1,h],[0,1]])
A = T*W
def work(X,Y):
    return (X.T*Q*Y)[0]
zero(work(W,W)+2*work(U,U)-2*work(U,A)
     -(work(W,W)-work(A,A)+work(A-U,A-U))-work(U,U))
# 262-263: kernel-compatible quadratic system and exact decomposition.
t,f,n,y,m = sp.symbols("t f n y m")
zero(a*y*y+2*b*y+b*b/a-a*(y+b/a)**2)
zero(sp.diff(a*y*y+2*b*y+2*t*(c+f),t)-2*(c+f))
# Q[U]=Q[N]=Q(U,N)=0. Rows vanish on U,N.
zero(q+2*a*(l-f*m)+2*n*z+2*f*m
     -(q+2*a*l+2*(1-a)*f*m+2*n*z))

# 264-265: ray peak including normalization, signed second term.
u,s,G,F,K = sp.symbols("u s G F K")
den = 1+s**2*G
gain = (2*s*u-s**2*q)/den
reading2 = s**2*a**2/den
zero(gain**2/(4*reading2)-(u-s*q/2)**2/(a**2*den))
zero((gain/(2*reading2))-(u-s*q/2)/(s*a**2))
zero(t**2*(2*F*b+2*K*b*b-t*b*b-F*F/t)
     -2*(t*b)**2*K+t*(t*b-F)**2)
zero(2*(t*b)**2*K-t*(t*b-F)**2
     -2*K*F**2*t/(t-2*K)+(t-2*K)*(t*b-t*F/(t-2*K))**2)

# A normalized ray with linear numerator deficit: both signs and zero q.
count = 0
for u in range(-4,5):
    for q in range(-7,8):
        for j in range(1,9):
            end = R(j,9)
            bound = max(0,u+max(-q,0)*end/2)
            for i in range(1,11):
                step = end*i/10
                assert max(0,u-step*q/2)<=bound
                count+=1

# Critical square-root offset and vanishing offset, no floating point.
for j in range(2,202):
    t = R(j*j)
    for offset in (R(1,2),R(1,j)):
        x = j+offset
        b = 1/x**2
        loss = t*(t*b-1)**2
        assert loss == (j*offset*(2*j+offset)/x**2)**2
        assert offset**2 < loss < 4*offset**2
        count+=1
print(f"258-265: kernel, transport and endpoint identities, {count} rational cases passed")
