"""Checks for Notes 737-742 using integer grids and Gaussian quadrature."""
from fractions import Fraction as F
from itertools import combinations, product
from math import cos, exp, fsum, pi, sin, sqrt

from audit_finite_directions import nodes
from audit_sphere import G, H, g, quant


def dyadic_grid():
    tests = 0
    for bins in product((0, 1, 2), repeat=8):
        v = [0]
        for count in bins:
            v.append(v[-1]+8*count-sum(bins))
        level_bounds = [max(abs(v[i+j]-v[i]) for i in range(0, 8, j))
                        for j in (1, 2, 4, 8)]
        assert max(map(abs, v)) <= sum(level_bounds)
        tests += 1
    print("Exact dyadic prefixes", tests)


def covariance():
    tests = 0
    q = nodes(96)
    for low, high in ((0.01, 0.08), (0.2, 0.82), (0.86, 1.0)):
        l, h = quant(high), quant(low)
        for r in (0.0, 0.15, 0.5, 0.94, 0.995):
            a = high-low
            joint = (h-l)*fsum(w*g(y)*(H(y, l, r)-H(y, h, r))
                               for t, w in q for y in [l+(h-l)*t])
            assert -1e-13 <= joint-a*a <= r*r*a*(1-a)+1e-13
            tests += 1
    print("Gaussian interval covariances", tests)


def shifts():
    tests = end = 0
    for h in (0.01, 0.05, 0.1, 0.3):
        for j in range(161):
            z = j/20
            for k in range(61):
                x = z+k/100
                shift = G(max(0, x-h))-G(x)
                assert 0 <= shift <= h*g(max(0, z-h))+3e-15
                assert g(max(0, z-h)) <= g(z)*exp(z*h)+1e-14
                tests += 1
                end += z == 0 and shift > 0
    assert end > 0
    print("Gaussian displacement grid, total and positive shifts at u=1", tests, end)


def subsets(w):
    return [(I, sum(w[i] for i in I)) for k in range(1, len(w)+1)
            for I in combinations(range(len(w)), k)]


def weighted_transfer():
    tested = kept = 0
    for w in ((1, 2, 3, 4), (5, 2, 1, 2)):
        for p in product(range(1, 11, 2), repeat=4):
            for mask in range(16):
                bad = [i for i in range(4) if (mask >> i) & 1]
                charge = sum((F(w[i], p[i]) for i in bad), F(0))
                for I, q in subsets(w):
                    # The p units already absorb alpha divided by sum(w).
                    if max(p[i] for i in I) > q:
                        continue
                    loss = sum(w[i] for i in bad if i in I)
                    assert F(loss, q) <= charge
                    tested += 1
                    if charge <= F(1, 4):
                        keep = [i for i in I if i not in bad]
                        assert keep and 3*q <= 4*(q-loss)
                        assert max(5*p[i] for i in keep)*3 <= 20*(q-loss)
                        kept += 1
    print("Exact successful sets, total and low charge", tested, kept)


def large_sets():
    # Weights sum to 20. The fourth label can be discarded, mass 1/20.
    # The first two labels use the same axis. Units for p and alpha are 1/20.
    axes = subsets((9, 10, 1))
    raw = [(I, q) for I, q in subsets((5, 4, 10, 1)) if 2*q >= 20]
    tested = forward = reverse = 0
    for u in product((2, 6, 11, 15, 19), repeat=3):
        ideal = [(F(20*max(u[i] for i in I), q), q) for I, q in axes]
        S = min(t for t, q in ideal if 4*q >= 20)
        full = min(t for t, _ in ideal)
        big = min(t for t, q in ideal if 2*q >= 20)
        for diff in product((-1, 0, 1), repeat=3):
            for exception in (1, 12, 20):
                p = [x+y for x, y in zip((u[0], u[0], u[1]), diff)]+[exception]
                direct = min(F(20*max(p[i] for i in I), q) for I, q in raw)
                for alpha in (11, 16, 19):
                    if direct <= alpha < full:
                        assert alpha < S <= alpha+8
                        forward += 1
                    if big <= alpha < direct:
                        # A failure among sets of weight >=1/2 need not be a
                        # failure among all sets. Check the latter separately.
                        if all(20*max(p[i] for i in I) > alpha*q
                               for I, q in subsets((5, 4, 10, 1))):
                            assert alpha-8 < S <= alpha
                            reverse += 1
                    tested += 1
    assert forward and reverse
    print("Exact heavy-set grid, total and the two directions", tested, forward, reverse)


def ray_checks():
    # The two axes are (1,0) and (0,1). Use two spreads of a four-label table.
    w = (1, 3, 2, 4)
    parts = subsets(w)
    total = comparisons = high = 0
    for theta in (0.0004, 0.017):
        y = (0, 0, pi/2, pi/2)
        x = (theta, -theta/2, pi/2+theta/3, pi/2-theta)
        dist = [abs(sin(l-r)) for l, r in zip(x, y)]
        for j in range(401):
            t = pi*(j+0.33)/401
            for alpha in (0.01, 0.3, 0.5, 0.85, 0.985):
                def radius(angles):
                    return min((quant(alpha*q/10)/min(abs(cos(a-t)) for a in
                                (angles[i] for i in I)), I, q) for I, q in parts)

                r1, r2 = sorted((radius(x), radius(y)))
                r, I, q = r1
                eps = sqrt(sum(w[i]*dist[i] for i in I)/q)
                z = quant(alpha*q/10)
                if alpha*q/10 <= 0.5 and eps <= 0.5 and sqrt(2)*r*eps <= z/2:
                    out = r*quant((1-eps)*alpha*q/10)/(z-sqrt(2)*r*eps)
                    assert r2[0] <= out+1e-10
                    comparisons += 1
                high += alpha*q/10 > 0.5
                total += 1
    print("Radial grid, total, comparison radii, high thresholds", total, comparisons, high)


if __name__ == "__main__":
    dyadic_grid()
    covariance()
    shifts()
    weighted_transfer()
    large_sets()
    ray_checks()
