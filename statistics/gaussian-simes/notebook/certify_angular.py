"""Uniform-over-m rank bounds of note 16. Requires python-flint 0.9.0.
Enclose a one-dimensional supremum at each angular endpoint, then integrate
between lower and upper Riemann sums, using the exact spherical cell masses.
"""
from flint import arb,ctx
from fractions import Fraction
import sys
ctx.prec=144
pi=arb.pi()
half=pi/2
rt=arb(2).sqrt()
sqrt2pi=(arb(2)/pi).sqrt()

def G(x):
    return (x/rt).erfc()

def radial(d,x):
    # chi tail and density for an integer d>=2, using recurrence.
    e=(-x*x/2).exp()
    if d%2:
        S=G(x)
        f=sqrt2pi*e
        start=1
    else:
        S=e
        f=x*e
        start=2
    for j in range(start,d,2):
        S+=x*f/j
        f*=x*x/j
    return S,f

def mass_primitive(d,theta):
    # integral sin(theta)^(d-2) starting at zero
    if d==2:return theta
    s,c=theta.sin_cos()
    h=1-c if d%2 else theta
    for j in range(3 if d%2 else 2,d-1,2):
        h=((j-1)*h-c*s**(j-1))/j
    return h

def envelope(c,d,A,a):
    if not c>0:raise ArithmeticError(('cos',c))
    def numerator(b):
        S,f=radial(d,b/c)
        return sqrt2pi*(-b*b/2).exp()*(S-A)-G(b)*f/c
    sa,_=radial(d,a/c)
    if sa<A:return arb(0)
    if numerator(a)<0:return ((sa-A)/G(a)).max(arb(0))
    lo,hi=a,arb(32)
    if not (hi>a and radial(d,hi)[0]<A):raise ArithmeticError('bracket')
    for _ in range(40):
        b=(lo+hi)/2
        v=numerator(b)
        if v>0:lo=b
        elif v<0:hi=b
        else:break
    # The optimizer lies in [lo,hi]. Numerator and denominator are decreasing.
    good=(radial(d,lo/c)[0]-A).max(arb(0))
    return (good/G(lo)).union(good/G(hi))

def cert(d,numer,den,k,n):
    alpha=arb(numer)/den
    A=alpha*k/1000
    a=rt*(1-alpha).erfinv()
    norm=mass_primitive(d,half)
    prev=arb(0)
    prev_h=envelope(arb(1),d,A,a)
    integ=arb(0)
    for j in range(1,n+1):
        angle=half*j/n
        cur=mass_primitive(d,angle)
        curr_h=envelope(angle.cos(),d,A,a) if j<n else arb(0)
        if not cur>prev:raise ArithmeticError('angular mass',j)
        integ+=(cur-prev)*curr_h.union(prev_h)
        prev,prev_h=cur,curr_h
    bound=A+alpha*integ/norm
    if not alpha<bound<1:raise ArithmeticError('bound',bound)
    print('rank',d,'alpha',Fraction(numer,den),'A/alpha',Fraction(k,1000),
          'cells',n,'formula',bound.str(14),'upper endpoint',bound.upper().str(12),flush=True)
    return bound

if __name__=='__main__':
    if len(sys.argv)>1:cert(*map(int,sys.argv[1:]))
    else:
        for d,k,n in [(2,99,16384),(3,129,8192),(4,147,4096),(6,174,4096)]:
            cert(d,1,20,k,n)
        for d,q,k in [(2,2,309),(2,1000,45),(3,1000,56),(4,1000,63)]:
            cert(d,1,q,k,4096)
