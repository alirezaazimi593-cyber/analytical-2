"""Stage 21: adaptive positive pinned-gap certificates N7–N8.
Requires NumPy, SciPy, mpmath. Run roller_upper_certificate.py for M8 recheck.
Only the interval sign of the rational-weight trial establishes exclusion.
"""
import numpy as np
from scipy.optimize import minimize
from fractions import Fraction as F
from math import comb
from mpmath import iv
import roller_upper_certificate as U
I=U.I;q=U.q;J=U.J;b=U.b;hx=U.hx;c0=U.c0
sig=I('.523');N=40
TT=U.TT;AA=[m*m*(t-sig) for m,t in enumerate(TT,1)];BB=[2*m*m*(4*t-sig) for m,t in enumerate(TT,1)];CC=[a+b for a,b in zip(AA,BB)];assert CC[0]<0 and all(c>0 for c in CC[1:])
pp=6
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
 Lm=np.sin(2*Q)/2*np.cos(Q*x);d=1.5*Lm[0];den=Jf*7.5e-6*.91*((x-2/3)*(1/150+12*y*y/150**3)+.53)+np.sum(2.25*Lm[1:]**2/C[1:])
 pd=np.r_[A[0],A[1:]*B[1:]/C[1:]];ell=np.r_[Lm[0]/2,(B[1:]-2*A[1:])/(2*C[1:])*Lm[1:]]@Z;h=A[0]*Z[0];Pmat=Z.T@(pd[:,None]*Z)+np.outer(ell,ell)/den;cross=h+d*ell/den;first=C[0]+d*d/den
 best=(first,1,np.zeros(pp+1))
 if first<0:return best
 for sign in [1,-1]:
  fun=lambda w:first+2*sign*cross@w+w@Pmat@w
  jac=lambda w:2*(sign*cross+Pmat@w)
  r=minimize(fun,np.zeros(pp+1),jac=jac,bounds=[(0,1000)]*(pp+1),method='L-BFGS-B',options={'ftol':1e-12,'gtol':1e-8,'maxiter':500})
  if r.fun<best[0]:best=(r.fun,sign,r.x)
 return best
def cert(l,h,y):
 f,sign,ww=candidate((l+h)/2,y)
 if f>=0:return False
 weights=[F(round(t*10**7),10**7) for t in ww];assert min(weights)>=0
 x=I([str(l),str(h)]);c=iv.cos(q*x);LL=[iv.sin(m*q*hx)/hx*iv.cos(m*q*x) for m in range(1,N+1)]
 R=J*I('.0000075')*c0*((x-hx/3)*(1/b+12*I(str(y))**2/b**3)+I('.53'))+sum(I('2.25')*z*z/cc for z,cc in zip(LL[1:],CC[1:]));assert R>0
 d=I('1.5')*LL[0]
 if CC[0]+d*d/R<0:return True
 ff=lambda a:I(a.numerator)/a.denominator
 g=[]
 for m in range(N):
  v=[sum((weights[j]*coef[j][k][m] for j in range(pp+1)),F(0)) for k in range(3)]
  g.append(ff(v[2])-2*c*ff(v[1])+c*c*ff(v[0]))
 p=AA[0]*g[0]**2+sum(a*b*gg*gg/cc for a,b,cc,gg in zip(AA[1:],BB[1:],CC[1:],g[1:]))
 cross=AA[0]*g[0];ell=g[0]*LL[0]/2+sum((b-2*a)*gg*z/(2*cc) for a,b,cc,gg,z in zip(AA[1:],BB[1:],CC[1:],g[1:],LL[1:]))
 return bool(CC[0]+2*sign*cross+p+(sign*d+ell)**2/R<0)
def cover(l,h,y,depth=0):
 if cert(l,h,y):return True
 if depth>=6:return False
 m=(l+h)/2
 return cover(l,m,y,depth+1) and cover(m,h,y,depth+1)
if __name__=='__main__':
 import sys
 ranges=[tuple(map(int,sys.argv[1:]))] if len(sys.argv)>1 else [(113,180,0),(180,395,69),(180,230,60),(325,395,60)]
 for lo,hi,yy in ranges:
  bad=[x for x in range(lo,hi) if not cover(x,x+1,yy)]
  print('gap certificate',lo,hi,yy,'failed:',bad,flush=True);assert not bad
 print('All requested Stage 21 adaptive gap certificates passed.')
