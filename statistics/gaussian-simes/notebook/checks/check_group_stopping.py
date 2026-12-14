"""Finite arithmetic and outward enclosures for Notes 383-389, not a proof checker."""
from fractions import Fraction as F
from itertools import product, permutations
from math import comb
from flint import arb, acb, ctx

if not __debug__:
    raise SystemExit("Use Python without -O")
ctx.prec = 192


def stopping():
    # Two groups. Each one updates its score, then either drops out or updates again.
    # Scores are integer units. Accounting is pointwise, so update differences may be negative.
    count = overs = 0
    schedules = sorted(set(permutations((0, 0, 1, 1))))
    for order in schedules:
        for new in product((0, 1, 4, 6), repeat=4):
            for err in product((0, 2), repeat=4):
                for barrier in ((6, 6, 6, 6), (7, 7, 5, 5), (5, 7, 7, 4)):
                    b = [2, 2]
                    extra = [0, 0]
                    initial = sum(b)
                    remainder = initial
                    charged = drift = exit_err = 0
                    alive = True
                    for g, v, e, level in zip(order, new, err, barrier):
                        if alive:
                            drift += b[g]-v
                        b[g], extra[g] = v, e
                        if alive and sum(b)+sum(extra) >= level:
                            alive = False
                            charged += level
                            exit_err += sum(extra)
                        remainder = sum(b)*alive
                        assert exit_err <= sum(err)
                        assert charged + drift + remainder <= initial+exit_err
                    overs += charged + drift + remainder > initial
                    count += 1
    print(count, "stopping paths with four prefixes,", overs, "requiring a correction")


def fractions():
    checks = 0
    for n in range(1, 12):
        for mask in product((0, 1), repeat=n-1):
            endpoints = [0]+[j for j, b in enumerate(mask, 1) if b]+[n]
            for independent in (0, 1, 3):
                total = n+independent
                for h in (F(1001, 1000), F(2), F(20)):
                    tail = F(independent, total)
                    bound = 1-tail/h
                    for j in range(len(endpoints)-1, 0, -1):
                        weight = F(endpoints[j]-endpoints[j-1], total)
                        assert h-tail > weight
                        bound *= 1-weight/(h-tail)
                        tail += weight
                    assert bound == 1-1/h and tail == 1
                    checks += 1
    print(checks, "exact product comparisons")
    for C in (2, 3, 10, 10**4, 10**9):
        c = F(1, 1000*C)
        P = 10**9*C
        p0 = c*c/4096
        q = p0/(100*P)
        assert (24*P+2)*q < p0 and 3*q < p0
        assert 16*p0-q-p0 > p0 and p0 < F(1, 200)
        assert 128**2*q < c*c and (342*64)**2*q < 1
        assert 96**2*C*c*c < F(1, 10)
        assert P-C*(342*64)**2//2 > C and c*C < 1
        assert 64**2 == 16*256
    print("Five rational parameter sets passed")


def quadratic():
    # Check tr(P Q) in the covariance for non-coordinate orthogonal projections.
    # For Rademacher fourth moments the formula is different. Use the exact Gaussian
    # moments of 0 with mass 2/3 and +/-sqrt(3) each with mass 1/6, up to order 4.
    tally = 0
    for d in range(2, 7):
        for k in range(1, d+1):
            # P averages all coordinates, Q retains just the first k.
            n = z = 0
            for y in product((-1, 0, 1), repeat=d):
                freq = 4**y.count(0)
                left = 3*sum(y)**2-d
                right = 3*sum(x*x for x in y[:k])-k
                z += left*right*freq
                n += freq
            assert n == 6**d and z == 2*k*n
            tally += 1
    print(tally, "quadratic covariance checks")
    for k in range(2, 81):
        mgf = sum(arb(comb(k, j))*(arb((2*j-k)**2)/(4*k)).exp()
                  for j in range(k+1))/(arb(2)**k)
        assert mgf < 3
    print("79 binomial exponential moments below 3")


def bound(x, digs=16):
    den = 10**digs
    k = int((x*den).floor().unique_fmpz())
    assert arb(k)/den < x < arb(k+1)/den
    return f"({k}, {k+1}) / 10^{digs}"


def phi_limit(h):
    a = arb(h).log().sqrt()
    p = 1-a.erfc()/2
    integral = acb.integral(lambda z, _: (-z*z).exp(), 0, a)
    check = arb(1)/2+integral.real/arb.pi().sqrt()
    assert integral.imag.contains(0) and check.overlaps(p)
    return p


if __name__ == "__main__":
    stopping()
    fractions()
    quadratic()
    for h in (2, 10, 20, 100):
        two = 1-phi_limit(2*h-1)*phi_limit(2*h)
        three = 1-(1-arb(1)/(3*h))*phi_limit(3*h-2)*phi_limit(3*h-1)
        assert 0 < two < 1/arb(h) and 0 < three < 1/arb(h)
        print(f"alpha=1/{h}: two scales in", bound(two), "with final group in", bound(three))
    print("No finite-dimensional rejection probability or asymptotic assertion is certified here.")
