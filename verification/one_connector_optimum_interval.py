"""Stage 12: interval certificate of a continuum normal-shear optimum.
Requires mpmath. All finite arithmetic for the certificate uses iv intervals.
The derivative estimates, contact and global comparison proofs are in Stage 12.
"""
from mpmath import iv, mp
iv.dps=45
mp.dps=50
I=iv.mpf
L=I(1000);b=I(150); E=I(200000); nu=I('0.3');c=1-nu**2;q=iv.pi/L; a=b/2; D1=E/(12*c); D2=8*D1; t1=I(1);t2=I(2)
elo=I('0.95512122972330');ehi=I('0.95512122972331')
h=1-nu
def tanh(z):return (iv.exp(z)-iv.exp(-z))/(iv.exp(z)+iv.exp(-z))
def cosh(z):return (iv.exp(z)+iv.exp(-z))/2
def sinh(z):return (iv.exp(z)-iv.exp(-z))/2
def f(e):return (e-h)**2*iv.sqrt(1+e)*tanh(q*a*iv.sqrt(1+e))-(e+h)**2*iv.sqrt(1-e)*tanh(q*a*iv.sqrt(1-e))
assert f(elo)<0 and f(ehi)>0
eta=I([elo.a,ehi.b]);rm=q*iv.sqrt(1-eta);rp=q*iv.sqrt(1+eta);beta=(eta-h)/(eta+h)*cosh(rm*a)/cosh(rp*a);den=cosh(rm*a)+beta*cosh(rp*a)
def phi(y):return (cosh(rm*y)+beta*cosh(rp*y))/den
def dphi(y):return (rm*sinh(rm*y)+beta*rp*sinh(rp*y))/den
def intcos(z):return 2*sinh(z*a)/z
def intcos2(z):return a+sinh(2*z*a)/(2*z)
J=t1*q*q*L/2*(intcos2(rm)+2*beta*(intcos(rm+rp)+intcos(rm-rp))/2+beta**2*intcos2(rp))/den**2
s0=D1*q*q*eta**2;s2=4*s0;cap=3*s0
print('eta bracket',eta,'s0',s0,'J',J)
# Complex anchored-exponential 4x4 diagonal Green; pivot by lower magnitude.
def sqrt_real_or_imag(x):
    if x.a>0:return iv.mpc(iv.sqrt(x),0)
    if x.b<0:return iv.mpc(0,iv.sqrt(-x))
    raise ValueError('root sign ambiguous')
def solve(A,b):
    A=[list(row)+[rhs] for row,rhs in zip(A,b)];n=len(A)
    for j in range(n):
        k=max(range(j,n),key=lambda k:float(abs(A[k][j]).a));A[j],A[k]=A[k],A[j]
        assert abs(A[j][j]).a>0
        for k in range(j+1,n):
            f=A[k][j]/A[j][j]
            for l in range(j+1,n+1):A[k][l]-=f*A[j][l]
            A[k][j]=iv.mpc(0)
    x=[iv.mpc(0)]*n
    for j in range(n-1,-1,-1):x[j]=(A[j][-1]-sum(A[j][k]*x[k] for k in range(j+1,n)))/A[j][j]
    return x
def diag_mode(sig,m,y,D,t):
    Q=m*q; et=iv.sqrt(sig*t/D)/Q;u=sqrt_real_or_imag(1-et);w=sqrt_real_or_imag(1+et);B=Q*b;z=Q*(y+a)
    r=[u,w,u,w];sg=[-1,-1,1,1];left=[0,0,B,B];right=[B,B,0,0]
    ll=[iv.exp(-rj*d) for rj,d in zip(r,left)];rr=[iv.exp(-rj*d) for rj,d in zip(r,right)]
    mom=[rj*rj-nu for rj in r];sh=[sgj*rj*(rj*rj-(2-nu)) for rj,sgj in zip(r,sg)]
    A=[[x*y for x,y in zip(mom,ll)],[x*y for x,y in zip(sh,ll)],[x*y for x,y in zip(mom,rr)],[x*y for x,y in zip(sh,rr)]]
    def p(d,j,s):return (((s*u)**j*iv.exp(-u*d)/(2*u))-((s*w)**j*iv.exp(-w*d)/(2*w)))/(2*et)
    rhs=[-(p(z,2,1)-nu*p(z,0,1)),-(p(z,3,1)-(2-nu)*p(z,1,1)),-(p(B-z,2,-1)-nu*p(B-z,0,-1)),-(p(B-z,3,-1)-(2-nu)*p(B-z,1,-1))]
    co=solve(A,rhs);at=[iv.exp(-rj*d) for rj,d in zip(r,[z,z,B-z,B-z])]
    return (p(I(0),0,1)+sum(ci*ai for ci,ai in zip(co,at))).real/(D*Q**3)
def Hmid(sig,y,N):
    return 2/L*sum(diag_mode(sig,m,y,D,t) for m in range(1,N+1,2) for D,t in [(D1,t1),(D2,t2)])
def tail(N):
    return 4/(L*c)*q**-3*(I(1)/(2*N*N)+1/(b*q)/(3*N**3))*sum(1/(D*(1-cap/(D/t*c*((N+1)*q)**2))) for D,t in [(D1,t1),(D2,t2)])
bar=I('.17');N=32;H=Hmid(bar,I(70),N);T=tail(N);An=lambda y:phi(y)**2/J
R=H+An(I(70))/(bar-s0)+I([-T.b,T.b]);print('Hmid32',H,'tail',T,'R interval',R);assert R<2
# zeta(2) exact, zeta(3) enclosed by positive series and integral tail.
z2=iv.pi**2/6
NN=1000;z3=sum(I(1)/(m**3) for m in range(1,NN+1))+I([0, I(1)/(2*NN**2)])
assert 2*q*b<1 and 3*q*b>1
q2=2*q;la1=4*c*D1*q*q;la_alt=D1*(c*q*q+2*(1-nu)*(iv.pi/b)**2);assert la1<la_alt
la2=s2
assert bar<la1 and bar<la2
fac=sum(1/(D*(1-bar/la)) for D,la in [(D1,la1),(D2,la2)])
sum2=q**-2*(z2-1-I(1)/4)+sum(1/(b*(q*m)**3) for m in [1,2])
sum3=q**-3*(z3-1-I(1)/8)+sum(1/(b*(q*m)**4) for m in [1,2])
R0=4/(L*c)*fac*sum3
sumyg=sum(iv.sqrt(2/(c*b*(q*m)**4)*(1/(b*(q*m)**2)+2*b)/(1-nu)) for m in [1,2])+iv.sqrt(6/(c*(1-nu)))/q**2*(z2-1-I(1)/4)
Ry=4/L*fac*sumyg
Rxx=I(0);Rnsx=I(0);hx=hy=I(2)
for D,t,la in [(D1,t1,la1),(D2,t2,la2)]:
    be0=1-bar/la;beh=1-bar*t/(D*c*q2*q2);Crel=(4*nu/iv.sqrt((1-nu)*c)+2+4/c+2*(1-beh))/beh
    m1=q*q*2/(q*b)/(c*D*be0*q**3)
    variation=2*(2+Crel)/(D*beh*c)*(1/(2*b*q2**2)+b/2)
    Rxx+=4/L*(m1+variation*iv.sqrt(2))
    Rnsx+=2/L*(t/2)*2/(c*D*be0*hx)*sum2
CR=iv.pi**2*Rxx/(16*q*q);CX=iv.pi*Rnsx/(2*iv.sqrt(2)*q);CY=Ry/(2*phi(I(64))*dphi(I(64))/J)
print('R0,Ry,Rxx,Rnsx',R0,Ry,Rxx,Rnsx);print('CR,CX,CY',CR,CX,CY)
M=[4/(L*c*D*(1-bar/la))*sum2 for D,la in [(D1,la1),(D2,la2)]]
Mn=sum(M);Ms=t1/(2*hx)*M[0]+t2/(2*hx)*M[1]
phib=(cosh(rm*70)*sinh(rm*hy)/(rm*hy)+beta*cosh(rp*70)*sinh(rp*hy)/(rp*hy))/den
Ab=An(I(70));Bb=(t1*q/2*iv.sin(q*hx)/(q*hx)*phib)**2/J;A64=An(I(64));k=I('.001');r=I(4000)
# Uniform certificate for 0<kn<=k and 0<=ks<=r*kn, worst case at these bounds.
sp=bar-s0-k*(Ab+r*Bb)
contact=2*phi(0)/(L*iv.sqrt(J))-k*iv.sqrt((Mn**2+r*Ms**2)*(Ab+r*Bb))
loc=Ab/(1+2*k)-max(A64,r*Bb)
locx=Ab/(1+2*k)-(Ab+r*Bb)/2
long=A64*(1/(1+k*R0)-k*CR)-r*(iv.sqrt(Bb)+k*CX*iv.sqrt(Ab))**2
trans=1/(1+k*R0)-k*Ab*CY
print('spectral, contact, y-localization, x-localization margins',sp,contact,loc,locx)
print('longitudinal and transverse margins',long,trans)
assert Ab>r*Bb and all(z>0 for z in [sp,contact,loc,locx,long,trans])
print('All interval inequalities passed: 0<kn<=.001, 0<=ks<=4000 kn; exact optimum at (500,+-70).')
# At the exact maximizing sites axial shear is zero by parity.
N=128;T=tail(N)
lo=I('.1662614210');hi=I('.1662614220')
flo=1+k*Hmid(lo,I(70),N)+I([-k.b*T.b,k.b*T.b]);fhi=1+k*Hmid(hi,I(70),N)+I([-k.b*T.b,k.b*T.b]);print('optimal stress signs',flo,fhi)
assert flo<0 and fhi>0
print('optimal stress bracket',lo,hi)
