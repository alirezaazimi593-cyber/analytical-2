"""Stage 16: certified hinge-side localization and second-order corner bound.
Requires mpmath. Reuses the Stage 14 exact integrated transverse Green kernel.
The Stage 15 H9 upper witness B(5)<22.773 is an explicit external premise.
"""
from mpmath import iv,mp
iv.dps=55;mp.dps=65;I=iv.mpf
L=I(1000);b=I(150);a=b/2;E=I(200000);nu=I('.3');c0=1-nu**2;q=iv.pi/L;hx=hy=I(2);D=E/(12*c0)
sinh=lambda z:(iv.exp(z)-iv.exp(-z))/2
cosh=lambda z:(iv.exp(z)+iv.exp(-z))/2
f=lambda e:(e-1+nu)**2*iv.sqrt(1+e)*sinh(q*a*iv.sqrt(1+e))/cosh(q*a*iv.sqrt(1+e))-(e+1-nu)**2*iv.sqrt(1-e)*sinh(q*a*iv.sqrt(1-e))/cosh(q*a*iv.sqrt(1-e))
eta=I(['.9551212297233040','.9551212297233045']);assert f(eta.a)<0 and f(eta.b)>0
rm=q*iv.sqrt(1-eta);rp=q*iv.sqrt(1+eta);beta=(eta-1+nu)/(eta+1-nu)*cosh(rm*a)/cosh(rp*a);den=cosh(rm*a)+beta*cosh(rp*a)
y=I(70);phi=(cosh(rm*y)+beta*cosh(rp*y))/den;phibar=(cosh(rm*y)*sinh(rm*hy)/(rm*hy)+beta*cosh(rp*y)*sinh(rp*hy)/(rp*hy))/den
ic=lambda z:2*sinh(z*a)/z
ic2=lambda z:a+sinh(2*z*a)/(2*z)
J=q*q*L/2*(ic2(rm)+beta*(ic(rm+rp)+ic(rm-rp))+beta**2*ic2(rp))/den**2
s0=D*q*q*eta**2;cap=3*s0;aa=phi/iv.sqrt(J);dd=q/2*iv.sin(q*hx)/(q*hx)*phibar/iv.sqrt(J);sr=aa/dd;r0=sr**2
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

N=256
coef=[I(0) for _ in range(N+1)];center=I(0);rows=[]
for m in range(1,N+1):
 hm=iv.sin(m*q*hx)/hx;row=[I(0)]*3
 for t in [1,2]:
  sig=I('.16491130757744') if (m,t)==(1,1) else s0
  gn,gm,gs=mode(sig,m,y,t);nn=2/L*gn;ns=2/L*((-1)**(t-1)*I(t)/2*hm)*gm;ss=2/L*(I(t)/2*hm)**2*gs
  if (m,t)==(1,1):
   nn+=aa**2/(sig-s0);ns+=aa*dd/(sig-s0);ss+=dd**2/(sig-s0);assert nn>0 and ss>0
   eps=(sig-s0)/(4*c0*D*q*q-s0);en=(eps*nn).b;es=(eps*ss).b;em=(eps*iv.sqrt(nn*ss)).b
   nn+=I([-en,0]);ss+=I([-es,0]);ns+=I([-em,em])
  row=[x+y for x,y in zip(row,[nn,ns,ss])]
 rows.append(row)
 nn,ns,ss=row;sign=(-1)**m;coef[0]+=sign*m*nn-nn/2+r0*ss/2-sign*sr*ns
 coef[m]+=sign*((nn+r0*ss)/2-sr*ns)
 if m%2:center+=nn
 if m%64==0:print('m',m,flush=True)
# Reverse cumulative sums for the lower Fourier coefficients.
S=I(0);W=I(0);C=I(0)
for j in range(N-1,0,-1):
 m=j+1;nn,ns,ss=rows[m-1];s=(-1)**m;S+=s*nn;W+=s*m*nn;C+=s*ns
 coef[j]+=2*(W-j*S-sr*C)
Tn=I(0);Ts=I(0);Vsum=I(0);Tder=I(0);Q=(N+1)*q
for t in [1,2]:
 Di=D*t**3;be=1-cap*t/(Di*c0*Q**2);assert be>0
 Tn+=4/(L*c0*Di*be*q**3)/(2*N*N)
 Ts+=(2/L)*(I(t)/(2*hx))**2/(2*hy*Di*be*c0*q**4)/(3*N**3)
 Crel=(4*nu/iv.sqrt((1-nu)*c0)+2+4/c0+2*(1-be))/be
 Vsum+=2*(2+Crel)/(Di*be*c0*Q)
 Tder+=2/L*(I(t)/(2*hx))/(Di*be*c0*iv.sqrt(hy)*q**I('3.5'))*2/(3*I(N)**I('1.5'))
TC=iv.pi**2/(16*q*q)*4/L*Vsum/iv.sin(iv.pi/4)+Tn+2*sr*Tder
lip=2*q*sum(j*abs(v) for j,v in enumerate(coef));print('lip, tail central, center',lip,TC,center+I([0,Tn.b]),flush=True)
assert center+Tn<2
Z=1/b+12*y*y/b**3
terms=[]
for j in range(1,65):
 k=j*iv.pi/b;lam=iv.sqrt((1-nu)/2)*k;w=lam*hx
 fj=iv.sqrt(2/b)*(iv.cos(k*(y+a))*iv.sin(k*hy)/(k*hy)-12*y/b**3*((-1)**j-1)/k**2)
 fm=2*(2*w-1+iv.exp(-2*w))/(2*w)**2;fp=2*(iv.exp(2*w)-1-2*w)/(2*w)**2;sc=(sinh(w)/w)**2
 terms.append((lam,fj**2/(2*lam*(1+iv.exp(-2*lam*L))),fm-fp*iv.exp(-2*lam*L),sc))
def ML(x):
 x=I(x);return I('.0000075')*c0*((x-hx/3)*Z+sum(c*(f-s*iv.exp(-2*l*x)+s*iv.exp(-2*l*(L-x))) for l,c,f,s in terms))
def bval(x):
 delta=q*(I(x)-L/2);return sum(v*iv.cos(2*j*delta) for j,v in enumerate(coef))
for lo,hi,tail in [(230,350,Tn/iv.cos(q*350)**2),(350,650,TC),(650,750,Tn/iv.cos(q*650)**2)]:
 worst=I(1000)
 for i in range(lo,hi):
  left=I(i);mid=left+I(1)/2
  lower=bval(mid)-lip/2-tail+r0*ML(left)
  if lower.a<worst.a:worst=lower
  assert lower>I('22.773'),(i,lower)
 print('covered',lo,hi,'worst',worst,flush=True)
far=r0*I('.0000075')*c0*(750-hx/3)*Z-4
print('far lower',far,flush=True);assert far>I('22.773')
print('All Stage 16 localization checks passed.',flush=True)
# Refine near the departure-location boundary and enclose global minimum.
for lo,hi,step,threshold in [(215,230,4,'22.773'),(5,215,4,'19.4')]:
 worst=I(1000)
 for i in range(step*lo,step*hi):
  left=I(i)/step;mid=left+I(1)/(2*step)
  lower=bval(mid)-lip/(2*step)-Tn/iv.cos(q*hi)**2+r0*ML(left)
  if lower.a<worst.a:worst=lower
  assert lower>I(threshold),(i,lower)
 print('refined covered',lo,hi,'worst',worst,flush=True)
# Reflection preference: rational complementary upper vs resultant lower.
from fractions import Fraction as F
Z0=F(1,150)+12*F(70)**2/150**3;U=F(478859,33750);V=F(43956955367,2025000);W=-U;Ff=F(1,4)-Z0
fac=F(3,400000);ell=F(57)
Mup=lambda x:fac*((x-2)*Z0+ell*F(13,35)*Ff+F(12,5)*(F(13,10)*U+F(3,10)*W)/ell+12*V/ell**3+F(1,3))
Mlo=lambda x:fac*F(91,100)*(x-F(2,3))*Z0
assert fac*(59-F(2,3))/4<Mlo(941)
assert Mup(215)<Mlo(785)
print('reflection compliance bounds',float(Mup(215)),float(Mlo(785)),flush=True)
print('Stage 16 refined localization, minimum bracket and reflection passed.',flush=True)
# Explicit sufficient eventual-corner threshold in the scaled transition layer.
vmin=iv.cos(q*215)**2;Tmix=I(0);Tnx=I(0);Tsx=I(0)
for t in [1,2]:
 Di=D*t**3;be=1-cap*t/(Di*c0*Q**2)
 pn=4/(L*c0*Di*be*q**3)/(2*N*N);ps=(2/L)*(I(t)/(2*hx))**2/(2*hy*Di*be*c0*q**4)/(3*N**3)
 Tmix+=iv.sqrt(pn*ps)
 Tnx+=4/(L*c0*Di*be*q**2)/N
 Tsx+=(2/L)*(I(t)/(2*hx))**2/(2*hy*Di*be*c0*q**3)/(2*N*N)
Dtail=(1/vmin+1)*Tnx+q*Tn/vmin**2+2*sr*(q*Tmix/vmin+q*Tder/iv.sqrt(vmin))+r0*Tsx
Mu=I('.00011');assert F(11,100000)>max(fac*(59-F(2,3))/4,Mup(215))
Mder=2*iv.sqrt(Mu*I('.0000075')/(4*hx*hy))
BL=lip+Dtail+r0*Mder
Babs=sum(abs(t) for t in coef)+Tn/vmin+2*sr*Tmix/iv.sqrt(vmin)+r0*Ts+r0*Mu
vprime=q*iv.sin(2*q*5)
Dc=Babs+BL/vprime
print('corner derivative, B upper, delta bound',BL,Babs,Dc,flush=True)
assert Dc<I(100000)
print('Stage 16 explicit corner threshold check passed.',flush=True)
