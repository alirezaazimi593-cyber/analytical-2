"""Stage 20: refined weak and hard placement certificates.
Requires numpy, scipy, mpmath. Stages 19 and 14 exclusions are explicit premises.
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
X2=list(range(0,141))+[144,150,160,180,200,220,240,260,280,300,330,360,400,460,520,600,700,800,1000,1200,1400,1600,1800,2000]
Y2=sorted(set(list(range(-150,81,10))+[84,88,92,96,100,104,108,112,116,118,120]+list(range(121,151))))
X=[F(x,2) for x in X2];Y=[F(y,2) for y in Y2]
(Mx,Kx,Bx),dx=mats(X2);(My,Ky,By),dy=mats(Y2)
assert dx==1200 and dy==60
U=20*kron(Kx,My)+7*kron(Mx,Ky);V=20*kron(Mx,Ky)+7*kron(Kx,My)
C=6*kron(Bx,By.T)+7*kron(Bx.T,By)
A=bmat([[U,C],[C.T,V]],format='csr');n=len(X)*len(Y);idx=np.r_[np.arange(len(Y),n),np.arange(n+1,2*n)];A=A[idx,:][:,idx].tocsr();denom=20*dx*dy
assert A.shape==(21384,21384)
lu=splu(A.tocsc().astype(float)/denom);ly=load(Y,F(70));scale=10**7
rowbound=max(sum(abs(int(a)) for a in A.data[A.indptr[i]:A.indptr[i+1]]) for i in range(A.shape[0]))
def cell(l,h):
 m=(l+h)/2;f=np.zeros(len(idx))
 for i,a in load(X,m).items():
  for j,b in ly.items():
   assert i>0;f[(i-1)*len(Y)+j]=float(a*b)
 w=[int(round(x*scale)) for x in lu.solve(f)]
 assert rowbound*max(map(abs,w))<2**63
 aw=A@np.array(w,dtype=np.int64)
 e=F(sum(wi*int(ai) for wi,ai in zip(w,aw)),denom*scale**2)
 def work(x):return sum((a*b*w[(i-1)*len(Y)+j]/scale for i,a in load(X,x).items() for j,b in ly.items()),F(0))
 assert not any(l<k+off<h for k in X for off in (-2,2))
 wl,wm,wh=map(work,(l,m,h));bern=min(wl,2*wm-(wl+wh)/2,wh)
 return [F(91,100)*F(3,400000)*(2*z-e) for z in (wl,2*wm-(wl+wh)/2,wh)]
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


from scipy.sparse import csr_matrix
from scipy.sparse.linalg import spsolve
def airy_energy(x,XX,YY,y,bound):
 mx,lx=assemble(XX,[1,2*len(XX)-2,2*len(XX)-1],lambda a,b:[F(1)] if b<=x-2 else [F(0)] if a>=x+2 else [F(x+2-a)/4,-F(b-a)/4])
 my,ly0=assemble(YY,[0,1,2*len(YY)-2,2*len(YY)-1],lambda a,b:[F(1,4)] if a>=y-2 and b<=y+2 else [F(0)])
 AX=[csr_matrix(np.array(k,float)) for k in mx];AY=[csr_matrix(np.array(k,float)) for k in my]
 kk=kron(AX[0],AY[2])+kron(AX[2],AY[0])+2*kron(AX[1],AY[1])
 ff=np.array(np.kron(lx[0],ly0[2])-F(3,10)*np.kron(lx[2],ly0[0]),float)
 c=spsolve(kk.tocsc(),-ff);S=10**9
 cr=np.array([int(round(v*S)) for v in c],dtype=object).reshape(len(lx[0]),len(ly0[0]))
 def exact_prod(A,C):
  return np.array([sum((a*C[j,:] for j,a in enumerate(row) if a),np.zeros(C.shape[1],dtype=object)) for row in A],dtype=object)
 energy=F(x,4)-F(1,6)+2*(lx[0]@cr@ly0[2]-F(3,10)*lx[2]@cr@ly0[0])/S
 for AA,BB,mult in [(mx[0],my[2],1),(mx[2],my[0],1),(mx[1],my[1],2)]:
  vv=exact_prod(BB,exact_prod(AA,cr).T).T;energy+=mult*sum((cr*vv).flat)/S**2
 print('Airy rational witness',x,y,float(energy),flush=True);assert energy<F(bound)
XX=sorted(set(list(range(0,61))+[65,70,80,90,100,120,140,170,210,270,350,450,600,800,1000,28,32]+[F(30)+F(i,2) for i in range(-10,11)]))
YY=sorted(set([-75,-70,-65,-60,-55,-50,-45,-40,-35,-30,-25,-20,-15,-10,-5,0,5,10,15,20,25,30,35,40,45,48,50,53,56,58,60,62,64,65,66,67,68,69,70,71,72,73,74,75]+[F(i,2) for i in range(132,151)]))
assert len(XX)==86 and len(YY)==53
airy_energy(30,XX,YY,70,'1.478747')
airy_energy(325,[0,40,100,160,220,260,280,300,310,315,320,323,327,330,335,345,365,400,450,520,650,800],[-75,-60,-40,-20,-10,-5,-2,2,5,10,20,40,60,75],0,'3')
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
third=8*q**3*sum(j**3*abs(v) for j,v in enumerate(coef))
def lower2(l,h):
 m=I((l+h).numerator)/(l+h).denominator/2;w=I((h-l).numerator)/(h-l).denominator
 vals=[I(t.numerator)/t.denominator for t in cell(l,h)]
 p=bval(m);z=q*(m-L/2)
 d=-2*q*sum(j*v*iv.sin(2*j*z) for j,v in enumerate(coef))
 dd=-4*q*q*sum(j*j*v*iv.cos(2*j*z) for j,v in enumerate(coef))
 tail=Tn/iv.cos(q*I(h.numerator)/h.denominator)**2
 return min((p+d*offset+dd*w*w/8*sg+r0*vv).a for offset,sg,vv in zip([-w/2,I(0),w/2],[1,-1,1],vals))-third*w**3/48-tail
x=I(30);v=iv.cos(q*x)**2;u=1-v
upper=bval(x)+(u*Tn+2*sr*iv.sin(q*x)*iv.cos(q*x)*Tb+r0*v*Ts)/v+r0*I('.0000075')*I('1.478747')
print('B30 upper',upper,flush=True);assert upper<I('20.208')
for i in range(75,173):
 val=lower2(F(i,4),F(i+1,4));assert val>I('20.1686'),(i,val)
 if i<84 or i>=159:assert val>I('20.208'),(i,val)
print('Stage 20 weak placement assertions passed.',flush=True)

# 512-mode positive-complement lower stability witness above sigma_C.
x=I(325);y0=I(0);ph=(1+beta)/den
phb=(sinh(rm*hy)/(rm*hy)+beta*sinh(rp*hy)/(rp*hy))/den
bn=ph/iv.sqrt(J)*iv.sin(q*x);bs=q/2*iv.sin(q*hx)/(q*hx)*phb/iv.sqrt(J)*iv.cos(q*x)
sig=I('.523');N=512;Q=(N+1)*q;Tn=I(0);Ts=I(0);Tb=I(0)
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
n=I(100000);k=I(500000);M=I('.0000225')
cn=n*bn**2/(1+n*rn);es=bs-n*rs*bn/(1+n*rn);tt=M+rss-n*rs**2/(1+n*rn);score=cn+k*es**2/(1+k*tt)
margin=score-(sig-s0);print('above ceiling margin',margin,flush=True);assert margin>0
# Uniform residual membrane lower contribution (I2), x>=100, all y.
terms=[]
for j in range(1,65):
 k=j*iv.pi/b;lam=iv.sqrt((1-nu)/2)*k;w=lam*hx;S=(sinh(w)/w)**2
 fm=2*(2*w-1+iv.exp(-2*w))/(2*w)**2;fp=2*(iv.exp(2*w)-1-2*w)/(2*w)**2
 G=(fm-S*iv.exp(-200*lam)+S*iv.exp(-2*lam*(L-100))-fp*iv.exp(-2*lam*L))/(2*lam*(1+iv.exp(-2*lam*L)))
 assert G>0;terms.append((k,G,j))
def res(y):
 return sum(2/b*(iv.cos(k*(y+a))*iv.sin(k*hy)/(k*hy)-12*y/b**3*((-1)**j-1)/k**2)**2*G for k,G,j in terms)
lo=min(res(I([i/4,(i+1)/4])).a for i in range(0,280))
print('uniform residual lower',lo,flush=True);assert lo>I('.53')
# Coupled pinned-gap above-ceiling upper matrix. All y, all stiffnesses.
sig=I('.523');r=[rm,rp];vv=[I(1),beta];I0=I(0);I1=I(0);I2=I(0);I02=I(0)
for i in range(2):
 for j in range(2):
  c=(ic(r[i]+r[j])+(2*a if i==j else ic(r[i]-r[j])))/2
  s=(ic(r[i]+r[j])-(2*a if i==j else ic(r[i]-r[j])))/2
  z=vv[i]*vv[j]/den**2;I0+=z*c;I1+=z*r[i]*r[j]*s;I2+=z*r[i]**2*r[j]**2*c;I02+=z*r[j]**2*c
N=19
TT=[D*((m*q)**4*I0+I2+2*(m*q)**2*((1-nu)*I1-nu*I02))/((m*q)**2*I0) for m in range(1,N+1)]
AA=[m*m*(t-sig) for m,t in enumerate(TT,1)];BB=[2*m*m*(4*t-sig) for m,t in enumerate(TT,1)];CC=[a+b for a,b in zip(AA,BB)]
assert CC[0]<0 and all(c>0 for c in CC[1:])
def trial(x,yy):
 c=iv.cos(q*x);z=c*c;LL=[iv.sin(m*q*hx)/hx*iv.cos(m*q*x) for m in range(1,N+1)]
 R=J*I('.0000075')*c0*((x-hx/3)*(1/b+12*I(yy)**2/b**3)+I('.53'))+sum(I('2.25')*l*l/cc for l,cc in zip(LL[1:],CC[1:]))
 assert R>0;d=I('1.5')*LL[0]
 for g in [[z+I(1)/4,-c,I(1)/4],[I(7)/32+5*z/8-z*z/4,c*(-I(3)/4+z/2),I(13)/64-3*z/8,c/8,-I(1)/64]]:
  p=AA[0]*g[0]**2+sum(a*b*gg*gg/cc for a,b,cc,gg in zip(AA[1:],BB[1:],CC[1:],g[1:]))
  h=AA[0]*g[0];ell=g[0]*LL[0]/2+sum((b-2*a)*gg*l/(2*cc) for a,b,cc,gg,l in zip(AA[1:],BB[1:],CC[1:],g[1:],LL[1:]))
  first=CC[0]+d*d/R;det=CC[0]*p-h*h+(CC[0]*ell*ell+p*d*d-2*h*d*ell)/R
  if first<0 or det<0:return True
 return False

for yy,l,h in [(0,395,626),(30,380,659),(50,355,900),(60,339,900)]:
 assert all(trial(I([i,i+1]),yy) for i in range(l,h))
 print('verified strip',yy,l,h,flush=True)
print('All Stage 20 reference assertions passed.',flush=True)
