"""Rational audit of all 52 cases in Note 1094. Standard library, Python 3.10+."""
from fractions import Fraction as F
from functools import cache
from math import isqrt
from pathlib import Path
from statistics import NormalDist

if not __debug__:
    raise RuntimeError("Enable assertions.")

g_lo, g_hi = F(".79788456080286535587989211"), F(".79788456080286535587989213")
scale = 10**12


def atan(n, size):
    return sum(F((-1)**j, (2*j+1)*n**(2*j+1)) for j in range(size))


def root_lo(x):
    return F(isqrt(x*scale**2 // 1), scale)


def lower(x):
    return F(x*scale // 1, scale)


def upper(x):
    return -lower(-x)


def integrated(x, n):
    """Integral from 0 to x of the degree n expansion of exp(-t), t=u^2/2."""
    t = -x*x/2
    s = F(1, 2*n+1)
    for k in range(n, 0, -1):
        s = F(1, 2*k-1)+t*s/k
    return x*s


@cache
def quantile(p):
    # The floating-point number only suggests the endpoints.
    j = round(-NormalDist().inv_cdf(float(p/2))*10**7)
    a, b = F(j-1, 10**7), F(j+1, 10**7)
    assert 0 < a < b
    assert 1-g_hi*integrated(a, 130) > p
    assert 1-g_lo*integrated(b, 131) < p
    return a, b


@cache
def exp_sum(x):
    s = F(1)
    for k in range(180, 0, -1):
        s = 1+s*x/k
    return s


def decay_hi(x):
    assert x >= 0
    return 1/exp_sum(lower(min(x, F(100))))


def decay_lo(x):
    x = upper(x)
    assert 0 <= x < 30
    s = exp_sum(x)
    from math import factorial
    return 1/(s+x**181/factorial(181)/(1-x/182))


def certify(lo, hi, den, entry):
    m = F(1, den)
    gap = entry/10**6
    c, v2, t = 1-gap, 2*gap, 1-4*gap
    assert 0 < lo < hi < 1 and c > F(1, 2) and v2 > 0 and t > 0
    a, a1, b = quantile(hi)[0], quantile(lo)[0], quantile(lo*m)
    lam0 = lower(g_lo*decay_lo(quantile(hi)[1]**2/2)/hi)
    lam1 = upper(g_hi*decay_hi(a1*a1/2)/lo)
    lamB = upper(g_hi*decay_hi(b[0]**2/2)/(lo*m))
    e = lower(min(a, m/(2*lam1)))
    C = upper((4+1/(e*lam0))/m)
    U = upper(b[1]/root_lo(c))
    v0 = root_lo(v2)
    r = lower(e/(v0+F(1, scale))-U)
    assert lam0 > 0 and e > 0 and v0 > 0 and r >= 1 and t*e*e >= 2*v2
    E0 = decay_hi((t*e*e/v2-lamB*lamB)/2)/(m*v2*root_lo(t))
    # G(r) <= g(r)/r by the normal tail bound.
    E1 = 4*g_hi**2*C*decay_hi(r*r/2)*(1+U/r)/(root_lo(c)*v0)
    margin = lo*(1-decay_hi(a*a/2))
    assert margin > 0 and 10*(E0+E1) < 9*margin, (lo, hi, den, entry)
    return (E0+E1)/margin


def main():
    pi_lo = 16*atan(5, 26)-4*atan(239, 27)
    pi_hi = 16*atan(5, 27)-4*atan(239, 26)
    assert g_lo**2*pi_hi < 2 < g_hi**2*pi_lo
    p = Path(__file__).resolve().with_name('1094-two-means.md')
    if not p.is_file():
        p = p.parent.parent/'1093-1097'/p.name
    rows = [s.strip('|').split('|') for s in p.read_text(encoding='utf-8').splitlines()
            if s.startswith('|')]
    denoms = (2, 3, 4, 10)
    assert len(rows) == 15 and [s.strip() for s in rows[0][2:]] == [f'$1/{d}$' for d in denoms]
    end = F('1e-9')
    for row in rows[2:]:
        lo, hi, *entries = map(F, row)
        assert lo == end
        end = hi
        total = max(certify(lo, hi, d, x) for d, x in zip(denoms, entries, strict=True))
        print(lo, hi, 'cost per thousand below', total*1000 // 1+1)
    assert end == F('.999')
    print("52 cases verified by rational bounds from the displayed table.")


if __name__ == '__main__':
    main()
