"""Stage 21: exact rational reflection comparison N3–N4.
Requires NumPy and SciPy. Floating solve selects candidate Hermite coefficients;
all energy evaluations and the full-interval Bernstein signs use Fraction.
"""
import numpy as np
from scipy.sparse import lil_matrix,kron
from scipy.sparse.linalg import spsolve
from fractions import Fraction as F
from math import comb
X=list(map(F,[0,20,40,60,80,100,115,125,135,140,145,148,150,152,155,160,165,175,185,200,220,250,280,300]))
frac=[F(t,100) for t in (0,15,30,45,60,70,80,86,90,93,95,97,98,99,100)]
def Ynodes(y):
 return [-75+(y+73)*f for f in frac]+[y,y+2]+[y+2+(73-y)*f for f in [1-f for f in frac[::-1]][1:]]
base=[[1,0,-3,2],[0,1,-2,1],[0,0,3,-2],[0,0,-1,1]]
def der(p,d):
 for _ in range(d):p=[(j+1)*p[j+1] for j in range(len(p)-1)]
 return p
def dot(p,q):
 return sum((a*b/F(i+j+1) for i,a in enumerate(p) for j,b in enumerate(q)),F(0))
def assemble(nodes,load):
 n=2*len(nodes);K=[np.full((n,n),F(0),dtype=object) for _ in range(3)];l=[np.full(n,F(0),dtype=object) for _ in range(3)]
 for i,(a,b) in enumerate(zip(nodes,nodes[1:])):
  h=b-a;p=[[F(c)*(h if j%2 else 1) for c in base[j]] for j in range(4)];g=load(a,b)
  for d in range(3):
   pd=[[c/h**d for c in der(v,d)] for v in p]
   for j in range(4):
    l[d][2*i+j]+=h*dot(pd[j],g)
    for k in range(4):K[d][2*i+j,2*i+k]+=h*dot(pd[j],pd[k])
 return K,l
mx,lx=assemble(X,lambda a,b:[F(1)] if b<=148 else [F(0)] if a>=152 else [F(152-a,4),-F(b-a,4)])
XX=[lil_matrix(np.array(t,float)).tocsc() for t in mx]
def HG(Y,y):
 z=Y+75;k=12*y/F(150**3);c=F(1,150)-75*k;d=max(Y-y+2,F(0));e=max(Y-y-2,F(0))
 return (d*d-e*e)/8-c*z*z/2-k*z**3/6,(d-e)/4-c*z-k*z*z/2
def boundary(y):
 Y=Ynodes(y);nx=2*len(X);ny=2*len(Y);C=np.zeros((nx,ny),dtype=object);C[:]=F(0)
 for j,t in enumerate(Y):
  H,G=HG(t,y);C[0,2*j]=-H;C[0,2*j+1]=-G
 return C
def make(y):
 Y=Ynodes(y);my,ly=assemble(Y,lambda a,b:[F(1,4)] if a>=y-2 and b<=y+2 else [F(0)])
 YY=[lil_matrix(np.array(t,float)).tocsc() for t in my];K=kron(XX[0],YY[2])+kron(XX[2],YY[0])+2*kron(XX[1],YY[1]);K=K.tocsr()
 f=np.array(np.kron(lx[0],ly[2])-F(3,10)*np.kron(lx[2],ly[0]),float)
 C=boundary(y);nx,ny=C.shape;idx=np.array([i*ny+j for i in range(2,nx-2) for j in range(2,ny-2)])
 c=spsolve(K[idx,:][:,idx].tocsc(),(-f-K@np.array(C,float).ravel())[idx])
 C.flat[idx]=[F(round(t*10**8),10**8) for t in c]
 return C
def energy(y,C0):
 Y=Ynodes(y);C=C0.copy();C[0,:]=boundary(y)[0,:];my,ly=assemble(Y,lambda a,b:[F(1,4)] if a>=y-2 and b<=y+2 else [F(0)])
 def prod(A,C):
  return np.array([sum((a*C[j,:] for j,a in enumerate(row) if a),np.zeros(C.shape[1],dtype=object)) for row in A],dtype=object)
 e=F(150,4)-F(1,6)+2*(lx[0]@C@ly[2]-F(3,10)*lx[2]@C@ly[0])
 for AA,BB,mult in [(mx[0],my[2],1),(mx[2],my[0],1),(mx[1],my[1],2)]:e+=mult*sum((C*prod(BB,prod(AA,C).T).T).flat)
 return e
def threshold(y):
 return (F(91,100)*(626-F(2,3))-224)*(F(1,150)+12*y*y/F(150**3))+F(91,100)*F(53,100)
def poly_bern(values):
 n=len(values)-1;d=list(values);a=[d[0]]
 for k in range(1,n+1):
  d=[(d[i+1]-d[i])*F(n,k) for i in range(len(d)-1)];a.append(d[0])
 p=[a[-1]]
 for k in range(n-1,-1,-1):
  z=[F(0)]*(len(p)+1)
  for j,v in enumerate(p):z[j]-=F(k,n)*v;z[j+1]+=v
  z[0]+=a[k];p=z
 return [sum((p[j]*F(comb(i,j),comb(n,j)) for j in range(i+1)),F(0)) for i in range(n+1)]
def prove_cell(lo,hi):
 lo,hi=F(lo),F(hi);C1=make(lo);C2=make(hi);val=[]
 for i in range(16):
  y=lo+(hi-lo)*F(i,15);d=(73+y)**3*(73-y)**3
  C=(1-F(i,15))*C1+F(i,15)*C2
  val.append((threshold(y)-energy(y,C)-F(1,2))*d)
 bern=poly_bern(val)
 print('reflection cell',float(lo),float(hi),'min normalized numerator',float(min(bern)/(73**6)),flush=True)
 return min(bern)>0
if __name__=='__main__':
 for j in range(0,50,5):assert prove_cell(j,j+5),j
 print('All ten Stage 21 rational reflection cells certified.')
