"""Exact identities and finite checks of the design map. No plate simulation."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import isqrt
import sympy as s

checks = 0


def zero(x):
    global checks
    assert s.simplify(x) == 0, x
    checks += 1


E,T,L,t,r,w,q,z,a,b,c,d,u,v,m,A,B,C,D = s.symbols(
    "E T L t r w q z a b c d u v m A B C D", positive=True)
zero(E*T**3/(T*L**2)-E*T**2/L**2)
zero((a*L**2/(E*T**3)).subs({L:L*c,T:T*c,a:a*c}, simultaneous=True)
     -a*L**2/(E*T**3))
zero((a/(E*T)).subs({T:c*T,a:c*a},simultaneous=True)-a/(E*T))
zero(a*u*u+b*v*v-(a*u+b*v)**2/(a+b)-a*b*(u-v)**2/(a+b))
f=(z-1)*(r+z)**2/((r-z)*(z+1)**2)
num=3*z*z-(r+1)*z+3*r
zero(s.diff(f,z)/f-(r-1)*num/((r-z)*(z-1)*(z+1)*(r+z)))
zero(s.discriminant(num,z)-(r**2-34*r+1))
rc=17+12*s.sqrt(2)
zero(rc**2-34*rc+1)
fold=z*(3*z-1)/(z-3)
zero(num.subs(r,fold))
zero(f.subs(r,fold)-8*z*(z-1)**3/((z-3)*(z+1)**3))
zero(f.subs(z,r/z)*f-r)
energy=z/(1+z)+w*z/(r+z)
diff=(1-z)/(1+z)**2+w*(r-z)/(r+z)**2
zero(2*z*s.diff(energy,z)-energy-z*diff)
zero((diff*(1+z)**2*(r+z)**2).subs({r:q*q,w:q})
     -(q-z)*(q+1)*(z*z-(q*q-4*q+1)*z+q*q))
qc=3+2*s.sqrt(2)
zero((q*q-4*q+1-2*q).subs(q,qc))
# Mixed determinant and corner signs.
H=s.Matrix([[a,b],[b,c]])
def mix(sign):
    p=s.Matrix([1,sign])
    return ((H+p*p.T).det()-H.det())/2
zero(mix(1)-mix(-1)+2*b)
zero((1-B/A)+(B-C)/A+(C-D)/A-(1-D/A))
income=a*u+b*v
zero((A+income-B)+(A+C-D)-(A-E)-(A+income+C-B-D+E))
# Pair optimum for equal floors with separated readings.
p=s.sqrt(b)/(s.sqrt(a)+s.sqrt(b))
zero((p*a*(1-p)*b)/(p*a+(1-p)*b)-1/(1/s.sqrt(a)+1/s.sqrt(b))**2)

# Compare analytic cubic classification with exact real-root counting.
cubic_cases = 0
for R,W in product(range(2,101), [Q(1),Q(4),Q(5),Q(6),Q(7),Q(8),Q(9),Q(11)]):
    poly = s.Poly((1-z)*(R+z)**2 + s.Rational(W.numerator,W.denominator)*(R-z)*(1+z)**2,z)
    roots = poly.count_roots(1,R)
    if R*R-34*R+1 <= 0:
        expect=1
    else:
        delta=s.sqrt(R*R-34*R+1)
        low=f.subs({r:R,z:(R+1+delta)/6})
        high=f.subs({r:R,z:(R+1-delta)/6})
        # Exact signs in the quadratic number field.
        def sign(value):
            terms=s.expand(s.radsimp(value))
            return int(s.sign(terms))
        sl,sh=sign(W-low),sign(high-W)
        expect=3 if min(sl,sh)>0 else (2 if min(sl,sh)==0 else 1)
    assert roots == expect, (R,W,roots,expect)
    cubic_cases+=1

# Four corner interaction is bounded by integrated marginal losses.
# For F=min of planes integrate exactly on edge breakpoints. Use inward derivatives.
def test_box(planes):
    def edge(swap):
        rows=[(z,b,a) if swap else (z,a,b) for z,a,b in planes]
        def trace(x, left):
            lines=[(z+x*a,b,a) for z,a,b in rows]
            cuts={Q(0),Q(1)}
            for (i,j,_),(k,l,_) in combinations(lines,2):
                if j!=l and 0<(k-i)/(j-l)<1:
                    cuts.add((k-i)/(j-l))
            total=Q(0)
            for l,h in zip(sorted(cuts),sorted(cuts)[1:]):
                vals=[(i+j*(l+h)/2, a) for i,j,a in lines]
                best=min(vals)[0]
                slopes=[a for z,a in vals if z==best]
                total+=(h-l)*(min(slopes) if left else max(slopes))
            return total
        return trace(0,True)-trace(1,False)
    F=lambda x,y:min(z+a*x+b*y for z,a,b in planes)
    I=F(1,1)-F(1,0)-F(0,1)+F(0,0)
    X,Y=edge(False),edge(True)
    assert X>=0 and Y>=0 and I*I<=X*Y
    return I

corners = []
for i,j,k in product(range(1,7),repeat=3):
    rows=[(0,i,j),(1,k,0),(2,0,k),(3,j,i),(4,0,0)]
    corners.append(test_box([tuple(map(Q,row)) for row in rows]))
assert min(corners)<0<max(corners)
assert test_box([(Q(0),Q(1),Q(0)),(Q(0),Q(0),Q(1))])==1

# Interval intersection, nonuniform transverse weights, indirect support proof.
pairs = 0
for a,b,u,v in product(range(1,5),range(1,5),range(1,6),range(1,6)):
    # Prescribe equal active height R at z=0, and opposite active slopes.
    R=Q(200)
    floors=[R-a*u*u,R-b*v*v]
    p=Q(b*v,a*u+b*v)
    assert p*a*u==(1-p)*b*v
    assert p*(floors[0]+a*u*u)+(1-p)*(floors[1]+b*v*v)==R
    assert isqrt((R-floors[0])//a)+isqrt((R-floors[1])//b)==u+v
    # A third strictly inactive package cannot raise the minimax value.
    for H in [0,1,120,199]:
        assert max(floors[0]+a*u*u,floors[1]+b*v*v,H)==R
    pairs+=1
print(checks,"identities,",cubic_cases,"root classifications,",len(corners)+1,
      "interaction boxes,",pairs,"budget cases passed")
