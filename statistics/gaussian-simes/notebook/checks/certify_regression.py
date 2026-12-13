"""Arb enclosures for notes 86-87. Requires python-flint 0.9.0."""
from flint import arb, ctx
from fractions import Fraction
ctx.prec = 192

def num(x):
    x=Fraction(x)
    return arb(x.numerator)/x.denominator

def margin(q,d,D):
    z=arb(2).sqrt()*(1-q).erfinv()
    v=z/d.sqrt()
    return (v/arb(2).sqrt()).erfc()/(v*(2/arb.pi()).sqrt()*(-v*v/2).exp())-(D/d-1)

def check(q,d,D,lower):
    q,d,D=map(num,(q,d,D))
    gap=margin(q,d,D)
    print("p threshold",q.str(10),"d",d.str(10),"D",D.str(10),"margin",gap.str(16))
    if not gap>num(lower):raise ArithmeticError("failed interval test")

if __name__=="__main__":
    check(Fraction(1,10*2**20),Fraction(123,125),Fraction(127,125),"0.0009")
    c=Fraction(73,1000)
    check(Fraction(1,30),1-c-2*c*c,1+c,"0.0009")
