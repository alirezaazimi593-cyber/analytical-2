"""Interval checks for the 1000 x 500 mm example. Requires mpmath 1.3."""
from mpmath import iv as v
v.dps=35
I=v.mpf
q=v.pi/1000
D=I(200000)/(12*I('.91'))
h=I('.7')
def ch(x):return (v.exp(x)+v.exp(-x))/2
def sh(x):return (v.exp(x)-v.exp(-x))/2
def det(e):
    a,b=v.sqrt(1-e),v.sqrt(1+e)
    l=v.pi/4
    return (e-h)**2*b*sh(l*b)*ch(l*a)-(e+h)**2*a*sh(l*a)*ch(l*b)
lo,hi=I('.954'),I('.9999')
for _ in range(52):
    mid=(lo+hi)/2
    if det(mid)>0:hi=mid
    else:
        assert det(mid)<0
        lo=mid
assert det(lo)<0 and det(hi)>0
e=I([lo.a,hi.b])
a,b=v.sqrt(1-e),v.sqrt(1+e)
l=v.pi/4
beta=(e-h)/(e+h)*ch(a*l)/ch(b*l)
phi0=(1+beta)/(ch(a*l)+beta*ch(b*l))
grad=(a*sh(a*l)+beta*b*sh(b*l))/(ch(a*l)+beta*ch(b*l))
s0=4*D*q*q*e**2
upper=100*I('6.25')*(1+grad**2)/(5*1000*250*phi0**2)
print("free, common, per bolt allowance",s0,7*s0/4,upper,flush=True)
def solve(rows):
    for i in range(4):
        k=max(range(i,4),key=lambda j:float(abs(rows[j][i]).a))
        rows[k],rows[i]=rows[i],rows[k]
        p=rows[i][i]
        assert abs(p)>0
        rows[i]=[x/p for x in rows[i]]
        for j in range(4):
            if j!=i:
                f=rows[j][i]
                rows[j]=[x-f*y for x,y in zip(rows[j],rows[i])]
    return [r[-1] for r in rows]
def green(m,t,s,P):
    k=m*q
    e=v.sqrt(s/D)/(k*t)
    a=v.sqrt(1-e) if e<1 else v.mpc(0,v.sqrt(e-1))
    b=v.sqrt(1+e)
    w=500*k
    r=[a,b,-a,-b]
    u=[w,w,0,0]
    loads={}
    for x,y,f in P:
        loads[y]=loads.get(y,0)+I(f)*v.sin(x*k)
    def base(y,j):
        total=0
        for Y,f in loads.items():
            z=k*abs(y-Y)
            sign=1 if y>=Y else -1
            total+=f*sign**j*((-a)**j*v.exp(-a*z)/a-(-b)**j*v.exp(-b*z)/b)/(4*e)
        return total
    rows=[]
    for y in [0,500]:
        for j,c in [(2,I('.3')),(3,I('1.7'))]:
            rows.append([v.exp(R*(y*k-U))*(R**j-c*R**(j-2)) for R,U in zip(r,u)]+[c*base(y,j-2)-base(y,j)])
    sol=solve(rows)
    ans=sum(f*(base(y,0)+sum(z*v.exp(R*(y*k-U)) for z,R,U in zip(sol,r,u))) for y,f in loads.items())
    return ans.real*2/(1000*D*t**3*k**3)
cases=[
('1.1672',[(500,250,'1')]),
('1.1714',[(500,115,'.5'),(500,385,'.5')]),
('1.1734',[(300,125,'.285'),(700,125,'.285'),(500,375,'.430')]),
('1.1744',[(350,100,'.25'),(350,400,'.25'),(650,100,'.25'),(650,400,'.25')])]
M=65
tail=2/(1000*D*q**3)*(I(1)/8+I(1)/27)*I('2.3')/(2*M**2)
for i,(stress,P) in enumerate(cases,1):
    s=I(stress)
    total=sum(I(f)**2 for x,y,f in P)/1000
    for m in range(1,M+1,2):
        for t in (2,3):
            total+=green(m,t,s,P)
    print(i,"finite + tail",total,tail,"upper",7*s0/4+i*upper,flush=True)
    limit=7*s0/4+i*upper
    U=I(['1.176005','1.176595','1.177184','1.177773'][i-1])
    K=[827,723,851,774][i-1]
    assert limit<U
    assert total+tail+sum(I(f)**2 for x,y,f in P)*(I(1)/K-I(1)/1000)<0
    assert 1-s/U<I(['.0075','.0045','.0033','.0029'][i-1])
    assert sum(I(f) for x,y,f in P).a<=1<=sum(I(f) for x,y,f in P).b
    for j,(x,y,f) in enumerate(P):
        assert min(x,1000-x,y,500-y)>=30
        assert (1000-x,y,f) in P
        for X,Y,_ in P[:j]:
            assert (x-X)**2+(y-Y)**2>=60**2
assert I('1.1672')>I('.99')*I('1.177773')
print("All four enclosures, reduced normal stiffnesses and placement checks passed.")
