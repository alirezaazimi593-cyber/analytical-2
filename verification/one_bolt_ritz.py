"""Finite inner levels of the one-bolt solution, in consistent units.

The exact finite cone gives a continuum stress upper bound. Floating-point
results are estimates, not outward-rounded certificates. Run with --help.
"""
import argparse
from dataclasses import dataclass, asdict
from math import comb, inf, isfinite, pi, sqrt
from fractions import Fraction
if __package__:
    from .cells31 import certificate
else:
    from cells31 import certificate
import json
import numpy as np
from numpy.polynomial import Polynomial as Poly, Legendre
from scipy.linalg import eigh, solve
from scipy.optimize import linprog


@dataclass(frozen=True)
class Plate:
    L: float
    b: float
    E: float
    nu: float
    t1: float
    t2: float
    x: float
    y: float
    hx: float
    hy: float
    kn: float
    kx: float
    ky: float = 0.

    def __post_init__(self):
        if not (0 < self.nu < .5 and min(self.L,self.b,self.E,self.t1,self.t2)>0
                and 0 < self.hx < min(self.x,self.L-self.x)
                and 0 < self.hy < min(self.y,self.b-self.y)
                and all(k>=0 for k in (self.kn,self.kx,self.ky))
                and all(isfinite(x) for x in list(asdict(self).values())[:10])):
            raise ValueError("Check geometry, material, patch clearance and stiffnesses")


def nodes(n, x0, x1, y0, y1):
    z,w = np.polynomial.legendre.leggauss(n)
    X,Y = np.meshgrid(x0+(z+1)*(x1-x0)/2, y0+(z+1)*(y1-y0)/2)
    return X.ravel(),Y.ravel(),np.outer(w,w).ravel()/4


def basis(d):
    r = Poly([0,1])
    leg = [Legendre.basis(i).convert(kind=Poly)(2*r-1) for i in range(d+1)]
    bern = [comb(d,i)*r**i*(1-r)**(d-i) for i in range(d+1)]
    return leg,bern


def tables(P,d,X,Y):
    x,y = np.broadcast_arrays(np.asarray(X,dtype=float),np.asarray(Y,dtype=float))
    x,y = x.ravel()/P.L,y.ravel()/P.b
    leg,bern = basis(d)
    r = Poly([0,1])
    def tensor(px,py,i,j):
        a = np.array([p.deriv(i)(x)/P.L**i for p in px]).T
        b = np.array([p.deriv(j)(y)/P.b**j for p in py]).T
        return (a[:,:,None]*b[:,None,:]).reshape(len(x),-1)
    bend = {}
    hard = P.kn == inf
    for i,j in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]:
        common = tensor([p*r*(1-r) for p in leg],leg,i,j)
        bx = [p*r*(1-r) for p in bern]
        if hard:
            gap = (tensor([p*(r-P.x/P.L)**2 for p in bx],bern,i,j)
                   +tensor(bx,[p*(r-P.y/P.b)**2 for p in bern],i,j))
        else:
            gap = tensor(bx,bern,i,j)
        bend[i,j] = (np.hstack((common,gap)),np.hstack((common,0*gap)))
    membrane = {}
    for i,j in [(0,0),(1,0),(0,1)]:
        u = tensor([p*r for p in leg],leg,i,j)
        v = tensor(leg,leg,i,j)[:,1:]
        membrane[i,j] = (np.hstack((u,0*v)),np.hstack((0*u,v)))
    return bend,membrane


def assemble(P,d):
    if d < 0:
        raise ValueError("Degree must be nonnegative")
    n = d+5
    X,Y,w = nodes(n,0,P.L,0,P.b)
    H,M = tables(P,d,X,Y)
    X,Y,p = nodes(n,P.x-P.hx,P.x+P.hx,P.y-P.hy,P.y+P.hy)
    h,m = tables(P,d,X,Y)
    pin = tables(P,d,P.x,P.y)[0][0,0]
    opening = (pin[0]-pin[1]).ravel()
    if P.kn == inf:
        opening *= 0
    def inner(u,v):
        return u.T@((w*P.L*P.b)[:,None]*v)
    def energy(x,y,z,factor):
        xy = inner(x,y)
        return inner(x,x)+inner(y,y)+P.nu*(xy+xy.T)+factor*(1-P.nu)*inner(z,z)
    membrane = energy(M[1,0][0],M[0,1][1],M[0,1][0]+M[1,0][1],.5)
    load = p@m[0,0][0]
    response = solve(membrane,load,assume_a='pos')
    A,G,ell,transverse,compliance = 0.,0.,0.,0.,0.
    responses = []
    for i,t in enumerate((P.t1,P.t2)):
        stiffness = P.E*t/(1-P.nu**2)
        D = stiffness*t*t/12
        A += D*energy(H[2,0][i],H[0,2][i],H[1,1][i],2)
        G += t*inner(H[1,0][i],H[1,0][i])
        ell += t/2*(p@h[1,0][i])
        transverse += t/2*(p@h[0,1][i])
        compliance += load@response/stiffness
        responses.append((2*i-1)*response/stiffness)
    k = 0 if P.kx==0 else 1/(compliance+1/P.kx)
    A += k*np.outer(ell,ell)
    if isfinite(P.kn):
        A += P.kn*np.outer(opening,opening)
    return ((A+A.T)/2,(G+G.T)/2,opening,ell,k,compliance,
            np.array(responses),transverse,p@m[0,0][1])


def cone_min(A,G,free):
    """Enumerate faces with pruning. Only a single minimizing ray is returned."""
    best = inf
    winner = None
    visited = 0
    def visit(active, start):
        nonlocal best,winner,visited
        visited += 1
        ids = list(range(free))+active
        ix = np.ix_(ids,ids)
        a,b = A[ix],G[ix]
        scale = np.sqrt(np.diag(a))
        z = np.outer(scale,scale)
        vals,V = eigh(a/z,b/z,subset_by_index=(0,min(1,len(ids)-1)))
        if vals[0] >= best:
            return
        v = V[:,0]/scale
        q = v[free:]
        if len(q) and np.max(q)<=0:
            v = -v
        if len(q) and np.min(v[free:])<0 and vals[1]-vals[0] <= 1e-10*abs(vals[0]):
            vals,V = eigh(a/z,b/z)
            U = V[:,vals<=vals[0]+1e-10*abs(vals[0])]/scale[:,None]
            # An interior minimizer on this face has strictly positive active entries.
            res = linprog(np.zeros(U.shape[1]),A_ub=-U[free:],
                          b_ub=-np.ones(len(q)),bounds=(None,None),method="highs")
            if res.success:
                v = U@res.x
        if not len(q) or np.min(v[free:])>=0:
            v = v/np.sqrt(v@b@v)
            val = float(v@a@v)
            if val < best:
                best = val
                winner = np.zeros(len(A))
                winner[ids] = v
            return
        for j in range(start,len(active)):
            visit(active[:j]+active[j+1:],j)
    visit(list(range(free,len(A))),0)
    if winner is None:
        raise ArithmeticError("No feasible eigenvector found")
    return best,winner,visited


def independent_bounds(P):
    """Two-cell relaxation and common-field trial, with a separate Poincare bound."""
    inputs = [P.L,P.b,P.E,P.nu,P.t1,P.t2,P.x,P.y,P.hx,P.hy,P.kn,P.kx]
    args = [None if x==inf else Fraction(str(x)) for x in inputs]
    r,s,upper,_ = certificate(*args)
    basic = pi**2*P.E*min(P.t1,P.t2)**2/(12*P.L**2)
    return max(basic,1/(float(r)+sqrt(float(s)))),float(upper)


def solution(P,d):
    A,G,a,ell,k,M,responses,ty,vy = assemble(P,d)
    stress,c,faces = cone_min(A,G,(d+1)**2)
    fx = k*(ell@c)
    mem = responses*fx
    shift = -ty@c-vy@(mem[0]-mem[1])
    opening = a@c
    lower,common = independent_bounds(P)
    return dict(stress=stress,degree=d,faces=faces,opening=float(opening),
                stress_lower=lower,stress_upper=min(stress,common),
                total_load_ritz=stress*P.b*(P.t1+P.t2),
                FN=None if P.kn==inf else float(P.kn*opening),
                FX=float(fx),FY=0.,slipX=float(ell@c-M*fx),slipY=0.,
                cross_shift=float(shift),M=float(M),G=float(c@G@c),
                bending=c.tolist(),membrane=mem.tolist())


def evaluate(P,result,X,Y):
    """Return w1,w2,gap,u1,v1,u2,v2 on broadcast physical coordinates."""
    H,M = tables(P,result['degree'],X,Y)
    c = np.array(result['bending'])
    w1,w2 = [row@c for row in H[0,0]]
    disp = [r@np.array(pair) for pair in result['membrane'] for r in M[0,0]]
    disp[1] += result['cross_shift']/2
    disp[3] -= result['cross_shift']/2
    return np.stack([w1,w2,w1-w2]+disp).reshape((7,)+np.broadcast(X,Y).shape)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for key in Plate.__annotations__:
        parser.add_argument('--'+key,type=float,required=key!='ky',default=0.)
    parser.add_argument('--degree',type=int,default=2)
    args = vars(parser.parse_args())
    degree = args.pop('degree')
    print(json.dumps(solution(Plate(**args),degree),indent=2,allow_nan=False))
