"""Finite checks for Notes 459-465. No asymptotic theorem is encoded."""
from fractions import Fraction as F
from itertools import product
from math import comb
from flint import arb, ctx

if not __debug__:
    raise RuntimeError("Enable assertions")
ctx.prec = 192


def fixed_points():
    # Equal weights, independent tests. Conditional on W_1 >= s,
    # the remaining positive ramps have a binomial count.
    # Their excesses and W_1-s are independent unit exponentials.
    def prob(m, s):
        tail = (-s).exp()
        q = arb(1).exp()*tail
        y = 64*m*tail - 1
        assert y > 0
        term = arb(1)
        cdf = arb(0)
        total = arb(0)
        for k in range(m):
            if k:
                term = term*y/k
            cdf += term
            mass = comb(m-1, k)*q**k*(1-q)**(m-1-k)
            total += mass*(1-(-y).exp()*cdf)
        return total

    for m in (1, 2, 3, 8, 16, 32):
        lo = arb(1)
        hi = arb(64*m).log()-arb(1)/1024
        assert prob(m, lo) > arb(1)/4 > prob(m, hi)
        for _ in range(60):
            mid = (lo+hi)/2
            hit = prob(m, mid)
            if hit > arb(1)/4:
                lo = mid
            else:
                assert hit < arb(1)/4
                hi = mid
        assert hi-lo < arb(1)/(2**55)
        assert prob(m, lo) > arb(1)/4 > prob(m, hi)
        if m == 1:
            root = (64/(1-(arb(3)/4).log())).log()
            assert lo < root < hi
        zhi = arb(2).sqrt()*(-hi).exp().erfcinv()
        assert 1+((zhi**2/4).exp()-1)/m < 5*64*16
        den = 10**12
        lower = int((lo*den).floor().unique_fmpz())
        upper = lower+1
        assert arb(lower)/den < lo < hi < arb(upper)/den
        print("Independent family, m =", m, "cutoff times 10^12 in", (lower, upper))


def mixed_derivative():
    # Differentiate each signed density using log derivatives.
    count = 0
    for a, b, c in product(range(1, 9), range(1, 11), range(1, 11)):
        r, x, y = arb(a)/16, arb(b)/3, arb(c)/4
        p, q = r**2/(1-r**2), r/(1-r**2)
        m = 0
        for sign in (-1, 1):
            v = sign*q
            m += (v*x*y).exp()*(v+(-p*x+v*y)*(-p*y+v*x))/2
        exact = (p*p+q*q)*x*y*(q*x*y).cosh()
        exact += q*(1-p*(x*x+y*y))*(q*x*y).sinh()
        assert (m-exact).contains(0)
        assert abs(m) <= (p*p+q*q*(2+p*(x*x+y*y)))*x*y*(q*x*y).exp()
        count += 1
    print("Signed density derivative comparisons:", count)


def phases():
    count = 0
    for length in range(7, 21):
        for gap in range(6, length):
            for n in range(length, 4*length):
                for factor in [F(1), F(13, 8)]:
                    u = (2**n)*factor
                    deleted = 0
                    for phase in range(length):
                        j = (n-phase)//length
                        a = 2**(phase+j*length)
                        assert a <= u < a*(2**length)
                        deleted += u < a*(2**gap)
                    assert deleted == gap
                    count += 1
    print("Boundary and interior phase counts:", count)


def survival():
    count = 0
    for vec in product(range(6), repeat=5):
        surv = arb(1)
        ideal = arb(0)
        err = arb(0)
        for x in vec:
            q = arb(x)/8
            surv *= 1-q
            ideal -= q
            err += q*q/2
        if any(vec):
            assert 0 < ideal.exp()-surv < err
        else:
            assert ideal.exp() == surv
        count += 1
    print("Conditional survival product checks:", count)
    count = 0
    for vec in product(range(1, 6), repeat=4):
        s = sum(vec)
        for h in [F(3, 2), F(2), F(20)]:
            mass, survival = F(0), F(1)
            for x in vec[::-1]:
                beta = F(x, s)
                survival *= 1-beta/(h-mass)
                mass += beta
                assert survival == 1-mass/h
            count += 1
    print("Exact independent survival identities:", count)
    print("Five percent, union-only bound as probability:", (arb(20)/19).log().str(17))


def layers():
    count = 0
    for g, b, k in product(range(2, 6), repeat=3):
        labels = list(product(range(g), range(b), range(k)))
        n = len(labels)
        diag = close = medium = far = 0
        for i, j in product(labels, repeat=2):
            if i == j:
                diag += 1
            elif i[:2] == j[:2]:
                close += 1
            elif i[0] == j[0]:
                medium += 1
            else:
                far += 1
            count += 1
        assert diag == n and diag+close == n*n//(g*b)
        assert medium == n*n//g-n*n//(g*b)
        assert far == n*n-n*n//g
    print("Ordered within-layer pairs:", count)


if __name__ == "__main__":
    fixed_points()
    mixed_derivative()
    phases()
    survival()
    layers()
    print("PASS: finite checks only")
