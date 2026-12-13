"""Interval certificate for note 171. Exact rational and dyadic inputs, python-flint."""
from fractions import Fraction
from flint import arb as A,ctx

import sys
fine='--fine' in sys.argv
ctx.prec=320 if fine else 192
def rat(x):
    f=Fraction(str(x))
    return A(f.numerator)/f.denominator

def check(tag, ok):
    if not ok:
        raise ArithmeticError(tag)

pi=A.pi()
s2=A(2).sqrt()
p0=1/(2*pi).sqrt()
def z(p): return s2*p.erfcinv()
def Phi(x): return (-x/s2).erfc()/2

alpha=rat('0.05')
W=rat('0.005')
a,c,b=z(alpha),z(alpha-W),z(W)
L=(b*b-c*c).sqrt()
L2=(z(W*3/4)**2-c*c).sqrt()
k=((a*a-c*c)/2).exp()
u=(A(25)/180*pi)
print("bits",ctx.prec)
print("a c b L L2 k")
print(*[q.str(16) for q in [a,c,b,L,L2,k]])
check("theta",u.sin()>rat('.42') and u.cos()<rat('.91'))
check("corner",a+rat('.42')*c<b and k>rat('.84'))
check("small", (a+rat('.03')*c)/(1-rat('.03')**2).sqrt()<L2)
check("0.7",2*rat('.7')**2<1)
# Note 18 (7), the forward difference increases in t. Compare left on
# the right end with right on the left end as long as the latter is >=0.
check("a",a>s2)
h=a*alpha/(2*p0*(-a*a/2).exp())
v=rat('.9')*h
gap=A(1)
for j in range(4096):
    l=A(j)/4096
    r=A(j+1)/4096
    rhs=1-v*(1+(l/a)**2)
    if rhs<0:
        continue
    s=(r/a).atan()+u
    check("sec",s<pi/2)
    lhs=((r*r-(a*s.tan())**2)/2).exp()
    check("merge",lhs>rhs)
    gap=gap.min(lhs-rhs)
print("merge 25 degrees, 4096 cells, gap at nonnegative RHS >",gap.lower().str(9))
n=4
q=[z(W*i/n) for i in range(1,n+1)]
def bounds(tag,lower,upper,cutoff,cost,cap,count=2048):
    if fine:
        count *= 4
    low,high=rat(lower),rat(upper)
    m=A(10)
    for i in range(count):
        r=(low+(high-low)*i/count).union(low+(high-low)*(i+1)/count)
        sd=(1-r*r).sqrt()
        rate=A(1) if cost==0 else (k/(2*r)).min(1) if cost==1 else (k*sd).min(1)
        top=((a-r*c)/sd).min(cutoff)
        bottom=((-a-r*c)/sd).max(-cutoff)
        check("intersect",top>bottom)
        ext=rate*(Phi(top)-Phi(bottom))
        if cost==0:
            inside=Phi((a-r*b)/sd)-Phi((-a-r*b)/sd)
        else:
            t=a.min(r*b)
            inside=sum(Phi((t-r*zz)/sd) for zz in q)/n + (a-r*b).max(0)*p0/sd
        diff=ext-inside
        if not diff>rat(cap):
            raise ArithmeticError((tag, i, r.str(10), diff.str(10),cap))
        m=m.min(diff)
    print(tag,lower,upper,count,"verified >",cap,"minimum lower endpoint",m.lower().str(9))

bounds("all small","0",".21",L,0,"-.0056")
bounds("all medium",".21",".42",L,0,".0021")
bounds("all large first",".42",".7",L,1,".0021")
bounds("all large second",".7",".91",L,2,".0021")
bounds("reduced small",".03",".21",L2,0,"0",4096)
check("balance",3*rat('.0021')>rat('.0056'))
print("mass split passed")
