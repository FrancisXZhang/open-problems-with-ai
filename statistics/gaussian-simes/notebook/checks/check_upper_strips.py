"""Rational scalar checks for Notes 1108-1114. Python 3.10+, standard library."""
from fractions import Fraction as F
from math import factorial

if not __debug__:
    raise RuntimeError("Enable assertions.")


def atan(n, terms):
    return sum(F((-1)**j, (2*j+1)*n**(2*j+1)) for j in range(terms))


def exp_lo(x):
    assert x >= 0
    return sum(x**j/factorial(j) for j in range(41))


def exp_hi(x):
    assert 0 <= x < 42
    return exp_lo(x)+x**41/factorial(41)/(1-x/42)


D = F("1e-6")
s = 2*D
g0lo = F(".79788")
g0hi = F(".79789")


def constants():
    pi_lo = 16*atan(5, 14)-4*atan(239, 15)
    pi_hi = 16*atan(5, 15)-4*atan(239, 14)
    assert g0lo**2*pi_hi < 2 < g0hi**2*pi_lo
    assert pi_hi**2 < 16
    assert 1/exp_lo(F(100)) < F("1e-10")
    assert 1/exp_lo(F(1000)) < F("1e-55")
    assert exp_hi(F(".5")) < 2 and exp_hi(F(1)) < 3
    # phi(x) lower bounds
    for point, bound in [(".2", ".375"), (".225", ".35"), (".5", ".32"),
                         ("1", ".24"), ("4", ".0001")]:
        x = F(point)
        assert g0lo/2 > F(bound)*exp_hi(x*x/2)
    assert F(".2")*F(".75") == F(".15")
    assert 1-F(".18")*g0hi > F(".85")
    assert 1-F(".45")*g0hi > F(5, 8)
    assert 1-F(".5")*g0hi > F(".6")
    print("Verified density bounds, normalizations and overlap of level ranges.")


def core():
    b = F(".45")
    assert 2*(1+1/b**2)/(1-4*s*s) < 13
    assert b*b*(1-4*s*s)/8 > F(".01")
    assert F(9, 8)*F(".2") == b/2
    assert 1-F(".2")*8/3 > F(".4")
    assert 1+F(".2")/8/F(".4") < 2 and F(".2")/F(".4") < 1
    assert F(".7")/16 > F(".04") and 8+F(".7")/2 < 9
    assert F(".32")/4 == F(".08")
    assert F(".01")/s**2 > 100
    assert 26*F(".2")/exp_lo(F(100)) < F("1e-4")
    assert F(".01")/s**2 >= 1/(1000*D**2)
    assert 26*s**2 < F("1e-4")
    assert F(".04")*F(".08")-9/exp_lo(F(1250)) > F(".003")
    assert F(".003")-F(".001") == F(".002")
    print("1108-1109: core and tail bounds verified.")


def spread():
    b = F(".005")
    l = b/8
    tiny = F("1e-10")
    assert (1+1/b**2)*2*s/(1-4*s**2) < 1
    assert b*b*(1-4*s*s)/(8*s*s) > 100
    assert l*l/(8*D**2) > 100
    assert 2*(l+b) < F(".5")
    assert l+200*D < b/2
    assert F(".15")-4*(l+b)-2*tiny > F(".12")
    assert (l+200*D)**2/2 < F("1e-6")
    gain = (1-F("1e-6"))*(1-3*tiny+(F(".12")-tiny)/800)
    assert gain > 1+F("1e-4")
    print("1110: separated good points and interval lengths verified.")


def variance():
    assert 10000*(F(".15")-F(".1"))**2 == 25
    assert F(".45")-F(".225")-8*D >= F(".45")/3
    assert 10**4 + 10**8*(2*2**2+2*32**2*factorial(3)) < 10**14
    assert 1-68*s*s > F(".25")
    assert F(".01")*(1-68*s*s)/(2*s*s) > 1000
    assert 2*10**14/exp_lo(F(1000)) < F("1e-40")
    assert 2*F("1e-40")/(1-F("1e-40"))**2 < F("1e-36")
    print("1111: variance and rare-event constants verified.")


def moving():
    assert 4*(3+2*2) < 128
    assert 128*F(1, 4)/1024 < F(1, 16)
    assert 2*F(1, 4)+F(1, 16) < 1
    assert 256*8 == 2048 and 8192*8 == 65536
    assert 16*D < 1 and 4*F(".2")*s < F(".5")
    assert F(".3")-F("1e-36") > F(".25")
    assert F(".7")*F(".0001")/65536/4 > F("2.5e-10")
    assert F("2.5e-10")-F("1e-36")-108/exp_lo(F(1250)) > F("1e-10")
    print("1112-1113: area, overlap and probability margins verified.")


def lower_levels():
    c = F(".99")
    a = F(".18")
    assert D**2/2 == F("5e-13")
    assert c*c < 1-D*D
    assert exp_lo(F(2)) > 2 and 1/(2*D*D) > 100
    # 1 - exp(-0.09 u) >= 0.09 u/(1+0.09 u)
    assert F(".09")/(1+F(".09")*D) > F(".04")
    assert F(".04")*F(".11")/exp_hi(F(1)) > F(".001")
    assert 2*g0hi/(c*a)+2 < 20
    assert (1+1/a**2)/(1-D**2) < 40
    assert (1/D**2-1)/2 > 10**10
    assert 2*20*40 == 1600
    assert (10**10-1)*a*a > 100 and 1600/exp_lo(F(100)) < F(".001")
    print("1114: same-sign and opposite-sign estimates verified.")


if __name__ == "__main__":
    constants()
    core()
    spread()
    variance()
    moving()
    lower_levels()
