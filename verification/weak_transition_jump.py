"""Stage 15: weak global transition jump and stronger coupled stress witness.
Requires mpmath and sympy. Earlier Stage 12/13 interval premises are identified in the text.
"""
from mpmath import iv, mp
from fractions import Fraction as F
from math import comb
iv.dps=85
mp.dps=85
I=iv.mpf
L=I(1000); b=I(150); a=b/2; E=I(200000); nu=I('.3'); c0=1-nu**2; q=iv.pi/L; hx=hy=I(2); D=E/(12*c0)
sinh=lambda z:(iv.exp(z)-iv.exp(-z))/2
cosh=lambda z:(iv.exp(z)+iv.exp(-z))/2
# Compute a narrow candidate root, then independently verify its endpoint signs.
qm=mp.pi/1000;am=mp.mpf(75);hm=mp.mpf('.7')
fm=lambda e:(e-hm)**2*mp.sqrt(1+e)*mp.tanh(qm*am*mp.sqrt(1+e))-(e+hm)**2*mp.sqrt(1-e)*mp.tanh(qm*am*mp.sqrt(1-e))
em=mp.findroot(fm,(mp.mpf('.95'),mp.mpf('.96')))
eta=I([mp.nstr(em-mp.mpf('1e-65'),80),mp.nstr(em+mp.mpf('1e-65'),80)]);h=1-nu
f=lambda e:(e-h)**2*iv.sqrt(1+e)*sinh(q*a*iv.sqrt(1+e))/cosh(q*a*iv.sqrt(1+e))-(e+h)**2*iv.sqrt(1-e)*sinh(q*a*iv.sqrt(1-e))/cosh(q*a*iv.sqrt(1-e))
assert f(eta.a)<0 and f(eta.b)>0
rm=q*iv.sqrt(1-eta);rp=q*iv.sqrt(1+eta);beta=(eta-h)/(eta+h)*cosh(rm*a)/cosh(rp*a);den=cosh(rm*a)+beta*cosh(rp*a)
phi=lambda y:(cosh(rm*y)+beta*cosh(rp*y))/den
phibar=lambda y:(cosh(rm*y)*sinh(rm*hy)/(rm*hy)+beta*cosh(rp*y)*sinh(rp*hy)/(rp*hy))/den
ic=lambda z:2*sinh(z*a)/z
ic2=lambda z:a+sinh(2*z*a)/(2*z)
J=q*q*L/2*(ic2(rm)+beta*(ic(rm+rp)+ic(rm-rp))+beta**2*ic2(rp))/den**2
s0=D*q*q*eta**2; cap=3*s0; ell1=4*c0*D*q*q; ell2=4*s0
assert ell1<D*(c0*q*q+2*(1-nu)*(iv.pi/b)**2)
Ab=phi(I(70))**2/J;Amin=phi(0)**2/J;Bb=(q/2*iv.sin(q*hx)/(q*hx)*phibar(I(70)))**2/J
# Sharper mixed derivative and shear response bound.
bar=I('.17');z2=iv.pi**2/6;N=1000;z3=sum(I(1)/m**3 for m in range(1,N+1))+I([0,I(1)/(2*N*N)])
fac=sum(1/(D*t**3*(1-bar/e)) for t,e in [(1,ell1),(2,ell2)])
S2=q**-2*(z2-1-I(1)/4)+sum(1/(b*(q*m)**3) for m in [1,2]);S3=q**-3*(z3-1-I(1)/8)+sum(1/(b*(q*m)**4) for m in [1,2]);R0=4/(L*c0)*fac*S3;Mn=4/(L*c0)*fac*S2
# Split the Abel estimate at harmonic 10, using sharper stable factors per mode.
Rxx=I(0);N=10
for t,e in [(1,ell1),(2,ell2)]:
 Di=D*t**3;be=1-bar/e
 low=q*q*2/(q*b)/(c0*Di*be*q**3)
 for m in range(2,N):
  Q=m*q; bh=1-bar*t/(Di*c0*Q**2);assert bh>0
  low+=2*max(I(1),1/(Q*b))/(Di*bh*c0*Q)
 Q=N*q;bh=1-bar*t/(Di*c0*Q**2);Crel=(4*nu/iv.sqrt((1-nu)*c0)+2+4/c0+2*(1-bh))/bh
 assert Q*b>1
 V=2*(2+Crel)/(Di*bh*c0*Q)
 Rxx+=4/L*(low+V*iv.sqrt(2))
CR=iv.pi**2*Rxx/(16*q*q)
N=159;assert N*q*hx<1 and (N+1)*q*hx>1 and 2*q*b<1 and 3*q*b>1
Sstar=sum(1/(b*(m*q)**2) for m in [1,2])+sum(1/(m*q) for m in range(3,N+1))+1/(hx*q*q*N)
Rx=2/(L*c0)*sum(t/(D*t**3*(1-bar/e)) for t,e in [(1,ell1),(2,ell2)])*Sstar;CX=Rx/q
print('R0,CR, Rx,CX',R0,CR,Rx,CX,flush=True)
assert Rx<I('.000503') and CX<I('.160') and CR<I('68.643')
# Uniform true bilateral branch throughout the rectangle for kn<=.001, ks<=1000.
n=I('.001');ks=I(1000)
sp=bar-s0-n*Ab-ks*Bb;ct=2*phi(0)/(L*iv.sqrt(J))-iv.sqrt((n*Mn**2+ks*Rx**2)*(n*Ab+ks*Bb))
print('all-site coupled margins, n<=.001, s<=1000',sp,ct,flush=True);assert sp>0 and ct>0
# Exact midpoint-edge wedge, using the Stage 12 normal-only optimality at this n
# and its previously verified R_b<2 premise. No coupled gap assumption needed for upper trial.
ratio=I(295000);loc=Ab/(1+2*n)-(Ab+ratio*Bb)/2
long=Amin*(1/(1+n*R0)-n*CR)-ratio*(iv.sqrt(Bb)+n*CX*iv.sqrt(Ab))**2
print('extended wedge margins, divided by n',loc,long,flush=True);assert Ab>ratio*Bb and loc>0 and long>0
# Exact averaged transverse Green coefficients (no quadrature).
def sqrtz(x):
 if x.a>0:return iv.mpc(iv.sqrt(x),0)
 if x.b<0:return iv.mpc(0,iv.sqrt(-x))
 raise ValueError('ambiguous root')
def solve(A,rhs):
 A=[list(row)+[v] for row,v in zip(A,rhs)];n=len(A)
 for j in range(n):
  k=max(range(j,n),key=lambda k:float(abs(A[k][j]).a));A[j],A[k]=A[k],A[j];assert abs(A[j][j]).a>0
  for k in range(j+1,n):
   f=A[k][j]/A[j][j]
   for l in range(j+1,n+1):A[k][l]-=f*A[j][l]
   A[k][j]=iv.mpc(0)
 x=[iv.mpc(0)]*n
 for j in range(n-1,-1,-1):x[j]=(A[j][-1]-sum(A[j][k]*x[k] for k in range(j+1,n)))/A[j][j]
 return x
def mode(sig,m,y,t):
 Q=m*q;Di=D*t**3;et=iv.sqrt(sig*t/Di)/Q;u=sqrtz(1-et);v=sqrtz(1+et);B=Q*b;z=Q*(y+a);w=Q*hy;rr=[u,v,u,v];sg=[-1,-1,1,1]
 le=[iv.exp(-r*d) for r,d in zip(rr,[0,0,B,B])];ri=[iv.exp(-r*d) for r,d in zip(rr,[B,B,0,0])];mom=[r*r-nu for r in rr];sh=[s*r*(r*r-(2-nu)) for s,r in zip(sg,rr)]
 A=[[x*y for x,y in zip(f,g)] for f,g in [(mom,le),(sh,le),(mom,ri),(sh,ri)]]
 def p(z,j,s,avg):
  ex=lambda r:iv.exp(-r*z)*(sinh(r*w)/(r*w) if avg else 1)
  return ((s*u)**j*ex(u)/(2*u)-(s*v)**j*ex(v)/(2*v))/(2*et)
 def rhs(avg):return [-(p(d,j,s,avg)-c*p(d,j-2,s,avg)) for d,s in [(z,1),(B-z,-1)] for j,c in [(2,nu),(3,2-nu)]]
 cp=solve(A,rhs(False));ca=solve(A,rhs(True));at=[iv.exp(-r*d) for r,d in zip(rr,[z,z,B-z,B-z])];atavg=[x*sinh(r*w)/(r*w) for x,r in zip(at,rr)]
 # free-space fundamental solution averages over one or both transverse arguments
 f1=lambda r:(1-iv.exp(-r*w))/(r*w)
 f2=lambda r:2*(2*r*w-1+iv.exp(-2*r*w))/(2*r*w)**2
 p1=(f1(u)/(2*u)-f1(v)/(2*v))/(2*et);p2=(f2(u)/(2*u)-f2(v)/(2*v))/(2*et)
 scale=Di*Q**3
 return [(p(0,0,1,False)+sum(x*y for x,y in zip(cp,at))).real/scale,(p1+sum(x*y for x,y in zip(ca,at))).real/scale,(p2+sum(x*y for x,y in zip(ca,atavg))).real/scale]
def gram(sig,x,y,N=256):
 sig=I(sig);x=I(x);y=I(y);H=[I(0),I(0),I(0)]
 for m in range(1,N+1):
  sn=iv.sin(m*q*x);cs=iv.cos(m*q*x);d=iv.sin(m*q*hx)/hx*cs
  for t in [1,2]:
   g=mode(sig,m,y,t);cc=[sn**2,(-1)**(t-1)*sn*d*t/2,(d*t/2)**2]
   H=[h+2/L*c*v for h,c,v in zip(H,cc,g)]
 # High modes stable; point-kernel bound and averaged L2 bound (both diagonal).
 assert (N+1)*q*b>1
 Tn=I(0);Ts=I(0);Tmix=I(0)
 for t in [1,2]:
  Di=D*t**3;be=1-cap*t/(Di*c0*((N+1)*q)**2);assert be>0
  pn=4/(L*c0*Di*be*q**3)/(2*N*N)
  ps=(2/L)*(I(t)/(2*hx))**2/(2*hy*Di*be*c0*q**4)/(3*N**3)
  Tn+=pn;Ts+=ps;Tmix+=iv.sqrt(pn*ps)
 H=[H[0]+I([0,Tn.b]),H[1]+I([-Tmix.b,Tmix.b]),H[2]+I([0,Ts.b])]
 bn=phi(y)*iv.sin(q*x)/iv.sqrt(J);bs=q/2*iv.sin(q*hx)/(q*hx)*phibar(y)*iv.cos(q*x)/iv.sqrt(J)
 R=[h+v/(sig-s0) for h,v in zip(H,[bn**2,bn*bs,bs**2])]
 return bn,bs,R

def score(sig,x,y,n,ks,M,N=256):
 bn,bs,R=gram(sig,x,y,N);r,t,v=R
 inv=1/(1/I(n)+r) if n!='hard' else 1/r
 cn=bn**2*inv; e=bs-t*bn*inv; T=v+M-t*t*inv
 assert T>0
 gain=cn+e*e/(1/I(ks)+T) if ks!='hard' else cn+e*e/T
 print('target,site,R,M,score margin',sig,x,y,R,M,gain-(I(sig)-s0),flush=True)
 return gain-(I(sig)-s0)

# Stage 15 checks. Uses exact G14 footprint integrals and root bracket above.
assert score('.49070',410,0,'100000','500000',I(5298329213)/77414400000000,1024)>0

def weak_transition(N=1024):
 y=I(70);xx=I(5);aa=phi(y)/iv.sqrt(J);dd=q/2*iv.sin(q*hx)/(q*hx)*phibar(y)/iv.sqrt(J);r0=(aa/dd)**2;sr=iv.sqrt(r0);co=iv.cos(q*xx);si=iv.sin(q*xx)
 mid=I(0);corner=I(0)
 for m in range(1,N+1):
  Q=m*q;sn=iv.sin(Q*xx);cs=iv.cos(Q*xx);hm=iv.sin(Q*hx)/hx
  for t in [1,2]:
   sig=I('.16491130757744') if (m,t)==(1,1) else s0
   gn,gm,gs=mode(sig,m,y,t);nn=2/L*gn;ns=2/L*((-1)**(t-1)*I(t)/2*hm)*gm;ss=2/L*(I(t)/2*hm)**2*gs
   if (m,t)==(1,1):
    nn+=aa**2/(sig-s0);ns+=aa*dd/(sig-s0);ss+=dd**2/(sig-s0)
    assert nn>0 and ss>0
    eps=(sig-s0)/(4*c0*D*q*q-s0)
    en=(eps*nn).b;es=(eps*ss).b;em=(eps*iv.sqrt(nn*ss)).b
    nn+=I([-en,0]);ss+=I([-es,0]);ns+=I([-em,em])
   if m%2:
    mid+=-(m*m+1)*nn+2*sr*m*ns
    center=nn
   else:
    mid+=m*m*nn-2*sr*m*ns+r0*ss
    center=I(0)
   corner+=(si**2*sn**2*nn+2*sr*si*co*sn*cs*ns+r0*co**2*cs**2*ss-center)/co**2
 Tn=I(0);Ts=I(0);Tm=I(0);Tcur=I(0);Tder=I(0)
 Q=(N+1)*q
 for t in [1,2]:
  Di=D*t**3;be=1-cap*t/(Di*c0*Q**2);assert be>0
  pn=4/(L*c0*Di*be*q**3)/(2*N*N)
  ps=(2/L)*(I(t)/(2*hx))**2/(2*hy*Di*be*c0*q**4)/(3*N**3)
  Tn+=pn;Ts+=ps;Tm+=iv.sqrt(pn*ps)
  Crel=(4*nu/iv.sqrt((1-nu)*c0)+2+4/c0+2*(1-be))/be
  V=2*(2+Crel)/(Di*be*c0*Q)
  Tcur+=2/(L*q*q)*V
  Tder+=2/L*(I(t)/(2*hx))/(Di*be*c0*iv.sqrt(hy)*q**I('3.5'))*2/(3*I(N)**I('1.5'))
 mid+=I([-(Tcur+Tn+2*sr*Tder).b,(Tcur+2*sr*Tder+r0*Ts).b])
 corner+=I([-(Tn/co**2).b,((si**2*Tn+2*sr*si*co*Tm+r0*co**2*Ts)/co**2).b])
 Z=1/b+12*y*y/b**3
 # Safe complementary-energy bound H1, including the Poisson factor.
 Mlow=I('0.0000075')*c0*(L/2-hx/3)*Z;Mhi=I('.000008125')
 low=mid+r0*Mlow;upper=corner+r0*Mhi
 print('transition bending mid, corner',mid,corner,flush=True)
 print('transition mid lower, corner upper',low,upper,flush=True)
 print('r0, Abel and mixed tails',r0,Tcur,Tder,flush=True)
 assert low>I('33.33') and upper<I('22.773') and low.a>upper.b
 return low,upper
weak_transition()
print('Stage 15 discontinuity and coupled stress assertions passed.',flush=True)
