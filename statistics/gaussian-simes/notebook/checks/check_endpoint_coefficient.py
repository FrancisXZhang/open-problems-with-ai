"""Strict interval inequalities for Note 527. No event probabilities are simulated."""
from flint import arb, ctx

if not __debug__:
    raise RuntimeError("Enable assertions")

ctx.prec = 224


def z(p):
    return arb(2).sqrt()*(1-p).erfinv()


def example(den, k):
    alpha = arb(1)/den
    c = arb(k)/100
    s = (1-c*c).sqrt()
    C, D, H, b, a = (z(alpha*i/100) for i in (49, 98, 2, 51, 100))
    r = arb(1)/1000
    h = arb(1)/200
    assert C/c < 3
    assert C/c+2*r < H
    assert (C+D)/(2*c)+2*r < b
    assert (C-a)/(2*c)+2*r < a
    assert a/c-a > 100*r+3*h*h
    assert b > D
    assert C-r/2 > D
    assert a > r
    assert (C-a+r)/(2*s) < 1
    assert (C+a-3*r/2)/(2*c)-3*h*h+44*r > C
    assert r/2 < alpha/50
    assert 2*c*s <= 1
    print(f"alpha=1/{den}, c={k}/100: 12 interval comparisons passed")


def constants():
    n = arb(100)
    h = arb(1)/200
    assert arb(-5).exp()/(2*arb.pi()) > arb(1)/1000
    assert 2*(-arb(1)/2).exp()/(2*arb.pi()).sqrt() > arb(1)/3
    assert (2*arb.pi()).sqrt() < 3
    assert h*h+3*h**4 < arb(2)/1000
    assert (arb(1)/1000)+3*h**4 < arb(2)/1000
    assert (arb(2).log()-arb(405)/1000) > 0
    assert ((arb(2).log()-arb(405)/1000)*n).exp() > 3*10**11
    assert 2*arb(2).log() < 2
    assert 4*((2*arb(2).log()-2)*n).exp() < 1
    print("9 common interval comparisons passed (224 bits)")


if __name__ == "__main__":
    example(20, 95)
    example(2, 82)
    constants()
