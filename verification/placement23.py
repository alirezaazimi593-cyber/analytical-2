"""Stage 23: adaptive positive pinned-gap certificates N7–N8.
Requires NumPy and SciPy. Run roller_upper_certificate.py for M8 recheck.
Only the interval sign of the rational-weight trial establishes exclusion.
"""
import numpy as np
from scipy.optimize import minimize
from fractions import Fraction as F
from math import comb
import outward22 as iv
import constants22 as U
I=U.I;q=U.q;J=U.J;b=U.b;hx=U.hx;c0=U.c0
import sys
upper='--upper' in sys.argv
sig=I('.583' if upper else '.523');N=40
assert sig<4*c0*U.D*q*q and sig<4*U.s0
assert sig<U.D*(c0*q*q+2*(1-U.nu)*(iv.pi/b)**2)
TT=U.TT;AA=[m*m*(t-sig) for m,t in enumerate(TT,1)];BB=[2*m*m*(4*t-sig) for m,t in enumerate(TT,1)];CC=[a+b for a,b in zip(AA,BB)];assert CC[0]<0 and all(c>0 for c in CC[1:])
def odd(m):
 k=m*q
 return U.L*b/2*(9*U.D*(k**4/3+2*(1-U.nu)*k**2/U.a**2)-sig*k**2)/J
OD=[odd(m) for m in range(1,N+1)]
assert all(z>0 for z in OD)
of=np.array([z.mid for z in OD])
# Complete transverse sine/cosine pairs, common only above gap degree.
trans=[(2*j*iv.pi/b) for j in range(1,51)]
wt=[2*(iv.sin(2*t)/(2*t))**2 for t in trans]
def periodic(m):
 k=m*q
 def energy(t):
  return (U.L*b/2)*(9*U.D*(k**2+t**2)**2-3*sig*k**2)/J
 return I('2.25')*(1/energy(I(0))+sum(w/energy(t) for w,t in zip(wt,trans)))
pw=[periodic(m) for m in range(18,401)]
pf=np.array([v.mid for v in pw[:23]])
# 191..392 mm implies sin(theta) > .56.
assert iv.sin(191*q)>I('.56') and 392*q<iv.pi/2
tail=I(0)
for start in range(41,401,12):
 terms=[pw[m-18]*(iv.sin(2*m*q)/2)**2 for m in range(start,start+12)]
 tail+=iv.pair(min(t.l for t in terms),min(t.l for t in terms))*(6-1/(2*I('.56')))
assert tail>0
pp=14
coef=[]
for j in range(pp+1):
 p=[F(0)]*(pp+1)
 for i in range(j+1):
  for l in range(pp-j+1):p[i+l]+=F(comb(pp,j)*comb(j,i)*comb(pp-j,l)*(-1)**l,2**pp)
 c=[]
 for k in range(3):
  row=[F(0)]*N
  for i,t in enumerate(p):
   z=i+k
   for l in range(z//2+1):row[z-2*l]+=t*F(comb(z,l)-(comb(z,l-1) if l else 0),2**z)
  c.append(row)
 coef.append(c)
cf=np.array(coef,float);A=np.array([float(t.mid) for t in AA]);B=np.array([float(t.mid) for t in BB]);C=A+B;Q=np.arange(1,N+1)*np.pi/1000;Jf=float(J.mid)
def candidate(x,y):
 c=np.cos(Q[0]*x);Z=(cf[:,2,:]-2*c*cf[:,1,:]+c*c*cf[:,0,:]).T
 Lm=np.sin(2*Q)/2*np.cos(Q*x);d=1.5*Lm[0];den=Jf*7.5e-6*.91*((x-2/3)*(1/150+12*y*y/150**3)+.53)+np.sum(2.25*Lm[1:17]**2/C[1:17])
 den+=np.sum(2.25*Lm[:17]**2/of[:17])*(y/75)**2+pf@Lm[17:]**2+tail.mid
 pd=np.r_[A[0],A[1:]*B[1:]/C[1:]];ell=np.r_[Lm[0]/2,(B[1:]-2*A[1:])/(2*C[1:])*Lm[1:]]@Z;h=A[0]*Z[0];Pmat=Z.T@(pd[:,None]*Z)+np.outer(ell,ell)/den;cross=h+d*ell/den;first=C[0]+d*d/den
 best=(first,1,np.zeros(pp+1))

 for sign in [-1,1]:
  try:
   from scipy.optimize import nnls
   H=np.linalg.cholesky(Pmat)
   w=nnls(H.T,np.linalg.solve(H,-sign*cross),maxiter=500)[0]
   f=first+2*sign*cross@w+w@Pmat@w
   if f<best[0]:best=(f,sign,w)
   continue
  except (RuntimeError,np.linalg.LinAlgError):pass
  fun=lambda w:first+2*sign*cross@w+w@Pmat@w
  jac=lambda w:2*(sign*cross+Pmat@w)
  r=minimize(fun,np.zeros(pp+1),jac=jac,bounds=[(0,1000)]*(pp+1),method='L-BFGS-B',options={'ftol':1e-12,'gtol':1e-8,'maxiter':500})
  if r.fun<best[0]:best=(r.fun,sign,r.x)
 return best
from functools import lru_cache
sn=[iv.sin(m*q*hx)/hx for m in range(1,N+1)]
def harmonics(x):
 t=q*x
 r=(t.h-t.l+1)//2
 z=iv.pair((t.h+t.l)//2,(t.h+t.l)//2)
 c=iv.cos(z)
 a,b=I(1),c
 for m in range(1,N+1):
  yield sn[m-1]*(b+iv.pair(-m*r,m*r))
  a,b=b,2*c*b-a
@lru_cache(maxsize=32)
def contract(weights):
 ff=lambda a:I(a.numerator)/a.denominator
 return [[ff(sum((weights[j]*coef[j][k][m] for j in range(pp+1)),F(0))) for k in range(3)] for m in range(pp+3)]
def cert(l,h,y,data):
 f,sign,ww=data
 if f>=0:ww=np.zeros(pp+1);sign=1
 weights=[F(round(t*10**7),10**7) for t in ww];assert min(weights)>=0
 x=I([str(l),str(h)]);c=iv.cos(q*x);LL=list(harmonics(x))
 R=J*I('.0000075')*c0*((x-hx/3)*(1/b+12*I(str(y))**2/b**3)+I('.53'))+sum(I('2.25')*z*z/cc for z,cc in zip(LL[1:17],CC[1:17]));assert R>0
 R+=sum(I('2.25')*z**2/o for z,o in zip(LL[:17],OD))*(I(str(y))/75)**2
 R+=tail+sum(v*z**2 for v,z in zip(pw,LL[17:]))
 d=I('1.5')*LL[0]
 if CC[0]+d*d/R<0:return True
 if f>=0:return False
 g=[u-2*c*t+c*c*r for r,t,u in contract(tuple(weights))]
 p=AA[0]*g[0]**2+sum(a*b*gg*gg/cc for a,b,cc,gg in zip(AA[1:],BB[1:],CC[1:],g[1:]))
 cross=AA[0]*g[0];ell=g[0]*LL[0]/2+sum((b-2*a)*gg*z/(2*cc) for a,b,cc,gg,z in zip(AA[1:],BB[1:],CC[1:],g[1:],LL[1:]))
 return bool(CC[0]+2*sign*cross+p+(sign*d+ell)**2/R<0)
def cover(l,h,y,data=None,depth=0):
 if data is None or depth==3:data=candidate((l+h)/2,y)
 assert 191<=l<h<=392
 if cert(l,h,y,data):return True
 if depth>=10:return False
 m=(l+h)/2
 return cover(l,m,y,data,depth+1) and cover(m,h,y,data,depth+1)
if __name__=='__main__':
 import sys
 ranges=[(195,388,0)] if upper else [(191,195,0),(388,392,0),(195,205,30),(373,388,30),(205,228,50),(336,373,50),(228,265,60),(300,336,60),(265,300,61)]
 failures=[]
 for lo,hi,yy in ranges:
  bad=[x for x in range(lo,hi) if not cover(x,x+1,yy)]
  print('gap certificate',lo,hi,yy,'failed:',bad,flush=True);failures+=bad
 assert not failures
 print('All requested Stage 23 adaptive gap certificates passed.')
