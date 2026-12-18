"""Exact identity checks for Stages 210–215. No plate discretization."""
import sympy as s

checks = []
def zero(name, expression):
    assert s.simplify(expression) == 0, name
    checks.append(name)

a,b,c,t,r,k,u,v,w,x,y,z = s.symbols("a b c t r k u v w x y z",positive=True)
# A half-space in Euclidean coordinates. Test the polar sign on the excluded side.
mu=s.symbols("mu")
poly=(-x+mu)**2+y**2
zero("polar orientation",poly.subs(mu,x)-y**2)
shift=-(a*u+b*v+c*w)/(a+b+c)
work=a*(u+shift)**2+b*(v+shift)**2+c*(w+shift)**2
zero("one transverse shift",work-a*b/(a+b)*(u-v)**2-c*(a+b)/(a+b+c)*(w-(a*u+b*v)/(a+b))**2)
zero("physical inverse",(a*b/(a+b)).subs(a,b*x/(b-x))-x)
for p in [s.Rational(1,3),s.Rational(1,2),s.Rational(2,3),s.Rational(3,4)]:
    exponent=p/(1-p)
    coefficient=(1-p)*c**(1/(1-p))*p**exponent
    star=(p*c/t)**(1/(1-p))
    zero("power deficit "+str(p),c*star**p-t*star-coefficient/t**exponent)
    zero("power slope "+str(p),star+ s.diff(coefficient/t**exponent,t))
R=s.symbols("R",positive=True)
cut=s.log(x/a)/s.log(R/a)
zero("annulus cost",s.integrate(2*s.pi*x*s.diff(cut,x)**2,(x,a,R))-2*s.pi/s.log(R/a))
d=1-r
zero("weighted slope",r*(x+d*t*y)+d*(x-r*t*y)-x)
zero("axial work",r*(x+d*t*y)**2+d*(x-r*t*y)**2-x**2-r*d*t**2*y**2)
zero("normal coupling",r**3*d-d**3*r-r*d*(2*r-1))
zero("equal gap rigidity",2*s.Rational(1,2)**3/12/4-s.Rational(1,192))
zero("bump loss",(2*b*t-k*t**2).subs(t,b/k)-b**2/k)
zero("adjacent bands",k*a-(k-1)*b-(b-k*(b-a)))
zero("packing squeeze",1/x**2-1/(x+1)**2-(2*x+1)/(x**2*(x+1)**2))
# Independent scalar complement. Compare three orders to the exact small root.
root=(t*a+k+t*b-s.sqrt((k+t*b-t*a)**2+4*t**2*c**2))/2
zero("analytic recurrence",s.series(root,t,0,4).removeO()-(t*a-t**2*c**2/k+t**3*c**2*(b-a)/k**2))
zero("cooperative relaxation",(x+y+z)**2-x**2-y**2-2*x*y-2*(x+y)*z-z**2)
zero("reversal tangent",(a*t-2*b*x).subs(x,a*t/(2*b)))
print(len(checks),"exact identities passed for Stages 210–215")
