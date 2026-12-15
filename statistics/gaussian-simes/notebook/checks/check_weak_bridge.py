"""Rational checks for Notes 1088-1091. Python 3.10+, standard library only."""
from fractions import Fraction as F
from math import factorial

if not __debug__:
    raise RuntimeError("Enable assertions.")


def atan(n, terms):
    return sum(F((-1)**j, (2*j+1)*n**(2*j+1)) for j in range(terms))


def exp_lower(x):
    assert x >= 0
    return sum(x**j/factorial(j) for j in range(41))


def exp_upper(x):
    assert 0 <= x < 42
    return exp_lower(x)+x**41/factorial(41)/(1-x/42)


def integrated(a, degree):
    return sum(a*(-a*a/2)**j/((2*j+1)*factorial(j)) for j in range(degree+1))


pi0 = F(".79788456")
pi1 = F(".79788457")
a = F("1.95")
c = F(".98")
v = 1-c*c
d = F("1e-5")


def gaussians():
    lo = 16*atan(5, 14)-4*atan(239, 15)
    hi = 16*atan(5, 15)-4*atan(239, 14)
    assert pi0**2*hi < 2 < pi1**2*lo
    Glo = 1-pi1*integrated(a, 32)
    Ghi = 1-pi0*integrated(a, 33)
    assert Glo > F(".05") and Ghi < F(".052")
    assert 6*(1-pi0*integrated(F("2.7"), 33)) < Glo
    print("Normal constants and tails verified.")


def margin():
    assert F(".198")**2 < v < F(".2")**2
    y = F("2.67")
    assert c*F("3.3")-F("2.7") >= F(".2")*y
    assert pi1/(y*exp_lower(y*y/2)) < F(".009")
    assert F(".55")*pi0/(2*exp_upper(F(".8")**2/2))-F(".009") > F(".14")
    assert F(".25")*F(".198")*a-F(".05")**2/2 > F(".095")
    assert 1-1/exp_lower(F(".095")) > F(".09")
    b, u = F(".068"), F(".164")
    assert c*b > F(".066") and c*u > F(".16")
    assert F("3.3")+1/F("3.3") < F("3.61")
    assert F("3.61")*b+b*b/2 < F(".26")
    assert F("3.61")*(b+u)+(b+u)**2/2 < F(".9")
    assert 1/exp_upper(F(".9")) > F(".09")
    assert F(".14")*F(".09")/3 == F(".0042")
    print("1088: positive margin verified.")


def outer_measure():
    assert 2/(c*a) < F("1.1")
    assert exp_lower(F(".75")) > 4/a
    assert (16-a*a)/2+F(".75") < 7
    assert 2*F("1.1")*F("4.25")+14 < 24
    assert F(".052")*8*exp_upper(d*17) < F(".5")
    assert a*a/2-16*d > F("1.90")
    assert (1-a*a/16)/2 > F(".38")
    assert c-F("2.7")/4 == F("1.525")/5
    assert F("1.525")**2 > 2 and 1+F(1,16) < F("1.1")
    print("1089: core and tail measures verified.")


def shear():
    assert (8*c)**2*(1-d*d) > 36
    assert 3*(c-d*d)-(1+8*d*d) > 1
    assert 4**2 < 4*12  # 4u <= 1+12u^2
    assert 320*d*d < F(".01")
    assert 25*72*12*exp_upper(640*d*d) < 150**2
    assert 20*d*d*F(25,16) < F(".01")
    assert 25*7 < 14**2
    assert 25/exp_lower(F("2.88")) < 2*(1-F("1.44")/exp_lower(F("1.62")))
    assert (1+1/a**2)**2 < 3
    assert 4096*12 < 222**2 and 16*7 < 11**2
    assert 2*(150+28+222+22) <= 900
    print("1090: translation and density constants verified.")


def total():
    r = F("2.5")/F(".68")
    assert r**5 < 25*exp_lower(2*F(".68")*(r-1))
    assert F(".0042")-900*5*F("5e-7") == F(".00195")
    assert 2/(1-d*d) < F("2.1") and c-F("2.1")*(d+d*d) > F(".97")
    assert F("2.1")**2*d < F(".01")**2
    assert 2*pi1/(F(".97")*a) < 1
    z = F(".202")
    assert v < (F(".99")*z)**2
    assert (1+1/a**2)*z/(1-z*z) < F(".3")
    assert (1/z**2-1)*a**2/2 > 44
    assert (1/d-1)*(a**2/2-1) > 1
    assert F(".6")/exp_lower(F(44))+F("1e-6") < F("1e-5")
    assert F(".00195")-F("1e-5") == F(".00194")
    print("1091: final coefficient 0.00194 verified.")


def example():
    u, noise = F(".09"), F("1e-4")
    b2 = 1-u**2-noise**2
    assert b2 > F(".99")**2 and 1-2*noise**2 > F(".99")
    assert b2-noise**2 > c
    assert (F(4,9)*u)**2 > F(".2")**2*v
    assert noise**2 < F("5e-7")*F(".2")
    print("Example: within-group and cross-group covariance bounds verified.")


if __name__ == "__main__":
    gaussians()
    margin()
    outer_measure()
    shear()
    total()
    example()
