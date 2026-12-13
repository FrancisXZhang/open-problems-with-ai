"""Rigorous angle and level certificates for note 19. Uses python-flint 0.9.0.
All candidate inputs rational (angles in degrees). Integral uses monotone
lower sums against exact chi masses. No random variables are sampled.
"""
from flint import arb,ctx
from fractions import Fraction
ctx.prec=232
def ar(q):return arb(q.numerator)/q.denominator
pi=arb.pi()
rt=arb(2).sqrt()
def G(x):return (x/rt).erfc()
def below(n,x):return (x*x/2).gamma_lower(arb(n)/2,regularized=1)
def check(d,angle,level=Fraction(1,20),N=4096):
    alpha=ar(level)
    a=rt*(1-alpha).erfinv()
    delta=pi*ar(Fraction(angle))/180
    s,c=delta.sin_cos()
    y=(1+c)/(1-c)
    D=a*a*y-d+1
    conditions=[
        a*a-2, c-arb(1)/2, D,
        (y-1)*a*a-(d-2)-2*a*a*y/D,
        a*a-d/(1+y)-2*a*a/D,
        (y+1-1/(c*c))*a*a-d]
    if not all(r>0 for r in conditions):
        raise ArithmeticError((d,angle,conditions))
    # Only need a lower bound. The probability beyond the truncation point
    # is nonnegative. Monotonicity holds on each cell, including endpoints.
    U=arb(d-1).sqrt()+5
    prev=arb(0)
    I=arb(0)
    for j in range(1,N+1):
        t=U*j/N
        curr=below(d-1,t)
        if not curr>prev:raise ArithmeticError(('chi mass',d,j,curr,prev))
        I+=(curr-prev)*G((a+s*t)/c)
        prev=curr
    plus=I/2*(1-(-a*a*s*s/(2*c*c)).exp())
    minus=alpha**2*y.sqrt()*(-a*a*(y-1)/2).exp()
    if not plus>minus>0:raise ArithmeticError((d,angle,plus,minus))
    print('d',d,'deg',angle,'alpha <=',level,'positive lower',plus.str(11),
          'mixed upper',minus.str(11),'ratio lower',(plus/minus).str(9),flush=True)

if __name__=='__main__':
    for d,n in [(2,556),(3,532),(4,514),(5,499),(6,486),(7,475),(8,465),
                (10,449),(12,436),(15,420),(20,399),(30,345),(50,280)]:
        check(d,Fraction(n,10))
    for d,n,q in [(2,580,1000),(3,570,1000),(10,500,1000),(2,590,1000000)]:
        check(d,Fraction(n,10),Fraction(1,q))
