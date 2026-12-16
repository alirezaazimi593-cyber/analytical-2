"""Stage 13 interval certificates. Requires mpmath, sympy.
For the extended finite wedges, first run one_connector_optimum_interval.py
to reproduce the Stage 12 premise R_b<2 at bar=.17 MPa.
"""
from mpmath import iv
from math import comb, acos, pi
import sympy as sp
iv.dps=45
I=iv.mpf
L=I(1000); b=I(150); nu=I('.3'); q=iv.pi/L; D=I(200000)/(12*(1-nu**2)); a=b/2
eta=I(['.95512122972330','.95512122972331']);h=1-nu
cosh=lambda x:(iv.exp(x)+iv.exp(-x))/2
sinh=lambda x:(iv.exp(x)-iv.exp(-x))/2
f=lambda e:(e-h)**2*iv.sqrt(1+e)*sinh(q*a*iv.sqrt(1+e))/cosh(q*a*iv.sqrt(1+e))-(e+h)**2*iv.sqrt(1-e)*sinh(q*a*iv.sqrt(1-e))/cosh(q*a*iv.sqrt(1-e))
assert f(eta.a)<0 and f(eta.b)>0
r=[q*iv.sqrt(1-eta),q*iv.sqrt(1+eta)]; beta=(eta-h)/(eta+h)*cosh(r[0]*a)/cosh(r[1]*a);v=[1,beta];den=cosh(r[0]*a)+beta*cosh(r[1]*a)
def integ(x,zero=False):return 2*a if zero else 2*sinh(a*x)/x
I0=I(0);I1=I(0);I2=I(0);I02=I(0)
for i in range(2):
 for j in range(2):
  C=(integ(r[i]+r[j])+integ(r[i]-r[j],i==j))/2
  S=(integ(r[i]+r[j])-integ(r[i]-r[j],i==j))/2
  t=v[i]*v[j]/den**2;I0+=t*C;I1+=t*r[i]*r[j]*S;I2+=t*r[i]**2*r[j]**2*C;I02+=t*r[j]**2*C
J=q*q*L/2*I0;s0=D*q*q*eta**2;cap=3*s0
T=[D*((m*q)**4*I0+I2+2*(m*q)**2*((1-nu)*I1-nu*I02))/((m*q)**2*I0) for m in range(1,20)]
print('J, tau2, tau3',J,T[1],T[2])
c,X,u=sp.symbols('c X u');weights=[1000,336,1051,0,0,2850,0,0,654]
f19=X**2*sum(sp.Rational(w,1000)*comb(8,i)*(X**2/4)**i*(1-X**2/4)**(8-i) for i,w in enumerate(weights))
def rational_iv(x):return I(int(x.p))/int(x.q)
def poly(expr):
 p=sp.Poly(expr,c);return [rational_iv(p.nth(i)) for i in range(max(0,p.degree())+1)] if not p.is_zero else [I(0)]
def add(a,b):return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))]
def mul(a,b):
 out=[I(0)]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):out[i+j]+=x*y
 return out
def scale(a,s):return [x*s for x in a]
def expansions(f):
 A=[sp.Integer(0)]*19
 for (j,),v in sp.Poly(f,X).terms():
  for k in range(j+1):
   for l in range(k//2+1):A[k-2*l]+=v*comb(j,k)*(-c)**(j-k)*sp.Rational(comb(k,l)-(comb(k,l-1) if l else 0),2**k)
 return [poly(a) for a in A]
AA=[expansions(f) for f in [X**2,X**2-X**4/4,f19]]
TT=[poly(sp.chebyshevt(m,c)) for m in range(1,20)]
LL=[scale(t,iv.sin(m*q*2)/2) for m,t in enumerate(TT,1)]
def tests(sig,ks):
 sig=I(sig);ks=I(ks);A=[m*m*(t-sig) for m,t in enumerate(T,1)];B=[2*m*m*(4*t-sig) for m,t in enumerate(T,1)];C=[a+b for a,b in zip(A,B)];assert all(v>0 for v in C)
 den=[J/ks]
 for l,cc in zip(LL,C):den=add(den,scale(mul(l,l),I('2.25')/cc))
 out=[]
 for av in AA:
  p=[I(0)];ell=[I(0)]
  for a,b,cc,l,g in zip(A,B,C,LL,av):
   p=add(p,scale(mul(g,g),a*b/cc));ell=add(ell,scale(mul(g,l),(b-2*a)/(2*cc)))
  out.append(add(mul(p,den),mul(ell,ell)))
 return out
def bern(p,lo,hi):
 n=len(p)-1;lo=I(lo);w=I(hi)-lo
 co=[sum(p[k]*comb(k,j)*lo**(k-j)*w**j for k in range(j,n+1)) for j in range(n+1)]
 return [sum(co[j]*I(comb(i,j))/comb(n,j) for j in range(i+1)) for i in range(n+1)]
def cover(ps,lo,hi,depth=0):
 for p in ps:
  vals=bern(p,lo,hi)
  if all(v<0 for v in vals):return 1,max(float(v.b) for v in vals)
 assert depth<20,(lo,hi)
 mid=(lo+hi)/2;n1,v1=cover(ps,lo,mid,depth+1);n2,v2=cover(ps,mid,hi,depth+1);return n1+n2,max(v1,v2)
for sig,ks,lo in [('.490104','1000',0),('.489740','1000',.1328125),('.489740','100',.111328125),('.489700','1000',.1484375),('.489000','1000',.25)]:
 print('polynomial certificate',sig,ks,lo,cover(tests(sig,ks),lo,1),'xlimit (display)',1000*acos(lo)/pi)
# Center Green diagonal interval and analytic tail
def root_sign(x):
 if x.a>0:return iv.mpc(iv.sqrt(x),0)
 if x.b<0:return iv.mpc(0,iv.sqrt(-x))
 raise ValueError('ambiguous root')
def solve(A,rhs):
 A=[list(row)+[v] for row,v in zip(A,rhs)];n=len(A)
 for j in range(n):
  k=max(range(j,n),key=lambda k:float(abs(A[k][j]).a));A[j],A[k]=A[k],A[j];assert abs(A[j][j]).a>0
  for k in range(j+1,n):
   v=A[k][j]/A[j][j]
   for l in range(j+1,n+1):A[k][l]-=v*A[j][l]
   A[k][j]=iv.mpc(0)
 x=[iv.mpc(0)]*n
 for j in range(n-1,-1,-1):x[j]=(A[j][-1]-sum(A[j][k]*x[k] for k in range(j+1,n)))/A[j][j]
 return x
def diag(sig,m,t):
 Q=m*q;Di=D*t**3;et=iv.sqrt(sig*t/Di)/Q;u=root_sign(1-et);w=root_sign(1+et);B=Q*b;z=B/2;r=[u,w,u,w];sg=[-1,-1,1,1]
 ll=[iv.exp(-rj*d) for rj,d in zip(r,[0,0,B,B])];rr=[iv.exp(-rj*d) for rj,d in zip(r,[B,B,0,0])];mom=[rj*rj-nu for rj in r];sh=[s*rj*(rj*rj-(2-nu)) for rj,s in zip(r,sg)]
 mat=[[x*y for x,y in zip(f,g)] for f,g in [(mom,ll),(sh,ll),(mom,rr),(sh,rr)]]
 def p(d,j,s):return (((s*u)**j*iv.exp(-u*d)/(2*u))-((s*w)**j*iv.exp(-w*d)/(2*w)))/(2*et)
 rhs=[-(p(z,2,s)-nu*p(z,0,s)) if j==0 else -(p(z,3,s)-(2-nu)*p(z,1,s)) for s in [1,-1] for j in [0,1]]
 co=solve(mat,rhs);return (p(0,0,1)+sum(v*iv.exp(-rj*z) for v,rj in zip(co,r))).real/(Di*Q**3)
def central(sig,N):
 sig=I(sig);HH=2/L*sum(diag(sig,m,t) for m in range(1,N+1,2) for t in [1,2]);c0=1-nu**2
 tail=4/(L*c0)*q**-3*(I(1)/(2*N*N)+1/(3*b*q*N**3))*sum(1/(D*t**3*(1-cap/(D*t**2*c0*((N+1)*q)**2))) for t in [1,2]);return HH+I([-tail.b,tail.b])
for sig,k in [('.489740','100000'),('.489700','1000'),('.489000','100')]:
 H=central(sig,512);print('center',sig,k,H,1+I(k)*H);assert 1+I(k)*H<0
# Strong-shear exclusion
bar=I('.18');c0=1-nu**2;ell1=D*4*c0*q*q;ell_alt=D*(c0*q*q+2*(1-nu)*(iv.pi/b)**2);assert ell1<ell_alt;ell2=4*s0
N=159;hx=hy=I(2);assert N*q*hx<1 and (N+1)*q*hx>1 and 2*q*b<1 and 3*q*b>1
ss=sum(1/(b*(m*q)**2) for m in [1,2])+sum(1/(m*q) for m in range(3,N+1))+1/(hx**2*q**3*2*N*N)
Rss=4/(L*c0)*sum((I(t)/2)**2/(D*t**3*(1-bar/e)) for t,e in [(1,ell1),(2,ell2)])*ss
phi=lambda y:sum(vj*cosh(rj*y) for vj,rj in zip(v,r))/den
phibar=sum(vj*cosh(rj*70)*sinh(rj*hy)/(rj*hy) for vj,rj in zip(v,r))/den
Bcorner=(q/2*iv.sin(q*hx)/(q*hx)*phibar*iv.cos(q*5))**2/J;Ab=phi(I(70))**2/J;M=I('0.000008125')
print('shear upper Rss',Rss,'Bcorner',Bcorner)
for n,k,target in [('.001','500','.16627'),('.005','10000','.172'),('.007','100000','.1745')]:
 d=I(target)-s0;score=I(k)*Bcorner/(1+I(k)*(Rss+M));mid=s0+I(n)*Ab;print('mid exclusion',n,k,target,score-d,I(target)-mid);assert score>d and I(target)>mid
# Extend Stage 12 exact placement (same R_b<2 premise).
bar=I('.17');z2=iv.pi**2/6;N=1000;z3=sum(I(1)/m**3 for m in range(1,N+1))+I([0,I(1)/(2*N*N)])
fac=sum(1/(D*t**3*(1-bar/e)) for t,e in [(1,ell1),(2,ell2)])
S2=q**-2*(z2-1-I(1)/4)+sum(1/(b*(q*m)**3) for m in [1,2]);S3=q**-3*(z3-1-I(1)/8)+sum(1/(b*(q*m)**4) for m in [1,2]);R0=4/(L*c0)*fac*S3
Ry=4/L*fac*(sum(iv.sqrt(2/(c0*b*(q*m)**4)*(1/(b*(q*m)**2)+2*b)/(1-nu)) for m in [1,2])+iv.sqrt(6/(c0*(1-nu)))/q**2*(z2-1-I(1)/4))
Rxx=I(0);Rx=I(0);Ms=[]
for t,e in [(1,ell1),(2,ell2)]:
 Di=D*t**3;be=1-bar/e;bh=1-bar*t/(Di*c0*(2*q)**2);Crel=(4*nu/iv.sqrt((1-nu)*c0)+2+4/c0+2*(1-bh))/bh
 V=2*(2+Crel)/(Di*bh*c0)*(1/(2*b*(2*q)**2)+b/2)
 Rxx+=4/L*(q*q*2/(q*b)/(c0*Di*be*q**3)+V*iv.sqrt(2));Rx+=2*t/(L*c0*hx*Di*be)*S2;Ms.append(4/(L*c0*Di*be)*S2)
CR=iv.pi**2*Rxx/(16*q*q);CX=iv.pi*Rx/(2*iv.sqrt(2)*q);Mn=sum(Ms);Msh=(Ms[0]+2*Ms[1])/(2*hx)
Bb=Bcorner/iv.cos(q*5)**2;dphi=lambda y:sum(vj*rj*sinh(rj*y) for vj,rj in zip(v,r))/den
for kn,ratio,ya in [('.0015','1000',61),('.0001','30000',64),('.00001','200000',64)]:
 n=I(kn);rr=I(ratio);Aa=phi(I(ya))**2/J;CY=Ry/(2*phi(I(ya))*dphi(I(ya))/J)
 mar=[bar-s0-n*(Ab+rr*Bb),2*phi(0)/(L*iv.sqrt(J))-n*iv.sqrt((Mn**2+rr*Msh**2)*(Ab+rr*Bb)),Ab/(1+2*n)-max(Aa,rr*Bb),Ab/(1+2*n)-(Ab+rr*Bb)/2,Aa*(1/(1+n*R0)-n*CR)-rr*(iv.sqrt(Bb)+n*CX*iv.sqrt(Ab))**2,1/(1+n*R0)-n*Ab*CY]
 print('extended exact wedge',kn,ratio,ya,[float(x.a) for x in mar]);assert all(x>0 for x in mar)
print('All Stage 13 interval assertions passed.')
