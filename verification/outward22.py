"""Integer outward enclosures. No external interval package required."""
from fractions import Fraction as F
S=10**36
def pair(a,b):
 z=object.__new__(I)
 z.l,z.h=a,b
 assert a<=b
 return z
def box(t):
 return t if isinstance(t,I) else I(t)
class I:
 def __init__(self,x):
  a,b=x if isinstance(x,list) else (x,x)
  self.l=int(F(a)*S//1)
  self.h=-int(-F(b)*S//1)
  assert self.l<=self.h
 @property
 def mid(self):return (self.l+self.h)/(2*S)
 @property
 def a(self):return pair(self.l,self.l)
 @property
 def b(self):return pair(self.h,self.h)
 def __neg__(self):return pair(-self.h,-self.l)
 def __add__(self,t):
  t=box(t)
  return pair(self.l+t.l,self.h+t.h)
 __radd__=__add__
 def __sub__(self,t):return self+-box(t)
 def __rsub__(self,t):return box(t)+-self
 def __mul__(self,t):
  if isinstance(t,int) and t>=0:return pair(self.l*t,self.h*t)
  t=box(t)
  p=[a*b for a in (self.l,self.h) for b in (t.l,t.h)]
  return pair(min(p)//S,-(-max(p)//S))
 __rmul__=__mul__
 def __truediv__(self,t):
  t=box(t)
  assert t.l*t.h>0
  return self*pair(S*S//t.h,-(-S*S//t.l))
 def __rtruediv__(self,t):return box(t)/self
 def __pow__(self,n):
  assert n>=0
  if n==0:return I(1)
  if n==1:return self
  if n==2:
   l,h=self.l,self.h
   return pair(0 if l<=0<=h else min(l*l,h*h)//S,-(-max(l*l,h*h)//S))
  return self**(n//2) * self**(n-n//2)
 def __lt__(self,t):return self.h<box(t).l
 def __gt__(self,t):return self.l>box(t).h
from math import isqrt
def sqrt(x):
 return pair(isqrt(x.l*S),isqrt(x.h*S)+1)
def exp(x):
 assert -1<x<1
 v=I(1)
 for i in range(40,0,-1):v=1+x*v/i
 return v+pair(-1,1)
pi=I(['3.141592653589793238462643383279502884','3.141592653589793238462643383279502885'])
def trig(x,odd):
 # Taylor through degree 38/39 after division by 64, then six doublings.
 assert -64<x<64
 t=pair((x.l+x.h)//2,(x.l+x.h)//2)/64
 z=-t**2
 c=s=I(1)
 for i in range(38,0,-2):
  c=1+z*c/(i*(i-1))
  s=1+z*s/(i*(i+1))
 c=c+pair(-1,1)
 s=s*t+pair(-1,1)
 for i in range(6):c,s=2*c**2-1,2*s*c
 r=(x.h-x.l+1)//2
 return (s if odd else c)+pair(-r,r)
def sin(x):return trig(x,True)
def cos(x):return trig(x,False)
mpf=I
