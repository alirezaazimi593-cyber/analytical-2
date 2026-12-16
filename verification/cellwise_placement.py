"""Stage 18: exact rational primal cell bounds and interval hard-regime tests.
Requires numpy, scipy, mpmath. Stage 17 witnesses/exclusions are explicit premises.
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


# Exact two-component membrane test: only the candidate solve uses floating point.
from fractions import Fraction as F
import numpy as np
from scipy.sparse import lil_matrix,kron,bmat
from scipy.sparse.linalg import splu
from math import lcm
def mats(X):
 n=len(X);ds=lcm(6,*[b-a for a,b in zip(X,X[1:])]);M=lil_matrix((n,n),dtype=np.int64);K=M.copy();B=M.copy()
 for i,(a,b) in enumerate(zip(X,X[1:])):
  h=b-a
  for j in range(2):
   for k in range(2):
    M[i+j,i+k]+=ds*h*(2 if j==k else 1)//6
    K[i+j,i+k]+=ds//h*(1 if j==k else -1)
    B[i+j,i+k]+=ds//2*(1 if j else -1)
 return [A.tocsc() for A in (M,K,B)],ds
def load(X,x):
 r={};a=x-2;b=x+2
 for i,(l,u) in enumerate(zip(X,X[1:])):
  lo=max(a,l);hi=min(b,u)
  if hi>lo:
   d=F(hi-lo)/4;mid=F(hi+lo)/2
   r[i]=r.get(i,F(0))+d*(u-mid)/(u-l);r[i+1]=r.get(i+1,F(0))+d*(mid-l)/(u-l)
 return r
X=list(range(0,114))+[120,130,145,160,180,200,230,260,300,350,400,500,600,700,800,900,1000]
Y=[-75,-60,-45,-30,-15,0,15,30,40,45,50,54,57,60]+list(range(61,76))
(Mx,Kx,Bx),dx=mats(X);(My,Ky,By),dy=mats(Y)
assert dx==4200 and dy==60
U=20*kron(Kx,My)+7*kron(Mx,Ky);V=20*kron(Mx,Ky)+7*kron(Kx,My)
C=6*kron(Bx,By.T)+7*kron(Bx.T,By)
A=bmat([[U,C],[C.T,V]],format='csr');n=len(X)*len(Y);idx=np.r_[np.arange(len(Y),n),np.arange(n+1,2*n)];A=A[idx,:][:,idx].tocsr();denom=20*dx*dy
assert A.shape==(7568,7568)
lu=splu(A.tocsc().astype(float)/denom);ly=load(Y,F(70));scale=10**7
rows_primal=[[(int(j),int(a)) for j,a in zip(A.indices[A.indptr[i]:A.indptr[i+1]],A.data[A.indptr[i]:A.indptr[i+1]])] for i in range(A.shape[0])]
def cell(l,h):
 m=(l+h)/2;f=np.zeros(len(idx))
 for i,a in load(X,m).items():
  for j,b in ly.items():
   assert i>0;f[(i-1)*len(Y)+j]=float(a*b)
 w=[int(round(x*scale)) for x in lu.solve(f)]
 e=F(sum(wi*sum(a*w[j] for j,a in row) for wi,row in zip(w,rows_primal)),denom*scale**2)
 def work(x):return sum((a*b*w[(i-1)*len(Y)+j]/scale for i,a in load(X,x).items() for j,b in ly.items()),F(0))
 assert not any(l<k+off<h for k in X for off in (-2,2))
 wl,wm,wh=map(work,(l,m,h));bern=min(wl,2*wm-(wl+wh)/2,wh)
 return F(91,100)*F(3,400000)*(2*bern-e)
def bending(N):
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
 Tn=I(0);Ts=I(0);Tb=I(0);Vsum=I(0);Tder=I(0);Q=(N+1)*q
 for t in [1,2]:
  Di=D*t**3;be=1-cap*t/(Di*c0*Q**2);assert be>0
  pn=4/(L*c0*Di*be*q**3)/(2*N*N)
  ps=(2/L)*(I(t)/(2*hx))**2/(2*hy*Di*be*c0*q**4)/(3*N**3)
  Tn+=pn;Ts+=ps;Tb+=iv.sqrt(pn*ps)
  Crel=(4*nu/iv.sqrt((1-nu)*c0)+2+4/c0+2*(1-be))/be
  Vsum+=2*(2+Crel)/(Di*be*c0*Q)
  Tder+=2/L*(I(t)/(2*hx))/(Di*be*c0*iv.sqrt(hy)*q**I('3.5'))*2/(3*I(N)**I('1.5'))
 TC=iv.pi**2/(16*q*q)*4/L*Vsum/iv.sin(iv.pi/4)+Tn+2*sr*Tder
 lip=2*q*sum(j*abs(v) for j,v in enumerate(coef));print('lip, tail central, center',lip,TC,center+I([0,Tn.b]),flush=True)
 assert center+Tn<2
 Z=1/b+12*y*y/b**3
 terms=[]
 for j in range(1,129):
  k=j*iv.pi/b;lam=iv.sqrt((1-nu)/2)*k;w=lam*hx
  fj=iv.sqrt(2/b)*(iv.cos(k*(y+a))*iv.sin(k*hy)/(k*hy)-12*y/b**3*((-1)**j-1)/k**2)
  fm=2*(2*w-1+iv.exp(-2*w))/(2*w)**2;fp=2*(iv.exp(2*w)-1-2*w)/(2*w)**2;sc=(sinh(w)/w)**2
  terms.append((lam,fj**2/(2*lam*(1+iv.exp(-2*lam*L))),fm-fp*iv.exp(-2*lam*L),sc))
 def ML(x):
  x=I(x);return I('.0000075')*c0*((x-hx/3)*Z+sum(c*(f-s*iv.exp(-2*l*x)+s*iv.exp(-2*l*(L-x))) for l,c,f,s in terms))
 def bval(x):
  delta=q*(I(x)-L/2);return sum(v*iv.cos(2*j*delta) for j,v in enumerate(coef))
 return bval,ML,lip,Tn,Ts,Tb,coef

bval,ML,lip,Tn,Ts,Tb,coef=bending(512)
curv=4*q*q*sum(j*j*abs(v) for j,v in enumerate(coef))
assert curv<I('.717802')
def dbval(x):
 z=q*(x-L/2);return -2*q*sum(j*v*iv.sin(2*j*z) for j,v in enumerate(coef))
def lower(l,h):
 m=I((l+h).numerator)/(l+h).denominator/2;w=I((h-l).numerator)/(h-l).denominator
 ml=cell(l,h);ml=I(ml.numerator)/ml.denominator
 return bval(m)-abs(dbval(m))*w/2-curv*w*w/8-Tn/iv.cos(q*I(h.numerator)/h.denominator)**2+r0*ml
for a1,b1,step in [(8,13,4),(70,110,1)]:
 worst=I(1000)
 for i in range(step*a1,step*b1):
  v=lower(F(i,step),F(i+1,step));assert v>I('20.30'),(i,v)
  if v.a<worst.a:worst=v
 print('covered',a1,b1,'worst',worst,flush=True)
# Above the common ceiling: use the full free positive complement, not F1/E7.
x=I(410);y0=I(0);ph=(1+beta)/den
phb=(sinh(rm*hy)/(rm*hy)+beta*sinh(rp*hy)/(rp*hy))/den
bn=ph/iv.sqrt(J)*iv.sin(q*x);bs=q/2*iv.sin(q*hx)/(q*hx)*phb/iv.sqrt(J)*iv.cos(q*x)
sig=I('.503');N=256;Q=(N+1)*q;Tn=I(0);Ts=I(0);Tb=I(0)
assert sig<4*c0*D*q*q and sig<4*s0
for t in [1,2]:
 Di=D*t**3;be=1-sig*t/(Di*c0*Q**2);assert be>0
 pn=4/(L*c0*Di*be*q**3)/(2*N*N)
 ps=(2/L)*(I(t)/(2*hx))**2/(2*hy*Di*be*c0*q**4)/(3*N**3)
 Tn+=pn;Ts+=ps;Tb+=iv.sqrt(pn*ps)
rn=I(0);rs=I(0);rss=I(0)
for m in range(1,N+1):
 sn=iv.sin(m*q*x);cs=iv.cos(m*q*x);hm=iv.sin(m*q*hx)/hx
 for t in [1,2]:
  gn,gm,gs=mode(sig,m,y0,t);rn+=2/L*sn**2*gn;rs+=2/L*(-1)**(t-1)*I(t)/2*hm*sn*cs*gm;rss+=2/L*(I(t)/2*hm*cs)**2*gs
rn+=bn**2/(sig-s0)+I([0,Tn.b]);rs+=bn*bs/(sig-s0)+I([-Tb.b,Tb.b]);rss+=bs**2/(sig-s0)+I([0,Ts.b])
n=I(100000);k=I(500000);M=I('3.555')*I('.0000075')
cn=n*bn**2/(1+n*rn);es=bs-n*rs*bn/(1+n*rn);tt=M+rss-n*rs**2/(1+n*rn);score=cn+k*es**2/(1+k*tt)
margin=score-(sig-s0);print('above ceiling margin',margin,flush=True);assert margin>0

# Two-harmonic common-field trial with a negative first target coefficient.
r=[rm,rp];vv=[I(1),beta];I0=I(0);I1=I(0);I2=I(0);I02=I(0)
for i in range(2):
 for j in range(2):
  c=(ic(r[i]+r[j])+(2*a if i==j else ic(r[i]-r[j])))/2
  s=(ic(r[i]+r[j])-(2*a if i==j else ic(r[i]-r[j])))/2
  z=vv[i]*vv[j]/den**2;I0+=z*c;I1+=z*r[i]*r[j]*s;I2+=z*r[i]**2*r[j]**2*c;I02+=z*r[j]**2*c
Q=2*q;T2=D*(Q**4*I0+I2+2*Q**2*((1-nu)*I1-nu*I02))/(Q**2*I0)
a2=12*J*(3*T2-sig);assert a2>0
phb=(sinh(rm*hy)/(rm*hy)+beta*sinh(rp*hy)/(rp*hy))/den
for yy,xx in [(0,454),(30,446),(50,435),(60,428),(70,421)]:
 Mlo=I('.0000075')*c0*(xx-hx/3)*(1/b+12*I(yy)**2/b**3)
 b2=(3*q*iv.sin(2*q*hx)/(2*q*hx)*phb*iv.cos(2*q*xx))**2
 b1=(3*q/2*iv.sin(q*hx)/(q*hx)*iv.cos(q*xx))**2
 margin=3*J*(cap-sig)+b1/(Mlo+b2/a2)
 print('two-harmonic excluded strip',yy,xx,margin,flush=True);assert margin<0
print('All Stage 18 cell and above-ceiling assertions passed.',flush=True)
