"""Symbolic/rational checks of cylinder identities and slit flux, not a plate solve."""
import sympy as sp
from itertools import product


def main():
    t, a, p, d = sp.symbols('t a p d', real=True)
    expected = d**4+4*a*d**3+(6*a*a+2*(p-1))*d*d+4*a*(a*a+p-1)*d+p*p+2*(a*a+1)*p+(a*a-1)**2
    assert sp.expand(((d+a-1)**2+p)*((d+a+1)**2+p)-expected)==0
    count=1
    for aa, j, f in product([sp.Rational(1,4),sp.Rational(1,2),sp.Rational(3,4)],range(4),[1+t+t**3,t**2-t**4,2-t+3*t**5]):
        A=6*aa**2-2*(j*j+1); B=4*aa*(aa*aa-j*j-1); C=j**4-2*(aa*aa+1)*j*j+(aa*aa-1)**2
        ft=sp.diff(f,t); ftt=sp.diff(f,t,2); fttt=sp.diff(f,t,3)
        L=sp.diff(f,t,4)+4*aa*fttt+A*ftt+B*ft+C*f
        E=fttt*ft-ftt*ftt/2+4*aa*ftt*ft+A*ft*ft/2+C*f*f/2
        diss=4*aa*(ftt*ftt+(1-aa*aa+j*j)*ft*ft)
        assert sp.expand(sp.diff(E,t)-diss-L*ft)==0
        count+=1
    q=sp.symbols('q',real=True)
    Lf=sp.Rational(3,2)*sp.sin(q/2); Xf=-sp.Rational(3,2)*sp.sin(q/2)**3
    assert sp.simplify(sp.integrate(Lf**2*sp.cos(q)-2*Lf*Xf,(q,0,2*sp.pi))-9*sp.pi/4)==0
    count+=1
    # Optimizing c a^(2/3)-n a^2; substitute a=(c/(3n))^(3/4).
    c,n=sp.symbols('c n', positive=True)
    opening=(c/(3*n))**sp.Rational(3,4)
    assert sp.simplify(c*opening**sp.Rational(2,3)-n*opening**2-2*c**sp.Rational(3,2)/(3*sp.sqrt(3*n)))==0
    count+=1
    print(count,'symbolic identity checks passed')


if __name__=='__main__':
    main()
