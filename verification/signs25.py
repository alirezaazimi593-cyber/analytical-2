"""Stage 25. Interval constants and rational sign tests. Run with assertions."""
from fractions import Fraction as F
import constants22 as u
from outward22 import I, sqrt

assert I('.164') < u.s0 < I('.166')
assert 4*u.c0*u.D*u.q**2 > I('.65')
assert 4*u.s0 > I('.65')
assert u.D*(u.c0*u.q**2+2*(1-u.nu)*(u.iv.pi/u.b)**2)>I('.65')
assert 1/sqrt(u.J)<I('1.2') and u.q<I('.00315')
assert (I('.65')-I('.583'))/(I('.65')-I('.164'))>I('.36')**2
d=I('.357')
e=I('.141')
assert d-2*e>I('.074')
assert d-sqrt(2*d*e)>I('.039')
assert d-sqrt(d*e/2)>I('.198')
assert I('.36')*I('.039')/(I('1.5')*I('.00315')*I('1.2'))>I('2.4')
assert I('.36')*I('.198')/(I('1.5')*I('1.2'))>I('.039')
print('Interval constants passed')
count=[0,0]
for k in range(524,583):
    sig=F(k,1000)
    d=sig-F(165,1000)
    e=F(660,1000)-sig
    for p in (1,-1):
        for j in range(-200,101):
            r=F(j,100)
            if r>p or 2*e*r*r>d*p*p:
                continue
            common=d*p-2*e*r
            relative=d*p+e*r
            assert p*common>F(39,1000)
            assert p*relative>0
            if p==1:
                assert relative>F(198,1000)
            count[p<0]+=1
assert min(count)>0
print('Admissible carrier samples (+,-):',count)
# D2/D1=8, displacement lift (8/9,-1/9), t1=1,t2=2
assert 8*F(1,9)-F(8,9)==0
assert (F(8,9)-2*F(1,9))/2==F(1,3)
