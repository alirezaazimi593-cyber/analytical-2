"""Run as a script next to one_bolt_ritz.py. Symbolic and floating regression tests."""
from dataclasses import replace
from math import inf, pi, sqrt, tanh
import sympy as sp
import numpy as np
from scipy.optimize import brentq
from one_bolt_ritz import Plate, solution, evaluate, nodes, tables, cone_min

a,b,L,x = sp.symbols("a b L x",positive=True)
assert sp.expand(L**-2-(2*b-a**2)-(a-1/L)**2-2*(a/L-b))==0
# Monomial moments versus direct integration on a small example cube.
p = 2*x*x-4*x**4
for r in (1,2,7,20):
    q = sp.Poly((7+p)**r,x)
    v = sum(c/(i+1) for (i,),c in q.terms())
    assert sp.integrate(q.as_expr(),(x,0,1)) == v
    assert float(v**(sp.Rational(1,r))-7) <= 0.25
print("Quartic and monomial moment identities passed")


def verify(P,d):
    result = solution(P,d)
    assert result['stress_lower'] <= result['stress_upper']+1e-8
    assert abs(result['G']-1)<1e-9
    assert min(result['bending'][(d+1)**2:]) >= 0
    X,Y = np.meshgrid(np.linspace(0,P.L,13),np.linspace(0,P.b,9))
    W = evaluate(P,result,X,Y)
    assert W[2].min()>-1e-9
    assert np.max(abs(W[:2,:,[0,-1]]))<1e-9
    assert np.max(abs(W[[3,5],:,0]))<1e-9
    gap = evaluate(P,result,P.x,P.y)[2]
    assert abs(result['opening']-gap)<1e-9
    if P.kn==inf:
        assert abs(gap)<1e-9 and result['FN'] is None
    else:
        assert abs(result['FN']-P.kn*gap)<1e-8
    # Re-evaluate without condensed work, at higher quadrature order.
    X,Y,w = nodes(d+8,0,P.L,0,P.b)
    H,M = tables(P,d,X,Y)
    c = np.array(result['bending'])
    total,geom = 0.,0.
    for i,t in enumerate((P.t1,P.t2)):
        u = np.array(result['membrane'][i])
        ex,ey = M[1,0][0]@u, M[0,1][1]@u
        shear = (M[0,1][0]+M[1,0][1])@u
        xx,yy,xy = (H[z][i]@c for z in [(2,0),(0,2),(1,1)])
        f = xx**2+yy**2+2*P.nu*xx*yy+2*(1-P.nu)*xy**2
        g = ex**2+ey**2+2*P.nu*ex*ey+(1-P.nu)*shear**2/2
        total += P.E*t/(1-P.nu**2)*P.L*P.b*(w@(g+t*t*f/12))
        geom += t*P.L*P.b*(w@((H[1,0][i]@c)**2))
    if P.kn != inf:
        total += P.kn*gap**2
    X,Y,w = nodes(d+8,P.x-P.hx,P.x+P.hx,P.y-P.hy,P.y+P.hy)
    H,_ = tables(P,d,X,Y)
    _,_,_,u,v,r,s = evaluate(P,result,X,Y)
    for der,slip,key in [((1,0),u-r,'slipX'),((0,1),v-s,'slipY')]:
        q = w@(slip+(P.t1*H[der][0]+P.t2*H[der][1])@c/2)
        assert abs(q-result[key])<1e-9
    if P.kx == inf:
        assert abs(result['slipX']) < 1e-9
    else:
        total += P.kx*result['slipX']**2
        assert abs(P.kx*result['slipX']-result['FX'])<1e-7
    assert abs(total/geom-result['stress'])<2e-8*result['stress']
    return result


P = Plate(1000,150,200000,.3,1,2,350,55,20,10,10,10000,500)
for Q in [P,replace(P,kn=inf,kx=inf),replace(P,kn=0,kx=0),
          replace(P,kn=inf,kx=0),replace(P,kn=0,kx=inf)]:
    seq = [verify(Q,d)['stress'] for d in range(3)]
    assert np.max(np.diff(seq)) < 1e-8
print("15 full energy, slip, normalization, support and nested space checks passed")
r = verify(P,2)
assert r['FN']>0 and abs(r['FX'])>0
# Reflection in X exchanges the axial restraint and the roller. With shear
# active the membrane compliance changes, even for a symmetric footprint.
mirrored = verify(replace(P,x=P.L-P.x),2)
assert mirrored['M']>r['M'] and mirrored['stress']<r['stress']
no_shear = replace(P,kx=0)
assert abs(verify(no_shear,2)['stress']-verify(replace(no_shear,x=P.L-P.x),2)['stress'])<1e-8
for Q in [replace(P,y=P.b-P.y),
          replace(P,t1=P.t2,t2=P.t1),replace(P,ky=inf)]:
    assert abs(verify(Q,2)['stress']-r['stress'])<1e-8
print("Both active rows, site reflections, plate interchange and transverse release passed")
# A repeated smallest eigenspace and a boundary optimum on the orthant.
for A, expected in [(np.diag([3.,1.,1.]),1.),
                    (np.array([[3.,0,0],[0,2.,1.],[0,1.,2.]]),2.)]:
    value,vec,_ = cone_min(A,np.eye(3),1)
    assert abs(value-expected)<1e-10 and np.min(vec[1:])>=0
# Stage 1 independent free-width equation.
z = pi*P.b/(2*P.L)
h = 1-P.nu
def dispersion(y):
    a,b = sqrt(1-y),sqrt(1+y)
    return b*tanh(z*b)*(y-h)**2-a*tanh(z*a)*(y+h)**2

eta = brentq(dispersion,h,1)
free = P.E*P.t1**2*(pi/P.L)**2*eta**2/(12*(1-P.nu**2))
for Q in [replace(P,kn=0,kx=0),replace(P,t2=P.t1,x=P.L/2)]:
    approx = verify(Q,2)['stress']
    assert -1e-9 < approx/free-1 < .005
    print("Free benchmark",free,"degree 2",approx)
print("All checks passed")
