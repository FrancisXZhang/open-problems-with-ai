"""Directed enclosures of all numerical inequalities used in 63. python-flint 0.9."""
from flint import arb,ctx
from fractions import Fraction as Q
ctx.prec=160

def b(x):
    q=Q(x)
    return arb(q.numerator)/q.denominator

def check(label,x,y):
    print(label, x.str(20), "<",y.str(20))
    if not x<y:
        raise ArithmeticError("overlap or failed strict inequality: "+label)

def phi(x):
    return (-x*x/2).exp()/(2*arb.pi()).sqrt()

def z(q):
    return arb(2).sqrt()*(1-b(q)).erfinv()

def main():
    v=b(".9991")
    L=b("1.95")
    a=b("2.25")
    l=b("2.75")
    check("z(.05) lower",L,z(".05"))
    check("z(.025) lower",b("2.2"),z(".025"))
    check("z(.025) upper",z(".025"),a)
    check("z(.00625) upper",z(".00625"),l)
    gap=2*L**2/(1+L**2)*b(2).log()
    check("difference of squares",b("1.08"),gap)
    check("ten times difference",1+l*l+2*b("1.25").log(),9*b("1.08"))
    check("clipping",l*l*b(".03")**2,b(".9"))
    check("normal coefficient",b(".071"),a*phi(a/v.sqrt()))
    check("exponential and sinh",b(".98"),(-1/(2*v)).exp()*(1+L**2/6))
    check("lower coefficient",b(".069"),b(".071")*b(".98"))
    check("pure gain",b(".0045"),b(".069")*b(".1")*b(".75")*b(".875"))
    check("second derivative interval",2*phi(b(1))/v,b(".50"))
    check("fourth derivative interval",4/(arb.pi()*v**2),b("1.28"))
    check("fourth derivative density",3/((2*arb.pi()*v).sqrt()*v**2),b("1.24"))
    check("band length coefficient",1/phi(a),b(32))
    check("first covariance",b(".5")*(1+2/b("5.84")),b(".70"))
    check("second covariance",b(".31")*32*b(".05")*(3+a*a)/b("5.84"),b(".70"))
    check("weighted moment",2+b(".1")*(a*a+1),b("2.61"))
    check("total error",b(".70")*(3+b("2.61")),b(4))
    if Q(".0045")-4*Q(".03")**2!=Q(".0009"):
        raise ArithmeticError("final rational subtraction")
    print("remaining coefficient at least .0009")
    n=1000
    psi=b(".03")**2/n*(1+z(Q(1,40*n))**2)
    check("example truncation",psi,b(1))
    check("example 2000 tests",b(".05")-b(".0009")*psi/40,b(".04999999963"))
if __name__=="__main__":
    main()
