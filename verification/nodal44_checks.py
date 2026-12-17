"""Exact rational checks for the positivity repair of Stage 44."""
from fractions import Fraction as Q
from itertools import product


def length(l,r,L):
    return max(Q(0),min(r,L)-max(l,Q(0)))


def mass(x,h,L):
    return (length(x-h,x+h,L)-length(-x-h,-x+h,L)
            -length(2*L-x-h,2*L-x+h,L))/(2*h)


def qform(H,nu):
    xx,yy,xy=H
    return xx*xx+yy*yy+2*nu*xx*yy+2*(1-nu)*xy*xy


def main():
    count=0
    L=Q(1)
    for x,h in product([Q(i,40) for i in range(41)],[Q(1,40),Q(1,10),Q(1,4)]):
        assert mass(x,h,L)==min(Q(1),x/h,(L-x)/h)
        for z in [Q(i,40) for i in range(41)]:
            k=int(abs(x-z)<=h)-int(x+z<=h)-int(2*L-x-z<=h)
            assert k>=0
            count+=1
    for a,nu,H in product([Q(1,2),Q(3,4),Q(99,100),Q(1)],[Q(1,10),Q(3,10),Q(49,100)],[(Q(1),Q(-2),Q(3)),(Q(0),Q(2),Q(-1)),(Q(2),Q(3),Q(0))]):
        xx,yy,xy=H
        assert qform((xx,a*a*yy,a*xy),nu)<=(1+4*(1-a))**2*qform(H,nu)
        count+=1
    for v in [Q(1,2),Q(1,4),Q(1,10),Q(1,100)]:
        tau=v**4; d=U=L=Q(1); E=Q(1); h=L*tau
        nc=d/L**2/v**2; delta=22*E*L*v*v
        assert nc*delta*delta==484*U*v*v
        assert v+22*v*v<=23*v
        assert delta>=22*E*h
        count+=1
    print(count,'exact rational checks passed (positive kernel, mass, bending factor, threshold)')


if __name__=='__main__':
    main()
