"""Rational enclosures for the one-dimensional cutoffs in Notes 798-802."""
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt


def atan_reciprocal(n):
    small = sum(F((-1)**k, (2*k+1)*n**(2*k+1)) for k in range(80))
    return small, small + F(1, 161*n**161)


def normalizer():
    # Machin's identity and alternating arctangent tails.
    a, b = atan_reciprocal(5), atan_reciprocal(239)
    low, high = 8*a[0]-2*b[1], 8*a[1]-2*b[0]  # pi/2
    scale = 10**80
    l = F(isqrt(int(low*scale**2)), scale)
    h = F(isqrt(int(high*scale**2))+1, scale)
    assert l*l <= low < high <= h*h
    return l, h


C, D = normalizer()


@lru_cache(None)
def integral(x):
    """Enclose integral from x to infinity of exp(-t*t/2)."""
    if x < 0:
        l, h = integral(-x)
        return 2*C-h, 2*D-l
    q = x*x/2
    assert q <= 55
    # Outward rounding at a common integer scale for each rational term.
    # The first omitted term after 256 summands is positive.
    scale = 10**85
    term = x
    low = 0
    for k in range(256):
        low += term.numerator*scale//(term.denominator*(2*k+1))
        term *= -q/(k+1)
    lo, hi = F(low, scale), F(low+256, scale)+term/513
    assert 0 < C-hi <= D-lo
    return C-hi, D-lo


def exponential(q):
    assert 0 <= q <= 25
    term = total = F(1)
    for k in range(1, 193):
        term *= q/k
        total += term
    return total, total+term*q/(193-q)


def sign(a, b):
    # Sign of F_a(b) after multiplying by exp(-(1-a)^2 b^2/2).
    l, h = exponential(a*(2-a)*b*b/2)
    u, v = integral(b)
    i, j = integral((1-a)*b)
    k, m = integral((1+a)*b)
    if 2*l*u > j+m:
        return 1
    if 2*h*v < i+k:
        return -1
    raise AssertionError("unresolved sign")


# r, central b in millionths, central z in millionths, sufficient mass.
cases = [
    ("21/100", 6512245, 6137957, "0.000000001"),
    ("22/100", 4364699, 4084895, "0.000045"),
    ("23/100", 3394406, 3152592, "0.0017"),
    ("24/100", 2809263, 2587606, "0.0097"),
    ("1/4",    2406552, 2196871, "0.029"),
    ("11/40",  1768809, 1573524, "0.116"),
    ("3/10",   1370896, 1181563, "0.238"),
    ("1/3",    1002434,  818484, "0.414"),
    ("7/20",    857488,  676860, "0.499"),
    ("2/5",     511963,  349737, "0.727"),
    ("9/20",    243010,  124775, "0.901"),
    ("12/25",    97632,   32942, "0.974"),
    ("49/100",   49318,   11922, "0.991"),
]


if __name__ == "__main__":
    assert __debug__
    for a in (F(1, 8), F(3, 8), F(1, 2)):
        for b in map(F, (1, 2, 4, 6)):
            assert sign(a, b) == 1
    assert sign(F(3, 5), F(5)) == -1
    print("Positive checks up to and including a=1/2: 12")
    print("Negative local integral at a=3/5, b=5: certified")
    print("r | b bracket in millionths | scaled bracket in millionths | sufficient mass")
    for value, b, z, mass in cases:
        r = F(value)
        a = 2*r/(1-r)
        sigma2 = (1+r)*(1-2*r)/(1-r)
        bl, bh = F(b-1, 10**6), F(b+1, 10**6)
        zl, zh = F(z-2, 10**6), F(z+2, 10**6)
        assert sign(a, bl) == 1 and sign(a, bh) == -1
        assert 0 < zl*zl < sigma2*bl*bl < sigma2*bh*bh < zh*zh
        assert integral(zl)[1] < C*F(mass)
        print(f"{value} | {b-1}..{b+1} | {z-2}..{z+2} | {mass}")
    print("Finite enclosures only. Analytic reductions require separate review.")
