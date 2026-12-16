"""Stage 32: exact formal identities and numerical width-tail diagnostics.
Run in verification with assertions enabled. Uses projection27.root.
"""
from fractions import Fraction as Q
from math import factorial, exp, sqrt, sinh, atan
from projection27 import root

def tree(N=24):
    # T=x exp(T). Compute from (exp T)'=T' exp T.
    u=[Q(0)]
    E=[Q(1)]
    for n in range(1,N+1):
        u.append(E[n-1])
        E.append(sum(k*u[k]*E[n-k] for k in range(1,n+1))/n)
        assert u[n]==Q(n**(n-1),factorial(n))
        # (1-T) theta T=T
        assert n*u[n]-sum(k*u[k]*u[n-k] for k in range(1,n))==u[n]
    # theta^j T = P(T)/(1-T)^(2j-1), P=T at j=1.
    p=[0,1]
    for j in range(1,N+1):
        assert sum(p)>0
        q=[0]*(len(p)+1)
        for k,v in enumerate(p):
            q[k]+=k*v
            q[k+1]+=(2*j-1-k)*v
        assert sum(q)==(2*j-1)*sum(p)
        p=q
    print(N,'tree coefficients and pole recurrences passed')

def tail():
    for nu in (.18,.31,.44):
        t=root(nu)
        h=1-nu
        a,c=sqrt(1-t),sqrt(1+t)
        slope=4*h*(t-h)/(t+h)**3+(a/c)/(1-t*t)
        b=-2*(a/c)/slope
        v,H=.7,.42
        def ratio(m,p,r):
            l,k=sqrt(1-m),sqrt(1+m)
            f=(exp(-l*v)+p*exp(l*v))/(1+p)
            g=(m-h)/(m+h)*(exp(-k*v)+r*exp(k*v))/(1+r)
            return (f*sinh(l*H)/(l*H)+g*sinh(k*H)/(k*H))/(f+g)
        y=ratio(t,0,0)
        obs=lambda m,p,r:(m*m,atan(ratio(m,p,r)),ratio(m,p,r)**-2)
        step=1e-4
        deriv=[(u-w)/(2*step) for u,w in zip(obs(t+b*step,step,0),obs(t-b*step,-step,0))]
        assert all(abs(q)>1e-8 for q in deriv)
        z=10/(2*a)
        m=root(nu,z)
        exact=obs(m,exp(-2*z*sqrt(1-m)),exp(-2*z*sqrt(1+m)))
        ratios=[(u-w)*exp(10)/q for u,w,q in zip(exact,obs(t,0,0),deriv)]
        print(nu,ratios)
        assert max(abs(1-r) for r in ratios)<.005
        R=(t-h)/(t+h)
        assert abs((a*a+R*c*c)/(1+R)-nu)<1e-12
        assert abs((a**4+R*c**4)/(1+R)-(1+t*t-2*h))<1e-12

def shifted_wronskian():
    from math import comb
    from itertools import permutations
    def det(A):
        n=len(A)
        result=0
        for perm in permutations(range(n)):
            p=1
            for i,j in enumerate(perm):
                p*=A[i][j]*(-1)**sum(v>j for v in perm[:i])
            result+=p
        return result
    for centers in [(1,1,7),(2,2,3,3),(0,0,9,13,13)]:
        n=len(centers)
        jets=[[Q((i+2)**k+k*i,1+k) for k in range(n)] for i in range(n)]
        rows=[[sum(comb(j,k)*centers[l]**(j-k)*jets[l][k]
                   for k in range(j+1)) for l in range(n)] for j in range(n)]
        coeff={(0,)*n:1}
        for i in range(n):
            for j in range(i+1,n):
                new={}
                for powers,v in coeff.items():
                    for index,w in [(None,centers[j]-centers[i]),(i,-1),(j,1)]:
                        power=list(powers)
                        if index is not None: power[index]+=1
                        key=tuple(power)
                        new[key]=new.get(key,0)+w*v
                coeff=new
        result=0
        for powers,v in coeff.items():
            for i,k in enumerate(powers): v*=jets[i][k]
            result+=v
        assert det(rows)==result and result!=0
    print('Three exact shifted determinant identities passed')

if __name__=='__main__':
    shifted_wronskian()
    tree()
    tail()
