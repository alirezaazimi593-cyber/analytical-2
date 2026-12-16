"""Two-cell bounds for the fully overlapping one-bolt plate family.
Use fractions or integers as inputs for exact rational inequalities.
None means a hard spring. Coordinates x,y are measured from the left
and lower edges. Patch half-sizes hx,hy are positive. See Stage 31.
"""
from fractions import Fraction as Q


def product_integral(end,knots,f,g):
    # Both functions are affine on each open interval.
    z=sorted(set([Q(0),end]+list(knots)))
    total=Q(0)
    for a,b in zip(z,z[1:]):
        u=(2*a+b)/3
        v=(a+2*b)/3
        p,q=f(u),f(v)
        r,s=g(u),g(v)
        total+=(b-a)*((p+q)*(r+s)+3*(q-p)*(s-r))/4
    return total

def certificate(L,b,E,nu,t1,t2,x,y,hx,hy,n,k):
    L,b,E,nu,t1,t2,x,y,hx,hy=map(Q,(L,b,E,nu,t1,t2,x,y,hx,hy))
    assert min(L,b,E,t1,t2)>0 and 0<nu<Q(1,2)
    assert 0<hx<min(x,L-x) and 0<hy<min(y,b-y)
    assert all(v is None or v>=0 for v in (n,k))
    D=[E*t**3/(12*(1-nu**2)) for t in (t1,t2)]
    def H(z):
        return lambda u:max(z-u,0)-z*(1-u/L)
    mid=H(L/2)
    point=H(x)
    slope=lambda u:(H(x+hx)(u)-H(x-hx)(u))/(2*hx)
    tail=lambda u:min(1,max(0,(x+hx-u)/(2*hx)))
    ix=lambda f,g:product_integral(L,[L/2,x,x-hx,x+hx],f,g)
    M=[[Q(0)]*4 for _ in range(4)]
    for i,(t,d) in enumerate(zip((t1,t2),D)):
        sign=1-2*i
        row=[(i,mid,Q(1)),(2,point,sign),(3,slope,t/2)]
        for j,f,r in row:
            for l,g,s in row:
                width=2*hy if j==l==3 else b
                M[j][l]+=r*s*ix(f,g)/(width*d*(1-nu**2))
        J=lambda v:Q(v<y)-1+v/b
        K=lambda u:Q(u<x)-x/L
        M[2][2]+=ix(K,K)*product_integral(b,[y],J,J)/(2*d*(1-nu))
        M[3][3]+=ix(tail,tail)/(2*hy*E*t)
    cross=M[2][3]
    for j,stiff in [(2,n),(3,k)]:
        if stiff==0: continue
        pivot=M[j][j]+(Q(0) if stiff is None else 1/Q(stiff))
        assert pivot>0
        M=[[M[r][s]-M[r][j]*M[j][s]/pivot for s in range(4)] for r in range(4)]
    tr=t1*M[0][0]+t2*M[1][1]
    disc=(t1*M[0][0]-t2*M[1][1])**2+4*t1*t2*M[0][1]**2
    eta=max(t/d for t,d in zip((t1,t2),D))*max((L/2)**2/(1-nu**2),b*b/(2*(1-nu)))
    # pi^2>9 gives a conservative rational enclosure.
    r=eta/9+2*b*tr/L
    s=(2*b/L)**2*disc
    inv=0 if k is None or k==0 else 1/Q(k)
    ke=Q(0) if k==0 else 1/(inv+x*x*(1/t1+1/t2)/(E*L*b))
    T=t1+t2
    upper=(4*L*b*sum(D)+ke*(T*(L-2*x)/2)**2)/(T*b*L**3/3)
    return r,s,upper,cross

def check():
    count=0
    for t2 in (2,3,7):
        for x in (11,25,39):
            for y in (4,8,12):
                base=[50,16,200000,Q(3,10),2,t2,x,y,2,1]
                for n in (0,100,None):
                    prev=None
                    for k in (0,500,None):
                        r,s,U,cross=certificate(*base,n,k)
                        assert r>0 and s>=0 and U>0
                        z=1/U-r
                        assert z<=0 or z*z<=s
                        assert (cross==0)==(x==25 or t2==2)
                        if prev is not None:
                            # compare old r+sqrt(s) with the new one exactly
                            a=prev[0]-r
                            w=s-prev[1]-a*a
                            assert a>=0 and (w<=0 or w*w<=4*a*a*prev[1])
                        prev=r,s
                        assert certificate(*base,n,k)[:3]==certificate(
                            *base[:7],16-y,*base[8:],n,k)[:3]
                        count+=1
    print(count,'two-cell checks passed')

if __name__=='__main__':
    check()
