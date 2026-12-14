"""Finite checks for Notes 466-477. The analytic argument needs separate review."""
from fractions import Fraction as F
from itertools import product

from flint import arb, ctx, fmpq, fmpq_mat

if not __debug__:
    raise RuntimeError("Enable assertions")
ctx.prec = 224


def thresholds(z):
    g = (z/arb(2).sqrt()).erfc()
    r = (2/arb.pi()).sqrt()*(-z*z/2).exp()/g
    return -g.log(), r


def mean_score():
    # Exponential tilting gives the two exact Gaussian integrals in Note 467.
    total = 0
    for x, den in product(range(2, 49), (2, 4, 8, 16, 256, 1024)):
        z = arb(x)/2
        t, r = thresholds(z)
        assert z < r < z+1/z
        for eta in (arb(1)/den, 1-arb(1)/den):
            a, b = r/eta, r*eta
            left = (t-a*z+a*a/2).exp()*(
                ((a-z)/arb(2).sqrt()).erfc()-(a/arb(2).sqrt()).erfc())
            right = (t-b*z+b*b/2).exp()*((z-b)/arb(2).sqrt()).erfc()
            assert 0 < left < eta/(1-eta)
            assert 1 < right < 1/(1-eta)
            total += 1
    print("Gaussian tilted integral pairs:", total)


def descent():
    # Three groups with three affine coordinates each, p = 2.
    # Compare the derivative with the logarithmic envelope on the same ray.
    cases = decreasing = 0
    params = {i: thresholds(arb(i)) for i in range(1, 5)}

    def evaluate(eta, base, slopes, v):
        norm_sq = arb(0)
        inner = arb(0)
        for k in range(3):
            winner = arb(-1)
            derivative = arb(0)
            for z in (1, 2, 3, 4):
                t, r = params[z]
                value = deriv = arb(0)
                for a, b in zip(base[k], slopes[k]):
                    coord = a+v*b
                    assert abs(coord) > 0 and (abs(coord) > z or abs(coord) < z)
                    slope = eta if abs(coord) > z else 1/eta
                    term = (t+slope*r*(abs(coord)-z)).exp()/9
                    value += term
                    deriv += term*slope*r*b*(1 if coord > 0 else -1)
                assert not value.overlaps(winner)
                if value > winner:
                    winner, derivative = value, deriv
            norm_sq += winner*winner
            inner += winner*derivative
        return norm_sq.sqrt(), inner/norm_sq.sqrt()

    for seed in range(1, 41):
        base = [[arb(1+2*((seed*17+5*i+7*j*j) % 43))/16 for i in range(3)]
                for j in range(3)]
        slopes = [[arb((seed*7+11*i*i+17*j) % 23-11)/2 for i in range(3)]
                  for j in range(3)]
        for eta in (arb(1)/4, arb(1)/2, arb(255)/256):
            origin, _ = evaluate(eta, base, slopes, arb(0))
            for v in (arb(1)/3, arb(1), arb(2), arb(7)/3):
                u, derivative = evaluate(eta, base, slopes, v)
                if derivative < 0:
                    decreasing += 1
                for shift in (0, 1):
                    log_gain = ((origin+shift)/(u+shift)).log().max(arb(0))
                    assert -v*derivative*eta*eta < (u+shift)*(1+log_gain)
                    cases += 1
    assert decreasing > 0
    print("Ray slope inequalities and falling inputs:", cases, decreasing)


def projected_geometry():
    count = 0
    for i in range(25):
        t = F(i, 100)
        r = 2*t/(1+t*t)
        q = (1-t*t)/(1+t*t)
        for x, u in product(range(1, 9), range(-8, 9)):
            y = r*x+q*u
            v = (x-r*y)/(1-r*r)
            assert x-r*y == v*(1-r*r)
            assert u-q*y == -v*r*q
            if abs(y) <= 2*x:
                assert v >= (1-2*r)*x
            if y < 0:
                assert abs(u) >= abs(y)+r*x
            count += 1
    print("Exact two-direction projections:", count)


def records():
    # Three positions, three candidate scores. At each position use
    # the full earlier history, even for records skipped on the diagonal.
    count = falling = 0
    for values in product(range(3), repeat=9):
        rows = [values[i:i+3] for i in range(0, 9, 3)]
        lengths = [max(0, row[i]-max(row[:i], default=0))
                   for i, row in enumerate(rows)]
        used = [i for i in range(3) if lengths[i]]
        cost = sum(max(0, rows[i][i]-rows[j][i])
                   for i, j in zip(used, used[1:]))
        assert sum(lengths) <= 2+cost
        count += 1
        falling += sum(lengths) > 2
    print("Exact record configurations, including those needing a loss:", count, falling)


def powers():
    gamma = F(1, 16)
    for k in range(128):
        eps = F(1, 2**(k+8))
        eta, r0 = 1-eps, eps/1000
        lam, nu = gamma*(1+eps), gamma*(1+10*eps)
        c1 = lam/((1-2*r0)*eta**2)
        assert F(1, 16) <= gamma < lam < nu < F(1, 8)
        assert nu*eta/c1 >= 1/eta
        assert lam-gamma >= eps/16
        gamma = nu
    print("Exact successive exponent comparisons:", k+1)


def price_identity():
    # f_j(x) = exp(-d_j*x^2/2). Compute both the determinant derivative
    # and the gradient products using exact Gaussian quadratic integrals.
    cases = 0
    for n, num, seed in product(range(2, 9), range(8, 16), range(1, 6)):
        b = fmpq(num, 16)
        d = [fmpq(1+(seed*i+3*i*i) % 7, 4) for i in range(n)]
        sigma = fmpq_mat([[1 if i == j else b for j in range(n)] for i in range(n)])
        diag = fmpq_mat([[d[i] if i == j else 0 for j in range(n)] for i in range(n)])
        tilted = (sigma.inv()+diag).inv()
        det_grad = (diag.inv()+sigma).inv()
        # Conditional covariance of the other coordinates given the i-th.
        assert b*(1-b)+(1-b) == 1-b*b
        lhs = -sum(det_grad[i, j] for i in range(n) for j in range(i))
        rhs = sum(b*d[i]*d[j]*tilted[i, j] for i in range(n)
                  for j in range(n) if i != j)/(2*b)
        assert lhs == rhs
        cases += 1
    print("Exact Gaussian covariance derivative comparisons:", cases)


def layer_constants():
    assert (-arb(8)).exp()/(2*arb.pi()).sqrt()/2 < arb(1)/10000
    assert 16*arb(2).sqrt() > 22
    assert F(22**2, 2)-4*22 > 100
    # At sufficiently large n, the o(1) in the small-level bound is <= 1e-4.
    price = (1+arb(1)/10000)*arb(99901)/99998 + (-arb(99)).exp()*100000
    assert price < arb(9999)/10000-arb(1)/2000
    assert F(3, 4) < F(12, 5) and F(3, 8) < F(9, 10)
    margin = (-arb(2)/19).exp()/(40000**2*16)
    assert margin > arb(1)/10**11
    print("Five percent proof margin before rounding:", margin.str(15))


def group_union():
    cases = 0
    for rates in product(range(1, 6), repeat=4):
        levels = [F(r, 64) for r in rates]
        total = sum(levels)
        repeats = (total.denominator+total.numerator-1)//total.numerator
        assert 1 <= repeats*total < 1+total
        probability = F(0)
        for q in levels:
            beta = q/total
            assert beta/(1/total) == q
            probability += (1-probability)*q
        survival = (1-probability)**repeats
        check = F(1)
        for q in levels:
            check *= (1-q)**repeats
        assert survival == check and probability <= total
        cases += 1
    print("Exact group normalizations and independent repetitions:", cases)


if __name__ == "__main__":
    mean_score()
    descent()
    projected_geometry()
    records()
    powers()
    price_identity()
    layer_constants()
    group_union()
    print("PASS: finite checks only")
