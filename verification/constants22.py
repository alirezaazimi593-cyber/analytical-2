"""Stage 22: constants from the Stage 21 roller trial.
Uses outward22. The remaining M7 and M9 premises are in Stage 20.
"""
import outward22 as iv
I=iv.mpf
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
