"""Two groups with arbitrary cross-correlations. See Notes 1093-1094.

Python 3.10+, python-flint 0.9.0. Entries in each row give the endpoints
of the level interval and the allowed (1-c) in millionths for minimum
group weight 1/2, 1/3, 1/4 and 1/10.
"""
from flint import arb as A, ctx

if not __debug__:
    raise RuntimeError("Enable assertions.")
ctx.prec = 192
rows = [
    (".000000001", ".000001", "3", "1.5", ".8", ".12"),
    (".000001", ".0001", "8", "3.5", "1.9", ".28"),
    (".0001", ".001", "17", "7", "4", ".55"),
    (".001", ".01", "28", "12", "6", ".9"),
    (".01", ".05", "55", "23", "12", "1.6"),
    (".05", ".10", "110", "45", "23", "3"),
    (".10", ".20", "160", "64", "33", "4.2"),
    (".20", ".50", "240", "95", "49", "6"),
    (".50", ".80", "500", "200", "100", "12"),
    (".80", ".90", "210", "190", "175", "23"),
    (".90", ".95", "46", "42", "39", "26"),
    (".95", ".99", "1.4", "1.2", "1.2", "1"),
    (".99", ".999", ".01", ".009", ".009", ".008"),
]
root = A(2).sqrt()
g0 = (2/A.pi()).sqrt()


def z(p):
    return root*(1-p).erfinv()


def g(x):
    return g0*(-x*x/2).exp()


def G(x):
    return (x/root).erfc()


def check(lo, hi, den, gap):
    m = A(1)/den
    v = (2*gap).sqrt()
    c = 1-gap
    a0, a1, B = z(hi), z(lo), z(lo*m)
    e = a0.min(m*lo/(2*g(a1)))
    C = 4/m+hi/(e*m*g(a0))
    U = B/c.sqrt()
    r = e/v-U
    s = 1-2*v*v
    assert lo > 0 and hi < 1 and hi > lo and c > A(1)/2
    assert r > 1 and s*e*e > 2*v*v and s > 0
    E0 = (((g(B)/(lo*m))**2-s*e*e/(v*v))/2).exp()/(m*v*v*s.sqrt())
    E1 = 4*g0*C*(g(r)+U*G(r))/(c.sqrt()*v)
    margin = lo*(1-(-a0*a0/2).exp())
    assert E0+E1 < margin*9/10, (lo, hi, den, gap, (E0+E1)/margin)
    return (E0+E1)/margin


def main():
    print("level lo, hi, gaps in millionths for 1/2 1/3 1/4 1/10, max cost per thousand")
    last = A(0)
    for i, row in enumerate(rows):
        lo, hi, *gaps = map(A, row)
        if i:
            assert rows[i-1][1] == row[0]
        ratios = [check(lo, hi, den, gap/10**6)
                  for den, gap in zip((2, 3, 4, 10), gaps, strict=True)]
        bound = next(x for x in range(1, 901) if all(1000*y < x for y in ratios))
        print(*row, bound)
        for ratio in ratios:
            last = last.max(ratio)
    assert last < A(9)/10
    print("Verified 52 full intervals with both endpoints included.")


if __name__ == "__main__":
    main()
