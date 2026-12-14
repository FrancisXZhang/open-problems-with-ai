"""Outward-rounded bounds used in Notes 548 through 551. Requires python-flint."""
from flint import arb, ctx

if not __debug__:
    raise RuntimeError("Enable assertions")

ctx.prec = 160
pi = arb.pi()
root = arb(2).sqrt()
g = (2/pi).sqrt()
one = arb(1)
A = 3*pi/10
B = 11*pi/30
e = pi/30
S = B.sin()
s = A.sin()
C = A.cos()
c = B.cos()
r = (A/2).tan()
R = (B/2).tan()
L = c/S
U = C/s
n = e.sin()/(B/2).cos()
a0 = arb(65)/1000
w0 = arb(86)/1000


def G(x):
    return (x/root).erfc()


def H(x):
    return (x/root).erf()


def z(t):
    return root*(1-t).erfinv()


def bounds(label, v, lo, hi):
    assert arb(lo) < v < arb(hi), (label, v, lo, hi)
    print(f"{lo} < {label} < {hi}")


def sign():
    # Pure branches, mixed endpoints, and the quadratic at a change of threshold.
    assert 0 < r < R < 1 and 0 < c < C < s < S < 1
    assert n < (A/2).sin() and n < c and n*(1+1/g) < 1
    J = (1/(4*c)-c)/s
    bounds("J", J, "0.256", "0.258")
    assert L-J > arb("0.04") and 2*(r-J) > arb("0.04")
    # When the negative part is nonzero, the opposite angle exceeds 60 degrees.
    assert 2/arb(3).sqrt()-J-U > arb("0.04") and 2*r-U > arb("0.04")
    rate = 2*c/(S*S)
    assert 2*r/S > rate
    bounds("L (1-exp(-rate/10))", L*(1-(-rate/10).exp()), "0.041", "0.042")
    K = 2*R/(1-n*n)
    x = K*n*n/L
    assert 0 < x < 1
    cap = S*n*n/(a0*L*(1-n*n)*(1-x))
    bounds("cap on b in the negative case", cap, "0.52", "0.53")
    bounds("K times the density factor", K*((1-r*r)*cap*cap/2).exp(), "1.45", "1.47")
    # The squared differences of the three gaps sum to at most 6 e^2.
    D = 3*e*e/(2*(B/2).cos()**2)
    bounds("bound on sum of nu^2", D, "0.023", "0.024")
    jensen = 3*a0*z(2*G(a0)/3)
    bounds("three times the Jensen term", jensen, "0.093", "0.094")
    assert arb("0.4")*arb("0.093") > arb("1.47")*arb("0.024")
    print("Lower bound on the sum of the three second derivatives exceeds 0.0019.")


def high():
    al = G(a0)
    bounds("G(a0)", al, "0.948", "0.949")
    # Heavy case.
    u = z(al*(1-w0))
    b = z(w0)
    M = (C*u+a0)/s
    assert C*u+S*M < b and b*c > a0
    assert (b-c*a0)/S > b
    K = (1+c)*(-M*M/2).exp()/(2*S)
    ratio = G((b-c*a0)/S)/w0
    bounds("heavy gain coefficient", K, "0.754", "0.755")
    bounds("heavy loss coefficient", ratio, "0.746", "0.748")
    # Other case.
    assert al*w0 > g*(C+c)*a0
    eta = (-((z(al/2)+c*a0)/S)**2/2).exp()
    bounds("eta", eta, "0.718", "0.720")
    D = 1/r+arb(3).sqrt()+1/R
    penalty = g*(D+(C-c*eta)/S)/2
    assert 0 < penalty < arb("2.22")
    for label, a in (("zero", arb(0)), ("a0", a0)):
        beta = G(a)
        # At zero the third term is exactly zero.
        total = H(z(beta*w0)/S)+H(z(beta*(1-w0))/S)+H(a/S)
        gap = total-1-penalty*a
        bounds("nonheavy margin at "+label, gap, "0.001", "0.04")
    print("Both endpoint margins are strictly positive.")


if __name__ == "__main__":
    sign()
    high()
