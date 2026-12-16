"""Stage 21: M8 residual recheck and .58 MPa roller-side upper trial.
Requires mpmath. The remaining M7 and M9 premises are in Stage 20.
"""
from mpmath import iv
iv.dps=55;I=iv.mpf
L=I(1000);b=I(150);a=b/2;E=I(200000);nu=I('.3');c0=1-nu**2;q=iv.pi/L;hx=hy=I(2);D=E/(12*c0)
sinh=lambda z:(iv.exp(z)-iv.exp(-z))/2
cosh=lambda z:(iv.exp(z)+iv.exp(-z))/2
f=lambda e:(e-1+nu)**2*iv.sqrt(1+e)*sinh(q*a*iv.sqrt(1+e))/cosh(q*a*iv.sqrt(1+e))-(e+1-nu)**2*iv.sqrt(1-e)*sinh(q*a*iv.sqrt(1-e))/cosh(q*a*iv.sqrt(1-e))
eta=I(['.9551212297233040','.9551212297233045']);assert f(eta.a)<0 and f(eta.b)>0
rm=q*iv.sqrt(1-eta);rp=q*iv.sqrt(1+eta);beta=(eta-1+nu)/(eta+1-nu)*cosh(rm*a)/cosh(rp*a);den=cosh(rm*a)+beta*cosh(rp*a)
ic=lambda z:2*sinh(z*a)/z
ic2=lambda z:a+sinh(2*z*a)/(2*z)
J=q*q*L/2*(ic2(rm)+beta*(ic(rm+rp)+ic(rm-rp))+beta**2*ic2(rp))/den**2
s0=D*q*q*eta**2;cap=3*s0
sig=I('.58');r=[rm,rp];vv=[I(1),beta];I0=I(0);I1=I(0);I2=I(0);I02=I(0)
for i in range(2):
 for j in range(2):
  c=(ic(r[i]+r[j])+(2*a if i==j else ic(r[i]-r[j])))/2
  s=(ic(r[i]+r[j])-(2*a if i==j else ic(r[i]-r[j])))/2
  z=vv[i]*vv[j]/den**2;I0+=z*c;I1+=z*r[i]*r[j]*s;I2+=z*r[i]**2*r[j]**2*c;I02+=z*r[j]**2*c
N=40
TT=[D*((m*q)**4*I0+I2+2*(m*q)**2*((1-nu)*I1-nu*I02))/((m*q)**2*I0) for m in range(1,N+1)]
AA=[m*m*(t-sig) for m,t in enumerate(TT,1)];BB=[2*m*m*(4*t-sig) for m,t in enumerate(TT,1)];CC=[a+b for a,b in zip(AA,BB)]
assert CC[0]<0 and all(c>0 for c in CC[1:])
assert sig<4*c0*D*q*q and sig<4*s0
assert sig<D*(c0*q*q+2*(1-nu)*(iv.pi/b)**2)
def trial(x):
 c=iv.cos(q*x);z=c*c;LL=[iv.sin(m*q*hx)/hx*iv.cos(m*q*x) for m in range(1,N+1)]
 R=J*I('.0000075')*c0*((x-hx/3)/b+I('.53'))+sum(I('2.25')*l*l/cc for l,cc in zip(LL[1:],CC[1:]))
 assert R>0;d=I('1.5')*LL[0]
 first=CC[0]+d*d/R
 if first<0:return True
 for g in [[z+I(1)/4,-c,I(1)/4],[I(7)/32+5*z/8-z*z/4,c*(-I(3)/4+z/2),I(13)/64-3*z/8,c/8,-I(1)/64]]:
  p=AA[0]*g[0]**2+sum(a*b*gg*gg/cc for a,b,cc,gg in zip(AA[1:],BB[1:],CC[1:],g[1:]))
  h=AA[0]*g[0];ell=g[0]*LL[0]/2+sum((b-2*a)*gg*l/(2*cc) for a,b,cc,gg,l in zip(AA[1:],BB[1:],CC[1:],g[1:],LL[1:]))
  det=CC[0]*p-h*h+(CC[0]*ell*ell+p*d*d-2*h*d*ell)/R
  if det<0:return True
 return False
def check_residual():
 terms=[]
 for j in range(1,65):
  k=j*iv.pi/b;lam=iv.sqrt((1-nu)/2)*k;w=lam*hx;S=(sinh(w)/w)**2
  fm=2*(2*w-1+iv.exp(-2*w))/(2*w)**2;fp=2*(iv.exp(2*w)-1-2*w)/(2*w)**2
  G=(fm-S*iv.exp(-200*lam)+S*iv.exp(-2*lam*(L-100))-fp*iv.exp(-2*lam*L))/(2*lam*(1+iv.exp(-2*lam*L)))
  assert G>0;terms.append((k,G,j))
 def res(y):return sum(2/b*(iv.cos(k*(y+a))*iv.sin(k*hy)/(k*hy)-12*y/b**3*((-1)**j-1)/k**2)**2*G for k,G,j in terms)
 lo=min(res(I([i/4,(i+1)/4])).a for i in range(280));print('uniform residual lower',lo,flush=True);assert lo>I('.53')
if __name__=='__main__':
 check_residual()
 failed=[i for i in range(626,840) if not trial(I([i,i+1]))]
 print('failed cells',failed);assert not failed
 print('All 214 Stage 21 roller cells at .58 certified.')
