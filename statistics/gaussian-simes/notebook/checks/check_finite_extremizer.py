"""Local checks for Notes 530-535. Neither a search for maxima nor a proof of existence."""
from itertools import product
from math import comb
from flint import arb, ctx

if not __debug__:
    raise RuntimeError("Enable assertions")

ctx.prec = 192
pi = arb.pi()
root = arb(2).sqrt()


def quantile(p):
    return root * (1 - p).erfinv()


def cdf(x):
    return (1 + (x / root).erf()) / 2


def cells():
    count = 0
    for d in range(1, 17):
        for h in range(1, 101):
            regions = lambda n, k: sum(comb(n, j) for j in range(k + 1))
            r = regions(h, d)
            assert r == regions(h - 1, d) + regions(h - 1, d - 1)
            assert r <= (1 + h)**d
            count += 1
    print(f"Hyperplane count: {count} integer recurrence and upper bound checks")


def cyclic():
    cuts = 0
    for n in range(2, 31):
        for first, size in product(range(n), range(1, n + 1)):
            bits = [(i - first) % n < size for i in range(n)]
            assert sum(bits[i] != bits[i - 1] for i in range(n)) == 2 * (size < n)
            cuts += 1
    words = 0
    for n in range(3, 11):
        for w in product((-1, 0, 1), repeat=n):
            if 1 not in w or -1 not in w or any(w[i] * w[i-1] < 0 for i in range(n)):
                continue
            changes = sum(w[i] != w[i-1] for i in range(n))
            assert changes >= 4
            words += 1
    print(f"Circle: {cuts} consecutive subsets and {words} marked cycles")


def smaller(a, b):
    if a < b:
        return a
    assert b < a
    return b


def larger(a, b):
    return -smaller(-a, -b)


def integral(z, low, high):
    if high < low:
        return arb(0)
    assert low < high
    return cdf(z * high.tan()) - cdf(z * low.tan())


def segment(z, low, high, offset):
    if offset is None:
        return integral(z, low, high)
    return (integral(z, low, smaller(high, (offset - pi)/2))
            + integral(z, larger(low, offset/2), high))


def angular(x, y, offset):
    # Positive side of one old normal, with s between -pi/2 and pi/2.
    a = (y / x).atan()
    b = (x / y).atan()
    if isinstance(offset, str):
        # At the other old axis the two limits coincide exactly with +/- pi/4.
        assert offset == "orthogonal" and a < pi/4 < b
        return integral(y, -b, -pi/4) + integral(y, pi/4, b)
    return (segment(x, -a, a, offset) + segment(y, -b, -pi/4, offset)
            + segment(y, pi/4, b, offset))


def diagonal():
    for pct in [1, 5, 10, 30, 50, 75, 90, 99]:
        alpha = arb(pct) / 100
        x, y = quantile(alpha / 2), quantile(alpha)
        old = angular(x, y, None) + angular(x, y, "orthogonal")
        assert old.contains(1) and abs(old - 1) < arb("1e-44")
        diag = angular(x, y, pi/4) + angular(x, y, 3*pi/4)
        threshold = y - (root-1)*x
        if threshold > 0:
            conditional = 2 * (cdf(x) - cdf((root-1)*x))
        else:
            assert threshold < 0
            conditional = 2 * (1 - cdf(y/(root-1)))
        assert 0 < diag < 1 and diag.overlaps(conditional)
        assert abs(diag - conditional) < arb("1e-44")
        if pct == 5:
            lower = int((diag * 10**9).floor().unique_fmpz())
            assert lower < diag * 10**9 < lower + 1
            print(f"At 5% the diagonal derivative of F for added mass lies in ({lower},{lower+1}) / 10^9")
    print("Old axis and diagonal: 8 levels, both branches of Note 534")


def cardinality():
    alpha = arb(1) / 20
    a = quantile(alpha)
    assert a > root
    g = (2 / pi).sqrt() * (-a**2 / 2).exp()
    for pct, n in [(50, 2259), (49, 2824), (45, 7603), (40, 34624), (25, 126646917)]:
        kappa = arb(pct) / 100
        b = ((1 + a*g/alpha) / kappa).sqrt()
        assert b > a
        k = alpha * (pi/2).sqrt() * b**2 / a * ((a**2 - b**2)/2).exp()
        L = b**2 * (-b**2/2).exp() * (b**2 - a**2).sqrt() / a
        C = alpha**2 * pi / 2 * (b**2 / 2).exp()
        combined = pi * C * L / k**2
        closed = pi * a * (b**2-a**2).sqrt() / b**2 * (b**2-a**2).exp()
        assert n < combined < n+1 and n < closed < n+1
        assert closed.overlaps(combined) and abs(closed - combined) < arb("1e-40")
        print(f"At 5%, kappa={pct}/100: both forms strictly between {n} and {n+1}")


if __name__ == "__main__":
    cells()
    cyclic()
    diagonal()
    cardinality()
