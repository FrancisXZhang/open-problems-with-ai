"""Positive correlation triples. Constants and independent upper sums."""
from fractions import Fraction as F
from flint import arb as A, ctx

if not __debug__:
    raise RuntimeError("Enable assertions.")

ctx.prec = 128
one = A(1)
root = A(2).sqrt()
a = A(39)/20


def phi(x):
    return (-x*x/2).exp()/(2*A.pi()).sqrt()


def G(x):
    return (x/root).erfc()


def gains():
    assert G(a) > one/20
    assert (a*a+2*A(4).log()).sqrt() < A(132)/100*a
    X = (a*a+2*A(5).log()).sqrt()
    assert X-a < A(7)/10 and X+1/X < A(156)/100*a
    assert A(5).log() > A(8)/5
    assert A(9)/50*(1+1/(a*a)) < one/3
    for r0,c0,u0,goal in [
            (one/5,A(3)/8,A(5)/9,A(4)/100),
            (one/3,A(2)/3,A(2)/3,A(75)/1000),
            (A(2)/5,A(14)/25,A(15)/28,one/5)]:
        gap = (1-A(132)/100*u0)*a-c0*A(7)/10
        assert gap > 0 or gap < 0
        arg = gap if gap > 0 else root*gap
        C = 1-G(arg)/2-G(a)/2-(-2*r0*a*a/(1-r0*r0)).exp()
        density = r0/(1-r0*r0).sqrt()*phi(((1-r0)/(1+r0)).sqrt()*a)/(a*G(a))
        assert C*(A(4)/5)/(A(156)/100)*density > goal
    print("Window bounds passed. Gain coefficients exceed 0.04, 0.075, 0.20.")


def loss(r,u,n):
    sig = (1-r*r).sqrt()
    Ga = G(a)
    step = (12-a)/n
    total = G((a+12*r)/sig)/(2*Ga)
    p = one
    mass = G((a+r*a)/sig)/(2*Ga)
    for j in range(1,n+1):
        x = a+j*step
        new_p = G(x)/Ga
        new_mass = G((a+r*x)/sig)/(2*Ga)
        w = 1-new_p if not u else (p/u).min((1-new_p)/(1-u)).min(one)
        total += w*(mass-new_mass)
        mass,p = new_mass,new_p
    return total


def losses():
    for n in (2053,4096):
        assert loss(one/5,0,n) < A(137)/1000
        assert loss(one/5,one/4,n) < A(46)/1000
        assert loss(A(2)/5,0,n) < A(19)/1000
    print("Two subdivisions: weak bounds 0.137, 0.046. Strong bound 0.019.")


def combine():
    assert 1-F(1,20)-F(10,9)/4-F(1,45) == F(13,20)
    assert 6*F(4,100) > 2*F(75,1000) == F(15,100)
    assert F(15,100)*F(13,20) > F(9,100)
    total = 0
    for l in (1,2):
        total += F(46,1000)*l + (F(137,1000)+F(91,1000)*l)*F(l,9)
    total = total*2+4*F(19,1000)*F(20,9)
    assert total < F(64,100)
    assert F(4,5)*F(44,45)-F(64,100) > F(9,100)
    assert F(4,5)*F(13,20) > F(9,100)
    assert F(9,100) > 6*F(41,3000)
    assert one/100*A(80)**(-A(9)/50) > one/250
    print("Loss below 0.64, positive group margin coefficient 0.09.")


if __name__ == "__main__":
    gains()
    losses()
    combine()
