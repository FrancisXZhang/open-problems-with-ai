"""Local checks for Notes 377-382, using Python integers, fractions and Arb."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb
from flint import arb, acb, ctx

if not __debug__:
    raise SystemExit("Use Python without -O")
ctx.prec = 180


def check_exponents():
    a, u, b = F(1, 200), F(3, 5), F(59, 100)
    first = 2*u - 2 + F(1, 10)
    second = -2*b + F(1, 10)
    assert first == F(-7, 10) and second == F(-27, 25)
    assert max(first+u, second+1)+3*a <= F(-1, 20)
    assert u-b == F(1, 100)
    assert 12*a+F(3, 2)*F(1, 10) == F(21, 100)
    assert F(4, 5) > F(21, 100)
    for C in (1, 2, 10, 10**6):
        c = F(1, 1000*C)
        P = C*(96*32)**2
        q = c*c/(1024*(15+3*P))
        assert 96*c <= 1 and c*C <= 1
        assert 2*32**2*q < c*c and 96**2*C*c*c < F(1, 10)
        assert q*(15+3*P) < c*c/256 and q*(14+3*P) < a
    print("Exponents for the two grids and four choices of the moment parameter passed")


def check_cube():
    # Hold one direction fixed. Sign flips on coordinates 2,...,d act transitively.
    total = 0
    for d in range(2, 17):
        hist = Counter(abs(1+sum(s)) for s in product((-1, 1), repeat=d-1))
        both = Counter()
        for k in range(d+1):
            both[abs(d-2*k)] += comb(d, k)
        assert both == Counter({k:2*v for k, v in hist.items()})
        assert sum(k*k*v for k, v in hist.items()) == d*2**(d-1)
        assert sum(k**4*v for k, v in hist.items()) == (3*d*d-2*d)*2**(d-1)
        total += 2**(d-1)
    print(total, "sign vectors checked using relative signs, dimensions 2 through 16")


def interval(y, digits=10):
    den = 10**digits
    lo = int((den*y).floor().unique_fmpz())
    assert arb(lo)/den < y < arb(lo+1)/den
    return f"({lo}, {lo+1}) / 10^{digits}"


def joint_moment(d):
    # Note 382 at u=1. The two-sided joint tail ratio starts at 1.
    t = arb(d).sqrt()
    z = (-t).exp().erfcinv()
    x2 = 2*z*z
    assert (z.erfc()*t.exp()).contains(1)

    def derivative(r, analytic):
        if (1-r).contains(0) or (1+r).contains(0):
            return acb(arb("nan"))
        diff = (2*t-x2/(1+r)).exp() - (2*t-x2/(1-r)).exp()
        return diff/(arb.pi()*(1-r*r).sqrt(analytic=analytic))

    assert d % 2 == 0 and d > 16
    mid = d//2
    mass = arb(comb(d, mid))/(arb(2)**d)
    moment = mass
    remainder = 1-mass
    k_t = arb(1)
    for j in range(1, mid):
        left, right = arb(j-1)/mid, arb(j)/mid
        area = acb.integral(derivative, left, right, rel_tol=1e-28, abs_tol=1e-28)
        assert area.imag.contains(0) and area.real.is_finite()
        k_t += area.real
        mass = mass*(mid-j+1)/(mid+j)
        moment += 2*mass*k_t
        remainder -= 2*mass
        if remainder*t.exp() < arb("1e-18"):
            break
    # Bound skipped mass by 1 <= K_t(r) <= exp(t), including r=1.
    if j == mid-1:
        moment += 2*t.exp()/(arb(2)**d)
    else:
        assert remainder*t.exp() < arb("1e-18")
        moment += arb(0, "1e-18")

    def ew(v):
        return (-v*t-v*v).exp()*(1-2*v/t)**(-mid)

    cross = ew(1)*(z*(1-2/t).sqrt()).erfc()*t.exp()
    radial = arb(2).exp()*ew(2)
    mse = moment - 2*cross + radial
    assert mse > 0
    print("d =", d, "E[H^2] in", interval(moment), "E[(H-W)^2] in", interval(mse))
    return mse


if __name__ == "__main__":
    check_exponents()
    check_cube()
    for h in (2, 10, 20, 100):
        answer = arb(h).log().sqrt().erfc()/2
        assert answer < arb(1)/(2*h)
        print("alpha = 1/"+str(h), "limiting probability in", interval(answer, 16))
    errors = [joint_moment(d) for d in (64, 256, 1024, 4096, 16384)]
    assert all(x > y for x, y in zip(errors, errors[1:]))
    print("Finite moment checks only. These checks do not certify any limiting result.")
