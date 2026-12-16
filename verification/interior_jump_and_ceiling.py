"""Stage 17: exact rational Airy upper stress witnesses and interval localization.
Requires numpy and mpmath. Prior Stage 16 localization is an explicit premise.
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

# Rational complementary energy: no floating arithmetic in the final inequality.
from fractions import Fraction as F
import numpy as np
base=[[1,0,-3,2],[0,1,-2,1],[0,0,3,-2],[0,0,-1,1]]
def der(p,d):
 for _ in range(d):p=[(j+1)*p[j+1] for j in range(len(p)-1)]
 return p
def dot(p,q):
 return sum((a*b/F(i+j+1) for i,a in enumerate(p) for j,b in enumerate(q)),F(0))
def assemble(nodes,fix,load):
 ids=[i for i in range(2*len(nodes)) if i not in fix];ix={j:i for i,j in enumerate(ids)};n=len(ids)
 K=[np.full((n,n),F(0),dtype=object) for _ in range(3)];l=[np.full(n,F(0),dtype=object) for _ in range(3)]
 for i,(a,b) in enumerate(zip(nodes,nodes[1:])):
  h=F(b-a);p=[[F(c)*(h if j%2 else 1) for c in base[j]] for j in range(4)];g=load(a,b)
  for d in range(3):
   pd=[[c/h**d for c in der(v,d)] for v in p]
   for j in range(4):
    if 2*i+j not in ix:continue
    J=ix[2*i+j];l[d][J]+=h*dot(pd[j],g)
    for k in range(4):
     if 2*i+k in ix:K[d][J,ix[2*i+k]]+=h*dot(pd[j],pd[k])
 return K,l
def airy(x,y,X,Y,bound):
 assert x-2 in X and x+2 in X and y-2 in Y and y+2 in Y
 mx,lx=assemble(X,[1,2*len(X)-2,2*len(X)-1],lambda a,b:[F(1)] if b<=x-2 else [F(0)] if a>=x+2 else [F(x+2-a,4),-F(b-a,4)])
 my,ly=assemble(Y,[0,1,2*len(Y)-2,2*len(Y)-1],lambda a,b:[F(1,4)] if a>=y-2 and b<=y+2 else [F(0)])
 K=np.kron(mx[0],my[2])+np.kron(mx[2],my[0])+2*np.kron(mx[1],my[1]);f=np.kron(lx[0],ly[2])-F(3,10)*np.kron(lx[2],ly[0])
 c=np.linalg.solve(np.array(K,float),-np.array(f,float))
 cr=np.array([F(round(v*10**9),10**9) for v in c],dtype=object)
 energy=F(x,4)-F(1,6)+2*(f@cr)+cr@(K@cr)
 assert energy<F(bound)
 print('Airy exact rational energy',x,y,float(energy),'less than',bound,flush=True)
airy(20,70,[0,3,8,13,18,22,27,35,50,75,110,170,250,400],[-75,-60,-40,-20,0,20,40,50,60,64,68,72,75],'1.174')
airy(410,0,[0,40,100,160,220,280,330,360,380,390,400,408,412,420,430,450,480,520,600,800],[-75,-60,-40,-20,-10,-5,-2,2,5,10,20,40,60,75],'3.555')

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
 return bval,ML,lip,Tn,Ts,Tb

def cover(bval,ML,lip,Tn,lo,hi,step):
 worst=I(1000)
 for i in range(step*lo,step*hi):
  left=I(i)/step;mid=left+I(1)/(2*step)
  lower=bval(mid)-lip/(2*step)-Tn/iv.cos(q*hi)**2+r0*ML(left)
  if lower.a<worst.a:worst=lower
  assert lower>I('20.30'),(i,lower)
 print('covered',lo,hi,'worst',worst,flush=True)
bval,ML,lip,Tn,Ts,Tb=bending(512)
x=I(20);v=iv.cos(q*x)**2;u=1-v
upper=bval(x)+(u*Tn+2*sr*iv.sin(q*x)*iv.cos(q*x)*Tb+r0*v*Ts)/v+r0*I('.0000075')*I('1.174')
print('upper witness B20',upper,flush=True);assert upper<I('20.30')
cover(bval,ML,lip,Tn,5,8,16)
bval,ML,lip,Tn,Ts,Tb=bending(256)
for lo,hi,step in [(110,125,4),(125,150,2),(150,215,1)]:
 cover(bval,ML,lip,Tn,lo,hi,step)

# Above the common ceiling: use the full free positive complement, not F1/E7.
x=I(410);y0=I(0);ph=(1+beta)/den
phb=(sinh(rm*hy)/(rm*hy)+beta*sinh(rp*hy)/(rp*hy))/den
bn=ph/iv.sqrt(J)*iv.sin(q*x);bs=q/2*iv.sin(q*hx)/(q*hx)*phb/iv.sqrt(J)*iv.cos(q*x)
sig=I('.500');N=256;Q=(N+1)*q;Tn=I(0);Ts=I(0);Tb=I(0)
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
lo=I(467);Mlo=I('.0000075')*c0*(lo-hx/3)/b
U=cap+3*q*q*(iv.sin(q*hx)/(q*hx))**2/(4*J)*iv.cos(q*lo)**2/Mlo
print('central strip upper',U,flush=True);assert U<sig
print('All Stage 17 exact rational and interval certificates passed.',flush=True)
