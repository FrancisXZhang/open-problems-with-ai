"""Rational bounds for the independent-group criterion in Notes 1074-1076.

Python 3.10+, standard library, no floating-point arithmetic.
"""
from fractions import Fraction as F
from math import isqrt

if not __debug__:
    raise RuntimeError("Enable assertions.")

levels = (5, 10, 20, 50, 75, 90, 95)
starts = (19599, 16448, 12815, 6744, 3186, 1256, 627)
# c in thousandths. Zero means the cell makes no claim.
rows = [
    (600,  2, 0, 0, 0, 0, 0, 0),
    (650,  3, 2, 0, 0, 0, 0, 0),
    (700,  4, 3, 2, 0, 0, 0, 0),
    (750,  6, 5, 3, 0, 0, 0, 0),
    (800, 10, 7, 5, 0, 0, 0, 0),
    (850, 17, 12, 8, 2, 0, 0, 0),
    (900, 32, 23, 14, 4, 0, 0, 0),
    (950, 83, 59, 37, 10, 2, 0, 0),
    (975, 200, 142, 87, 24, 5, 0, 0),
    (990, 585, 414, 253, 70, 14, 0, 0),
    (995, 1260, 890, 545, 150, 31, 4, 0),
    (999, 7000, 4900, 2900, 830, 180, 24, 5),
]
scale = 10**22
bits = 40


def atan(n, terms):
    return sum(F((-1)**k, (2*k+1)*n**(2*k+1)) for k in range(terms))


def normal_checks():
    # Machin formula, then integrate the upper Taylor polynomial on [0,a].
    pi_lo = 16*atan(5, 14)-4*atan(239, 15)
    g_hi = F(797884561, 10**9)
    assert g_hi**2*pi_lo > 2
    assert len(levels) == len(starts)
    for level, arg in zip(levels, starts):
        a = F(arg, 10000)
        term, bound = a, a
        for k in range(1, 25):
            term *= -a*a/(2*k)
            bound += term/(2*k+1)
        assert 0 < bound and 1-g_hi*bound > F(level, 100)


def exp_lo(x):
    # Lower bound on scale * exp(x), x nonnegative.
    assert x >= 0
    p = scale + (scale*x.numerator)//(x.denominator << bits)
    for _ in range(bits):
        p = (p*p)//scale
    return p


def value(c, n, s, u):
    if not u:
        return 0
    x = s*(1-((u+1-c)/c)**2)/2
    b = c/(1+(1+c)*u)
    # Multiply exact powers by the integer lower bound before dividing.
    return (b.numerator*u.numerator**(n-1)*exp_lo(x))//(
        b.denominator*u.denominator**(n-1))


def ratio(c, n, a, parts):
    s = a*a*(1+c)/(1-c)
    D = s-n+1
    assert D > 0 and n >= 2 and F(1, 2) < c < 1
    upper = 1/D+(1+c)/(2*c*D**2)
    step = (2*c-1)/parts
    # For large ranks integrate just the last quarter of the domain.
    left = 3*parts//4 if n >= 1000 else 0
    last = value(c, n, s, left*step)
    total = 0
    for k in range(left+1, parts+1):
        curr = value(c, n, s, k*step)
        total += isqrt(last*curr)
        last = curr
    return total*step/scale/upper


def main():
    normal_checks()
    print("Level caps in percent:", *levels)
    print("Normal arguments in ten-thousandths:", *starts)
    count = 0
    print("c/0.001  level(%)  rank  subdivisions  lower ratio (thousandths)")
    for key, *ranks in rows:
        assert len(ranks) == len(levels)
        c = F(key, 1000)
        for arg, level, n in zip(starts, levels, ranks):
            if n == 0:
                continue
            parts = 32
            r = ratio(c, n, F(arg, 10000), parts)
            assert r > F(201, 200), (key, level, n, r)
            print(f"{key:4d} {level:8d} {n:8d} {parts:10d} {int(1000*r):14d}")
            count += 1
    print(f"Verified {count} rank bounds. Every ratio exceeds 1.005.")


if __name__ == "__main__":
    main()
