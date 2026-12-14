"""Finite checks for Notes 439-447. Requires python-flint. No asymptotic claims."""
from itertools import combinations, combinations_with_replacement, product
from fractions import Fraction as F
from flint import arb, ctx

if not __debug__:
    raise RuntimeError("Assertions must be enabled")
ctx.prec = 192
rt = arb(2).sqrt()


def positive(x):
    if x > 0:
        return x
    assert x < 0
    return arb(0)


def prob(h, r, n):
    # Given the first projection z(n), the aligned neighbours are r z(n) +/- s V.
    # A witness using k of the three labels can use the threshold log(3 h / k).
    if n > arb(3 * h).log():
        return arb(1)
    assert n < arb(3 * h).log()
    if n < arb(h).log():
        return arb(0)
    assert n > arb(h).log()
    x = rt * (-arb(n)).exp().erfcinv()
    s = (1 - r*r).sqrt()
    left = positive((r*x - rt * (arb(1)/h).erfcinv()) / s)
    small = (left / rt).erf()
    if n < (arb(3*h)/2).log():
        return small
    assert n > (arb(3*h)/2).log()
    right = positive((rt * (arb(2)/(3*h)).erfcinv() - r*x) / s)
    if left >= right:
        return arb(1)
    assert left < right
    return small + (right / rt).erfc()


def median_times():
    checks = 0
    for h in (2, 3, 4, 5, 10, 20, 25, 50, 100, 500, 1000):
        for numerator in range(1,100):
            r = arb(numerator)/100
            last = arb(-1)
            for n in range(12):
                value = prob(h, r, n)
                assert value >= last and (value < arb(1)/2 or value > arb(1)/2)
                checks += 1
                if value > arb(1)/2:
                    assert n-1 < arb(3*h).log()
                    if h == 20 and numerator in (50, 75, 95, 99):
                        print(f"h=20, r={numerator}/100, median n={n}")
                        for label, x in (("before",last),("at",value)):
                            a = int((x*1000000).floor().unique_fmpz())
                            assert a <= x*1000000 and x*1000000 < a+1
                            if a not in (0, 1000000):
                                assert a < x*1000000
                            print(f"  {label}: scaled by 1000000 in [{a},{a+1})")
                    break
                last = value
            else:
                raise AssertionError("Missing median")
    print("Conditional probability comparisons:", checks)


def rotating_kernels():
    count = 0
    phi0 = 1 / (2*arb.pi()).sqrt()
    def phi(x):
        return phi0 * (-x*x/2).exp()
    for a, b2, delta, off in product((4, 10, 50, 200), (50,80,97), (0, 1, 4, 10), range(-7,8)):
        z0 = rt * (-arb(a)).exp().erfcinv()
        z = rt * (-arb(a+delta)).exp().erfcinv()
        mu = (arb(b2)/100).sqrt() * z0
        b = mu / z
        sigma = (1-b*b).sqrt()
        x = abs(mu + sigma * off) + arb(1)/1000
        def risk(y):
            return 2*phi(y) / (y/rt).erfc()
        lhs = (x/rt).erfc()*arb(a+delta).exp()*b/sigma*(
            phi((z-b*x)/sigma) - phi((z+b*x)/sigma))
        rhs = b*risk(z)/risk(x)/sigma*(phi((x-mu)/sigma) - phi((x+mu)/sigma))
        assert lhs.overlaps(rhs) and abs(lhs-rhs) < arb("1e-40")
        count += 1
    print("Fixed-centre kernel identity, interval spot checks:", count)


def matrix_test():
    # Six rational unit vectors in the plane. Test arbitrary outside directions too.
    vec = [(5,0),(0,5),(3,4),(4,-3),(-3,4),(-4,-3)]
    def dot(x, y):
        return sum(a*b for a,b in zip(x,y))
    grams = [[abs(dot(x,y)) for x in vec] for y in vec]
    cases = 0
    for mass in product(range(4), repeat=len(vec)):
        rows = [sum(w*x*x for w,x in zip(mass,row)) for row in grams]
        frob2 = dot(mass, rows)
        assert max(rows)**2 <= 25**2*frob2
        assert sum(w*dot(mass,row) for w,row in zip(mass,grams))**2 <= sum(mass)**2*frob2
        for cutoff in (1,7,14,20,25):
            for row in grams:
                strong = sum(w for w,x in zip(mass,row) if x >= cutoff)
                assert (cutoff**2*strong)**2 <= 25**2*frob2
                cases += 1
    print("Strong-neighbour projection bounds:", cases)


def edges():
    count = 0
    for n in range(4,23):
        edges = list(combinations(range(n),2))
        hits = [0]*len(edges)
        for (j,(a,b)), (k,(c,d)) in combinations_with_replacement(enumerate(edges),2):
            r = int(a == c) + int(b == d) - int(a == d) - int(b == c)
            same_vertex = bool({a,b} & {c,d})
            hits[j] += same_vertex
            if j != k:
                hits[k] += same_vertex
            # r/4 is the shared endpoint term for two different test labels.
            for q in (F(1,20), F(1,57), F(1,1000)):
                corr = abs((1-q)*r/4 + q*(1 if (j-k)%3 == 0 else F(-1,2)))
                if same_vertex:
                    assert F(1,8) < corr <= F(21,40)
                else:
                    assert q/2 <= corr <= q
                count += 1
        assert min(hits) == max(hits) == 2*n-3
    print("Exact edge-pair classifications:", count)


if __name__ == "__main__":
    median_times()
    rotating_kernels()
    matrix_test()
    edges()
    print("PASS: local checks only")
