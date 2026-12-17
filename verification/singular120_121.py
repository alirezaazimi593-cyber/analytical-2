"""Symbolic checks for the fixed-load threshold and the two abstract cones."""
import sympy as s
x,y,t,a,f,M,n,b,h,k,d,z,u,v = s.symbols('x y t a f M n b h k d z u v')
Q = 2*x*t-y**2-2*f*x*a
A = x**2+y**2+t**2-2*f*x*a+M*a**2
assert s.expand(A-Q-(x-t)**2-2*y**2-M*a**2) == 0
# Stage 120. Replacing the spring with load f at n=M+f/a.
J = Q+d+M*a**2+2*f*a
assert s.expand(-Q-(M+f/a)*a**2-f*a-d+J) == 0
# Stage 121. u here denotes the cube root of the generator's fourth power
# and v the cube root of c**(3/2)*opening.
assert s.expand(2*u**3+4*v**3-6*u*v**2-2*(u-v)**2*(u+2*v)) == 0
p = h**2
dist = A.subs(x,x-b)
gap = (x-t-b)**2+(s.sqrt(2)*y-h)**2-p-dist
N = n*a
D = n*(-Q-n*a**2)
rhs = D+N**2-M*N**2/n-2*b*f*N+2*n*(b*t-s.sqrt(2)*h*y)
assert s.expand(n*gap-rhs) == 0
assert s.expand(2*(f+2)**2-2*f*(f+2)-4*(f+2)) == 0
print("Stages 120-121: five exact identities passed")
