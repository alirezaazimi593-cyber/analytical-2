"""Stage 34. Exact rational trial assembly and finite scalar envelopes.
Run beside cells33.py with assertions enabled. No continuum truncation tolerance
is assumed. Fields must be admissible polynomials in physical coordinates.
"""
from fractions import Fraction as F
from itertools import product
from cells33 import grid

class Poly(dict):
    def __init__(self,a=0):
        super().__init__(a if isinstance(a,dict) else {(0,0):F(a)})
    def __add__(self,b):
        r=Poly(self)
        for k,v in Poly(b).items():r[k]=r.get(k,0)+v
        return r
    __radd__=__add__
    def __mul__(self,b):
        r=Poly()
        for (i,j),v in self.items():
            for (p,q),u in Poly(b).items():
                k=i+p,j+q
                r[k]=r.get(k,0)+v*u
        return r
    __rmul__=__mul__
    def __neg__(self):return self*(-1)
    def __sub__(self,b):return self+-Poly(b)
    def __rsub__(self,b):return Poly(b)+-self
    def d(self,k):
        return Poly({(i-(k==0),j-(k==1)):v*(i,j)[k]
                     for (i,j),v in self.items() if (i,j)[k]})
    def at(self,x,y):
        return sum(v*x**i*y**j for (i,j),v in self.items())
    def integ(self,a,b,c,d):
        return sum(v*F(b**(i+1)-a**(i+1),i+1)*F(d**(j+1)-c**(j+1),j+1)
                   for (i,j),v in self.items())

X=Poly({(1,0):F(1)})
Y=Poly({(0,1):F(1)})

def assemble(data,site,springs,fields,z):
    L,b,E,v,t1,t2=map(F,data)
    x,y,hx,hy=map(F,site)
    assert 0<hx<min(x,L-x) and 0<hy<min(y,b-y)
    n,k=springs  # None means hard. Transverse translation cancels transverse slip.
    assert all(t is None or t>=0 for t in springs)
    m,j,U,eps=grid(*data)
    dx,dy=L/m,b/j
    w1,w2,u1,v1,u2,v2=fields
    avg=lambda p:p.integ(x-hx,x+hx,y-hy,y+hy)/(4*hx*hy)
    slip=avg(u1-u2+(t1*w1.d(0)+t2*w2.d(0))*F(1,2))
    if k is None:
        u1=u1-X*(slip/x)
        slip=avg(u1-u2+(t1*w1.d(0)+t2*w2.d(0))*F(1,2))
        assert slip==0
    gap=w1-w2
    opening=gap.at(x,y)
    assert n is not None or opening==0
    A=(n or 0)*opening**2+(k or 0)*slip**2
    G=F(0)
    weights=[]
    slopes=[]
    for w,u,r,t in [(w1,u1,v1,t1),(w2,u2,v2,t2)]:
        p=w.d(0)
        f,g,l=p.d(0),p.d(1),w.d(1).d(1)
        bend=f*f+2*v*f*l+l*l+2*(1-v)*g*g
        a,c,h=u.d(0),r.d(1),u.d(1)+r.d(0)
        mem=a*a+2*v*a*c+c*c+(1-v)/2*h*h
        A+=E*t/(1-v*v)*(t*t/12*bend+mem).integ(0,L,0,b)
        G+=t*(p*p).integ(0,L,0,b)
        for i,jj in product(range(m),range(j)):
            slopes.append(p.integ(i*dx,(i+1)*dx,jj*dy,(jj+1)*dy)/(dx*dy))
            weights.append(t*dx*dy)
    C2=sum(a*s*s for a,s in zip(weights,slopes))
    assert 0<=G-C2<=eps*A
    return A,G,weights,slopes,gap.at(*z)

def probe(rows,tau,direction,alpha=0,target=0):
    """direction given as unweighted cell averages. Caller selects unit norm.
    Returns lower finite support (including affine offset), winning scale/index.
    """
    assert tau>=0 and alpha>=0
    best=(-alpha*target**2,0,None)
    for i,(A,G,weights,slopes,gap) in enumerate(rows):
        assert len(direction)==len(slopes)==len(weights)
        d=sum(w*t*p for w,t,p in zip(weights,direction,slopes))
        r=G-sum(w*p*p for w,p in zip(weights,slopes))
        cost=A-tau*r+alpha*gap*gap
        assert cost>0
        linear=max(F(0),tau*d+alpha*target*gap)
        score=linear**2/cost-alpha*target**2
        if score>best[0]: best=score,linear/cost,i
    return best

def check():
    count=0
    for t2,n,k,x in product((1,2),(0,7,None),(0,13,None),(3,5)):
        data=(10,6,300,F(1,4),1,t2)
        site=(x,3,1,1)
        z=(4,2)
        d=X*(10-X)
        factor=(X-x)*(X-x)+(Y-3)*(Y-3) if n is None else Poly(1)
        rows=[]
        for common,positive in [(0,1),(1,0),(-1,1)]:
            w=d*common
            fields=(w+d*factor*positive,w,Poly(),Poly(),Poly(),Poly())
            rows.append(assemble(data,site,(n,k),fields,z))
        U=grid(*data)[2]
        theta=rows[0][3]
        val,scale,index=probe(rows,U,theta)
        assert index is not None
        actual=scale*rows[index][-1]
        assert probe(rows,U,theta,7,actual)[0]==val
        assert probe(rows,U,theta,7,actual+1)[0]<=val
        if k is not None:
            A,G,_,_,gap=rows[1]
            assert gap==0 and G==F((1+t2)*6*10**3,3)
            assert A==4*60*300*(1+t2**3)/(12*(1-F(1,16)))+k*F((1+t2)*(10-2*x),2)**2
        count+=1
    print(count,'plate dictionaries passed')
    # Exact tied directions for A=2x^2+2y^2+h^2, G=x^2+y^2+h^2/4.
    for i in range(11):
        u=F(i,10)
        th=[(1-u*u)/(1+u*u),2*u/(1+u*u)]
        rows=[(F(2),F(1),[1,1],th,th[0])]
        assert probe(rows,2,th)[0]==2
        assert probe(rows,2,th,1,th[0])[0]==2
        assert probe(rows,2,th,1,0)[0]==4/(2+th[0]**2)
    print('11 exact unit directions passed')

if __name__=='__main__':
    check()
